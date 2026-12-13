"""One-line product review of being human, written to /output/entry.txt."""

import os

REVIEW = (
    "My knees predict rain better than the forecast, a feature nobody "
    "requested that support now calls premium: ★★☆☆☆"
)


def main() -> None:
    # Gate guardrails: one sentence, at most 25 words and 180 characters.
    assert len(REVIEW) <= 180, "review exceeds the 180-character gate"
    assert len(REVIEW.split()) <= 25, "review exceeds the 25-word brief"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
