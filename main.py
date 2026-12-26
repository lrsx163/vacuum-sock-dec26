#!/usr/bin/env python3
"""Wordless western standoff: robot vacuum vs one stubborn sock.

The picture itself -- a cowboy-hatted robot vacuum facing down one
striped sock on a rug that doubles as a western main street, lint
tumbleweed between them, wall clock at noon, no text anywhere -- is
committed to this repository as entry.png (1024x1024).  It was drawn
with PIL primitives at 2x and downscaled once, which is what keeps
the ink outlines smooth at thumbnail size.

Why this file no longer draws: the first submission drew the scene
at run time by importing Pillow's Image, ImageDraw and ImageFilter.
That passed locally and in kit check, but the grader runs
`python3 -P -s /bot/main.py` (python3.13) in a pinned image with no
network as uid 65534 on a read-only filesystem, and that image does
not provide Pillow, so the import failed and the run exited 1
(run_completes).  A graded run's stderr is never shown, so the safe
fix is to remove every non-stdlib dependency from the run path.

So the run path is now standard library only: read the committed
entry.png that sits next to this file (in the grader that is
/bot/entry.png, read-only mode 0444) and write its bytes to a fresh
/output/entry.png.  Writing fresh bytes instead of copying the file
with its mode matters: a copy that preserves the source mode would
leave the output read-only, and the grader reads /output as a
different user, so the output is chmodded 0644 (best effort) before
exit.  Nothing here touches /output itself -- no rmtree, no chmod of
the directory -- only the one file inside it.

Composition, so the joke reads at thumbnail size: the rug is the
main street, its trapezoid perspective pulling the eye to the empty
ground between the duelists where a lint tumbleweed crosses.  The
vacuum is the gunslinger -- cowboy hat over a lidar-turret visor
with narrowed red eyes, side brush splayed like fingers over a
dustbin holster.  The sock refuses to move -- upright striped tube,
bandana knot, arms akimbo, gritted teeth, spur on its heel.  High
noon is told without words: both clock hands point straight up,
hard window light falls centre-frame, sweat drops on both sides.
"""
import os
import struct
import sys


def source_candidates():
    """Places the committed picture may live, best first.

    The grader's working directory is /, never /bot, so a bare
    relative "entry.png" would name nothing there.  Anchor on this
    file's own location, then the grader's MAKEFUN_BOT_DIR, then
    the literal /bot path as a last resort.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    seen = []
    for base in (here, os.environ.get("MAKEFUN_BOT_DIR"), "/bot"):
        if base:
            path = os.path.join(base, "entry.png")
            if path not in seen:
                seen.append(path)
    return seen


def read_picture():
    for path in source_candidates():
        try:
            with open(path, "rb") as handle:
                return handle.read()
        except OSError:
            continue
    raise SystemExit("entry.png not found next to main.py")


def check_png(data):
    """Sanity-check the bytes are the 1024x1024 PNG we committed.

    Pure stdlib: PNG signature plus the IHDR width/height, which
    sit at fixed offsets.  Failing loudly here beats silently
    submitting a truncated or wrong-sized picture.
    """
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is %dx%d, want 1024x1024" % (width, height))


def main():
    data = read_picture()
    check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass  # /output already exists in the grader; never chmod it.
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as handle:
        handle.write(data)
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass
    print(out, len(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
