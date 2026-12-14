"""One Line to Your Boss You'd Never Send.

Writes one honest line to a boss, at most 200 characters,
to /output/entry.txt.
"""

import os

LINE = (
    "That 11:48 p.m. 'quick question' took three hours, so I am "
    "billing it to the nephew you promoted over the person who "
    "answered it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
