from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "app": "sample-python-app",
        "status": "running",
        "platform": "centralized-jenkins"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)