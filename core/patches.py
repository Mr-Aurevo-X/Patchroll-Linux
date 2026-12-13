# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass, field

from suite_common.steam_library import SteamGame, list_steam_games


@dataclass(frozen=True)
class PatchNote:
    game: str
    title: str
    body: str
    url: str


@dataclass
class FetchResult:
    notes: list[PatchNote] = field(default_factory=list)
    games: list[SteamGame] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return bool(self.notes)


def _safe_url(url: str) -> str:
    """Only http(s) links are opened from news items."""
    return url if url.startswith(("https://", "http://")) else ""


def fetch_news(game: SteamGame, count: int = 3) -> list[PatchNote]:
    url = (
        "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/"
        f"?appid={game.app_id}&count={count}&maxlength=800"
    )
    request = urllib.request.Request(url, headers={"User-Agent": "Patchroll"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 — URLError, RemoteDisconnected, ConnectionReset, bad UTF-8…
        raise RuntimeError(f"{game.name}: {exc}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError(f"{game.name}: unexpected Steam API response")
    appnews = payload.get("appnews")
    items = appnews.get("newsitems", []) if isinstance(appnews, dict) else []
    if not isinstance(items, list):
        items = []
    notes: list[PatchNote] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        notes.append(
            PatchNote(
                game=game.name,
                title=str(item.get("title") or "Update"),
                body=str(item.get("contents") or "").strip(),
                url=_safe_url(str(item.get("url") or "")),
            )
        )
    return notes


def fetch_all_news(limit_games: int = 24) -> FetchResult:
    games = list_steam_games()
    result = FetchResult(games=games)
    if not games:
        result.errors.append(
            "Aucun jeu Steam détecté. Monte le SSD externe, ouvre Steam une fois, "
            "puis vérifie Diskloom → Bibliothèques."
        )
        return result
    for game in games[:limit_games]:
        try:
            result.notes.extend(fetch_news(game))
        except RuntimeError as exc:
            result.errors.append(str(exc))
    if not result.notes and not result.errors:
        result.errors.append(
            "Jeux détectés mais aucune actualité Steam pour eux (API vide ou jeu sans news)."
        )
    return result
