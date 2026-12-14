"""Write the make.fun entry text to /output/entry.txt."""

import os

ENTRY = "Formula: [PRODUCT] on [SURFACE], [BACKGROUND colour/gradient], shot at [ANGLE] with [LENS]mm lens, [LIGHTING: key/fill/rim], [SHADOW style], [PROPS: max two, out of focus], palette [3 colours], ultra-sharp label, no hands, no text, no watermark, square crop, 15% headroom. Example: matte black travel mug on wet slate, deep teal gradient, 45-degree three-quarter view, 85mm, soft window key left, cool rim right, long soft shadow, blurred coffee beans, teal/black/amber, label tack-sharp, no hands or text."
LIMIT = 780


def main() -> None:
    if len(ENTRY) > LIMIT:
        raise ValueError(f"Entry is {len(ENTRY)} chars, over the {LIMIT}-char limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
