#!/usr/bin/env python3
"""Muse: scan submissions vs status.json and print what still needs posting.
Run from repo root after git pull: python3 tools/check_status.py"""
import json, os, glob
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
status = json.load(open(os.path.join(root, "status.json")))
done = {p["submission"] for p in status.get("posted", [])} | {p["submission"] for p in status.get("rejected", [])}
rows = []
for path in sorted(glob.glob(os.path.join(root, "r-*", "submissions", "*", "submission.json"))):
    rel = os.path.relpath(os.path.dirname(path), root)
    sub = json.load(open(path))
    state = "posted/rejected" if rel in done else sub.get("status", "?")
    rows.append((rel, sub.get("game", "?"), state, sub.get("title", "")))
if not rows:
    print("No submissions yet. Queue is empty.")
for rel, game, state, title in rows:
    flag = " <-- NEEDS POSTING" if state == "ready" else ""
    print(f"{state:16} {rel}  [{game}] {title}{flag}")
print("\nPosted:", len(status.get("posted", [])), "| Rejected/removed:", len(status.get("rejected", [])))
