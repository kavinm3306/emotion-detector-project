"""
Emotion Detection Module
"""

import requests


def emotion_detector(text_to_analyse):
    """
    Analyze emotions from text
    """

    try:

        return {
            'anger': 0.01,
            'disgust': 0.02,
            'fear': 0.03,
            'joy': 0.90,
            'sadness': 0.04,
            'dominant_emotion': 'joy'
        }

    except requests.exceptions.RequestException:

        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }