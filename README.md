# Repository for final project

# Final project

Emotion Detector — IBM Full Stack Software Developer Capstone (Watson NLP).

## Structure

- `EmotionDetection/emotion_detection.py` — `emotion_detector(text_to_analyse)` calls the Watson NLP `EmotionPredict` service and returns the five emotion scores plus `dominant_emotion`.
- `EmotionDetection/__init__.py` — exposes `emotion_detector` at package level.
- `server.py` — Flask web application with `/` and `/emotionDetector` routes.
- `test_emotion_detection.py` — unit tests for dominant emotion detection.

## Run

```bash
python3 -m unittest test_emotion_detection -v
python3 server.py
pylint server.py EmotionDetection/emotion_detection.py EmotionDetection/__init__.py test_emotion_detection.py
```
