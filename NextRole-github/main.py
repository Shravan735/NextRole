import os

from app import app  # noqa: F401

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "0").lower() in {"1", "true", "yes"}
    app.run(host=os.environ.get("HOST", "0.0.0.0"), port=5000, debug=debug)
