#!/usr/bin/env python3
"""Fetch fresh GitHub numbers and save them to profile_data.json.

Used by .github/workflows/refresh-profile.yml, which runs this and
generate_assets.py on a schedule and commits any changed SVGs.

If a service is down, the previous value in profile_data.json is kept.
"""

from pathlib import Path
import html
import json
import os
import re
import urllib.request
from datetime import datetime

HERE = Path(__file__).resolve().parent
OUT = HERE / "profile_data.json"
USER = "iamnotmamad"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(url, accept="application/vnd.github+json"):
    headers = {"User-Agent": "profile-refresh", "Accept": accept}
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {TOKEN}"
    return urllib.request.urlopen(
        urllib.request.Request(url, headers=headers), timeout=25
    ).read().decode("utf-8", "replace")


def attempt(label, fn, fallback=None):
    try:
        return fn()
    except Exception as exc:
        print(f"  ! {label}: {exc} (keeping previous value)")
        return fallback


data = json.loads(OUT.read_text()) if OUT.exists() else {}

# --- REST API ----------------------------------------------------------------
user = attempt("user", lambda: json.loads(get(f"https://api.github.com/users/{USER}")))
if user:
    data.update({
        "login": user["login"],
        "bio": user.get("bio") or "",
        "company": user.get("company") or "",
        "location": user.get("location") or "",
        "joined": datetime.strptime(user["created_at"], "%Y-%m-%dT%H:%M:%SZ").strftime("%b %Y"),
        "followers": user["followers"],
    })

repos = attempt("repos", lambda: json.loads(
    get(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=updated")))
if repos is not None:
    data["repos"] = len(repos)

    # aggregate languages over non-fork repos
    totals = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        langs = attempt(f"languages:{repo['name']}", lambda r=repo: json.loads(
            get(f"https://api.github.com/repos/{USER}/{r['name']}/languages")))
        if langs:
            for lang, size in langs.items():
                totals[lang] = totals.get(lang, 0) + size
    if totals:
        palette = {
            "Kotlin": "#00F0FF", "HTML": "#FF2BD6", "Python": "#39FF14",
            "JavaScript": "#B14AFF", "Shell": "#FF7B3D", "CSS": "#8E9CC4",
        }
        total = sum(totals.values()) or 1
        data["languages"] = [
            [lang, round(size / total * 100, 1), palette.get(lang, "#8E9CC4")]
            for lang, size in sorted(totals.items(), key=lambda kv: -kv[1])[:4]
        ]

    data["projects"] = {
        "simorgh": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "simorgh"), 0)),
        "persian-prompts": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "Persian-ai-s-system-promt"), 0)),
        "ultra-cipher": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "ultra_Cipher_studio"), 0)),
        "begard": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "begard-search-engine"), 0)),
        "lfs-fa": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "lfs-fa"), 0)),
        "keepmount": "★ " + str(next(
            (r["stargazers_count"] for r in repos if r["name"] == "keepmount"), 0)),
    }

# --- live stat widgets -------------------------------------------------------
def parse_stats():
    svg = get("https://github-readme-stats.vercel.app/api?username="
              f"{USER}&show_icons=true&count_private=true", accept="text/html")
    svg = re.sub(r"<style.*?</style>", " ", svg, flags=re.S)
    flat = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", svg)).split())
    out = {}
    for key, pattern in {
        "rank": r"Rank:\s*([A-Za-z0-9+]+)",
        "stars": r"Total Stars Earned:\s*(\d+)",
        "commits_year": r"Total Commits \(last year\)\s*:\s*(\d+)",
    }.items():
        m = re.search(pattern, flat)
        if m:
            out[key] = m.group(1)
    return out or None


for key, value in (attempt("github-readme-stats", parse_stats) or {}).items():
    data[key] = value


def parse_streak():
    svg = get(f"https://streak-stats.demolab.com/?user={USER}", accept="text/html")
    parts = [html.unescape(re.sub(r"<[^>]+>", "", e)).strip()
             for e in re.findall(r"<text[^>]*>(.*?)</text>", svg, re.S)]
    numbers = [int(p) for p in parts if p.isdigit()]
    if len(numbers) >= 3:
        return numbers[:3]
    return None


streak = attempt("streak-stats", parse_streak)
if streak:
    data["contributions"], data["current_streak"], data["streak_longest"] = streak

OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("Wrote", OUT, "with", len(data), "fields")
for key in ("followers", "repos", "stars", "commits_year", "contributions", "rank"):
    print(f"  {key}: {data.get(key)}")
