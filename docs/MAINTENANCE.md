# Maintenance Guide

## Single Source of Truth
- `data/profile.json` — Bio, education, domain definitions, milestones, pinned recommendations, and broader interests.
- `data/projects.json` — All public project repositories (auto-synced metadata + manually curated descriptions, metrics, limitations, and links).
- `data/activity.json` — Real GitHub GraphQL contribution calendar and summary telemetry.

## Regenerating Locally
```bash
python scripts/generate_assets.py
python scripts/generate_readme.py
python tests/validate_repo.py
```

## Automated Sync
`.github/workflows/sync-profile.yml` runs weekly (Monday 04:00 UTC) and on manual `workflow_dispatch`. It:
1. Pulls updated repository metadata and public GraphQL contribution history.
2. Preserves manually curated descriptions, research classifications, and scientific limitations.
3. Regenerates `assets/animations/hero-spectral.svg`, `assets/generated/*.svg`, and `README.md`.
4. Runs `tests/validate_repo.py`.
5. Commits only if tracked files actually changed.
