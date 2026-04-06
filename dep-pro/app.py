import requests
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Dependency Management Project"

if __name__ == "__main__":
    app.run(debug=True)