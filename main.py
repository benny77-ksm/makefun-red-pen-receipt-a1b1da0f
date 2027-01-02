import os

RECEIPT = (
    "Receipt 6, 100/100: In six drafts she never cut 'just' "
    "— she cut every 'sorry' around it, so spot her by the "
    "'just checking in' that apologizes to no one."
)


def check_receipt(text):
    # Whole-receipt guard: number, top score, exactly one sentence, gate size.
    assert text.startswith("Receipt 6, 100/100: ")
    assert 1 <= len(text) <= 400
    assert text.count(".") == 1 and text.endswith(".")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(check_receipt(RECEIPT) + "\n")


if __name__ == "__main__":
    main()
