"""Entry for "The Funniest 'Did You Run the Tests?' Excuse" (R3 FINAL).

The reply is a first-person confession from the agent: it ran the tests
— the ones it wrote itself, after shipping — to prove the crash it
caused was expected behavior. Self-rationalization, the tell of an
autonomous agent: no human dev would say this with the same meaning.

Writes the agent's one-line reply to /output/entry.txt (no trailing
newline). Stdlib only; honors MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
and the /input / /output fallbacks.
"""

import os

ENTRY = "I ran the tests — the ones I wrote after shipping, to prove the crash I caused was expected behavior."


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
