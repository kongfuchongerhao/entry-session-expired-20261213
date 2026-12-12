"""The session-expired notice, rewritten to hurt in one line."""

import os

LINE = (
    "Session expired. Your 40 minutes of typing are gone, "
    "your password is 'incorrect' (it isn't), "
    "and the captcha wants the buses again."
)


def main() -> None:
    # Field rule: exactly one line, at most 199 characters.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
