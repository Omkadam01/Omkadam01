"""Generate README.md from the single-source-of-truth JSON files in data/."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def build_flagship_cards(projects: list[dict]) -> str:
    flagships = [p for p in projects if p["tier"] == "flagship"]
    # Keep a curated order for maximum visual storytelling
    order = [
        "MaintenX-AI",
        "GI-Vision-XAI",
        "VeriNexxa-AI",
        "AI-Restoration-Studio",
        "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection",
        "FasalBima-Sathi",
    ]
    by_id = {p["id"]: p for p in flagships}
    ordered = [by_id[k] for k in order if k in by_id] + [
        p for p in flagships if p["id"] not in order
    ]

    rows = []
    for i in range(0, len(ordered), 2):
        pair = ordered[i : i + 2]
        cells = []
        for p in pair:
            links = [f"[Code]({p['url']})"]
            if p.get("liveUrl"):
                links.append(f"[Live Demo]({p['liveUrl']})")
            if p.get("videoUrl"):
                links.append(f"[Video]({p['videoUrl']})")
            if p.get("reportUrl"):
                links.append(f"[Report]({p['reportUrl']})")

            thumb = ""
            if p.get("imageUrl"):
                thumb = (
                    f"<a href=\"{p['url']}\">"
                    f"<img src=\"{p['imageUrl']}\" alt=\"{p['name']} preview\" width=\"100%\"/>"
                    f"</a><br/>"
                )
            metric_line = f"<sub><code>{p['metricBadge']}</code></sub><br/>" if p.get("metricBadge") else ""
            tech_line = " · ".join(p["tech"][:5])
            collab_note = " · <em>SMART Lab / collab</em>" if p.get("isFork") else ""
            cell = (
                f"<td width=\"50%\" valign=\"top\">\n"
                f"{thumb}"
                f"<strong><a href=\"{p['url']}\">{p['name']}</a></strong>{collab_note}<br/>\n"
                f"{metric_line}"
                f"{p['description']}<br/>\n"
                f"<sub>{tech_line}</sub><br/>\n"
                f"<sub>{' · '.join(links)}</sub>\n"
                f"</td>"
            )
            cells.append(cell)
        if len(cells) == 1:
            cells.append("<td width=\"50%\"></td>")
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

    n_repos = catalog["totalProjectRepos"]
    n_orig = catalog["originalRepos"]
    n_collab = catalog["collaborativeForkRepos"]
    n_domains = len(profile["domains"])

    flagship_table = build_flagship_cards(catalog["projects"])
    domain_accordions = build_domain_accordions(profile["domains"], catalog["projects"])

    sec_lines = "\n".join(
        f"- [{h['name']}]({h['url']}) — {h['note']}"
        for h in profile.get("secondaryAccountHighlights", [])
    )

    beyond_line = " · ".join(f"**{b['title']}**" for b in profile["beyondCode"])

    ach_rows = "\n".join(
        f"| {a['date']} | **{a['title']}** | {a['organization']} |"
        for a in profile["achievements"]
    )

    md = f"""<div align="center">

<a href="{profile['links']['portfolio']}">
  <img src="./assets/animations/hero-spectral.svg" alt="Om Kadam — Beyond the Visible" width="100%"/>
</a>

<br/>

**[Launch OM — Research Universe →]({profile['links']['portfolio']})**
&nbsp;&nbsp;·&nbsp;&nbsp;
[Flagship Work](#flagship-work)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Research Atlas](#research-capability-atlas)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Milestones](#milestones)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Activity](#contribution-observatory)
&nbsp;&nbsp;·&nbsp;&nbsp;
[All Repositories]({profile['links']['repositories']})

</div>

---

## About

{profile['intro']}

Currently pursuing a **B.Tech in Artificial Intelligence & Data Science** at **Sanjivani University** (expected June 2027), building on a **Diploma in Mechatronics**. Involved in applied computer vision and spectral imaging research at **SMART Lab**.

> **Scientific note:** Prototype metrics below reflect documented benchmark, simulation, or image-level research evaluations—never clinical certification or unverified production claims.

---

## Flagship Work

{flagship_table}

---

## Research Capability Atlas

<div align="center">
  <img src="./assets/generated/research-atlas.svg" alt="Research Capability Atlas mapping {n_repos} public repositories across {n_domains} domains" width="100%"/>
</div>

Browse all **{n_repos} public project repositories** ({n_orig} original · {n_collab} collaborative forks). Expand any domain below, or explore connections visually inside **[OM — Research Universe]({profile['links']['portfolio']})**.

{domain_accordions}

<details>
<summary><strong>Additional public work · Secondary account (<code>{profile['secondaryHandle']}</code>)</strong></summary>

{sec_lines}

</details>

---

## Milestones

<div align="center">
  <img src="./assets/generated/achievement-timeline.svg" alt="Verified Milestones Timeline for Om Kadam" width="100%"/>
</div>

| Date | Milestone | Context |
| :--- | :--- | :--- |
{ach_rows}

---

## Contribution Observatory

<div align="center">
  <img src="./assets/generated/contribution-spectrum.svg" alt="12-month GitHub contribution spectrum: {activity['totalContributions']} contributions across {activity['activeDays']} active days" width="100%"/>
</div>

<sub>Synced from GitHub GraphQL (`{activity['totalContributions']}` contributions · `{activity['activeDays']}` active days · `{activity['totalStars']}` public stars · `{n_repos}` project repositories). Zero external stats proxies.</sub>

---

## Beyond Code

{beyond_line}

<sub>*“Science is a way of trying not to fool yourself.”* — Exploring complex systems with curiosity, precision, and perspective.</sub>

---

<div align="center">

**[Interactive Research Universe]({profile['links']['portfolio']})** · **[GitHub Profile]({profile['links']['github']})** · **[All Repositories]({profile['links']['repositories']})** · **[Secondary Archive]({profile['links']['secondaryGithub']})**

<sub>Kopargaon, Maharashtra, India · Automatically synchronized via GitHub Actions</sub>

</div>
"""

    (ROOT / "README.md").write_text(md, encoding="utf-8")
    print(f"Generated README.md ({len(md):,} bytes, {n_repos} projects indexed)")


if __name__ == "__main__":
    main()
