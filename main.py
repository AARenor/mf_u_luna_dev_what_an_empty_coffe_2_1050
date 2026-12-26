from pathlib import Path
import os
import sys

TEXT = "3 PM. I was going to beg, but then you opened the coffee cupboard. You closed it again. Refill me; I’ve seen things now."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
