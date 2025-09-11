from flask import flask

app = flask(__name__)

@app.route("/")
def hello_wold():
    return "<p>Hello, Wold!</P>"
    