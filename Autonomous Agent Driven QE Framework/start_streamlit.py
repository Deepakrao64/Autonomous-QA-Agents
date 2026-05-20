"""Detached Streamlit launcher for Windows process runners."""

from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parent
LOG_PATH = PROJECT_ROOT / "streamlit.detached.log"


def main() -> None:
    """Start the Streamlit frontend with stdout and stderr redirected."""
    log_file = LOG_PATH.open("a", encoding="utf-8")
    sys.stdout = log_file
    sys.stderr = log_file

    from streamlit.web import bootstrap

    bootstrap.run(
        str(PROJECT_ROOT / "frontend" / "app.py"),
        False,
        [],
        {
            "server.headless": True,
            "server.port": 8501,
            "server.fileWatcherType": "none",
        },
    )


if __name__ == "__main__":
    main()
