# Cyberpunk GitHub profile — setup & upkeep

Dark-native neon profile, built from your **real** GitHub data (snapshot: 2026-12-16). No placeholder people, links, or projects. Every SVG carries its own dark canvas, so it looks the same whether GitHub is in light or dark mode.

```
github-profile/
├── README.md              ← profile page
├── GUIDE.md               ← this file
├── generate_assets.py     ← rebuilds all neon artwork from the data below
└── assets/
    ├── avatar.png         ← your real GitHub avatar (240px)
    ├── hero.svg           ← neon identity card (avatar, grid, synthwave sun, stats)
    ├── stats.svg          ← 6 stat tiles
    ├── languages.svg      ← language bars
    ├── now.svg            ← current activity card
    ├── heading-*.svg      ← 5 section titles
    ├── project-*.svg      ← 6 project cards
    ├── button-*.svg       ← 4 buttons
    ├── divider.svg
    └── footer.svg
```

## 1. Publish

GitHub displays a README on your profile when it lives in a **public repo named exactly after your username**.

```bash
git clone https://github.com/iamnotmamad/iamnotmamad.git
cd iamnotmamad
cp -r /home/iamnotmamad/github-profile/* .
git add . && git commit -m "Cyberpunk profile README" && git push
```

Visit `https://github.com/iamnotmamad`. Keep `assets/` next to `README.md` — the art is referenced by relative path.

## 2. Where the data came from

- `GET /users/iamnotmamad` → name, bio, company, location, join date, followers
- `GET /users/iamnotmamad/repos?per_page=100` → the 8 repositories, descriptions, stars, dates
- `GET /repos/{owner}/{repo}/languages` → Kotlin 47.8%, HTML 43.0%, Python 8.2%, other 1.0%
- `github-readme-stats` + `streak-stats` → rank C+, 28 stars, 60 commits (last year), 68 contributions, longest streak 2 days
- `GET /users/iamnotmamad/events/public` → current work (Simorgh, KeepMount, arman-vpn-client issues)

No email, Twitter/X, LinkedIn, or blog links were invented because none are published on your GitHub profile. The only outbound links are real repo URLs and the two real Simorgh store pages.

## 3. Refresh later

Edit `DATA` / `PROJECTS` in `generate_assets.py`, then:

```bash
python3 generate_assets.py
```

The facts in the `whoami` block in `README.md` are plain text — update those by hand if they change.

To refresh the avatar:

```bash
curl -sL "https://avatars.githubusercontent.com/u/200082115?s=240&v=4" -o assets/avatar.png
python3 generate_assets.py
```

## 4. Design notes

Neon palette: cyan `#00F0FF`, magenta `#FF2BD6`, green `#39FF14`, violet `#B14AFF`, orange `#FF7B3D`, near-black `#07060F`. Panels use dark translucent fills with neon strokes, glow filters, perspective grid, synthwave sun, and scanlines.

**Animations are off by default** (`ANIMATE = False` at the top of `generate_assets.py`) to keep the page fast. Regenerating with that flag produces completely static SVGs — no CSS, no keyframes, no moving scanline or floating particles. Set it to `True` and rerun the generator if you want the motion back.

## 5. Troubleshooting

- **Art doesn't appear:** confirm `assets/` was committed and paths still say `assets/...`.
- **Numbers look stale:** edit the data in `generate_assets.py`, rerun, and update the `whoami` block in `README.md`.
- **Recolor:** change the palette constants at the top of `generate_assets.py` and rerun.
