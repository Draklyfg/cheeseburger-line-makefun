# One line, classic build: soft bun, thin smashed patty, draped cheese.
import os

ENTRY = (
    "Toast a soft bun; smash 45g beef patty thin in hot pan, salt, "
    "sear 90s a side, melt American cheese till it drapes, add pickles, "
    "diced onion, ketchup, mustard."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
