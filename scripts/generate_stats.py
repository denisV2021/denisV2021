"""Рисует stats.svg — карточку статистики профиля из GitHub API.

Запуск:  GITHUB_TOKEN=... python scripts/generate_stats.py
Без токена тоже работает (публичные запросы, лимит 60/час).
В GitHub Actions токен передаётся из secrets.GITHUB_TOKEN.
"""

from __future__ import annotations

import json
import os
import urllib.request
from datetime import date
from pathlib import Path

USER = "denisV2021"
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "stats.svg"

BG = "#1a1b26"
BORDER = "#414868"
TEXT = "#c0caf5"
MUTED = "#8b93b0"
ACCENT = "#7dcfff"
COLORS = ["#7aa2f7", "#9ece6a", "#bb9af7", "#f7768e", "#e0af68", "#7dcfff", "#73daca"]


def api(path: str):
    request = urllib.request.Request(f"{API}{path}", headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "denisV2021-stats",
    })
    token = os.getenv("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main() -> None:
    user = api(f"/users/{USER}")
    repos = api(f"/users/{USER}/repos?per_page=100")

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    languages: dict[str, int] = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        for name, size in api(f"/repos/{USER}/{repo['name']}/languages").items():
            languages[name] = languages.get(name, 0) + size

    total_bytes = sum(languages.values()) or 1
    top = sorted(languages.items(), key=lambda kv: -kv[1])

    W, H = 830, 232
    parts: list[str] = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub статистика {USER}">')
    parts.append('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
                 '<stop offset="0" stop-color="#1a1b26"/><stop offset="1" stop-color="#16161e"/></linearGradient></defs>')
    parts.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#bg)" stroke="{BORDER}" stroke-width="1.5"/>')
    parts.append(f'<text x="28" y="34" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="13" font-weight="600" letter-spacing="2" fill="{ACCENT}">GITHUB · {USER.upper()}</text>')

    tiles = [
        ("Репозиториев", user.get("public_repos", len(repos)), "#7aa2f7"),
        ("Звёзд", total_stars, "#e0af68"),
        ("Подписчиков", user.get("followers", 0), "#9ece6a"),
        ("Языков", len(languages), "#bb9af7"),
    ]
    x = 28
    for label, value, color in tiles:
        parts.append(f'<text x="{x}" y="86" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="34" font-weight="700" fill="{color}">{value}</text>')
        parts.append(f'<text x="{x}" y="108" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="12" fill="{MUTED}">{esc(label)}</text>')
        x += 190

    # Языковая полоса
    bar_x, bar_y, bar_w, bar_h = 28, 136, W - 56, 10
    parts.append(f'<text x="{bar_x}" y="128" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{MUTED}">Языки по объёму кода</text>')
    offset = 0.0
    for i, (name, size) in enumerate(top):
        share = size / total_bytes
        w = bar_w * share
        if w < 0.5:
            continue
        color = COLORS[i % len(COLORS)]
        parts.append(f'<rect x="{bar_x + offset:.1f}" y="{bar_y}" width="{max(w - 2, 0.5):.1f}" height="{bar_h}" rx="4" fill="{color}"/>')
        offset += w

    legend_x = 28
    legend_y = 176
    for i, (name, size) in enumerate(top[:5]):
        share = size / total_bytes * 100
        if share < 1:
            continue  # мелочь вроде Linker Script 0% только шумит
        color = COLORS[i % len(COLORS)]
        parts.append(f'<circle cx="{legend_x + 5}" cy="{legend_y - 4}" r="5" fill="{color}"/>')
        text = f"{name} {share:.0f}%"
        parts.append(f'<text x="{legend_x + 16}" y="{legend_y}" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="12" fill="{TEXT}">{esc(text)}</text>')
        legend_x += 16 + int(len(text) * 7.3) + 18

    parts.append(f'<text x="28" y="{H - 12}" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="10" fill="{MUTED}">обновлено {date.today():%d.%m.%Y} · автоматически, GitHub Actions</text>')
    parts.append('</svg>')

    OUT.write_text("\n".join(parts), encoding="utf-8")
    print("OK", OUT, f"{OUT.stat().st_size} байт; языки: {top}")


if __name__ == "__main__":
    main()
