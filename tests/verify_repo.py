"""Deterministic repository verification for copper-price-analysis.

Checks harness structure, internal links, paper asset references, unit tests,
SOURCES.csv SHA-256 integrity, and optionally grouped_comparison metrics or
XeLaTeX paper build.

Usage:
    python tests/verify_repo.py            # harness + links + paper assets + tests + SOURCES.csv
    python tests/verify_repo.py --quick    # skip SOURCES.csv hashing
    python tests/verify_repo.py --metrics  # also run grouped_comparison/check_metrics.py
    python tests/verify_repo.py --paper    # also run xelatex build check
    python tests/verify_repo.py --all      # run every check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_AGENT_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "docs/agent/progress.md",
    "docs/agent/decisions.md",
    "docs/agent/methods/README.md",
    "docs/agent/plans/README.md",
    ".claude/skills/verify-project/SKILL.md",
    ".claude/skills/sync-group-repo/SKILL.md",
]

LEGACY_ECC_TOKENS = [
    "mle-reviewer",
    "python-reviewer",
    "agent-evaluator",
    "/prp-prd",
    "/prp-plan",
]

STALE_DOC_PATHS = [
    "docs/progress.md",
    "docs/decision.md",
    "docs/conventions.md",
    "docs/group-repo.md",
    "docs/agent/conventions.md",
    "docs/agent/group-repo.md",
    "docs/methods/",
    "docs/plans/",
    "docs/references/",
]

MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
TEX_INPUT_RE = re.compile(r"\\input\{([^}]+)\}")
TEX_FIG_RE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_harness() -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_AGENT_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required harness file: {rel}")

    agents_path = ROOT / "AGENTS.md"
    if agents_path.is_file():
        lines = agents_path.read_text(encoding="utf-8").splitlines()
        if len(lines) > 50:
            errors.append(f"AGENTS.md has {len(lines)} lines (limit: 50)")
        text = "\n".join(lines)
        for token in LEGACY_ECC_TOKENS:
            if token in text:
                errors.append(f"Legacy ECC token '{token}' still in AGENTS.md")

    claude_path = ROOT / "CLAUDE.md"
    if claude_path.is_file():
        if "@AGENTS.md" not in claude_path.read_text(encoding="utf-8"):
            errors.append("CLAUDE.md must reference @AGENTS.md")

    plans_readme = ROOT / "docs/agent/plans/README.md"
    if plans_readme.is_file():
        text = plans_readme.read_text(encoding="utf-8")
        for token in LEGACY_ECC_TOKENS:
            if token in text:
                errors.append(f"Legacy ECC token '{token}' still in docs/agent/plans/README.md")

    return errors


def check_doc_links() -> list[str]:
    errors: list[str] = []
    md_files = [
        ROOT / "AGENTS.md",
        ROOT / "README.md",
        *sorted((ROOT / "docs/agent").rglob("*.md")),
        *sorted((ROOT / ".claude/skills").rglob("*.md")),
    ]
    for md in md_files:
        if not md.is_file():
            continue
        rel_md = md.relative_to(ROOT).as_posix()
        text = md.read_text(encoding="utf-8")

        for match in MD_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {rel_md}: {target}")

        if rel_md != "docs/agent/decisions.md":
            for stale in STALE_DOC_PATHS:
                if stale in text:
                    errors.append(f"Stale path '{stale}' in {rel_md}")

    return errors


def check_paper_assets() -> list[str]:
    errors: list[str] = []
    paper_dir = ROOT / "paper"
    main_tex = paper_dir / "main.tex"
    if not main_tex.is_file():
        return ["Missing paper/main.tex"]

    tex_files = [main_tex]
    main_text = main_tex.read_text(encoding="utf-8")
    for req_tpl in ("llncs.cls", "splncs04.bst"):
        if not (paper_dir / req_tpl).is_file():
            errors.append(f"Missing required Springer LNCS file: paper/{req_tpl}")
    if r"\documentclass[runningheads]{llncs}" not in main_text:
        errors.append("paper/main.tex must use \\documentclass[runningheads]{llncs} (instructor template)")
    if r"\bibliographystyle{splncs04}" not in main_text:
        errors.append("paper/main.tex must use \\bibliographystyle{splncs04} (instructor template)")
    for match in TEX_INPUT_RE.finditer(main_text):
        rel = match.group(1).strip()
        candidate = paper_dir / (rel if rel.endswith(".tex") else f"{rel}.tex")
        if not candidate.is_file():
            errors.append(f"Missing LaTeX input: paper/{rel}")
        else:
            tex_files.append(candidate)

    for tex in tex_files:
        text = tex.read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.lstrip().startswith("%"):
                continue
            for match in TEX_FIG_RE.finditer(line):
                fig = match.group(1).strip()
                if not ((paper_dir / "figures" / fig).is_file() or (paper_dir / fig).is_file()):
                    errors.append(f"Missing figure '{fig}' referenced in {tex.relative_to(ROOT).as_posix()}")

    return errors


def check_unit_tests() -> list[str]:
    proc = subprocess.run(
        [sys.executable, str(ROOT / "tests/test_walk_forward_lstm.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        return [f"tests/test_walk_forward_lstm.py failed:\n{proc.stdout}\n{proc.stderr}"]
    return []


def check_sources() -> tuple[int, list[str]]:
    csv_path = ROOT / "reports/SOURCES.csv"
    if not csv_path.is_file():
        return 0, ["Missing reports/SOURCES.csv"]

    errors: list[str] = []
    count = 0
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            count += 1
            rel = row["file"].strip()
            expected = row["sha256"].strip().lower()
            target = ROOT / rel
            if not target.is_file():
                errors.append(f"SOURCES.csv missing file: {rel}")
                continue
            actual = sha256_file(target)
            if actual != expected:
                errors.append(f"SOURCES.csv SHA-256 mismatch: {rel}")
    return count, errors


def check_metrics() -> list[str]:
    script = ROOT / "reports/evaluation/grouped_comparison/check_metrics.py"
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=script.parent,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        return [f"grouped_comparison/check_metrics.py failed:\n{proc.stdout}\n{proc.stderr}"]
    return []


def check_paper_build() -> list[str]:
    paper_dir = ROOT / "paper"
    proc = subprocess.run(
        ["xelatex", "--disable-installer", "-interaction=nonstopmode", "main.tex"],
        cwd=paper_dir,
        capture_output=True,
        text=True,
    )
    errors: list[str] = []
    if proc.returncode != 0:
        errors.append(f"xelatex failed with exit code {proc.returncode}")
    log_path = paper_dir / "main.log"
    if log_path.is_file():
        log_text = log_path.read_text(encoding="utf-8", errors="replace")
        overfull = [line for line in log_text.splitlines() if "Overfull \\hbox" in line]
        if overfull:
            errors.append(f"paper/main.log has {len(overfull)} Overfull \\hbox warning(s)")
        undef = [
            line
            for line in log_text.splitlines()
            if "Citation `" in line and "undefined" in line
            or "Reference `" in line and "undefined" in line
        ]
        if undef:
            errors.append(f"paper/main.log has {len(undef)} undefined citation/reference warning(s)")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify copper-price-analysis repo integrity.")
    parser.add_argument("--quick", action="store_true", help="Skip SOURCES.csv SHA-256 verification")
    parser.add_argument("--metrics", action="store_true", help="Run grouped_comparison/check_metrics.py")
    parser.add_argument("--paper", action="store_true", help="Run xelatex build check on paper/main.tex")
    parser.add_argument("--all", action="store_true", help="Run all checks including metrics and paper build")
    args = parser.parse_args()

    all_errors: list[str] = []

    steps: list[tuple[str, list[str]]] = [
        ("harness", check_harness()),
        ("doc_links", check_doc_links()),
        ("paper_assets", check_paper_assets()),
        ("unit_tests", check_unit_tests()),
    ]
    for name, errs in steps:
        status = "OK" if not errs else f"FAIL ({len(errs)})"
        print(f"[{status}] {name}")
        all_errors.extend(errs)

    if not args.quick:
        count, errs = check_sources()
        status = "OK" if not errs else f"FAIL ({len(errs)})"
        print(f"[{status}] sources ({count} files)")
        all_errors.extend(errs)
    else:
        print("[SKIP] sources (--quick)")

    if args.metrics or args.all:
        errs = check_metrics()
        status = "OK" if not errs else f"FAIL ({len(errs)})"
        print(f"[{status}] grouped_comparison_metrics")
        all_errors.extend(errs)

    if args.paper or args.all:
        errs = check_paper_build()
        status = "OK" if not errs else f"FAIL ({len(errs)})"
        print(f"[{status}] paper_build")
        all_errors.extend(errs)

    if all_errors:
        print("\nErrors:")
        for err in all_errors:
            print(f"- {err}")
        return 1

    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
