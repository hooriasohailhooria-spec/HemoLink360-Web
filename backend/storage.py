"""Safe JSON storage for local demos and fictional starter data."""

import json
from pathlib import Path

from backend.records import BLOOD_GROUPS

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_FILE = PROJECT_ROOT / "data" / "sample_data.json"
RUNTIME_FILE = PROJECT_ROOT / "data" / "runtime" / "demo_data.json"


def _validate_data(data):
    """Reject unreadable structures rather than silently replacing user records."""
    required = ("inventory", "donors", "recipients", "verifications", "issuances")
    if not isinstance(data, dict) or any(key not in data for key in required):
        raise ValueError("JSON data is missing a required HemoLink section.")
    if not isinstance(data["inventory"], dict):
        raise ValueError("JSON inventory must be an object.")
    for group in BLOOD_GROUPS:
        units = data["inventory"].get(group)
        if not isinstance(units, int) or isinstance(units, bool) or units < 0:
            raise ValueError(
                "JSON inventory must contain a non-negative whole-unit count "
                "for " + group + "."
            )
    for key in required[1:]:
        if not isinstance(data[key], list) or any(
            not isinstance(record, dict) for record in data[key]
        ):
            raise ValueError("JSON section '" + key + "' must be a list of objects.")
    return data


def load_data(path):
    """Read one JSON file and give a clear error for missing or invalid data."""
    try:
        with open(path, "r", encoding="utf-8") as data_file:
            return _validate_data(json.load(data_file))
    except FileNotFoundError as error:
        raise ValueError("Data file not found: " + str(path)) from error
    except json.JSONDecodeError as error:
        raise ValueError(
            "Data file contains invalid JSON at line "
            + str(error.lineno)
            + ", column "
            + str(error.colno)
            + "."
        ) from error


def load_sample_data():
    return load_data(SAMPLE_FILE)


def load_local_data():
    """Create the local runtime copy once, then load it on future visits."""
    if not RUNTIME_FILE.exists():
        data = load_sample_data()
        save_local_data(data)
        return data
    return load_data(RUNTIME_FILE)


def save_local_data(data):
    """Write local demo records as readable JSON."""
    RUNTIME_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = RUNTIME_FILE.with_suffix(".tmp")
    with open(temporary_file, "w", encoding="utf-8") as data_file:
        json.dump(_validate_data(data), data_file, indent=2)
    temporary_file.replace(RUNTIME_FILE)
