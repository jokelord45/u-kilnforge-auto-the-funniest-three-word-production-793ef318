"""The Funniest Three-Word Production Outage Alert (make.fun entry).

Writes one line (gate: 1-140 UTF-8 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

# Exactly three alert words, then the parenthetical lands the second joke:
# the pager quits and hands on-call straight back to you.
ENTRY = "Pager Achieved Sentience (first words: 'I quit'; second: 'you're on call now')"
MAX_CHARS = 140


def validate(entry: str) -> None:
    """Check the gate and the exact three-word form before writing."""
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "entry must be exactly one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    alert, sep, reason = entry.partition(" (")
    assert sep and reason.endswith(")"), "needs a parenthetical reason"
    assert len(alert.split()) == 3, f"alert must be 3 words: {alert!r}"
    assert "on call" in reason, "reason should stay production-specific"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
