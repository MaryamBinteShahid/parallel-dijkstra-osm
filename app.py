"""Emotion -> UI preference data collection app.

Run:  streamlit run app.py

Flow per trial:
  1. Screen asks the user to show a target emotion (happy / sad / angry).
  2. Live webcam is scored with DeepFace for a few seconds; scores are averaged.
  3. If the dominant emotion (among the 3) matches the target, the trial continues.
  4. The same content is shown in all 8 UI formats (random order).
  5. The user rates every format 1-5 and picks a favourite.
  6. One row is appended to data/emotion_ui_dataset.csv.
"""

import csv
import random
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from content import EMOTIONS, FORMAT_LABELS, FORMATS, TOPICS

DATA_PATH = Path("data/emotion_ui_dataset.csv")

DETECT_SECONDS = 4        # how long the webcam is sampled per attempt
SAMPLE_EVERY = 0.4        # seconds between DeepFace calls
MIN_FACE_FRAMES = 3       # need at least this many frames with a face
MATCH_THRESHOLD = 0.5     # target's share among the 3 emotions must be >= this
MAX_FAILS_BEFORE_OVERRIDE = 3

COLUMNS = (
    ["user_id", "trial_id", "timestamp", "topic", "query", "target_emotion",
     "detected_emotion", "score_happy", "score_sad", "score_angry",
     "raw_dominant_emotion", "face_frames", "attempts", "match_forced",
     "formats_order", "preferred_format"]
    + [f"rating_{f}" for f in FORMATS]
)


# ---------------------------------------------------------------- detection
def detect_emotion(placeholder):
    """Sample the webcam and return averaged emotion scores, or None."""
    import cv2
    from deepface import DeepFace

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        st.error("Could not open the webcam. Close other apps using it and try again.")
        return None

    all_emotions = ["angry", "disgust", "fear", "happy", "sad", "surprise", "neutral"]
    samples = []
    start = time.time()
    last = 0.0
    try:
        while time.time() - start < DETECT_SECONDS:
            ok, frame = cap.read()
            if not ok:
                continue
            placeholder.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB",
                              caption="Live webcam", width=420)
            if time.time() - last < SAMPLE_EVERY:
                continue
            last = time.time()
            try:
                res = DeepFace.analyze(frame, actions=["emotion"],
                                       enforce_detection=True, silent=True)
                res = res[0] if isinstance(res, list) else res
                samples.append(res["emotion"])
            except ValueError:
                continue  # no face in this frame
    finally:
        cap.release()
        placeholder.empty()

    if len(samples) < MIN_FACE_FRAMES:
        return {"ok": False, "face_frames": len(samples)}

    avg = {e: sum(s[e] for s in samples) / len(samples) for e in all_emotions}
    three = {e: avg[e] for e in EMOTIONS}
    total = sum(three.values()) or 1.0
    share = {e: three[e] / total for e in EMOTIONS}
    return {
        "ok": True,
        "face_frames": len(samples),
        "share": share,
        "detected": max(share, key=share.get),
        "raw_dominant": max(avg, key=avg.get),
    }


# ------------------------------------------------------------------ storage
def load_done(user):
    if not DATA_PATH.exists():
        return set()
    df = pd.read_csv(DATA_PATH)
    df = df[df["user_id"] == user]
    return set(zip(df["topic"], df["target_emotion"]))


def next_trial_id():
    if not DATA_PATH.exists():
        return 1
    return len(pd.read_csv(DATA_PATH)) + 1


