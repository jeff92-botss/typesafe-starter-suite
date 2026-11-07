"""All question wording for shelf-package detection (Box + companion Noul).

Decision (in decide.py): log a detection with box, skip, or flag unreadable.
Box always returns a location — pair it with a companion Noul.
"""

from __future__ import annotations

from pathlib import Path

from typesafe_sdk import Box, Choice, Image, Noul, NoulCriteria

NOUL_YES = 0.7
NOUL_NO = 0.3
# Box confidence is separate from the Noul; tune on your images.
MIN_BOX_CONFIDENCE = 0.55

ASSET_PATH = Path(__file__).resolve().parent / "assets" / "shelf_placeholder.png"

CONDITION_CRITERIA = {
    "intact": "The package looks closed and undamaged.",
    "damaged": "The package looks crushed, torn, or otherwise damaged.",
    "open": "The package appears open or partially unpacked.",
}


def build_questions() -> dict:
    return {
        "package_present": Noul(
            instructions="Is there at least one shipping package in `shelf_photo`?",
            criteria=NoulCriteria(
                true="A cardboard or shipping package is clearly visible on the shelf.",
                false="The shelf shows no shipping package (empty shelf or only loose items).",
            ),
        ),
        "package_box": Box(instructions="the shipping package in `shelf_photo`"),
        "package_condition": Choice(
            instructions="What is the condition of the shipping package in `shelf_photo`?",
            criteria=CONDITION_CRITERIA,
        ),
    }


def sample_state() -> dict:
    """State for a live call. Default runners do not send this to the API."""
    return {
        "shelf_photo": Image(ASSET_PATH),
        "camera_id": "aisle-3-cam",
        "note": "Placeholder PNG generated for the starter suite.",
    }


def sample_state_paths_only() -> dict:
    """JSON-serializable sample without Image objects (for printing / fixtures)."""
    return {
        "shelf_photo_path": str(ASSET_PATH),
        "camera_id": "aisle-3-cam",
        "note": "Placeholder PNG generated for the starter suite.",
    }
