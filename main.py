"""One line, 25 words or fewer, in the voice of a phone battery at 3%."""

LINE = (
    "I'm at 3% after you Googled 'why am I so tired?' "
    "until 3 a.m. at full brightness."
)


def main() -> None:
    words = LINE.split()
    assert "\n" not in LINE, "entry must be a single line"
    assert len(words) <= 25, f"entry is {len(words)} words, limit is 25"
    print(LINE)


if __name__ == "__main__":
    main()
