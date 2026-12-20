"""Copy the finished reindeer picture into the grader output folder."""
import os
import shutil
from pathlib import Path

PNG_MAGIC = bytes([137, 80, 78, 71, 13, 10, 26, 10])
LIMIT_BYTES = 1024 * 1024


def deliver() -> Path:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    with source.open("rb") as fh:
        magic = fh.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise ValueError("entry.png does not start with the PNG signature")
    if source.stat().st_size >= LIMIT_BYTES:
        raise ValueError("entry.png is not under the one-mebibyte cap")
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise IOError("copied picture size differs from the original")
    print(f"reindeer picture delivered to {target} ({target.stat().st_size} bytes)")
    return target


if __name__ == "__main__":
    deliver()
