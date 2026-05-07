from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.before_request
def log_request():
    print({
        "path": request.path,
        "method": request.method,
        "time": str(datetime.utcnow())
    })

@app.route("/")
def home():
    return "Hello"

if __name__ == "__main__":
    app.run(debug=True)
