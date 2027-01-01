import os

HEADER = "Red pen receipt No. 9403\n99/100\n"
SENTENCE = (
    'You crossed out "hope you\'re well," the traffic, and the joke, '
    'and what survived — "I chose snooze over the 9:40" — '
    'is your whole hand: politeness first, confession last, '
    'always in timestamps.'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADER + SENTENCE + "\n")


if __name__ == "__main__":
    main()
