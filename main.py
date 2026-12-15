#!/usr/bin/env python3
# Draft notes (friday-deploy-pain):
# 1. Gate: one line, 1-140 chars, UTF-8, not blank.
# 2. Judge order: on-topic, humor, originality, recognition, concision.
# 3. Stock trap to avoid: plain "never deploy on Friday" moralising.
# 4. Stock trap to avoid: generic "weekend debugging" with no twist.
# 5. The pain everyone knows: the change looked tiny and safe.
# 6. "One-line change" is the most recognisable Friday lie there is.
# 7. A fresh analogy beats another pager / Slack / on-call list.
# 8. Disaster scale contrast: small input, catastrophic output.
# 9. The Titanic gives instant scale without explaining anything.
# 10. Iceberg as a "minor change" mirrors the one-line deploy exactly.
# 11. Weekend plans on the Titanic is the absurd final beat.
# 12. That last phrase ties the analogy back to Friday specifically.
# 13. Keep the deploy in the first half so topic lands immediately.
# 14. Em dash pause lets the punchline arrive as a second thought.
# 15. No exclamation mark; deadpan reads funnier than shouting.
# 16. First draft was the plain beach-debugging version; too familiar.
# 17. Polish pass swaps that scene for the analogy above.
# 18. Final line stays well under 140 so nothing feels padded.
import os
import sys

ENTRY = (
    "It was a one-line Friday deploy — the iceberg was also just "
    "a minor change to the Titanic's weekend plans."
)


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"gate: {len(text)} chars, need 1-140"
    assert "\n" not in text, "gate: must be one line"
    assert text.strip(), "gate: must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
