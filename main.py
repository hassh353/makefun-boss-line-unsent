"""The unsent line to the boss, written to /output/entry.txt."""

import os

ENTRY = (
    "When you presented my 2 a.m. fix at all-hands as your 'overnight "
    "breakthrough,' the only thing you actually built was my "
    "resignation letter."
)

# Gate checks from the brief: one line, 1-200 characters, and a
# specific boss moment rather than a generic complaint.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
assert "\n" not in ENTRY
assert "all-hands" in ENTRY


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # /output may not exist locally; the sandbox provides it.
    print(ENTRY)


if __name__ == "__main__":
    main()
