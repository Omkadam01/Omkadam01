"""Generate bespoke, data-driven, zero-JS animated SVG assets from data/*.json."""
import html
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

BG = "#080E19"
SURFACE = "#0D1628"
BORDER = "#1F314D"
CYAN = "#00D9FF"
VIOLET = "#7955F5"
LIME = "#D9FF83"
ICE = "#EDF4FF"
MUTED = "#8FA3BF"
TEAL = "#45E6C4"


def esc(val: object) -> str:
    return html.escape(str(val), quote=True)


def make_monogram() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="Om Kadam optical monogram">
  <defs>
    <linearGradient id="ok-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D1628"/>
      <stop offset="100%" stop-color="#060B14"/>
    </linearGradient>
    <linearGradient id="ok-spec" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="52%" stop-color="{VIOLET}"/>
      <stop offset="100%" stop-color="{LIME}"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="112" height="112" rx="26" fill="url(#ok-bg)" stroke="url(#ok-spec)" stroke-width="2.5"/>
  <circle cx="48" cy="60" r="22" fill="none" stroke="{ICE}" stroke-width="5.5"/>
  <path d="M76 36v48M96 36L76 60l20 24" fill="none" stroke="url(#ok-spec)" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="48" cy="60" r="4" fill="{CYAN}"/>
  <path d="M18 60h10" stroke="{ICE}" stroke-width="2" stroke-linecap="round" opacity="0.65"/>
  <path d="M98 46l12-6M98 60l14 0M98 74l12 6" stroke="url(#ok-spec)" stroke-width="1.6" stroke-linecap="round" opacity="0.7"/>
