# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Completeness check for the step-3 sub-project designs.

Reads the coverage matrix (`07-coverage-matrix.md`) and the H.5 table
(`06-roadmap.md`). For each `spN-*.md` design that exists, it lists every
decision id the matrix assigns to SPN and every H.5 row key (H5-nn) of SPN
that the design does not mention. Exit 1 when a design has a gap.

Usage, from this folder:
    uv run completeness.py           summary and gaps
    uv run completeness.py --lists   also print the per-SP lists as Markdown
    uv run completeness.py --self-test   prove that a removed citation fails
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PD = HERE.parent / "06-product-design"
SPS = [f"SP{n}" for n in range(1, 8)]  # SP7 feedback server added by D-246
MATRIX_ROW = re.compile(r"^\| ((?:F|D)-\d+) \|")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def sub_projects(column: str) -> set[str]:
    """Reading of the matrix Sub-project column (see 00-completeness.md)."""
    if re.search(r"\ball\b", column):  # "all" was written for SP1 to SP6, before SP7 existed
        return {f"SP{n}" for n in range(1, 7)}
    return {f"SP{n}" for n in re.findall(r"\bSP([1-7])\b", column)}


def parse_matrix(text: str) -> tuple[dict[str, list[str]], list[tuple[str, str]]]:
    assigned: dict[str, list[str]] = {sp: [] for sp in SPS}
    unassigned: list[tuple[str, str]] = []
    for line in text.splitlines():
        match = MATRIX_ROW.match(line)
        if not match:
            continue
        row = cells(line)
        assert len(row) == 4, f"matrix row has {len(row)} cells: {line[:60]}"
        owners = sub_projects(row[3])
        if not owners and "no build" not in row[3]:  # D-238 marks product and plan rows
            unassigned.append((match.group(1), row[3]))
        for sp in sorted(owners):
            assigned[sp].append(match.group(1))
    return assigned, unassigned


def parse_h5(text: str) -> list[tuple[str, set[str], str]]:
    section = text.split("## H.5", 1)[1].split("## H.6", 1)[0]
    rows = [cells(line) for line in section.splitlines() if line.startswith("| SP")]
    return [(f"H5-{i:02d}", sub_projects(r[0]), r[1]) for i, r in enumerate(rows, 1)]


def mentions(text: str, key: str) -> bool:
    return re.search(rf"\b{re.escape(key)}\b", text) is not None


Assigned = dict[str, list[str]]
H5Rows = list[tuple[str, set[str], str]]


def gaps_for(sp: str, text: str, assigned: Assigned, h5: H5Rows) -> list[str]:
    missing = [d for d in assigned[sp] if not mentions(text, d)]
    missing += [key for key, owners, _ in h5 if sp in owners and not mentions(text, key)]
    return missing


def print_lists(assigned: Assigned, unassigned: list[tuple[str, str]], h5: H5Rows) -> None:
    for sp in SPS:
        print(f"\n### {sp}\n\nDecisions ({len(assigned[sp])}): {', '.join(assigned[sp])}\n")
        for key, owners, title in h5:
            if sp in owners:
                print(f"- {key}: {title}")
    print("\n### Unassigned (sub-project column names no SP)\n")
    for row_id, column in unassigned:
        print(f"- {row_id}: {column}")


def self_test(assigned: Assigned, h5: H5Rows) -> None:
    sample = " ".join(assigned["SP1"] + [k for k, o, _ in h5 if "SP1" in o])
    assert gaps_for("SP1", sample, assigned, h5) == []
    dropped = assigned["SP1"][0]
    broken = re.sub(rf"\b{dropped}\b", "", sample)
    assert gaps_for("SP1", broken, assigned, h5) == [dropped], "removed id not reported"
    assert not mentions("D-180", "D-18"), "D-18 must not match D-180"
    print("self-test: ok")


def main() -> int:
    assigned, unassigned = parse_matrix((PD / "07-coverage-matrix.md").read_text())
    h5 = parse_h5((PD / "06-roadmap.md").read_text())
    rows = sum(len(v) for v in assigned.values())
    assert rows > 200 and len(h5) >= 15, "parse found too few rows: check the tables"
    assert all(assigned[sp] for sp in SPS), "a sub-project has no assigned rows"
    if "--self-test" in sys.argv:
        self_test(assigned, h5)
    if "--lists" in sys.argv:
        print_lists(assigned, unassigned, h5)
    print(f"\nH.5 rows: {len(h5)}. Unassigned matrix rows: {len(unassigned)}.")
    failed = False
    for sp in SPS:
        designs = sorted(HERE.glob(f"{sp.lower()}-*.md"))
        h5_count = sum(sp in owners for _, owners, _ in h5)
        line = f"{sp}: {len(assigned[sp])} decisions, {h5_count} H.5 rows"
        if not designs:
            print(f"{line}: no design yet")
            continue
        missing = gaps_for(sp, designs[0].read_text(), assigned, h5)
        failed |= bool(missing)
        verdict = "complete" if not missing else f"{len(missing)} missing: {', '.join(missing)}"
        print(f"{line}: {designs[0].name} {verdict}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
