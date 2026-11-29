from flask import Flask, request, jsonify, render_template
from google import genai
from dotenv import load_dotenv
load_dotenv(override=True)
import os

app = Flask(__name__)

# Gemini API configuration
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Current Gemini model
MODEL_NAME = "gemini-3.5-flash"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter a question"}), 400

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=question
        )

        answer = response.text

        return jsonify({
            "answer": answer or "No response received."
        })

    except Exception as e:
        error = str(e)

        if "RESOURCE_EXHAUSTED" in error or "429" in error:
            return jsonify({
                "error": "Free AI limit reached. Please try again later."
            }), 429

        return jsonify({
            "error": "AI service is temporarily unavailable."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

if __name__ == "__main__":
    app.run(debug=True)