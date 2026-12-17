"""The One Reply That Ends Any Group-Chat Argument — entry for make.fun.

Writes the entry line to /output/entry.txt (or $OUTPUT_PATH).
"""
import os

ENTRY = (
    "Confession: I've sent Mom screenshots since 9:14. "
    "She just joined this chat, heart-reacted twice, and she's typing."
)


def main():
    # Brief gate: one message, at most 25 words. Chosen line is
    # 17 words (68% of gate) and 115 characters.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert 17 <= len(ENTRY.split()) <= 20, len(ENTRY.split())
    assert 100 <= len(ENTRY) <= 125, len(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: grader must see exactly the one entry line.
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"
    assert oct(os.stat(out).st_mode)[-3:] == "644"


if __name__ == "__main__":
    main()
