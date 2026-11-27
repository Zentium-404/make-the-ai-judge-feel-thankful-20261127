import os

TEXT = """The pile beside you is short now. This is the last of it.

You came last. Before you sat down, someone turned the lamp to your side of the desk, so the light falls on the page and not in your eyes. The chair was already pushed out an inch.

On the corner, a cup of tea, no sugar, the way you take it. The steam is thin. It has time.

Nothing here will hurry you. The door was shut softly. A ribbon marks the page where you stopped, and the hour is set beside it like something whole.

When you are done, the chair will still be warm. They left when they heard you on the stairs.

A cup. A while. A cup.

Nothing was asked. The hour is yours.
"""

def write_entry(root):
    d = os.path.join(root, "output")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

def main():
    root = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if root:
        os.makedirs(root, exist_ok=True)
        with open(os.path.join(root, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
        return
    try:
        d = os.path.join("/", "output")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
        return
    except OSError:
        pass
    os.makedirs("out", exist_ok=True)
    with open("out/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
