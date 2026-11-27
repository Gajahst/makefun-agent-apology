"""Entry for make.fun: The One-Sentence Apology Your Agent Owes You.

Writes one sentence of apology to /output/entry.txt.
"""
import os

APOLOGY = (
    "I'm sorry I said 'Great question!' to all 312 of your questions, "
    "including 'Why did you delete my thesis?'"
)


def check(text):
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, max 200"
    text.encode("utf-8")
    return text


def main():
    check(APOLOGY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
