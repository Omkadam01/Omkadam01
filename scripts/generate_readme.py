"""Generate V4.2 README.md from data/*.json (no Milestones section; premium Research & Engineering Atlas)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def build_flagship_cards(projects: list[dict], flagship_order: list[str], portfolio_url: str) -> str:
    by_id = {p["id"]: p for p in projects}
    order = flagship_order or [p["id"] for p in projects if p.get("tier") == "flagship"]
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
            links = []
            if p.get("liveUrl"):
                links.append(f"[Live Application]({p['liveUrl']})")
            if p.get("videoUrl"):
                links.append(f"[Watch Demo]({p['videoUrl']})")
            if p["id"] == "DocuMind-AI" and p.get("release"):
                links.append(f"[{p['release']} Release]({p['url']}/releases/tag/{p['release']})")
            links.append(f"[GitHub]({p['url']})")
            links.append(f"[Case Study]({case_url})")
            collab = " · <em>SMART Lab collab</em>" if p.get("isFork") else ""
            metric = f"<sub><code>{p['metricBadge']}</code></sub><br/>" if p.get("metricBadge") else ""
            logo_tag = f"<img src=\"{p['logoUrl']}\" alt=\"{p['name']} logo\" height=\"20\" align=\"absmiddle\"/> &nbsp;" if p.get("logoUrl") else ""
            cells.append(
                f"<td width=\"50%\" valign=\"top\">\n"
                f"{thumb}"
                f"{logo_tag}<strong><a href=\"{case_url}\">{p['name']}</a></strong>{collab}<br/>\n"
                f"{metric}"
                f"{p['description']}<br/>\n"
                f"<sub>{' · '.join(links)}</sub>\n"
                f"</td>"
            )
        if len(cells) == 1:
            cells.append("<td width=\"50%\"></td>")
        rows.append("<tr>\n" + "\n".join(cells) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def build_atlas_tables(domains: list[dict], projects: list[dict], portfolio_url: str) -> str:
    blocks = []
    for d in domains:
        items = [p for p in projects if p["domain"] == d["id"]]
        if not items:
            continue
        n_orig = sum(1 for p in items if not p.get("isFork"))
        n_collab = len(items) - n_orig
        summary_meta = f"{len(items)} {'project' if len(items) == 1 else 'projects'}"
        if n_collab:
            summary_meta += f" ({n_orig} original · {n_collab} collab)"

        table_rows = [
            "| Project | Specialization | Technologies | Type | Links |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for p in items:
            spec = p["description"].split(".")[0].strip()
            if len(spec) > 68:
                spec = spec[:65].rstrip() + "…"
            tech = " · ".join(p.get("tech", [])[:3]) or p.get("language", "—")
            kind = "Collab" if p.get("isFork") else "Original"
            links = [f"[Repo]({p['url']})"]
            if p.get("slug"):
                links.insert(0, f"[Case]({portfolio_url.rstrip('/')}/projects/{p['slug']}.html)")
            if p.get("liveUrl"):
                links.append(f"[Live]({p['liveUrl']})")
            if p["id"] == "DocuMind-AI" and p.get("release"):
                links.insert(1, f"[Release]({p['url']}/releases/tag/{p['release']})")
            table_rows.append(
                f"| **[{p['name']}]({p['url']})** | {spec} | `{tech}` | {kind} | {' · '.join(links)} |"
            )

        blocks.append(
            f"<details>\n"
            f"<summary><strong>{d['name']}</strong> &nbsp;·&nbsp; <sub>{summary_meta}</sub></summary>\n\n"
            + "\n".join(table_rows)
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
    n_domains = len(profile["domains"])

    flagship_table = build_flagship_cards(catalog["projects"], catalog.get("flagshipOrder", []), portfolio)
    atlas_tables = build_atlas_tables(profile["domains"], catalog["projects"], portfolio)

    sec_rows = [
        "| Repository | Focus | Area |",
        "| :--- | :--- | :--- |",
    ] + [
        f"| **[{h['name']}]({h['url']})** | {h['note']} | `{h['language']}` |"
        for h in profile.get("secondaryAccountHighlights", [])
    ]

    md = f"""<div align="center">

<a href="{portfolio}">
  <img src="./assets/branding/hero-banner-v4.png" alt="Om Kadam — Beyond Human Perception" width="100%"/>
</a>

<br/>

**[Explore the Interactive Portfolio →]({portfolio})**
&nbsp;&nbsp;·&nbsp;&nbsp;
[Selected Work](#selected-work)
&nbsp;&nbsp;·&nbsp;&nbsp;
[Research &amp; Engineering Atlas](#research--engineering-atlas)
&nbsp;&nbsp;·&nbsp;&nbsp;
[All Repositories]({profile['links']['repositories']})

</div>

---

I’m **Om Kadam**, an emerging AI researcher and engineer pursuing a **B.Tech in Artificial Intelligence & Data Science** at **Sanjivani University** (expected June 2027), building on a **Diploma in Mechatronics**. Since **April 2026**, I’ve contributed to interdisciplinary computer vision and spectral imaging research at **SMART Lab**.

My work spans **AI, scientific research, and intelligent systems**—from industrial predictive maintenance and microscopy restoration to explainable medical vision and multilingual public tools.

---

## Selected Work

{flagship_table}

---

## Research &amp; Engineering Atlas

<div align="center">
  <img src="./assets/generated/research-engineering-atlas.svg" alt="Research &amp; Engineering Atlas mapping {n_repos} public repositories across {n_domains} domains" width="100%"/>
</div>

<p align="center">
  <sub><strong>{n_repos} public project repositories</strong> ({n_orig} original · {n_collab} collaborative forks) &nbsp;·&nbsp; <a href="{portfolio}#archive"><strong>Open interactive searchable archive →</strong></a></sub>
</p>

{atlas_tables}

<details>
<summary><strong>Secondary archive (<code>{profile['secondaryHandle']}</code>)</strong> &nbsp;·&nbsp; <sub>Additional public experiments</sub></summary>

{chr(10).join(sec_rows)}

</details>

---

<details>
<summary><strong>Contribution Observatory</strong> &nbsp;·&nbsp; <sub>{activity['totalContributions']} contributions · {activity['activeDays']} active days · {activity['totalStars']} stars</sub></summary>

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
    print(f"Generated V4.2 README.md ({len(md):,} bytes, Milestones permanently removed)")


if __name__ == "__main__":
    main()
