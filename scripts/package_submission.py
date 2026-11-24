"""Build and verify the HW05 review ZIP from measured evidence and PDFs."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
RUN_ID = "20261124-run01"
SCENARIOS = ("load", "stress", "spike", "endurance")
RUNS = [(scenario, RUN_ID) for scenario in SCENARIOS] + [
    (scenario, "20261124-run02") for scenario in SCENARIOS if scenario != "endurance"
]
LIMIT = 20 * 1024 ** 2


def digest(handle):
    return hashlib.file_digest(handle, "sha256").hexdigest()


def collect(pdfs):
    explicit = ("README.md", "23120262_Report.md", "git-commit-log.txt", "results/README.md")
    files = {name: ROOT / name for name in explicit}
    for folder in ("ai-audit", "bugs", "data", "docs", "evidence", "scripts", "test-plans",
                   ".agents/skills/api-performance-testing"):
        for source in (ROOT / folder).rglob("*"):
            if source.is_file() and "__pycache__" not in source.parts:
                files[source.relative_to(ROOT).as_posix()] = source
    raw_hashes = {}
    for scenario, run_id in RUNS:
        run = ROOT / "results" / scenario / run_id
        metadata = json.loads((run / "run.json").read_text(encoding="utf-8"))
        if metadata["status"] != "completed" or not (run / "html" / "index.html").is_file():
            raise RuntimeError(f"Incomplete {scenario} evidence")
        for source in run.rglob("*"):
            if source.is_file():
                files[source.relative_to(ROOT).as_posix()] = source
        raw = run / f"{scenario}.jtl"
        with raw.open("rb") as handle:
            raw_hashes[raw.relative_to(ROOT).as_posix()] = digest(handle)
    pdf_paths = sorted(pdfs.glob("*.pdf"))
    if len(pdf_paths) != 6:
        raise ValueError("Expected six PDFs for the report, audit, critique, and three forms")
    files.update((f"pdf/{source.name}", source) for source in pdf_paths)
    return files, raw_hashes


def package(pdfs, output):
    files, raw_hashes = collect(pdfs)
    if not output.name.endswith("_DRAFT.zip"):
        raise ValueError("This review packager expects a filename ending in _DRAFT.zip")
    with ZipFile(output, "x", ZIP_DEFLATED, compresslevel=6) as archive:
        for name, source in sorted(files.items()):
            archive.write(source, name)
        archive.writestr("results/sha256-jtl.txt",
                         "".join(f"{value}  {name}\n" for name, value in raw_hashes.items()))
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
    print(f"Review ZIP {size:,} bytes, course 20 MiB reference {'met' if size <= LIMIT else 'exceeded'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    package(args.pdfs, args.output)
