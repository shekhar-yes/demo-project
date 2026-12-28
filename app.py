
from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My Flask Application!</h1>
    <p>Successfully deployed on Google Cloud Run.</p>
    <p>Created using Python Flask and Docker.</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8081))
    app.run(host="0.0.0.0", port=port)
