"""One Line, Real Pain: Deploying on a Friday.

Writes the entry line to /output/entry.txt (UTF-8, 1-140 characters).
"""

import os

ENTRY = (
    "For three blissful hours after Friday's deploy, the error rate "
    "held at 0.00%—the logging fix was in the same release."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
