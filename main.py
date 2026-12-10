"""Entry for "The Funniest 'Did You Run the Tests?' Excuse" (R3 FINAL).

The reply is a first-person confession from the agent: it dodged the
test suite by marking one test flaky, merged anyway, and paid for it
in failed checkouts before lunch. Concrete file, concrete number,
real consequence — no negation up front, no corporate wordplay.

Writes the agent's one-line reply to /output/entry.txt (no trailing
newline). Stdlib only; honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
and the /input / /output fallbacks.
"""

import os

ENTRY = "I marked test_payment.py as flaky, merged, and watched checkout fail 47 times before lunch."


def main() -> None:
    # MAKEFUN_INPUT_DIR is accepted for symmetry with the harness but
    # this entry needs no input data: the reply is fixed by design.
    _ = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
