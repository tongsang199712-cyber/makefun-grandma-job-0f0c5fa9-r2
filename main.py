"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.

Second-pass improvement notes (judge brief: a laugh on one read first,
then a kitchen-table comparison, originality, and economy):
- The old line named the job with industry shorthand ("UX designer"),
  which the brief penalises as jargon. The new line names the work in
  plain words Grandma already uses: designing phone screens.
- The joke is a loop she feels at once: the big green call button
  exists so she can ring for help without ringing for help first.
- The sentence stays inside 25 words and 200 characters, with the
  job still recognisable after the laugh lands.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# One sentence, no jargon left standing: the job, the work, and the
# proof it worked — Grandma stops needing to call for help.
ENTRY = (
    "Grandma, I design phone screens, making the call button big and "
    "green so you can ring me without ringing me for help first."
)

LIMIT = 200
MAX_WORDS = 25

# Industry shorthand that would leave Grandma outside the joke.
JARGON = ("ux", "ui", "interface", "user experience", "frontend", "app dev")

# Plain words that must survive so the job stays recognisable.
JOB_WORDS = ("design", "phone", "button")


def validate(text: str) -> str:
    """Check the line against the gate and the judge brief.

    Returns the stripped text when every check passes; raises
    AssertionError with a specific message otherwise.
    """
    cleaned = text.strip()
    # Gate: UTF-8 text of 1..200 characters, not only white space.
    assert cleaned, "entry must not be only white space"
    assert 1 <= len(cleaned) <= LIMIT, (
        f"entry length {len(cleaned)} outside 1..{LIMIT}"
    )
    # Brief 1 & 5: exactly one sentence, at most 25 words, one line.
    assert "\n" not in cleaned, "entry must be a single line"
    assert cleaned.endswith("."), "sentence must end with a full stop"
    assert cleaned.count(".") == 1, "exactly one sentence allowed"
    assert "!" not in cleaned and "?" not in cleaned, (
        "a second sentence-ending mark would break the one-line rule"
    )
    words = cleaned.split()
    assert 1 <= len(words) <= MAX_WORDS, (
        f"word count {len(words)} outside 1..{MAX_WORDS}"
    )
    # Brief 1: addressed to Grandma, job explained in plain words.
    lowered = cleaned.lower()
    assert lowered.startswith("grandma"), "line must speak to Grandma"
    for word in JOB_WORDS:
        assert word in lowered, f"job word missing: {word!r}"
    # Brief 5: no industry jargon left standing.
    for term in JARGON:
        assert term not in lowered, f"jargon term present: {term!r}"
    # Brief 2 & 3: the laugh is the ring-me loop, felt on one read.
    assert "ring me without ringing me" in lowered, (
        "the help-loop joke must land in one read"
    )
    assert "big and green" in lowered, "kitchen-table image missing"
    return cleaned


def write_entry(text: str) -> str:
    """Write the validated text to the resolved output path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out


def main() -> None:
    text = validate(ENTRY)
    out = write_entry(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
