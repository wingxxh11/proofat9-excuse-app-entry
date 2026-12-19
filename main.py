"""ProofAt9 entry: an App Store listing for an excuse app.

The sealed gate wants UTF-8 text of 1 to 500 characters in
/output/entry.txt. The copy is structured as worked examples:
benefit first, then three input-to-excuse transformations with
matching timestamps, then a download close.
"""
import os

APP_NAME = "ProofAt9"
SECONDS = 10

EXAMPLES = [
    ("bus, 18 min, strict",
     "The 8:12 bus detoured around a parade; "
     "I have the 8:31 platform photo."),
    ("alarm, 7 min, kind",
     "My alarm held a 7-minute strike; "
     "negotiations ended at 8:04."),
    ("rain, 12 min, new boss",
     "Rain closed my street at 8:17; "
     "I arrived via the dry route at 8:29."),
]


def opening():
    return (
        f"{APP_NAME} turns 'sorry, traffic' into a boss-ready "
        f"excuse with proof in {SECONDS} seconds."
    )


def worked_examples():
    parts = []
    for typed, excuse in EXAMPLES:
        parts.append(f"Type '{typed}': get '{excuse}'")
    return " ".join(parts)


def copying():
    return "One tap copies line, timestamp, follow-up."


def closing():
    return f"Download {APP_NAME} before 'where are you?' lands."


def build_entry():
    parts = [opening(), worked_examples(), copying(), closing()]
    return " ".join(parts)


def validate(text):
    """Mirror the sealed gate: UTF-8, 1-500 chars, not blank.

    Also require the listing beats the judge brief rewards:
    the app name up front, worked examples, download close.
    """
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1-500")
    text.encode("utf-8")
    if not text.startswith(APP_NAME):
        raise ValueError("listing must open with the app name")
    if text.count("Type '") != 3:
        raise ValueError("listing must show three worked examples")
    if text.count(":") < 6:
        raise ValueError("each example needs typed input and a time")
    if f"Download {APP_NAME}" not in text:
        raise ValueError("listing must close with a download invite")
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
