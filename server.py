from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_API_KEY = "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"

headers = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json"
}

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"reply": "Nie podałeś wiadomości."}), 400

    payload = {
        "model": "mistral-7b-instruct",
        "messages": [{"role": "user", "content": user_message}],
        "max_tokens": 200,
        "temperature": 0.7
    }

    try:
        response = requests.post(OPENROUTER_API_URL, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        reply = data["choices"][0]["message"]["content"]
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Błąd API: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)