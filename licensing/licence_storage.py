import json
import os
from pathlib import Path


# Store licence information in the user's Windows AppData folder.
APP_DATA_FOLDER = Path(
    os.getenv("APPDATA", Path.home())
) / "InsightAI"

# The licence file will be stored separately from settings.json.
LICENCE_FILE = APP_DATA_FOLDER / "licence.json"


def save_licence(licence_data):
    """
    Save the activated licence information to the computer.
    """

    if not isinstance(licence_data, dict):
        raise ValueError("Invalid licence information.")

    try:
        # Create the InsightAI AppData folder if it doesn't exist.
        APP_DATA_FOLDER.mkdir(
            parents=True,
            exist_ok=True
        )

        # Write to a temporary file first to reduce the risk
        # of leaving a partially written licence file.
        temporary_file = LICENCE_FILE.with_suffix(".tmp")

        temporary_file.write_text(
            json.dumps(
                licence_data,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        # Replace the existing licence file.
        temporary_file.replace(LICENCE_FILE)

        return True

    except Exception as error:
        raise RuntimeError(
            f"Unable to save licence: {error}"
        ) from error


def load_licence():
    """
    Load the saved licence information.
    Returns None if no licence has been saved.
    """

    if not LICENCE_FILE.exists():
        return None

    try:
        licence_data = json.loads(
            LICENCE_FILE.read_text(encoding="utf-8")
        )

        if not isinstance(licence_data, dict):
            return None

        return licence_data

    except (json.JSONDecodeError, OSError):
        return None


def delete_licence():
    """
    Delete the locally saved licence.
    """

    try:
        if LICENCE_FILE.exists():
            LICENCE_FILE.unlink()

        return True

    except OSError as error:
        raise RuntimeError(
            f"Unable to delete licence: {error}"
        ) from error