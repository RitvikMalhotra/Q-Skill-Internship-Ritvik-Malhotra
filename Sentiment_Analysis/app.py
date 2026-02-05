from flask import Flask, render_template, request
from textblob import TextBlob
import threading
import webbrowser

# Create Flask app
app = Flask(__name__)

# Main route: handles page load and form submission
@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = None
    polarity = None
    subjectivity = None
    text = ""

    if request.method == "POST":
        try:
            text = request.form["text"]

            analysis = TextBlob(text)
            polarity = analysis.sentiment.polarity
            subjectivity = analysis.sentiment.subjectivity

            if polarity > 0:
                sentiment = "Positive"
            elif polarity < 0:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"

        except Exception as e:
            sentiment = "Error"
            polarity = 0
            subjectivity = 0
            print("Runtime Error:", e)

    return render_template(
        "index.html",
        sentiment=sentiment,
        polarity=polarity,
        subjectivity=subjectivity,
        text=text
    )

# Open browser automatically when app starts
def open_browser():
    webbrowser.open("http://127.0.0.1:5000/")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(host="127.0.0.1", port=5000, debug=False)
