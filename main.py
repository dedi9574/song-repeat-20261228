import os

LINE = "Hey Jude by The Beatles: I replay it for the long na-na-na ending, singing along until the fade, then press repeat to hear it build again."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be one line of 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
