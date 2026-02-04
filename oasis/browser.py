from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Store messages temporarily
messages = []

@app.route("/")
def home():
    return "hello"

@app.route("/send", methods=["POST"])
def send():
    msg = request.form.get("message")
    if msg:
        messages.append(msg)
    return jsonify({"status": "ok"})

@app.route("/messages")
def get_messages():
    return jsonify(messages)

if __name__ == "__main__":
    app.run(debug=True)
