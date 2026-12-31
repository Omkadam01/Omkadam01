"""Safely synchronize public GitHub metadata into data/*.json while preserving curated fields."""
import json
import os
import pathlib
import urllib.request
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OWNER = os.environ.get("PROFILE_OWNER", "Omkadam01")
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api_get(url: str):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "Omkadam01-Profile-Sync",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_graphql(query: str, variables: dict):
    body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Content-Type": "application/json",
        "User-Agent": "Omkadam01-Profile-Sync",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sync_repos():
    catalog_path = DATA / "projects.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    existing = {p["repoName"]: p for p in catalog["projects"]}

    all_repos = []
    page = 1
    while True:
        batch = api_get(f"https://api.github.com/users/{OWNER}/repos?type=public&per_page=100&page={page}")
        if not batch:
            break
        all_repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    project_repos = [r for r in all_repos if r["name"] != OWNER]
    updated = []
    for r in project_repos:
        name = r["name"]
        cur = existing.get(name, {})
        updated.append({
            "id": name,
            "name": cur.get("name", name),
            "repoName": name,
            "url": f"https://github.com/{OWNER}/{name}",
            "domain": cur.get("domain", "applied-ml"),
            "secondaryDomains": cur.get("secondaryDomains", []),
            "tier": cur.get("tier", "catalog"),
            "type": cur.get("type", "Repository"),
            "description": cur.get("description") or r.get("description") or "Public repository.",
            "highlights": cur.get("highlights", []),
            "limitation": cur.get("limitation", ""),
            "language": r.get("language") or cur.get("language") or "Research / Multi-file",
            "tech": cur.get("tech", [r["language"]] if r.get("language") else ["Research"]),
            "stars": r.get("stargazers_count", 0),
            "forks": r.get("forks_count", 0),
            "isFork": bool(r.get("fork", False)),
            "pushedAt": (r.get("pushed_at") or "")[:10],
            "createdAt": (r.get("created_at") or "")[:10],
            "liveUrl": cur.get("liveUrl") or (r.get("homepage") or None),
            "videoUrl": cur.get("videoUrl"),
            "reportUrl": cur.get("reportUrl"),
            "release": cur.get("release"),
            "imageUrl": cur.get("imageUrl"),
            "readmeImageUrl": cur.get("readmeImageUrl"),
            "logoUrl": cur.get("logoUrl"),
            "logoDarkBg": cur.get("logoDarkBg"),
            "posterUrl": cur.get("posterUrl"),
            "previewVideoUrl": cur.get("previewVideoUrl"),
            "captionsUrl": cur.get("captionsUrl"),
            "specialization": cur.get("specialization"),
            "version": cur.get("version"),
            "factualNote": cur.get("factualNote"),
            "slug": cur.get("slug"),
            "accent": cur.get("accent"),
            "caseStudyUrl": cur.get("caseStudyUrl"),
            "metricBadge": cur.get("metricBadge"),
            "related": cur.get("related", []),
        })

    tier_order = {"flagship": 0, "featured": 1, "catalog": 2}
    updated.sort(key=lambda p: (tier_order.get(p["tier"], 3), -int(p["pushedAt"].replace("-", "") or "0")))

    new_catalog = {
        "schemaVersion": "3.0.0",
        "owner": OWNER,
        "flagshipOrder": catalog.get("flagshipOrder", []),
        "totalPublicReposIncludingProfile": len(all_repos),
        "totalProjectRepos": len(updated),
        "originalRepos": sum(1 for p in updated if not p["isFork"]),
        "collaborativeForkRepos": sum(1 for p in updated if p["isFork"]),
        "domainCounts": dict(Counter(p["domain"] for p in updated)),
        "languageCounts": dict(Counter(r.get("language") or "Docs / Multi" for r in project_repos).most_common()),
        "projects": updated,
    }
    catalog_path.write_text(json.dumps(new_catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return new_catalog


def sync_activity(catalog: dict):
    if not TOKEN:
        print("Skipping GraphQL contribution sync (no GITHUB_TOKEN).")
        return
    q = """query($login:String!){
      user(login:$login){
        followers{totalCount}
        following{totalCount}
        contributionsCollection{
          contributionCalendar{
            totalContributions
            weeks{ contributionDays{ date contributionCount } }
          }
        }
      }
    }"""
    res = api_graphql(q, {"login": OWNER})
    u = res["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = []
    monthly = Counter()
    for week in cal["weeks"]:
        for day in week["contributionDays"]:
            d, c = day["date"], int(day["contributionCount"])
            days.append({"date": d, "count": c})
            monthly[d[:7]] += c
    active_days = sum(1 for d in days if d["count"] > 0)
    peak_day = max(days, key=lambda d: d["count"]) if days else {"date": "", "count": 0}
    total_stars = sum(p["stars"] for p in catalog["projects"])

    activity = {
        "totalContributions": cal["totalContributions"],
        "activeDays": active_days,
        "totalDaysTracked": len(days),
        "peakDay": peak_day,
        "totalStars": total_stars,
        "monthly": [{"month": m, "count": monthly[m]} for m in sorted(monthly.keys())],
        "days": days,
        "source": "GitHub GraphQL contributionCalendar (publicly synced)",
        "followers": u["followers"]["totalCount"],
        "following": u["following"]["totalCount"],
    }
    (DATA / "activity.json").write_text(json.dumps(activity, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    cat = sync_repos()
    sync_activity(cat)
    print(f"Synced {cat['totalProjectRepos']} public project repositories for {OWNER}.")
