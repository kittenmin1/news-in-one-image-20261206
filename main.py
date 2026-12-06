"""News in One Image — 6 December 2026.

A newspaper-style page summing up Sunday 6 December 2026 world news:
Bitcoin crashes to $40,833, Ukraine strikes a Russian missile-fuel
plant, China tested a satellite missile interception, and the U.S.
military executes the Fort Hood gunman. The page is a single image;
this program copies it to the output path the grader reads.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def pick_output():
    """Prefer /output, fall back to a local ./output directory."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.png")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.jpg is missing from the repo")
    path = pick_output()
    with open(SOURCE, "rb") as src:
        data = src.read()
    with open(path, "wb") as dst:
        dst.write(data)
    if len(data) > 1048576:
        raise ValueError("entry image exceeds 1 MiB")
    print("wrote %s (%d bytes)" % (path, len(data)))


if __name__ == "__main__":
    main()
