import os

REVIEW = (
    "We split the atom, yet 14 adults in a group chat can't choose dinner "
    "before the memes arrive and everyone starves politely: two stars."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
