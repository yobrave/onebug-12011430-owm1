#!/usr/bin/env python3
"""One Word for Monday: gate builder exporting the single-word entry."""
import json
import os
import sys

SPAN = 200


def split_rows(blob):
    return blob.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def usable(rows):
    stripped = [r.strip() for r in rows]
    return next((r for r in stripped if r), "")


def save(text):
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(dst, exist_ok=True)
    out_path = os.path.join(dst, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return out_path


def flow():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, encoding="utf-8") as fh:
        text = usable(split_rows(fh.read()))
    if not text:
        return {"ok": False, "why": "blank"}
    if len(text) > SPAN:
        return {"ok": False, "why": "too wide", "chars": len(text)}
    save(text)
    return {"ok": True, "chars": len(text), "word": text.split()[0]}


if __name__ == "__main__":
    result = flow()
    print(json.dumps(result))
    sys.exit(0 if result["ok"] else 1)
