"""Validate the HW05 pre-PDF source tree without changing measured artifacts."""

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
STUDENT_ID = "23120262"
SCENARIOS = ("Load", "Stress", "Spike")
RUNS = (
    ("load", "20261124-run01"),
    ("load", "20261124-run02"),
    ("stress", "20261124-run01"),
    ("stress", "20261124-run02"),
    ("spike", "20261124-run01"),
    ("spike", "20261124-run02"),
    ("endurance", "20261124-run01"),
)
EXPECTED_LISTENERS = {
    "Load": "Summary Report",
    "Stress": "Aggregate Report",
    "Spike": "View Results Tree",
}
EXPECTED_SAMPLERS = {
    "01 Login",
    "02 Product list",
    "03 Product detail",
    "04 Add to cart",
    "05 Checkout",
    "06 Order history",
}
REQUIRED = (
    "README.md",
    "23120262_Report.md",
    "git-commit-log.txt",
    "ai-audit/AI-Audit-Report.md",
    "ai-audit/AI-LOG.md",
    "ai-audit/AI-Critique.md",
    "ai-audit/[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.md",
    "ai-audit/[AI-04] - FIT@HCMUS - AI Reflective Statement_Vn.md",
    "ai-audit/[AI-05] - FIT@HCMUS - AI Privacy Checklist_Vn.md",
    "ai-audit/signature.png",
    "docs/continuous-performance-testing.md",
    "evidence/continuous-performance-testing.png",
    "evidence/dxdiag-playwright.png",
    "evidence/agent-skill-demo/smoke.jtl",
    "evidence/agent-skill-demo/run.json",
    "evidence/agent-skill-demo/resources.csv",
    ".agents/skills/api-performance-testing/SKILL.md",
    ".agents/skills/api-performance-testing/references/order-workflow.md",
)
REMOVED_ANALYSIS = ("AI-Analysis-Draft.md", "AI-Analysis-Review.md")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCED_CODE = re.compile(r"```.*?```", flags=re.DOTALL)
VIDEO_ROW = re.compile(r"^\| Video \|([^\n]+)\|$", flags=re.MULTILINE)
YOUTUBE_VIDEO_ID = re.compile(
    r"https://(?:youtu\.be/|www\.youtube\.com/watch\?v=)"
    r"([A-Za-z0-9_-]{11})(?=$|[\s?&)>])"
)


class Check:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.details = {}

    def require(self, condition, message):
        if not condition:
            self.errors.append(message)

    def warn(self, condition, message):
        if not condition:
            self.warnings.append(message)


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def check_required(result):
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    result.require(not missing, f"Missing required files: {missing}")


def check_plans(result):
    summary = {}
    for scenario in SCENARIOS:
        path = ROOT / "test-plans" / f"{STUDENT_ID}_{scenario}_20261124.jmx"
        result.require(path.is_file(), f"Missing plan {path.relative_to(ROOT)}")
        if not path.is_file():
            continue
        root = ET.parse(path).getroot()
        samplers = {node.attrib.get("testname") for node in root.findall(".//HTTPSamplerProxy")}
        listeners = [node.attrib.get("testname") for node in root.findall(".//ResultCollector")]
        result.require(samplers == EXPECTED_SAMPLERS,
                       f"{path.name} sampler set differs: {sorted(samplers)}")
        result.require(listeners == [EXPECTED_LISTENERS[scenario]],
                       f"{path.name} listener differs: {listeners}")
        summary[scenario] = {"samplers": len(samplers), "listeners": listeners}
    result.details["plans"] = summary


