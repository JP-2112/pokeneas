"""Run the Flask WSGI app using waitress (works on Windows).

Usage (PowerShell):
    python run_waitress.py

This will bind to 0.0.0.0:8000 by default.
"""
from waitress import serve

from app.wsgi import app


def main(host: str = "0.0.0.0", port: int = 8000) -> None:
    # small startup message so it's obvious the server began
    print(f"Starting Waitress on http://{host}:{port} — press Ctrl+C to stop")
    serve(app, host=host, port=port)


if __name__ == "__main__":
    main()
