"""The funniest one-line excuse your cat gave for knocking it over.

Rebuilt 2026-12-21 under the new three-stage playbook after the
first draft (gravity/edge, no name, no number, no third party)
was judged structurally weak. Fifteen candidates were drafted
and eliminated pairwise on: concrete premise (name/number/time),
irreversible consequence already happened, third-party
intervention or re-framing, one quoted line, 120-150 chars.

Candidates considered:
1. gravity finished it / blame the edge (old draft, no premise)
2. vase was testing me / I passed (no third party)
3. shelf moved first at midnight (no irreversible result)
4. dog dared me twice (consequence reversible)
5. I saved Maya from dusting it (no quote)
6. the vase owed me money (premise vague)
7. earthquake, probably, at 3 a.m. (no third party)
8. I was checking if it could fly (classic, overused)
9. it fell in self-defence (no name or number)
10. the plant framed me (consequence unclear)
11. $400 vase, two taps, shards spelled gravity (close)
12. 3:12 a.m., two nudges, shattered, dog barked gravity,
    Maya blamed the shelf (winner: all three stages)
13. landlord's vase, dog confessed (premise heavy)
14. vase jumped, neighbour saw nothing (weak quote)
15. I tapped it for science, it died, dog reported gravity
    (close second, Maya passive)

Winner is candidate 12: time, name and price up front, the
shattering already done, then the dog's one-word testimony
and Maya blaming the shelf re-frame the cat as innocent.
Final check: 133 chars, two short sentences, one quote,
premise -> irreversible consequence -> third-party re-frame.
"""

import os

LINE = (
    "At 3:12 a.m. I nudged Maya's $400 vase twice; it shattered "
    "before I could blink. The dog barked 'gravity,' and Maya "
    "blamed the shelf."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    assert 120 <= len(line) <= 150, f"{len(line)} chars outside 120-150"
    assert "\n" not in line, "entry must stay on a single line"
    assert "Maya" in line and "$400" in line, "premise needs name+number"
    assert "shattered" in line, "consequence must be irreversible"
    assert "'gravity,'" in line, "one quoted line required"
    assert line.endswith("blamed the shelf."), "end on the re-frame"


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
