"""
Content Calendar Builder

Creates a CSV marketing calendar from generated posts.
Behavior identical to original implementation.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import List, Dict, Any

import pandas as pd


logger = logging.getLogger(__name__)


REQUIRED_FIELDS = {
    "day",
    "topic",
    "post",
    "caption",
    "hashtags",
    "image_prompt",
}


def build_calendar(posts: List[Dict[str, Any]], output_folder: str | Path) -> str:
    """
    Build a CSV content calendar from generated posts.

    Args:
        posts: List of dictionaries containing post data.
        output_folder: Folder where the CSV will be written.

    Returns:
        Path to the generated CSV file.
    """

    if not posts:
        raise ValueError("Posts list is empty. Cannot build calendar.")

    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []

    for index, post in enumerate(posts, start=1):

        missing = REQUIRED_FIELDS - post.keys()

        if missing:
            logger.warning(
                "Post %s missing fields: %s",
                index,
                ", ".join(missing),
            )

        rows.append(
            {
                "Day": post.get("day", ""),
                "Topic": post.get("topic", ""),
                "Post": post.get("post", ""),
                "Caption": post.get("caption", ""),
                "Hashtags": post.get("hashtags", ""),
                "Image Prompt": post.get("image_prompt", ""),
            }
        )

    df = pd.DataFrame(rows)

    file_path = output_path / "content_calendar.csv"

    try:
        df.to_csv(file_path, index=False)
    except Exception as exc:
        logger.exception("Failed to write calendar CSV")
        raise RuntimeError("Calendar export failed") from exc

    logger.info("Content calendar created: %s", file_path)

    return str(file_path)