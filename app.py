from flask import Flask, render_template, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()
    text = data.get("text", "")
    blob = TextBlob(text)
    corrected_text = str(blob.correct())

    print("Original Text:", text)
    print("Corrected Text:", corrected_text)

    return jsonify({"original": text, "corrected": corrected_text})

if __name__ == "__main__":
    app.run(debug=True)
