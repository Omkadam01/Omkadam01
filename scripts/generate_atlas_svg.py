"""Generate the editorial V4.2 Research & Engineering Atlas SVG from data/*.json."""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "assets" / "generated" / "research-engineering-atlas.svg"

BG = "#0A0B0D"
SURFACE = "#111318"
BORDER = "rgba(243,239,231,0.12)"
INK = "#F3EFE7"
MUTED = "#9A958B"
GOLD = "#E7C99B"

# Restrained V4.2 per-domain accent palette + minimal geometric vector icons (24x24 viewBox coords)
DOMAIN_STYLE = {
    "industrial-mlops": ("#E0A85C", '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z" fill="none" stroke="{c}" stroke-width="1.6"/><circle cx="12" cy="12" r="2.6" fill="{c}"/>'),
    "vision-healthcare": ("#68B5A2", '<path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z" fill="none" stroke="{c}" stroke-width="1.6"/><circle cx="12" cy="12" r="3" fill="none" stroke="{c}" stroke-width="1.6"/>'),
    "spectral-imaging": ("#A799D4", '<path d="M4 16l4-8 4 5 4-6 4 9" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><line x1="3" y1="19" x2="21" y2="19" stroke="{c}" stroke-width="1.2" opacity="0.6"/>'),
    "trustworthy-xai": ("#8FC7B8", '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6l7-3z" fill="none" stroke="{c}" stroke-width="1.6"/><path d="M9 12l2 2 4-4" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'),
    "generative-agentic": ("#9CC27E", '<circle cx="6" cy="7" r="2.4" fill="none" stroke="{c}" stroke-width="1.6"/><circle cx="18" cy="7" r="2.4" fill="none" stroke="{c}" stroke-width="1.6"/><circle cx="12" cy="17" r="2.4" fill="{c}"/><path d="M8 8.4l2.8 6.4M16 8.4l-2.8 6.4M8.4 7h7.2" stroke="{c}" stroke-width="1.3" opacity="0.7"/>'),
    "applied-ml": ("#63B0C4", '<rect x="4" y="4" width="6" height="6" rx="1.5" fill="none" stroke="{c}" stroke-width="1.6"/><rect x="14" y="4" width="6" height="6" rx="1.5" fill="none" stroke="{c}" stroke-width="1.6"/><rect x="9" y="14" width="6" height="6" rx="1.5" fill="{c}" fill-opacity="0.8"/>'),
    "data-analytics": ("#98B9CE", '<line x1="5" y1="19" x2="5" y2="12" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><line x1="12" y1="19" x2="12" y2="6" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><line x1="19" y1="19" x2="19" y2="10" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>'),
}


def esc(v: object) -> str:
    return html.escape(str(v), quote=True)


def main():
    profile = json.loads((DATA / "profile.json").read_text(encoding="utf-8"))
    catalog = json.loads((DATA / "projects.json").read_text(encoding="utf-8"))

    domains = profile["domains"]
    projects = catalog["projects"]
    total = catalog["totalProjectRepos"]
    n_orig = catalog["originalRepos"]
    n_collab = catalog["collaborativeForkRepos"]

    width = 1120
    # 7 domain cards in a crisp editorial 2-col grid (top 6) + full-width bottom card OR balanced 4 + 3
    pad_x = 44
    gap = 18
    cols = 2
    card_w = (width - pad_x * 2 - gap) / cols
    card_h = 84
    top_y = 118
    rows = (len(domains) + 1) // 2
    height = top_y + rows * (card_h + 14) + 38

    cards_svg = []
    for idx, d in enumerate(domains):
        did = d["id"]
        d_items = [p for p in projects if p["domain"] == did]
        c_total = len(d_items)
        c_orig = sum(1 for p in d_items if not p.get("isFork"))
        c_collab = c_total - c_orig
        color, icon_tpl = DOMAIN_STYLE.get(did, (GOLD, '<circle cx="12" cy="12" r="6" fill="{c}"/>'))
        icon = icon_tpl.format(c=color)

        is_last_odd = (len(domains) % 2 == 1) and (idx == len(domains) - 1)
        row = idx // cols
        col = idx % cols
        x = pad_x if is_last_odd else pad_x + col * (card_w + gap)
        w = (width - pad_x * 2) if is_last_odd else card_w
        y = top_y + row * (card_h + 14)

        sample = " · ".join(p["name"] for p in d_items[:3])
        attr = f"{c_orig} original" + (f" · {c_collab} collab" if c_collab else "")

        # Proportional subtle track (repo share)
        bar_w = 132
        fill_w = max(8, (c_total / max(total, 1)) * bar_w * 3.2)
        fill_w = min(bar_w, fill_w)

        cards_svg.append(
            f"""  <g transform="translate({x:.1f}, {y:.1f})">
    <rect width="{w:.1f}" height="{card_h}" rx="12" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
    <rect x="0" y="18" width="2.5" height="{card_h - 36}" rx="1.25" fill="{color}"/>
    <g transform="translate(20, 22)">
      <rect width="40" height="40" rx="10" fill="{BG}" stroke="{color}" stroke-opacity="0.35" stroke-width="1"/>
      <g transform="translate(8, 8)">{icon}</g>
    </g>
    <text x="76" y="34" fill="{INK}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="15" font-weight="650">{esc(d["name"])}</text>
    <text x="76" y="54" fill="{MUTED}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="11.5">{esc(sample)}</text>
    <text x="{w - 22:.1f}" y="35" text-anchor="end" fill="{color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="22" font-weight="700">{c_total}</text>
    <text x="{w - 22:.1f}" y="53" text-anchor="end" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10">{esc(attr)}</text>
    <rect x="76" y="65" width="{bar_w}" height="3" rx="1.5" fill="rgba(243,239,231,0.08)"/>
    <rect x="76" y="65" width="{fill_w:.1f}" height="3" rx="1.5" fill="{color}" opacity="0.85"/>
  </g>"""
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" aria-labelledby="ra-t ra-d">
  <title id="ra-t">Research &amp; Engineering Atlas — {total} repositories across {len(domains)} domains</title>
  <desc id="ra-d">Visual overview of Om Kadam's {total} public project repositories ({n_orig} original, {n_collab} collaborative) organized across {len(domains)} technical domains.</desc>
  <defs>
    <linearGradient id="ra-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D0F13"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <linearGradient id="ra-rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD}"/>
      <stop offset="100%" stop-color="rgba(231,201,155,0.08)"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="url(#ra-bg)" stroke="{BORDER}" stroke-width="1"/>
  <text x="{pad_x}" y="42" fill="{GOLD}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600" letter-spacing="2.4">RESEARCH &amp; ENGINEERING ATLAS</text>
  <text x="{pad_x}" y="72" fill="{INK}" font-family="Georgia, 'Times New Roman', serif" font-size="29" font-weight="400">{total} public project repositories across {len(domains)} domains</text>
  <text x="{width - pad_x}" y="58" text-anchor="end" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11">{n_orig} ORIGINAL &#160;·&#160; {n_collab} COLLAB</text>
  <rect x="{pad_x}" y="90" width="{width - pad_x * 2}" height="1" fill="url(#ra-rule)"/>
{chr(10).join(cards_svg)}
</svg>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8")
    print(f"Generated {OUT.relative_to(ROOT)} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
