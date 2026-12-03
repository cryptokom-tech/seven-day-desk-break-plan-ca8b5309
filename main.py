"""Seven-Day Desk-Break Plan entry.

Writes the plan text to /output/entry.txt (the competition gate reads
UTF-8 text of 1 to 1000 characters). Falls back to ./output/entry.txt
when /output is not present, for local runs.
"""

from pathlib import Path

TEXT = """Desk-break plan, 7 days. Sit tall, feet flat; move gently, stop if it hurts or dizzy. No equipment.
Day 1 10:30 neck/shoulders (4m): chin tucks 5x5s; shoulder rolls 8 each way; ear-to-shoulder 20s/side; gaze 20ft away 20s; 4 slow breaths.
Day 2 after lunch back (4m): stand at desk, hands on hips, small lean-back 5s x4; seated twist 20s/side; march 30s; box breathing x4.
Day 3 15:00 wrists/eyes (3m): wrist circles 10 each way; palms-together stretch 20s; finger spreads x10; 20-20-20 gaze 20s x2; shrugs x8.
Day 4 10:30 hips/legs (4m): heel raises x12 holding desk; knee lifts 8/side; calf stretch 20s/side; 5 deep breaths.
Day 5 14:00 posture (4m): clasp hands behind back, chest opener 20s x2; chin tucks x5; slow sit-to-stand x6; far gaze 20s.
Day 6 11:00 full reset (5m): neck half-circles x4 slow; side bend 15s/side; seated figure-four 20s/side; breathe 4-4-4 x4.
Day 7 16:00 unwind (4m): shoulder rolls x10; chest opener 20s; far gaze 20s x2; long exhales x6; pick favourite."""


def main() -> None:
    out = Path("/output/entry.txt") if Path("/output").is_dir() else Path("output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
