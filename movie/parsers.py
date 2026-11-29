"""解析层：豆瓣电影 Top250 列表页 -> movie 字典。"""

from __future__ import annotations

from urllib.parse import urljoin

from bs4 import BeautifulSoup

DOUBAN_BASE = "https://movie.douban.com"


def _soup(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "lxml")


def _text(node) -> str:
    return node.get_text(" ", strip=True) if node is not None else ""


def parse_douban_top250(html: str, base: str = DOUBAN_BASE) -> list[dict]:
    soup = _soup(html)
    movies: list[dict] = []
    for item in soup.select("ol.grid_view li div.item"):
        link = item.select_one(".hd a")
        if link is None:
            continue
        href = (link.get("href") or "").strip()
        cover = item.select_one(".pic img")
        movies.append(
            {
                "title": _text(item.select_one(".hd span.title")),
                "url": urljoin(base, href) if href else None,
                "rating": _text(item.select_one(".star .rating_num")),
                "quote": _text(item.select_one(".inq")),
                "info": _text(item.select_one(".bd p")),
                "rank": _text(item.select_one(".pic em")),
                "cover": (cover.get("src") or "").strip() if cover else None,
            }
        )
    return movies
