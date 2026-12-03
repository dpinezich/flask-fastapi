"""Hello Flask: smoke test for the course setup.

If this endpoint is reachable, Flask + Werkzeug are running on your system.
"""
import sys
from importlib.metadata import version

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def hello():
    return jsonify(
        framework="flask",
        version=version("flask"),
        python=sys.version.split()[0],
        message="Hello from the Flask starter, your setup works.",
    )


if __name__ == "__main__":
    # Start directly via `python app.py` for participants without CLI experience.
    # Later in the course we use `flask run` or `gunicorn`.
    # Port 5001 instead of 5000: on macOS the Flask default 5000 is often
    # taken by AirPlay Receiver (consistent with chapter 1).
    app.run(host="127.0.0.1", port=5001, debug=True)
