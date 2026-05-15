import json
from flask import Flask, request, jsonify
from summarizer import summarize_text

app = Flask(__name__, static_folder="../frontend", static_url_path="")

@app.route("/")
def index():
    return app.send_static_file("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    if not request.is_json:
        return jsonify(error="JSON request required"), 400

    payload = request.get_json()
    text = payload.get("text", "").strip()
    max_sentences = payload.get("max_sentences", 3)

    try:
        max_sentences = int(max_sentences)
    except (TypeError, ValueError):
        max_sentences = 3

    if not text:
        return jsonify(error="No text provided"), 400

    summary = summarize_text(text, max_sentences=max_sentences)
    return jsonify(summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
