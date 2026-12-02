"""Build, inspect and verify an HW05 submission package."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
RUNS = [
    (scenario, "20261124-run01") for scenario in ("load", "stress", "spike", "endurance")
] + [
    (scenario, "20261124-run02") for scenario in ("load", "stress", "spike")
]
LIMIT = 20 * 1024 ** 2
NAME = re.compile(r"^23120262_HW05_AI_Performance_(DRAFT|\d{3})\.zip$")


def digest(handle):
    return hashlib.file_digest(handle, "sha256").hexdigest()


def collect(pdfs=None, require_pdfs=False):
    explicit = ("README.md", "23120262_Report.md", "git-commit-log.txt",
                "results/README.md")
    files = {name: ROOT / name for name in explicit}
    folders = (
        "ai-audit",
        "bugs",
        "data",
        "docs",
        "evidence",
        "scripts",
        "test-plans",
        ".agents/skills/api-performance-testing",
    )
    for folder in folders:
        for source in (ROOT / folder).rglob("*"):
            if source.is_file() and "__pycache__" not in source.parts:
                files[source.relative_to(ROOT).as_posix()] = source

    raw_hashes = {}
    for scenario, run_id in RUNS:
        run = ROOT / "results" / scenario / run_id
        metadata = json.loads((run / "run.json").read_text(encoding="utf-8"))
        if metadata.get("status") != "completed" or not (run / "html" / "index.html").is_file():
            raise RuntimeError(f"Incomplete {scenario}/{run_id} evidence")
        for source in run.rglob("*"):
            if source.is_file():
                files[source.relative_to(ROOT).as_posix()] = source
        raw = run / f"{scenario}.jtl"
        with raw.open("rb") as handle:
            raw_hashes[raw.relative_to(ROOT).as_posix()] = digest(handle)

    demo_jtl = "evidence/agent-skill-demo/smoke.jtl"
    if demo_jtl in files:
        with files[demo_jtl].open("rb") as handle:
            raw_hashes[demo_jtl] = digest(handle)

    pdf_paths = [] if pdfs is None else sorted(pdfs.glob("*.pdf"))
    if require_pdfs and len(pdf_paths) != 6:
        raise ValueError("Expected six PDFs: report, audit, critique and three forms")
    files.update((f"pdf/{source.name}", source) for source in pdf_paths)
    missing = [name for name, source in files.items() if not source.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing package sources: {missing}")
    return files, raw_hashes


def validate_name(output):
    match = NAME.fullmatch(output.name)
    if not match:
        raise ValueError("Expected 23120262_HW05_AI_Performance_DRAFT.zip or a 3-digit grade")
    grade = match.group(1)
    if grade != "DRAFT" and not 0 <= int(grade) <= 100:
        raise ValueError("Self-assessed grade must be in 000..100")


def manifest(files, raw_hashes):
    return {
        "file_count": len(files),
        "source_bytes": sum(source.stat().st_size for source in files.values()),
        "pdf_count": sum(name.startswith("pdf/") for name in files),
        "jtl_sha256": raw_hashes,
    }


def package(pdfs, output):
    validate_name(output)
    files, raw_hashes = collect(pdfs, require_pdfs=True)
    with ZipFile(output, "x", ZIP_DEFLATED, compresslevel=6) as archive:
        for name, source in sorted(files.items()):
            archive.write(source, name)
        archive.writestr(
            "results/sha256-jtl.txt",
            "".join(f"{value}  {name}\n" for name, value in raw_hashes.items()),
        )
    with ZipFile(output) as archive:
        corrupt = archive.testzip()
        if corrupt:
            raise RuntimeError(f"Corrupt entry {corrupt}")
        for name, expected in raw_hashes.items():
            with archive.open(name) as handle:
                if digest(handle) != expected:
                    raise RuntimeError(f"JTL checksum mismatch for {name}")
        print(f"{len(archive.infolist())} entries, {len(raw_hashes)} matching JTL checksums")
    size = output.stat().st_size
    print(f"ZIP {size:,} bytes, 20 MiB reference {'met' if size <= LIMIT else 'exceeded'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path, help="folder containing the six final PDFs")
    parser.add_argument("--output", type=Path, help="ZIP path for package mode")
    parser.add_argument("--manifest-only", action="store_true",
                        help="validate sources and print a pre-PDF manifest without writing a ZIP")
    args = parser.parse_args()
    if args.manifest_only:
        files, raw_hashes = collect(args.pdfs, require_pdfs=False)
        print(json.dumps(manifest(files, raw_hashes), indent=2))
        return
    if args.pdfs is None or args.output is None:
        parser.error("--pdfs and --output are required unless --manifest-only is used")
    package(args.pdfs, args.output)


if __name__ == "__main__":
    main()
