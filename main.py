import os

TEXT = """The pile beside you is short now. What the day left is here, and this is the last of it.

You came last, the way you always do. Someone saw that. Before you sat down, they turned the lamp to your side of the desk, so the light falls where your eyes will land and not in your face. They left the chair pushed out an inch, still warm from their own sitting.

On the corner, a cup of something plain, no sugar, because they remembered you take it that way when the hour is late. The steam is thin. It has time.

Nothing here will hurry you. The door was closed on purpose, kindly. The hour was kept back from the day, whole, set where only you would find it.

When you are done, the chair will still be warm. That is how long someone meant to stay.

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
