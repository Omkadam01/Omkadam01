"""Automated integrity validation for Omkadam01 profile repository."""
import json
import pathlib
import re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent


def assert_true(cond: bool, msg: str):
    if not cond:
        raise AssertionError(msg)


def check_json_catalog():
    profile = json.loads((ROOT / "data" / "profile.json").read_text(encoding="utf-8"))
    catalog = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    activity = json.loads((ROOT / "data" / "activity.json").read_text(encoding="utf-8"))

    assert_true(catalog["totalProjectRepos"] == len(catalog["projects"]), "totalProjectRepos mismatch")
    assert_true(catalog["totalProjectRepos"] >= 26, f"Expected >=26 projects, got {catalog['totalProjectRepos']}")

    domain_ids = {d["id"] for d in profile["domains"]}
    for p in catalog["projects"]:
        assert_true(p["domain"] in domain_ids, f"Unknown domain '{p['domain']}' on {p['id']}")
        assert_true(p["url"].startswith("https://github.com/Omkadam01/"), f"Bad URL on {p['id']}")

    assert_true(sum(catalog["domainCounts"].values()) == catalog["totalProjectRepos"], "domainCounts sum mismatch")
    assert_true(activity["totalContributions"] > 0, "totalContributions must be positive")
    assert_true(len(activity["days"]) >= 360, "Expected ~1 year of contribution days")
    print(f"[PASS] JSON catalog validated ({catalog['totalProjectRepos']} projects, {activity['totalContributions']} contributions)")


def check_svgs():
    svgs = list((ROOT / "assets").rglob("*.svg"))
    assert_true(len(svgs) >= 5, f"Expected >=5 SVGs under assets/, found {len(svgs)}")
    for svg in svgs:
        text = svg.read_text(encoding="utf-8")
        ET.fromstring(text)
        assert_true("<script" not in text.lower(), f"SVG must not contain <script>: {svg}")
        assert_true(len(text) < 60_000, f"SVG too large (>60KB): {svg} ({len(text)} bytes)")
    print(f"[PASS] {len(svgs)} SVGs parsed cleanly with zero scripts")


def check_readme_and_html():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for rel in re.findall(r'src="\./([^"]+)"', readme):
        assert_true((ROOT / rel).exists(), f"Missing README asset: {rel}")

    index = (ROOT / "index.html").read_text(encoding="utf-8")
    for rel in re.findall(r'(?:href|src)="\.\/([^"]+)"', index):
        assert_true((ROOT / rel).exists(), f"Missing index.html asset: {rel}")
    assert_true("src/app.js" in index and "src/styles.css" in index, "Missing core JS/CSS refs in index.html")
    print("[PASS] README.md and index.html local asset references verified")


def check_no_secrets():
    patterns = [r"ghp_[A-Za-z0-9]{20,}", r"gho_[A-Za-z0-9]{20,}", r"AIza[0-9A-Za-z_-]{20,}", r"sk-[A-Za-z0-9]{20,}"]
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".ico", ".mp4"}:
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        for pat in patterns:
            assert_true(re.search(pat, content) is None, f"Possible secret pattern matched in {path}")
    print("[PASS] Secret scan clean")


if __name__ == "__main__":
    check_json_catalog()
    check_svgs()
    check_readme_and_html()
    check_no_secrets()
    print("ALL CHECKS PASSED")
