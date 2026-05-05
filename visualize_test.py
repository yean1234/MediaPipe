import pandas as pd
import matplotlib.pyplot as plt

# 샘플 데이터 만들기
data = {
    "frame": [0, 1, 2, 3, 4],
    "timestamp_ms": [0, 33, 66, 99, 132],
    "happiness": [0.10, 0.15, 0.30, 0.55, 0.70],
    "sadness": [0.05, 0.04, 0.03, 0.02, 0.01],
    "surprise": [0.20, 0.25, 0.35, 0.25, 0.15],
    "anger": [0.03, 0.02, 0.02, 0.01, 0.01],
    "neutral": [0.62, 0.54, 0.30, 0.17, 0.13]
}

df = pd.DataFrame(data)

emotion_cols = ["happiness", "sadness", "surprise", "anger", "neutral"]

# 감정별 평균값 계산
emotion_mean = df[emotion_cols].mean()

# Bar chart
plt.figure(figsize=(8, 5))
plt.bar(emotion_mean.index, emotion_mean.values)
plt.ylim(0, 1)
plt.xlabel("Emotion")
plt.ylabel("Average Score")
plt.title("Average Emotion Intensity")
plt.show()