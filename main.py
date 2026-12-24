# Entry polished after a first run.
"""make.fun bounty entry: a suitcase speaks after the trip."""

import os

ENTRY = "You sat on me in Bali, dragged me over airport floors, filled me with souvenirs I never asked to carry, left unopened by the door for a week—like I booked it."
assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
