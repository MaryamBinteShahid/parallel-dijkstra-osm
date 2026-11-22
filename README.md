# Emotion to UI preference study

Collects which UI format each user prefers while showing happy, sad or angry,
using live webcam emotion detection (DeepFace).

## Setup
```
pip install streamlit deepface tf-keras opencv-python pandas
```
First run downloads the DeepFace emotion model (needs internet once).

## Run
```
streamlit run app.py
```
1. Pick the participant (U1 (Maryam Binte Shahid), U2 (Maryam Ali), U3 (Fatime Faisal)) in the sidebar.
2. Show the requested emotion, press "Start webcam check".
3. If the detector agrees, the same answer appears in 8 layouts (random order).
4. Rate each layout 1-5, pick a favourite, save.

Each user does 6 trials (3 emotions x 2 topics), 18 rows in total.
Rows go to `data/emotion_ui_dataset.csv`. Closing the app and reopening resumes
where that user left off.

## Analyse
```
python analyze.py
```

## Add a topic
Add one entry to `TOPICS` in `content.py` with the same 8 format keys.

## Settings (top of app.py)
`DETECT_SECONDS`, `MATCH_THRESHOLD`, `MAX_FAILS_BEFORE_OVERRIDE`.
