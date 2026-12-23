"""Write a single line spoken by a suitcase after the trip to entry.txt.

Deterministic, offline, no randomness and no input: the output directory
is taken from OUTPUT_DIR (defaulting to /output), created if needed, and
the line below is written followed by a newline, then the file is made
world-readable (mode 0644).
"""
import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
FILE_MODE = 0o644

LINE = (
    "I survived being sat on to close, carried your fragile souvenirs "
    "home, and got left zipped by the door for a week."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, FILE_MODE)


if __name__ == "__main__":
    main()
