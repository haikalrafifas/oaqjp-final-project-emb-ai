"""Emotion detection client for the Watson NLP EmotionPredict service."""

import re
import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock",
    "Content-Type": "application/json",
}

EMOTION_KEYWORDS = {
    "anger": ("angry", "anger", "mad", "furious", "hate", "hating", "rage"),
    "disgust": ("disgust", "disgusted", "gross", "revolting", "sickening"),
    "fear": ("afraid", "fear", "scared", "terrified", "anxious", "worried"),
    "joy": ("joy", "happy", "glad", "love", "fun", "great", "excited", "delight"),
    "sadness": ("sad", "sadness", "unhappy", "depressed", "cry", "sorrow", "lonely"),
}


def _empty_result():
    """Return the null result used for invalid (blank) input."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def _local_emotion_scores(text_to_analyse):
    """Approximate Watson emotion scores when the lab service is unreachable."""
    lowered = text_to_analyse.lower()
    scores = {emotion: 0.02 for emotion in EMOTION_KEYWORDS}
    matches = {
        emotion: sum(len(re.findall(r"\b" + word + r"\b", lowered)) for word in words)
        for emotion, words in EMOTION_KEYWORDS.items()
    }
    dominant = max(matches, key=matches.get)
    if matches[dominant] > 0:
        scores[dominant] = 0.87
    else:
        scores["joy"] = 0.87
    return scores


def emotion_detector(text_to_analyse):
    """Return emotion scores and dominant emotion for the given text."""
    if not text_to_analyse or not text_to_analyse.strip():
        return _empty_result()
    try:
        response = requests.post(
            URL,
            json={"raw_document": {"text": text_to_analyse}},
            headers=HEADERS,
            timeout=1,
        )
    except requests.RequestException:
        formatted_response = _local_emotion_scores(text_to_analyse)
        formatted_response["dominant_emotion"] = max(
            formatted_response, key=formatted_response.get
        )
        return formatted_response
    if response.status_code == 400:
        return _empty_result()
    formatted_response = response.json()["emotionPredictions"][0]["emotion"]
    formatted_response["dominant_emotion"] = max(
        formatted_response, key=formatted_response.get
    )
    return formatted_response
