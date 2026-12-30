# Design System — Beyond the Visible

## Concept
**Optical Observatory**: An editorial, scientific-instrument aesthetic pairing disciplined obsidian surfaces with physical light dispersion. Designed to communicate curiosity, precision, and technical maturity without cyberpunk clutter, badge walls, or arbitrary skill ratings.

## Palette
| Token | Hex | Role |
| :--- | :--- | :--- |
| Obsidian | `#080E19` | Primary canvas (optical chamber) |
| Surface | `#0D1628` | Elevated cards and modals |
| Electric Cyan | `#00D9FF` | Computer Vision, Optical Sensing & Active Signals |
| Spectral Violet | `#7955F5` | Hyperspectral Imaging & Deep Learning |
| Soft Lime | `#D9FF83` | Industrial Systems, Applied AI & Grounded Highlights |
| Ice White | `#EDF4FF` | Primary typography |
| Muted Slate | `#8FA3BF` | Secondary metadata and captions |

Light mode maps these to high-contrast alabaster (`#F4F7FB`) and calibrated deep cyan/violet/olive accents.

## Typography
- **Display & Body:** System UI geometric stack (`-apple-system`, `Segoe UI`, `Roboto`, `Helvetica`, `Arial`) for instant load speed and crisp rendering across platforms.
- **Metadata & Telemetry:** System monospace (`ui-monospace`, `SFMono-Regular`, `Menlo`, `Consolas`).

## Motion Principles
- Pure CSS `@keyframes` and SMIL inside GitHub README SVGs (zero JavaScript).
- Subtle Canvas2D breathing and cursor-reactive wavefield on GitHub Pages.
- Full `prefers-reduced-motion: reduce` support across both SVGs and the interactive web app.
