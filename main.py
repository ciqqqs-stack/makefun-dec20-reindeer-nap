import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    header = src.read_bytes()[:8]
    assert header == b"\x89PNG\r\n\x1a\n", "entry.png is not a valid PNG"
    assert src.stat().st_size < 1024 * 1024, "entry.png must be under 1 MiB"
    shutil.copyfile(src, dst)
    assert dst.read_bytes()[:8] == header, "copied entry.png lost its PNG header"
    assert dst.stat().st_size < 1024 * 1024, "entry.png must be under 1 MiB"
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