def save_row(row):
    DATA_PATH.parent.mkdir(exist_ok=True)
    new = not DATA_PATH.exists()
    with open(DATA_PATH, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if new:
            w.writeheader()
        w.writerow(row)


# ---------------------------------------------------------------- rendering
def render_format(fmt, data):
    if fmt == "paragraph":
        st.write(data)
    elif fmt == "bullets":
        for b in data:
            st.markdown(f"- {b}")
    elif fmt == "table":
        st.dataframe(pd.DataFrame(data["rows"], columns=data["columns"]),
                     hide_index=True)
    elif fmt == "cards":
        cols = st.columns(len(data))
        for col, (title, text) in zip(cols, data):
            with col.container(border=True):
                st.markdown(f"**{title}**")
                st.write(text)
    elif fmt == "steps":
        for i, s in enumerate(data, 1):
            st.markdown(f"{i}. {s}")
    elif fmt == "chart":
        if data["kind"] == "graphviz":
            st.graphviz_chart(data["dot"])
        elif data["kind"] == "bar":
            st.bar_chart(data["data"])
        else:
            st.line_chart(data["data"])
        st.caption(data["caption"])
    elif fmt == "qa":
        for q, a in data:
            st.markdown(f"**{q}**")
            st.write(a)
    elif fmt == "summary":
        st.info(data["summary"])
        for title, text in data["details"]:
            with st.expander(title):
                st.write(text)


# --------------------------------------------------------------------- app
st.set_page_config(page_title="Emotion to UI study", layout="wide")
ss = st.session_state

st.sidebar.header("Participant")
user = st.sidebar.text_input("Enter your user ID (press Enter)").strip().lower()
if not user:
    st.title("Emotion to UI preference study")
    st.info("Enter your user ID in the sidebar to start.")
    st.stop()
if ss.get("user") != user:
    ss.user = user
    ss.stage = "prompt"
    ss.fails = 0
    ss.detection = None
    ss.order = None
    ss.last_msg = None

done = load_done(user)
pending = [(t, e) for t in TOPICS for e in EMOTIONS if (t, e) not in done]
random.Random(user).shuffle(pending)
total_trials = len(TOPICS) * len(EMOTIONS)
st.sidebar.write(f"Completed: {total_trials - len(pending)} / {total_trials}")

st.title("Emotion to UI preference study")

if not pending:
    st.success(f"{user} has finished all trials. Switch user in the sidebar, "
               "or run analyze.py to see the results.")
    st.stop()

topic, target = pending[0]
query = TOPICS[topic]["query"]

# ------------------------------------------------------------ stage: prompt
if ss.stage == "prompt":
    st.subheader(f"Trial {total_trials - len(pending) + 1} of {total_trials}")
    st.markdown(f"### Show this emotion: **{target.upper()}**")
    st.write("Face the camera and look " + target + ". Then press the button and hold the "
             "expression for a few seconds.")
    st.write(f"Your query for this trial: **{query}**")

    if ss.last_msg:
        st.warning(ss.last_msg)

    live = st.empty()
    if st.button("Start webcam check", type="primary"):
        ss.fails = ss.get("fails", 0)
        res = detect_emotion(live)
        if res is None:
            pass
        elif not res["ok"]:
            ss.fails += 1
            ss.last_msg = (f"Face not detected clearly enough ({res['face_frames']} good frames). "
                           "Check lighting and try again.")
            st.rerun()
        else:
            ss.attempts = ss.fails + 1
            sc = ", ".join(f"{e} {res['share'][e]:.2f}" for e in EMOTIONS)
            if res["detected"] == target and res["share"][target] >= MATCH_THRESHOLD:
                ss.detection = {**res, "forced": False}
                ss.order = random.sample(FORMATS, len(FORMATS))
                ss.stage = "rate"
                ss.last_msg = None
                st.rerun()
            else:
                ss.fails += 1
                ss.last_msg = (f"Detected {res['detected']} ({sc}), not {target}. "
                               "Try again with a clearer expression.")
                ss.pending_res = res
                st.rerun()

    if ss.fails >= MAX_FAILS_BEFORE_OVERRIDE and ss.get("pending_res"):
        if st.button("Accept anyway (logged as not matched)"):
            res = ss.pending_res
            ss.attempts = ss.fails + 1
            ss.detection = {**res, "forced": True}
            ss.order = random.sample(FORMATS, len(FORMATS))
            ss.stage = "rate"
            ss.last_msg = None
            st.rerun()

# ------------------------------------------------------------- stage: rate
elif ss.stage == "rate":
    det = ss.detection
    st.subheader(query)
    st.caption("Same answer shown in 8 layouts. Open each tab, rate it 1 (poor) to 5 (great) "
               "for how well it suits you right now, then pick your favourite.")

    with st.form("rating_form"):
        tabs = st.tabs([FORMAT_LABELS[f] for f in ss.order])
        ratings = {}
        for tab, fmt in zip(tabs, ss.order):
            with tab:
                render_format(fmt, TOPICS[topic][fmt])
                st.divider()
                ratings[fmt] = st.radio(f"Rate: {FORMAT_LABELS[fmt]}", [1, 2, 3, 4, 5],
                                        horizontal=True, index=None, key=f"r_{fmt}")
        label_to_fmt = {FORMAT_LABELS[f]: f for f in FORMATS}
        fav_label = st.selectbox("Your favourite layout", list(label_to_fmt), index=None)
        favourite = label_to_fmt.get(fav_label)
        submitted = st.form_submit_button("Save trial", type="primary")

    if submitted:
        if favourite is None or any(v is None for v in ratings.values()):
            st.error("Please rate all 8 layouts and pick a favourite.")
        else:
            row = {
                "user_id": user,
                "trial_id": next_trial_id(),
                "timestamp": datetime.now().isoformat(timespec="seconds"),
                "topic": topic,
                "query": query,
                "target_emotion": target,
                "detected_emotion": det["detected"],
                "score_happy": round(det["share"]["happy"], 4),
                "score_sad": round(det["share"]["sad"], 4),
                "score_angry": round(det["share"]["angry"], 4),
                "raw_dominant_emotion": det["raw_dominant"],
                "face_frames": det["face_frames"],
                "attempts": ss.attempts,
                "match_forced": det["forced"],
                "formats_order": "|".join(ss.order),
                "preferred_format": favourite,
            }
            for f in FORMATS:
                row[f"rating_{f}"] = ratings[f]
            save_row(row)
            for f in FORMATS:
                ss.pop(f"r_{f}", None)
            ss.stage = "prompt"
            ss.fails = 0
            ss.detection = None
            ss.pending_res = None
            ss.last_msg = None
            st.rerun()
