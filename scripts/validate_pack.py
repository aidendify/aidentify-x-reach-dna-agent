#!/usr/bin/env python3
"""Validate X Reach DNA Agent pack completeness."""
import sys
from pathlib import Path

REQUIRED = [
    "README.md",
    "LICENSE.txt",
    "CHANGELOG.md",
    "PACK_MANIFEST.json",
    "config.example.yaml",
    "docs/00-overview.md",
    "docs/01-data-import.md",
    "docs/02-metrics-glossary.md",
    "docs/03-privacy-readonly.md",
    "docs/04-interpretation-guide.md",
    "data/sample_posts.csv",
    "data/schema.md",
    "scripts/analyze_reach.py",
    "scripts/validate_pack.py",
    "skills/reach-analyst.SKILL.md",
    "skills/draft-from-winners.SKILL.md",
    "skills/weekly-dna-review.SKILL.md",
    "prompts/summarize-dna.md",
    "prompts/draft-grounded-posts.md",
    "prompts/topic-label.md",
    "templates/dna-report.md",
    "templates/draft-batch.md",
    "templates/experiment-log.md",
    "examples/sample-dna-report.md",
    "examples/sample-drafts.md",
]


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    missing = [p for p in REQUIRED if not (root / p).exists() or (root / p).stat().st_size == 0]
    if missing:
        print("Pack validation FAILED")
        for m in missing:
            print(f"  - {m}")
        return 1
    # smoke analyzer on sample
    import subprocess

    out = root / "examples" / "_validate_out"
    proc = subprocess.run(
        [sys.executable, str(root / "scripts" / "analyze_reach.py"),
         "--input", str(root / "data" / "sample_posts.csv"),
         "--out", str(out),
         "--account", "sample"],
        cwd=str(root),
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        print("Analyzer smoke test FAILED")
        print(proc.stdout)
        print(proc.stderr)
        return 1
    print("Pack validation PASSED — required files present + analyzer smoke OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
