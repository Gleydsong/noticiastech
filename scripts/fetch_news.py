#!/usr/bin/env python3
"""
Coletor diário de notícias de tecnologia.
Busca as 10 principais manchetes em 4 temas:
  - Tecnologia (geral)
  - Programação
  - JavaScript
  - Node.js

Estrutura de saída:
  <tema>/AAAA-MM-DD/01.md, 02.md, ..., 10.md
  <tema>/AAAA-MM-DD/README.md (índice do dia)
  <tema>/README.md (índice geral atualizado)
  README.md (índice raiz com links para todos os temas)
"""
import os
import re
import sys
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

import feedparser
import requests
from bs4 import BeautifulSoup

# Força horário de Lisboa para nomear a pasta
try:
    from zoneinfo import ZoneInfo
    LISBON = ZoneInfo("Europe/Lisbon")
except ImportError:
    LISBON = timezone.utc

REPO_ROOT = Path(__file__).resolve().parent.parent
TODAY = datetime.now(LISBON).strftime("%Y-%m-%d")
USER_AGENT = "noticiastech-bot/1.0 (+https://github.com/Gleydsong/noticiastech)"

# Top-10 por tema via RSS (fontes gratuitas, sem chave de API)
SOURCES = {
    "tecnologia": [
        ("Hacker News — front page", "https://hnrss.org/frontpage"),
        ("The Verge", "https://www.theverge.com/rss/index.xml"),
        ("Ars Technica", "https://feeds.arstechnica.com/arstechnica/index"),
        ("Wired", "https://www.wired.com/feed/rss"),
        ("TechCrunch", "https://techcrunch.com/feed/"),
    ],
    "programacao": [
        ("Hacker News — best", "https://hnrss.org/best"),
        ("Dev.to — top", "https://dev.to/feed"),
        ("Lobsters", "https://lobste.rs/rss"),
        ("GitHub Blog — engineering", "https://github.blog/engineering/feed/"),
    ],
    "javascript": [
        ("JavaScript Weekly", "https://javascriptweekly.com/rss"),
        ("Echo JS", "https://echojs.com/rss.xml"),
        ("Hacker News — javascript", "https://hnrss.org/newest?q=javascript+OR+js"),
    ],
    "nodejs": [
        ("Node.js Blog", "https://nodejs.org/en/feed/blog.xml"),
        ("Hacker News — node.js", "https://hnrss.org/newest?q=nodejs+OR+%22node.js%22"),
        ("This Week in Node", "https://thisweekinnode.com/rss"),
    ],
}

KEYWORDS = {
    "tecnologia": [
        "tech", "technology", "ai", "software", "startup", "google", "apple",
        "microsoft", "openai", "chip", "robot", "space", "cyber", "data",
        "cloud", "quantum",
    ],
    "programacao": [
        "programming", "code", "developer", "github", "rust", "python", "go ",
        "developer", "engineering", "open source", "compiler", "debug",
        "api", "database",
    ],
    "javascript": [
        "javascript", "js", "ecmascript", "typescript", "react", "vue",
        "angular", "svelte", "deno", "bun", "npm", "frontend", "es6",
    ],
    "nodejs": [
        "node", "nodejs", "node.js", "npm", "express", "fastify", "nestjs",
    ],
}

MAX_PER_THEME = 10


def fetch_feed(url: str) -> list:
    """Busca um RSS e devolve entries com title, link, summary, published."""
    try:
        r = requests.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=15,
        )
        r.raise_for_status()
    except Exception as e:
        print(f"  [warn] {url}: {e}", file=sys.stderr)
        return []
    feed = feedparser.parse(r.content)
    out = []
    for e in feed.entries[:25]:
        title = getattr(e, "title", "").strip()
        link = getattr(e, "link", "").strip()
        summary = getattr(e, "summary", "") or getattr(e, "description", "")
        if not title or not link:
            continue
        # limpa HTML do summary
        summary = BeautifulSoup(summary, "html.parser").get_text(" ", strip=True)
        summary = re.sub(r"\s+", " ", summary)[:400]
        out.append({
            "title": title,
            "link": link,
            "summary": summary,
        })
    return out


def relevance_score(item: dict, theme: str) -> int:
    """Pontua o item pela presença de keywords do tema."""
    text = (item["title"] + " " + item["summary"]).lower()
    return sum(1 for kw in KEYWORDS[theme] if kw in text)


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower())[:60].strip("-")
    return s or "item"


