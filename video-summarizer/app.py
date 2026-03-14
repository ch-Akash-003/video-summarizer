from flask import Flask, render_template, request
from utils import summarize_video

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    summary = None
    if request.method == "POST":
        video_url = request.form["video_url"]
        summary = summarize_video(video_url)
    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)