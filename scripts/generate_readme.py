"""Generate streamlined, editorial V4 README.md from data/*.json."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def build_flagship_cards(projects: list[dict], portfolio_url: str) -> str:
    order = [
        "MaintenX-AI",
        "GI-Vision-XAI",
        "VeriNexxa-AI",
        "AI-Restoration-Studio",
        "FasalBima-Sathi",
        "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection",
    ]
    by_id = {p["id"]: p for p in projects}
    ordered = [by_id[k] for k in order if k in by_id]

    rows = []
    for i in range(0, len(ordered), 2):
        pair = ordered[i : i + 2]
        cells = []
        for p in pair:
            slug = p.get("slug")
            case_url = f"{portfolio_url.rstrip('/')}/projects/{slug}.html" if slug else p["url"]
            img_src = p.get("readmeImageUrl") or p.get("imageUrl")
            thumb = (
                f"<a href=\"{case_url}\">"
                f"<img src=\"{img_src}\" alt=\"{p['name']} preview\" width=\"100%\"/>"
                f"</a><br/>"
            )
            links = [f"[Case Study]({case_url})", f"[Code]({p['url']})"]
            if p.get("liveUrl"):
                links.append(f"[Live Demo]({p['liveUrl']})")
            collab = " · <em>SMART Lab collab</em>" if p.get("isFork") else ""
            metric = f"<sub><code>{p['metricBadge']}</code></sub><br/>" if p.get("metricBadge") else ""
            cells.append(
                f"<td width=\"50%\" valign=\"top\">\n"
                f"{thumb}"
                f"<strong><a href=\"{case_url}\">{p['name']}</a></strong>{collab}<br/>\n"
                f"{metric}"
                f"{p['description']}<br/>\n"
                f"<sub>{' · '.join(links)}</sub>\n"
                f"</td>"
            )
        rows.append("<tr>\n" + "\n".join(cells) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def build_domain_accordions(domains: list[dict], projects: list[dict]) -> str:
    blocks = []
    for d in domains:
        items = [p for p in projects if p["domain"] == d["id"]]
        if not items:
            continue
        lines = []
        for p in items:
            extras = []
            if p.get("isFork"):
                extras.append("collab fork")
            if p.get("liveUrl"):
                extras.append(f"[live]({p['liveUrl']})")
            if p.get("metricBadge"):
                extras.append(f"`{p['metricBadge']}`")
            suffix = f" ({' · '.join(extras)})" if extras else ""
            lines.append(f"- **[{p['name']}]({p['url']})** — {p['description']}{suffix}")
        blocks.append(
            f"<details>\n"
            f"<summary><strong>{d['name']}</strong> · {len(items)} {'project' if len(items) == 1 else 'projects'}</summary>\n\n"
            + "\n".join(lines)
            + "\n\n</details>"
        )
    return "\n\n".join(blocks)


def main():
    profile = json.loads((DATA / "profile.json").read_text(encoding="utf-8"))
    catalog = json.loads((DATA / "projects.json").read_text(encoding="utf-8"))
    activity = json.loads((DATA / "activity.json").read_text(encoding="utf-8"))

    portfolio = profile["links"]["portfolio"]
    n_repos = catalog["totalProjectRepos"]
    n_orig = catalog["originalRepos"]
    n_collab = catalog["collaborativeForkRepos"]

    flagship_table = build_flagship_cards(catalog["projects"], portfolio)
    domain_accordions = build_domain_accordions(profile["domains"], catalog["projects"])
    ach_rows = "\n".join(
        f"| {a['date']} | **{a['title']}** | {a['organization']} |"
        for a in profile["achievements"]
    )
    sec_lines = "\n".join(
        f"- [{h['name']}]({h['url']}) — {h['note']}"
        for h in profile.get("secondaryAccountHighlights", [])
    )

    md = f"""<div align="center">

<a href="{portfolio}">
  <img src="./assets/branding/hero-banner-v4.png" alt="Om Kadam — The Architecture of Curiosity" width="100%"/>
</a>

<br/>

**[Explore the Interactive Portfolio →]({portfolio})**
&nbsp;&nbsp;·&nbsp;&nbsp;
[Selected Work](#selected-work)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Milestones](#milestones)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Complete Archive](#complete-repository-index)
&nbsp;&nbsp;·&nbsp;&nbsp;
[GitHub Repos]({profile['links']['repositories']})

</div>

---

I’m **Om Kadam**, an emerging AI researcher and engineer pursuing a **B.Tech in Artificial Intelligence & Data Science** at **Sanjivani University** (expected June 2027), building on a **Diploma in Mechatronics**. Since **April 2026**, I’ve contributed to interdisciplinary computer vision and spectral imaging research at **SMART Lab**.

My work connects intelligent systems, scientific imaging, predictive maintenance, explainable AI, and multilingual tools—grounded in verifiable evidence and honest scientific limits.

---

## Selected Work

{flagship_table}

---

## Milestones

| Date | Milestone | Context |
| :--- | :--- | :--- |
{ach_rows}

---

## Complete Repository Index

Browse all **{n_repos} public project repositories** ({n_orig} original · {n_collab} collaborative forks). Expand a domain below or explore visually in the **[interactive portfolio]({portfolio})**.

{domain_accordions}

<details>
<summary><strong>Secondary archive (<code>{profile['secondaryHandle']}</code>)</strong></summary>

{sec_lines}

</details>

---

<details>
<summary><strong>Contribution Observatory</strong> · {activity['totalContributions']} contributions · {activity['activeDays']} active days · {activity['totalStars']} stars</summary>

<br/>

<img src="./assets/generated/contribution-spectrum.svg" alt="12-month GitHub contribution spectrum" width="100%"/>

<sub>Synced via GitHub GraphQL · Zero external proxy badges.</sub>

</details>

---

<div align="center">

<sub>**Beyond Code:** Quantum Computing · Aerospace · World Affairs &amp; Economics · Human Well-Being · Nature &amp; Cinema</sub>

<br/><br/>

**[Portfolio]({portfolio})** · **[GitHub]({profile['links']['github']})** · **[All Repositories]({profile['links']['repositories']})** · **[Secondary Archive]({profile['links']['secondaryGithub']})**

<sub>Kopargaon, Maharashtra, India · Automatically synchronized via GitHub Actions</sub>

</div>
"""
    (ROOT / "README.md").write_text(md, encoding="utf-8")
    print(f"Generated V4 README.md ({len(md):,} bytes)")


if __name__ == "__main__":
    main()