def check_runs(result):
    summary = {}
    hashes = {}
    for scenario, run_id in RUNS:
        run = ROOT / "results" / scenario / run_id
        metadata_path = run / "run.json"
        jtl = run / f"{scenario}.jtl"
        html = run / "html" / "index.html"
        result.require(metadata_path.is_file(), f"Missing {metadata_path.relative_to(ROOT)}")
        result.require(jtl.is_file(), f"Missing {jtl.relative_to(ROOT)}")
        result.require(html.is_file(), f"Missing {html.relative_to(ROOT)}")
        if not metadata_path.is_file() or not jtl.is_file():
            continue
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        result.require(metadata.get("status") == "completed",
                       f"Incomplete run {scenario}/{run_id}: {metadata.get('status')}")
        key = f"{scenario}/{run_id}"
        summary[key] = {"status": metadata.get("status"), "bytes": jtl.stat().st_size}
        hashes[jtl.relative_to(ROOT).as_posix()] = digest(jtl)
    result.details["runs"] = summary
    result.details["jtl_sha256"] = hashes


def normalize_link(source, raw):
    target = raw.strip().strip("<>").split("#", 1)[0]
    if not target or re.match(r"^(?:https?://|mailto:|plugin://|thread://)", target):
        return None
    return (source.parent / unquote(target)).resolve()


def check_links(result):
    broken = []
    forbidden = []
    for source in ROOT.rglob("*.md"):
        if "results" in source.parts and "html" in source.parts:
            continue
        text = source.read_text(encoding="utf-8")
        link_text = FENCED_CODE.sub("", text)
        for removed in REMOVED_ANALYSIS:
            if removed in text:
                forbidden.append(f"{source.relative_to(ROOT)} references {removed}")
        for match in MARKDOWN_LINK.finditer(link_text):
            target = normalize_link(source, match.group(1))
            if target is not None and not target.exists():
                broken.append(f"{source.relative_to(ROOT)} -> {match.group(1)}")
    result.require(not forbidden, f"Removed analysis references remain: {forbidden}")
    result.require(not broken, f"Broken local Markdown links: {broken}")
    result.details["markdown_files"] = sum(1 for _ in ROOT.rglob("*.md"))


def check_critique(result):
    path = ROOT / "ai-audit" / "AI-Critique.md"
    text = path.read_text(encoding="utf-8")
    body = "\n".join(
        line for line in text.splitlines()
        if not line.startswith("#") and not line.startswith("Đây là bản pre-PDF")
    )
    count = len(re.findall(r"[\wÀ-ỹ]+", body, flags=re.UNICODE))
    result.require(200 <= count <= 300, f"AI Critique word count is {count}, expected 200..300")
    result.details["ai_critique_words"] = count


def check_demo_video(result):
    videos = {}
    for name in ("README.md", "23120262_Report.md"):
        source = ROOT / name
        if not source.is_file():
            continue
        row = VIDEO_ROW.search(source.read_text(encoding="utf-8"))
        ids = set(YOUTUBE_VIDEO_ID.findall(row.group(1))) if row else set()
        result.require(len(ids) == 1, f"{name} needs a YouTube demo link in the Video row")
        if len(ids) == 1:
            videos[name] = ids.pop()

    if len(videos) == 2:
        result.require(len(set(videos.values())) == 1,
                       "README.md and the report link to different demo videos")
    result.details["demo_videos"] = videos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print machine-readable output")
    args = parser.parse_args()
    result = Check()
    check_required(result)
    check_plans(result)
    check_runs(result)
    check_links(result)
    check_critique(result)
    check_demo_video(result)
    payload = {
        "status": "pass" if not result.errors else "fail",
        "errors": result.errors,
        "warnings": result.warnings,
        "details": result.details,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"preflight: {payload['status']}")
        for message in result.errors:
            print(f"ERROR: {message}")
        for message in result.warnings:
            print(f"WARNING: {message}")
        print(f"plans: {len(result.details.get('plans', {}))}")
        print(f"runs: {len(result.details.get('runs', {}))}")
        print(f"AI Critique words: {result.details.get('ai_critique_words', 0)}")
        print(f"demo video links: {len(result.details.get('demo_videos', {}))}")
    return 0 if not result.errors else 1


if __name__ == "__main__":
    sys.exit(main())
