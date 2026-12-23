"""Cat Crime Scene: Wordless Comedy.

Writes the finished 1024x1024 wordless illustration to the grader's
output path. The artwork ships beside this file in the repository:
a proud orange tabby sits bolt-upright, chin lifted and eyes wide with
innocence, beside the cracked terracotta flowerpot it plainly knocked
over -- soil fanned across the floor, muddy paw prints trailing
straight to its paws, one soil-caked paw hidden under the clean one,
a smudge of soil on its cheek and a leaf still stuck on its head.
No caption, no lettering, no speech bubble: the picture is the joke.
"""

import os
import shutil
import sys


def output_path():
    """Where the grader expects the single entry image."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def artwork_path():
    """The illustration shipped in this repository, beside main.py."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "artwork.jpg")


MAX_BYTES = 1_048_576  # the gate: one whole image, at most 1 MiB


def check_artwork(path):
    """Refuse to ship anything but a whole JPEG inside the size gate."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        return f"artwork is {size} bytes, gate is 1..{MAX_BYTES}"
    with open(path, "rb") as fh:
        head = fh.read(2)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8" or tail != b"\xff\xd9":
        return "artwork is not a whole JPEG (bad start/end markers)"
    return None


def main():
    src = artwork_path()
    if not os.path.isfile(src):
        print(f"missing artwork: {src}", file=sys.stderr)
        return 1
    problem = check_artwork(src)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    # The copy is the entry: prove it landed whole before exiting 0.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("output copy is truncated", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
