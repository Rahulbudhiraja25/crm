from flask import Flask
from sqlalchemy import text

app = Flask(__name__)


@app.route("/health")
def healthcheck():
    return "Up"


if __name__ == "__main__":
    app.run(debug=True)