</svg>
"""


def make_hero(profile: dict, catalog: dict) -> str:
    n_repos = catalog["totalProjectRepos"]
    n_domains = len(profile["domains"])

    # Spectral dispersion rays emanating from prism exit point (806, 178)
    ray_specs = [
        (0, 74, CYAN, 2.0, 0.90, 0.0),
        (1, 108, "#29C4FF", 1.5, 0.72, -0.8),
        (2, 144, "#5E98FF", 1.3, 0.60, -1.6),
        (3, 178, VIOLET, 1.9, 0.85, -2.4),
        (4, 212, "#8F78FF", 1.3, 0.58, -3.2),
        (5, 248, TEAL, 1.5, 0.74, -4.0),
        (6, 282, LIME, 1.9, 0.88, -4.8),
    ]

    rays_svg = []
    pulses_svg = []
    for idx, y_end, color, width, alpha, delay in ray_specs:
        d = f"M 804 178 Q 970 {178 + (y_end - 178) * 0.42:.1f}, 1280 {y_end}"
        rays_svg.append(
            f'    <path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{alpha}"/>'
        )
        pulses_svg.append(
            f'    <path class="motion" d="{d}" pathLength="1000" fill="none" stroke="{ICE}" '
            f'stroke-width="{width + 0.6:.1f}" stroke-linecap="round" stroke-dasharray="48 952" opacity="0.75">'
            f'<animate attributeName="stroke-dashoffset" from="48" to="-952" dur="{4.8 + idx * 0.45:.2f}s" '
            f'begin="{delay}s" repeatCount="indefinite"/></path>'
        )

    # Subtle tilted hyperspectral slice planes on the right
    planes = [
        ("940,86 1018,62 1018,292 940,316", CYAN, 0.14),
        ("1036,78 1114,54 1114,284 1036,308", VIOLET, 0.16),
        ("1132,90 1210,66 1210,296 1132,320", LIME, 0.12),
    ]
    planes_svg = []
    for pts, color, fill_op in planes:
        planes_svg.append(
            f'    <polygon points="{pts}" fill="{color}" fill-opacity="{fill_op}" stroke="{color}" '
            f'stroke-opacity="0.58" stroke-width="1.2"/>'
        )
    # Fine grid lines inside planes to suggest datacube slicing
    plane_lines = []
    for x0, y0 in [(940, 86), (1036, 78), (1132, 90)]:
        for step in (46, 92, 138, 184):
            plane_lines.append(
                f'    <line x1="{x0}" y1="{y0 + step}" x2="{x0 + 78}" y2="{y0 - 24 + step}" '
                f'stroke="{ICE}" stroke-opacity="0.14" stroke-width="0.7"/>'
            )

    # Concentric optical interference arcs around the prism
    arcs = []
    for r, op in [(112, 0.12), (162, 0.08), (218, 0.06)]:
        arcs.append(
            f'    <circle cx="775" cy="182" r="{r}" fill="none" stroke="{CYAN}" stroke-opacity="{op}" '
            f'stroke-width="1" stroke-dasharray="3 8"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 360" width="100%" role="img" aria-labelledby="hero-title hero-desc">
  <title id="hero-title">Om Kadam — Beyond the Visible</title>
  <desc id="hero-desc">Minimal optical obsidian banner showing an equilateral prism dispersing an incident white beam into spectral cyan, violet, and soft lime wavelengths across three hyperspectral planes. {n_repos} public projects across {n_domains} research domains.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#050912"/>
      <stop offset="55%" stop-color="{BG}"/>
      <stop offset="100%" stop-color="#0E1730"/>
    </linearGradient>
    <radialGradient id="prism-glow" cx="62%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.30"/>
      <stop offset="48%" stop-color="{CYAN}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="beam-in" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ICE}" stop-opacity="0"/>
      <stop offset="55%" stop-color="{ICE}" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="{ICE}" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="spec-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="50%" stop-color="{VIOLET}"/>
      <stop offset="100%" stop-color="{LIME}"/>
    </linearGradient>
    <linearGradient id="prism-glass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{ICE}" stop-opacity="0.22"/>
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0.20"/>
    </linearGradient>
    <pattern id="micro-grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M36 0H0V36" fill="none" stroke="{ICE}" stroke-opacity="0.032" stroke-width="1"/>
    </pattern>
    <clipPath id="frame"><rect width="1280" height="360" rx="18"/></clipPath>
    <style>
      @keyframes breath {{ 0%,100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
      .prism-core {{ animation: breath 5.2s ease-in-out infinite; }}
      @media (prefers-reduced-motion: reduce) {{
        .motion {{ display: none; }}
        .prism-core {{ animation: none; opacity: 0.9; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="1280" height="360" fill="url(#bg)"/>
    <rect width="1280" height="360" fill="url(#micro-grid)"/>
    <rect width="1280" height="360" fill="url(#prism-glow)"/>

    <!-- Subtle optical arcs -->
{chr(10).join(arcs)}

    <!-- Hyperspectral slice planes -->
{chr(10).join(planes_svg)}
{chr(10).join(plane_lines)}

    <!-- Dispersed spectral rays -->
{chr(10).join(rays_svg)}
{chr(10).join(pulses_svg)}

    <!-- Incident white light beam -->
    <line x1="520" y1="186" x2="736" y2="186" stroke="url(#beam-in)" stroke-width="3.2" stroke-linecap="round"/>
    <line x1="520" y1="186" x2="736" y2="186" stroke="{ICE}" stroke-width="1.1" opacity="0.9"/>

    <!-- Equilateral optical prism -->
    <g class="prism-core">
      <polygon points="775,92 848,242 702,242" fill="url(#prism-glass)" stroke="{ICE}" stroke-opacity="0.72" stroke-width="1.8" stroke-linejoin="round"/>
      <line x1="775" y1="92" x2="758" y2="242" stroke="{CYAN}" stroke-opacity="0.28" stroke-width="1"/>
      <line x1="736" y1="186" x2="804" y2="178" stroke="{ICE}" stroke-opacity="0.9" stroke-width="2.6"/>
      <circle cx="736" cy="186" r="3.4" fill="{ICE}"/>
      <circle cx="804" cy="178" r="3.8" fill="{CYAN}"/>
    </g>

    <!-- Editorial left composition -->
    <g transform="translate(64, 58)">
      <!-- Compact OK monogram -->
      <rect x="0" y="0" width="46" height="46" rx="11" fill="#0D1628" stroke="url(#spec-line)" stroke-width="1.6"/>
      <circle cx="18" cy="23" r="8.5" fill="none" stroke="{ICE}" stroke-width="2.4"/>
      <path d="M29 14v18M37 14l-8 9 8 9" fill="none" stroke="url(#spec-line)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="18" cy="23" r="1.8" fill="{CYAN}"/>

      <!-- Eyebrow -->
      <text x="60" y="21" fill="{CYAN}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="600" letter-spacing="2.4">RESEARCH OBSERVATORY · 01</text>
      <text x="60" y="39" fill="{MUTED}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="12.5" letter-spacing="0.4">Sanjivani University · SMART Lab · Kopargaon, India</text>

      <!-- Display name -->
      <text x="0" y="138" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" font-size="68" font-weight="800" letter-spacing="-2.6">Om Kadam</text>

      <!-- Spectral rule -->
      <rect x="0" y="156" width="224" height="3" rx="1.5" fill="url(#spec-line)"/>

      <!-- Tagline -->
      <text x="0" y="192" fill="{LIME}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="16" font-weight="600" letter-spacing="3.2">BEYOND THE VISIBLE</text>

      <!-- Concise subtitle -->
      <text x="0" y="222" fill="#C4D4EA" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="15.5">Emerging AI Researcher &amp; Engineer · Vision · Hyperspectral · MLOps</text>

      <!-- Grounded readout pills -->
      <g transform="translate(0, 246)" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" fill="{ICE}">
        <rect x="0" y="0" width="136" height="24" rx="12" fill="#0F1C32" stroke="{BORDER}"/>
        <circle cx="14" cy="12" r="3.2" fill="{CYAN}"/>
        <text x="25" y="16">{n_repos} PROJECT REPOS</text>

        <rect x="148" y="0" width="108" height="24" rx="12" fill="#0F1C32" stroke="{BORDER}"/>
        <circle cx="162" cy="12" r="3.2" fill="{VIOLET}"/>
        <text x="173" y="16">{n_domains} DOMAINS</text>

        <rect x="268" y="0" width="194" height="24" rx="12" fill="#0F1C32" stroke="{BORDER}"/>
        <circle cx="282" cy="12" r="3.2" fill="{LIME}"/>
        <text x="293" y="16">1ST · IITB PHYSICAL AI</text>
      </g>
    </g>

    <!-- Frame border -->
    <rect x="1" y="1" width="1278" height="358" rx="17" fill="none" stroke="{BORDER}" stroke-width="1.2"/>
  </g>
</svg>
"""


