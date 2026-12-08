#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line — the CAPTCHA challenge speaking to the human trying to
prove they are not a robot — to /output/entry.txt. The gate requires
1-200 characters of UTF-8 text, not only whitespace.
"""
import os

LINE = "Please select every traffic light. The robots did it in 0.4 seconds \u2014 but take your time. I enjoy watching you struggle."

def main():
    # Fail loudly instead of shipping an entry the gate would refuse:
    # one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate needs 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out = os.environ.get("CAPTCHA_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
