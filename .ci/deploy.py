#!/usr/bin/env python3

import os
import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).parent.parent
USERNAME = "__token__"
PASSWORD = os.environ["PYPI_TOKEN"]


def upload() -> None:
    cmd = ["twine", "upload", "--username", USERNAME, "--password", PASSWORD, "dist/*"]

    try:
        subprocess.run(cmd, cwd=REPO_DIR, check=True)
    except subprocess.CalledProcessError:
        sys.exit("upload failed")


if __name__ == "__main__":
    upload()
