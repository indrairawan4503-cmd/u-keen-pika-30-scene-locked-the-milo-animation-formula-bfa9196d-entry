"""Scene-Locked: The Milo Animation Formula — variant A (LOCK-BLOCK).

Writes the entry text deterministically to /output/entry.txt.
Stdlib only, no network.
"""

import os

ENTRY = (
    "MILO FORMULA: LOCK-BLOCK. Template: PROMPT=[LOCK]+[SOUND]+Scene. "
    "LOCK (paste verbatim every scene): Milo the orange tabby cat, stocky 40cm, "
    "round face, pink nose, striped tail, amber eyes, white chest, red scarf; "
    "teal-amber palette, teal shadows, amber highlights, 35mm, rain backlight. "
    "SOUND (same every scene): rain -18dB, lantern hum 120Hz drone, "
    "soft piano 72bpm, no voice, Audacity mix. "
    "WORKFLOW: Runway Gen-4, 24fps, 1280x720, 30 steps, CFG 7, seed locked 42, "
    "same reference image, negative: no extra legs, no colour shift; "
    "Topaz upscaler, DaVinci grade, QC frame-match 95%. "
    "SCENES: 1 Rainy street: Milo walks, slow dolly, light 20%. "
    "2 Alley: Milo pauses, static shot, light 30%. "
    "3 Rain Lantern appears: Milo reaches, close-up, light 50%. "
    "4 Lantern's glow grows: Milo sits, crane up, light 75%. "
    "5 Glow warms street: Milo sleeps by lantern, wide fade, light 100%. "
    "Change only action/camera/light; never reword LOCK or SOUND. "
    "Reuse one seed, one palette, one mix; drift fails QC."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
