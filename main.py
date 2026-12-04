"""Thin stdlib entrypoint for the news-image-20261203 entry.

The front-page image was rendered ahead of time by build/render.py
and is committed beside this file as entry.png. All this program
does at grading time is deliver those exact bytes to the output
directory, so it needs nothing beyond the Python standard library.
"""

import os
import shutil
from pathlib import Path

IMAGE_NAME = "entry.png"


def output_directory():
    """Return the directory the grader wants the image written to.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; a blank value
    counts as unset, and the production default is /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return Path(chosen)
    return Path("/output")


def main():
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / IMAGE_NAME)


if __name__ == "__main__":
    main()
