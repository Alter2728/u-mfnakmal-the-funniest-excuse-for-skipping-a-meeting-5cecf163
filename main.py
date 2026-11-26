"""Entry for u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.

Draft flaw: the draft line was a vague, boring conflict claim that
anyone could see through and that landed no joke at all. Revision
fix: gave the calendar legal agency against agenda-less recurring
meetings, which is specific, polite, and instantly recognizable.
"""
import os

TEXT = "I'd love to join, but my calendar just filed a restraining order against recurring meetings with no agenda."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert len(TEXT) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
