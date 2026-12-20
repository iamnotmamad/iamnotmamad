# Cyberpunk GitHub profile — setup & upkeep

Dark-native neon profile. **Numbers are not frozen:** live stats refresh on every profile view via external badge services, and the custom SVG artwork refreshes automatically once a day via a GitHub Action.

```
github-profile/
├── README.md                       ← profile page (live widgets + static art)
├── fetch_data.py                   ← pulls fresh numbers into profile_data.json
├── generate_assets.py              ← rebuilds all neon artwork from the data
├── profile_data.json               ← latest fetched snapshot (auto-generated)
├── .github/workflows/
│   └── refresh-profile.yml         ← daily 06:17 UTC + manual trigger
└── assets/
    ├── avatar.png
    ├── hero.svg, stats.svg, languages.svg, now.svg
    ├── heading-*.svg, project-*.svg, button-*.svg
    └── divider.svg, footer.svg
```

## 1. Publish

GitHub displays a README on your profile when it lives in a **public repo named exactly after your username**. Everything in this folder should sit in `iamnotmamad/iamnotmamad`.

```bash
git clone https://github.com/iamnotmamad/iamnotmamad.git
cd iamnotmamad
cp -r /home/iamnotmamad/github-profile/. .
git add . && git commit -m "Live stats + daily refresh" && git push
```

## 2. Which numbers are truly live

These are requested fresh from a service each time someone loads your profile — no action needed:

- **Followers / repos / total stars** → `img.shields.io/github/...` badges under the hero
- **Rank, stars, commits, issues, PRs** → `github-readme-stats.vercel.app` cards
- **Current / longest streak, total contributions** → `streak-stats.demolab.com` card
- **Top languages** → `github-readme-stats.vercel.app/api/top-langs`
- **Per-project star labels inside the SVG cards** → NOT live per view (see below)

## 3. Which numbers refresh on a schedule

A GitHub profile can't run JavaScript or fetch data at view time, so anything drawn **inside** an SVG (the hero stat tiles, project star labels, now card) is frozen until the file is regenerated.

The workflow `.github/workflows/refresh-profile.yml` handles that for you:

- runs daily at **06:17 UTC** and can be triggered manually from the Actions tab;
- runs `fetch_data.py` (GitHub REST API + live stat widgets) → writes `profile_data.json`;
- runs `generate_assets.py` → rebuilds all 21 SVGs with the fresh numbers;
- commits the changes automatically if anything changed.

The token used is the built-in `GITHUB_TOKEN`; no personal secret is stored. Override the schedule by editing the `cron` line in the workflow.

## 4. Run it manually

```bash
python3 fetch_data.py      # refresh profile_data.json
python3 generate_assets.py # regenerate assets/*.svg
```

`generate_assets.py` falls back to its built-in snapshot when `profile_data.json` is absent, so it always works.

To refresh the avatar:

```bash
curl -sL "https://avatars.githubusercontent.com/u/200082115?s=240&v=4" -o assets/avatar.png
python3 generate_assets.py
```

## 5. Design notes

Neon palette: cyan `#00F0FF`, magenta `#FF2BD6`, green `#39FF14`, violet `#B14AFF`, orange `#FF7B3D`, near-black `#07060F`. The live widget cards use the same colors via URL parameters.

**Animations are off by default** (`ANIMATE = False` in `generate_assets.py`) for performance. Set it to `True` and rerun if you want motion back.

## 6. Troubleshooting

- **A live card is blank:** the third-party service is down or rate-limiting. It recovers on its own — refresh later.
- **SVG art still shows old numbers:** check the Actions tab for a failed run, or run steps in section 4 manually and push.
- **Workflow not running:** confirm the repo is public and Actions are enabled; scheduled workflows can be paused after 60 days of repo inactivity — push any commit to wake it up.
