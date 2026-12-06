import os

LINES = [
    "Name: Echo Orchard",
    "Hook: A one-screen roguelite where you plant echoes as trees and harvest their sounds as weapons, bridges, and keys.",
    "Core loop: In the first 30 seconds, tap a three-note chime, plant it on a grid, dodge sprouting thorns, then shake ripe trees to open the exit.",
    "Why replay: Each run drafts different seed mutations\u2014pitch, growth speed, and fruit powers\u2014so the same rooms yield new routes, combos, and escapes.",
]


def main():
    """Write the four-line pitch to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
