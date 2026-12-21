"""The funniest one-line excuse your cat gave for knocking it over.

Thinking: the cat must sound innocent, scientific and faintly
offended that anyone is asking. The joke needs a cause that is
not the cat, a motive that sounds almost reasonable, and a
final turn where the broken object is blamed for the outcome.
Draft one leans on gravity, the classic cat defence. Revision:
add the maintained eye contact every owner recognises, so the
scene is visual before the punchline lands.
"""

import os

LINE = (
    "I didn't knock it over — I held eye contact, nudged it twice, "
    "and let gravity finish; if it wanted to live, it shouldn't "
    "have sat that close to the edge."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    assert 0 < len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line, "entry must stay on a single line"
    assert line.endswith("edge."), "end by blaming the edge"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
