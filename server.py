"""Flask server for the Emotion Detection application."""

from flask import Flask, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def home():
    """Display the home page."""
    return """
    <h1>Emotion Detection</h1>
    <form action="/emotionDetector">
    <input name="textToAnalyze" placeholder="Enter text">
    <button type="submit">Analyze</button>
    </form>
    """


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze text and return the detected emotions."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    result = emotion_detector(text_to_analyze)

    if result is None or result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']}, "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
