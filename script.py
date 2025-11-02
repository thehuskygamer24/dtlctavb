from flask import Flask, abort

app = Flask(__name__)

@app.route("/connect")
def connection():
    return "connected"
@app.route("/auth")
def auth():
    return "true-A"
@app.route("/")
def index():
    abort(500)