def collect_theme(theme: str) -> list:
    """Coleta, deduplica e ranqueia itens para um tema."""
    print(f"==> {theme}")
    seen = {}  # link -> item com score
    for source_name, url in SOURCES[theme]:
        print(f"  - {source_name}")
        for item in fetch_feed(url):
            link = item["link"]
            if link in seen:
                seen[link]["score"] += 1
                continue
            score = relevance_score(item, theme) + 1
            seen[link] = {**item, "source": source_name, "score": score}
    ranked = sorted(seen.values(), key=lambda x: x["score"], reverse=True)
    return ranked[:MAX_PER_THEME]


def write_theme(theme: str, items: list) -> None:
    day_dir = REPO_ROOT / theme / TODAY
    day_dir.mkdir(parents=True, exist_ok=True)

    # Se já tem índice do dia, não duplica (idempotente)
    if (day_dir / "README.md").exists():
        print(f"  [skip] {day_dir} já tem README.md — pasta do dia preenchida.")
        return

    for i, item in enumerate(items, 1):
        slug = slugify(item["title"])
        file_path = day_dir / f"{i:02d}-{slug}.md"
        if file_path.exists():
            continue
        content = (
            f"# {i:02d}. {item['title']}\n\n"
            f"- **Fonte:** {item['source']}\n"
            f"- **Link:** {item['link']}\n\n"
            f"{item['summary']}\n\n"
            f"---\n"
            f"*Coletado em {datetime.now(LISBON).strftime('%Y-%m-%d %H:%M')} (Europe/Lisbon) "
            f"— score: {item['score']}*\n"
        )
        file_path.write_text(content, encoding="utf-8")

    # índice do dia
    index_lines = [
        f"# {theme.title()} — {TODAY}\n",
        f"Top {len(items)} notícias de **{theme}** em {TODAY}.\n",
        "",
    ]
    for i, item in enumerate(items, 1):
        slug = slugify(item["title"])
        index_lines.append(
            f"{i:02d}. [{item['title']}]({i:02d}-{slug}.md) — *{item['source']}*"
        )
    index_lines.append("")
    (day_dir / "README.md").write_text("\n".join(index_lines), encoding="utf-8")

    # índice geral do tema (atualizado)
    theme_readme = REPO_ROOT / theme / "README.md"
    if theme_readme.exists():
        existing = theme_readme.read_text(encoding="utf-8")
    else:
        existing = f"# {theme.title()}\n\nNotícias diárias ranqueadas de {theme}.\n"
    new_section = f"\n## {TODAY}\n\n[Ver {len(items)} notícias de hoje](./{TODAY}/README.md)\n"
    if TODAY not in existing:
        theme_readme.write_text(existing + new_section, encoding="utf-8")


def write_root_index(all_themes: dict) -> None:
    readme = REPO_ROOT / "README.md"
    lines = [
        "# 📰 noticiastech\n",
        "Digest diário automático de notícias de **tecnologia**, **programação**, **JavaScript** e **Node.js**.\n",
        f"Atualizado em **{TODAY}** (Europe/Lisbon) via GitHub Actions.\n",
        "",
        "## Temas\n",
    ]
    for theme, items in all_themes.items():
        lines.append(f"### [{theme.title()}](./{theme}/README.md)")
        lines.append("")
        if not items:
            lines.append("_Sem itens hoje._\n")
            continue
        lines.append(f"**Hoje ({TODAY}) — Top {len(items)}:**\n")
        for i, item in enumerate(items, 1):
            slug = slugify(item["title"])
            lines.append(f"{i:02d}. [{item['title']}](./{theme}/{TODAY}/{i:02d}-{slug}.md)")
        lines.append("")
    lines.append(
        "---\n"
        "_Gerado por `scripts/fetch_news.py` rodando em GitHub Actions (8h Europe/Lisbon)._\n"
    )
    readme.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    print(f"[noticiastech] {TODAY} ({datetime.now(LISBON).tzinfo})")
    all_themes = {}
    for theme in SOURCES:
        items = collect_theme(theme)
        all_themes[theme] = items
        write_theme(theme, items)
        print(f"  {theme}: {len(items)} itens")
    write_root_index(all_themes)
    print("[ok] done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