def make_research_atlas(profile: dict, catalog: dict) -> str:
    domains = profile["domains"]
    counts = catalog["domainCounts"]
    max_nodes = max(counts.values()) if counts else 1
    row_h = 46
    top = 92
    height = top + len(domains) * row_h + 36
    width = 1040

    rows = []
    for i, d in enumerate(domains):
        y = top + i * row_h
        c = counts.get(d["id"], 0)
        color = d["color"]
        label = esc(d["name"])
        # Discrete optical nodes representing real repositories (NO percentage bars)
        track_x = 410
        step = 56
        nodes = []
        for slot in range(max_nodes):
            cx = track_x + slot * step
            if slot < c:
                nodes.append(
                    f'    <circle cx="{cx}" cy="{y}" r="8" fill="{color}"/>'
                    f'<circle class="pulse" cx="{cx}" cy="{y}" r="8" fill="none" stroke="{color}" stroke-width="1.4" opacity="0">'
                    f'<animate attributeName="r" values="8;17;17" keyTimes="0;0.24;1" begin="{(i * 0.22 + slot * 0.10):.2f}s" dur="4.6s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0.72;0;0" keyTimes="0;0.24;1" begin="{(i * 0.22 + slot * 0.10):.2f}s" dur="4.6s" repeatCount="indefinite"/>'
                    f'</circle>'
                )
            else:
                nodes.append(
                    f'    <circle cx="{cx}" cy="{y}" r="4" fill="#132138" stroke="#283C5C" stroke-width="1"/>'
                )

        # Representative repos inline caption
        sample_repos = [
            p["name"] for p in catalog["projects"] if p["domain"] == d["id"]
        ][:2]
        sample_txt = esc(" · ".join(sample_repos))
        rows.append(
            f"""  <g>
    <text x="42" y="{y + 5}" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="16" font-weight="600">{label}</text>
    <line x1="{track_x}" y1="{y}" x2="{track_x + (max_nodes - 1) * step}" y2="{y}" stroke="#223554" stroke-width="1.2"/>
{chr(10).join(nodes)}
    <text x="752" y="{y + 4}" fill="{MUTED}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="12.5">{sample_txt}</text>
    <text x="996" y="{y + 6}" text-anchor="end" fill="{color}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="18" font-weight="700">{c}</text>
  </g>"""
        )

    total = catalog["totalProjectRepos"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" aria-labelledby="atlas-t atlas-d">
  <title id="atlas-t">Research Capability Atlas — {total} repositories across {len(domains)} domains</title>
  <desc id="atlas-d">Discrete node map showing actual repository counts across Om Kadam's seven research and engineering domains without arbitrary percentage ratings.</desc>
  <defs>
    <linearGradient id="atlas-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{SURFACE}"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <style>@media (prefers-reduced-motion: reduce) {{ .pulse {{ display: none; }} }}</style>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#atlas-bg)" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="42" y="42" fill="{CYAN}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="2.2">RESEARCH CAPABILITY ATLAS</text>
  <text x="42" y="64" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="20" font-weight="700">{total} public project repositories mapped by domain</text>
  <text x="996" y="54" text-anchor="end" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5">1 NODE = 1 PUBLIC REPO</text>
  <line x1="42" y1="74" x2="{width - 42}" y2="74" stroke="{BORDER}" stroke-width="1"/>
{chr(10).join(rows)}
</svg>
"""


def make_contribution_spectrum(activity: dict, catalog: dict) -> str:
    width, height = 1040, 270
    monthly = activity["monthly"][-12:]
    max_m = max((m["count"] for m in monthly), default=1) or 1
    chart_x, chart_y, chart_w, chart_h = 46, 118, 636, 108
    slot_w = chart_w / max(len(monthly), 1)

    bars = []
    poly_pts = []
    for i, m in enumerate(monthly):
        val = m["count"]
        bh = max(3, (val / max_m) * (chart_h - 14)) if val > 0 else 2
        bx = chart_x + i * slot_w + slot_w * 0.18
        bw = slot_w * 0.64
        by = chart_y + chart_h - bh
        color = CYAN if i % 3 == 0 else (VIOLET if i % 3 == 1 else LIME)
        opacity = "0.92" if val > 0 else "0.24"
        bars.append(
            f'    <rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{color}" fill-opacity="{opacity}"/>'
        )
        cx = bx + bw / 2
        poly_pts.append(f"{cx:.1f},{by:.1f}")
        lbl = m["month"][5:] + "/" + m["month"][2:4]
        bars.append(
            f'    <text x="{cx:.1f}" y="{chart_y + chart_h + 18}" text-anchor="middle" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">{lbl}</text>'
        )
        if val > 0:
            bars.append(
                f'    <text x="{cx:.1f}" y="{by - 6:.1f}" text-anchor="middle" fill="{ICE}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" font-weight="600">{val}</text>'
            )

    waveform = f'    <polyline points="{" ".join(poly_pts)}" fill="none" stroke="{ICE}" stroke-opacity="0.32" stroke-width="1.4"/>'

    stats = [
        ("CONTRIBUTIONS", str(activity["totalContributions"]), CYAN),
        ("PROJECT REPOS", str(catalog["totalProjectRepos"]), VIOLET),
        ("ACTIVE DAYS", str(activity["activeDays"]), LIME),
        ("PUBLIC STARS", str(activity["totalStars"]), TEAL),
    ]
    stat_cards = []
    for idx, (lbl, val, col) in enumerate(stats):
        gx = 720 + (idx % 2) * 146
        gy = 92 + (idx // 2) * 76
        stat_cards.append(
            f"""    <g transform="translate({gx}, {gy})">
      <rect width="134" height="64" rx="12" fill="#0B1322" stroke="{BORDER}"/>
      <rect x="0" y="12" width="3" height="40" rx="1.5" fill="{col}"/>
      <text x="16" y="28" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" letter-spacing="1.2">{lbl}</text>
      <text x="16" y="51" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="24" font-weight="800">{val}</text>
    </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" aria-labelledby="act-t act-d">
  <title id="act-t">GitHub Contribution Spectrum — {activity["totalContributions"]} contributions</title>
  <desc id="act-d">Monthly emission spectrum generated directly from GitHub GraphQL contributionCalendar data for Omkadam01. Total {activity["totalContributions"]} contributions across {activity["activeDays"]} active days.</desc>
  <defs>
    <linearGradient id="act-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{SURFACE}"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#act-bg)" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="46" y="40" fill="{LIME}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="2.2">CONTRIBUTION OBSERVATORY</text>
  <text x="46" y="64" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="19" font-weight="700">12-month public activity spectrum</text>
  <text x="996" y="52" text-anchor="end" fill="{MUTED}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">SYNCED VIA GITHUB GRAPHQL</text>
  <line x1="46" y1="76" x2="{width - 44}" y2="76" stroke="{BORDER}" stroke-width="1"/>
  <line x1="{chart_x}" y1="{chart_y + chart_h}" x2="{chart_x + chart_w}" y2="{chart_y + chart_h}" stroke="{BORDER}" stroke-width="1.2"/>
{waveform}
{chr(10).join(bars)}
{chr(10).join(stat_cards)}
</svg>
"""


def make_achievement_timeline(profile: dict) -> str:
    items = profile["achievements"]
    width, height = 1040, 210
    start_x, end_x = 76, 964
    line_y = 112
    step = (end_x - start_x) / max(len(items) - 1, 1)

    nodes = []
    for i, item in enumerate(items):
        cx = start_x + i * step
        col = item["accent"]
        above = i % 2 == 0
        title_parts = item["title"].split(" — ")
        short_t = title_parts[0] if len(title_parts) > 1 else item["title"]
        if len(short_t) > 22:
            short_t = short_t[:20] + "…"
        sub_t = item["date"] if item["date"] != item["year"] else item["year"]
        cat_t = item["category"].upper()

        ty = line_y - 38 if above else line_y + 34
        sy = line_y - 21 if above else line_y + 50
        conn_y2 = line_y - 14 if above else line_y + 14

        nodes.append(
            f"""  <g>
    <line x1="{cx:.1f}" y1="{line_y}" x2="{cx:.1f}" y2="{conn_y2}" stroke="{col}" stroke-width="1.5" opacity="0.7"/>
    <circle cx="{cx:.1f}" cy="{line_y}" r="8" fill="{BG}" stroke="{col}" stroke-width="2.4"/>
    <circle cx="{cx:.1f}" cy="{line_y}" r="3" fill="{col}"/>
    <text x="{cx:.1f}" y="{ty}" text-anchor="middle" fill="{ICE}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-size="11.5" font-weight="700">{esc(short_t)}</text>
    <text x="{cx:.1f}" y="{sy}" text-anchor="middle" fill="{col}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" letter-spacing="0.8">{esc(cat_t)} · {esc(sub_t)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" aria-labelledby="tl-t tl-d">
  <title id="tl-t">Verified Milestones &amp; Achievements</title>
  <desc id="tl-d">Timeline of Om Kadam's verified hackathon awards, certifications, research presentations, and SMART Lab involvement.</desc>
  <defs>
    <linearGradient id="tl-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{SURFACE}"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <linearGradient id="tl-line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{CYAN}"/>
      <stop offset="50%" stop-color="{VIOLET}"/>
      <stop offset="100%" stop-color="{LIME}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="url(#tl-bg)" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="42" y="36" fill="{VIOLET}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="2.2">VERIFIED MILESTONES</text>
  <line x1="{start_x}" y1="{line_y}" x2="{end_x}" y2="{line_y}" stroke="url(#tl-line)" stroke-width="2" stroke-linecap="round" opacity="0.65"/>
{chr(10).join(nodes)}
</svg>
"""


def main():
    profile = json.loads((DATA / "profile.json").read_text(encoding="utf-8"))
    catalog = json.loads((DATA / "projects.json").read_text(encoding="utf-8"))
    activity = json.loads((DATA / "activity.json").read_text(encoding="utf-8"))

    outputs = {
        ASSETS / "branding" / "ok-monogram.svg": make_monogram(),
        ASSETS / "animations" / "hero-spectral.svg": make_hero(profile, catalog),
        ASSETS / "generated" / "research-atlas.svg": make_research_atlas(profile, catalog),
        ASSETS / "generated" / "contribution-spectrum.svg": make_contribution_spectrum(activity, catalog),
        ASSETS / "generated" / "achievement-timeline.svg": make_achievement_timeline(profile),
    }

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
