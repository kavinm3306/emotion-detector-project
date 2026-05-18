"""
Flask server for Emotion Detector
"""

from flask import Flask
from flask import render_template
from flask import request

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route('/')
def index():
    """
    Render homepage
    """
    return render_template('index.html')


@app.route('/emotionDetector')
def emotion_detection():
    """
    Handle emotion detection
    """

    text_to_analyze = request.args.get('textToAnalyze')

    if text_to_analyze == "":
        return (
            "Invalid text! Please try again!"
        )

    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return (
            "Invalid text! Please try again!"
        )

    return (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} "
        f"and 'sadness': {response['sadness']}. "
        f"The dominant emotion is "
        f"{response['dominant_emotion']}."
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
