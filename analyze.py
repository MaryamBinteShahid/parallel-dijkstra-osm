"""Summarise the collected dataset: who prefers which UI in which emotion."""

import pandas as pd

from content import FORMATS

df = pd.read_csv("data/emotion_ui_dataset.csv")
print(f"{len(df)} trials, users: {sorted(df['user_id'].unique())}")
print(f"Detector matched target in {(df['detected_emotion'] == df['target_emotion']).mean():.0%} of trials\n")

print("Favourite format per user x emotion (target emotion):")
fav = df.pivot_table(index="user_id", columns="target_emotion", values="preferred_format",
                     aggfunc=lambda s: ", ".join(sorted(set(s))))
print(fav, "\n")

rating_cols = [f"rating_{f}" for f in FORMATS]
print("Mean rating per format by emotion:")
by_emotion = df.groupby("target_emotion")[rating_cols].mean().round(2)
by_emotion.columns = FORMATS
print(by_emotion, "\n")

print("Mean rating per format by user x emotion:")
by_user = df.groupby(["user_id", "target_emotion"])[rating_cols].mean().round(2)
by_user.columns = FORMATS
print(by_user)

fav.to_csv("data/summary_favourite_format.csv")
by_user.to_csv("data/summary_mean_ratings.csv")
