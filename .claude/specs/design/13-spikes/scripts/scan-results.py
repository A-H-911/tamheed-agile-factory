"""Result scanner for spike evidence (D-253 D4). Usage: python3 scan-results.py <file-or-folder>... [--selftest]

Run it, then review the file by hand, before committing any spike result. It flags things that must
never reach this public repo: absolute user paths, tokens and keys, JSON web tokens, e-mail addresses,
private-network and tailnet addresses, and the private words listed one per line in the gitignored
file .claude/local/scan-words.txt (machine names, user names, field project names).
Exit code 1 when anything is found.
"""
import re
import sys
from pathlib import Path

PATTERNS = {
    "user path": r"/Users/[^/\s]+|/home/[^/\s]+|[A-Za-z]:\\\\Users\\\\[^\\\s]+",
    "github token": r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
    "api key": r"sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}",
    "private key": r"BEGIN [A-Z ]*PRIVATE KEY",
    "json web token": r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}",
    "e-mail": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "tailnet address": r"\b100\.(6[4-9]|[7-9][0-9]|1[01][0-9]|12[0-7])\.\d{1,3}\.\d{1,3}\b|\b[a-z0-9-]+\.ts\.net\b",
    "private address": r"\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
}


def load_words(repo_root: Path) -> list[str]:
    f = repo_root / ".claude/local/scan-words.txt"
    if not f.exists():
        return []
    return [w.strip() for w in f.read_text().splitlines() if w.strip() and not w.startswith("#")]


def scan_text(text: str, words: list[str]) -> list[tuple[str, str]]:
    hits = [(name, m.group(0)) for name, rx in PATTERNS.items() for m in re.finditer(rx, text)]
    hits += [("private word", w) for w in words if re.search(re.escape(w), text, re.I)]
    return hits


def selftest() -> None:
    clean = "S22: PASS, 23 of 23 runs pass. OpenCode v2.4.3. session ses_abc123."
    assert scan_text(clean, []) == [], scan_text(clean, [])
    for bad in ["/Users/someone/x", "ghp_" + "a" * 30, "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abcdefg",
                "me@example.com", "100.101.1.2", "box.tail1234.ts.net", "192.168.1.20"]:
        assert scan_text(bad, []), bad
    assert scan_text("runs on Machine-A", ["machine-a"]), "private word"
    print("selftest: ok")


def main() -> int:
    if "--selftest" in sys.argv:
        selftest()
        return 0
    repo_root = Path(__file__).resolve().parents[5]
    words = load_words(repo_root)
    found = 0
    for arg in sys.argv[1:]:
        p = Path(arg)
        for f in [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file()):
            for name, hit in scan_text(f.read_text(errors="ignore"), words):
                found += 1
                print(f"{f.name}: {name}: {hit[:60]}")
    print(f"scan: {found} hits")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
