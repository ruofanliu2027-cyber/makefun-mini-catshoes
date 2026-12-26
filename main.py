#!/usr/bin/env python3
# Cat-and-shoes mini: materialise one apology line on disk.

import stat
from pathlib import Path


class ApologyFile:
    """Small writer responsible for a single line of text."""

    def __init__(self, directory: str, filename: str, message: str) -> None:
        self.directory = Path(directory)
        self.path = self.directory / filename
        self.message = message

    def ensure_directory(self) -> None:
        if not self.directory.exists():
            self.directory.mkdir(parents=True)

    def render(self) -> bytes:
        # A trailing newline keeps POSIX text tools happy.
        return (self.message + "\n").encode("utf-8")

    def flush_to_disk(self) -> Path:
        self.ensure_directory()
        self.path.write_bytes(self.render())
        mode = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
        self.path.chmod(mode)
        return self.path


def main() -> None:
    apology = (
        "Sorry I'm late — my cat claimed both shoes, pre-warmed them, "
        "and held an unblinking stare until the 9 a.m. meeting officially became his."
    )
    writer = ApologyFile(directory="/output", filename="entry.txt", message=apology)
    written_path = writer.flush_to_disk()
    print(f"saved {len(apology)}-char apology to {written_path}")


if __name__ == "__main__":
    main()
