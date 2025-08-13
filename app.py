from flask import Flask, render_template, request, jsonify
import json
import random
import responses  # your custom responses.py file

# Load intents file
with open("intents.json", "r") as f:
    intents = json.load(f)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.form["message"].lower()

    # Match intent
    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in user_message:
                return jsonify({"reply": random.choice(intent["responses"])})

    # Fallback from responses.py
    return jsonify({"reply": responses.default_response()})

if __name__ == "__main__":
    app.run(debug=True)