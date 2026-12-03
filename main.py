"""Seven-Day Desk-Break Plan - make.fun text-program entry.

Writes the entry text to /output/entry.txt (creating /output if needed).
Python 3.13, standard library only, no network, fully deterministic:
the same bytes are written on every run.
"""

import os

ENTRY = "\n".join([
    "Seven-Day Desk-Break Plan: 5 minutes a day, no equipment. Move slowly, never force a stretch; stop if it hurts.",
    "Day 1, 10:00 \u2014 Neck reset: chin tucks 5 x 5 seconds; ear-to-shoulder stretch 20 seconds each side; shoulder rolls, 10 circles back.",
    "Day 2, 11:00 \u2014 Eye rest: 20-20-20 rule \u2014 every 20 minutes, look 20 ft away for 20 seconds; slow blinks x10; palms over closed eyes, 30 seconds.",
    "Day 3, 14:00 \u2014 Posture: sit tall, feet flat; squeeze shoulder blades, 10 x 5 seconds; seated twist, 20 seconds each side.",
    "Day 4, 10:30 \u2014 Breathing reset: inhale 4, hold 4, exhale 6, x5 rounds; drop shoulders each exhale.",
    "Day 5, 15:00 \u2014 Back and hips: seated cat-cow x8; stand, hip circles 5 each way; side bend, 20 seconds each side.",
    "Day 6, 11:30 \u2014 Wrists and hands: wrist circles 10 each way; spread fingers wide, hold 3 seconds x10; open and close fists x10.",
    "Day 7, 16:00 \u2014 Full reset: 1 min breathing, 1 min neck rolls, 1 min shoulder rolls, 1 min eye rest, 1 min standing stretch.",
])


def main():
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > 1000:
        raise SystemExit("entry text too long: %d chars" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
