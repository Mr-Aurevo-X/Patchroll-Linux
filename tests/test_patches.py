# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import http.client
import io
import json
from pathlib import Path

import pytest

from core import patches
from suite_common.steam_library import SteamGame

GAME = SteamGame(app_id="123", name="Game", install_dir=None, compatdata_dir=None)


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _serve(monkeypatch: pytest.MonkeyPatch, body: bytes | Exception) -> None:
    def fake(request, timeout=0):
        if isinstance(body, Exception):
            raise body
        return _Resp(body)

    monkeypatch.setattr(patches.urllib.request, "urlopen", fake)


@pytest.mark.parametrize(
    "body",
    [
        http.client.RemoteDisconnected("closed"),
        ConnectionResetError("reset"),
        b"\xff\xfe not utf8",
        b"[1, 2]",
        b"not json",
    ],
)
def test_network_and_payload_errors_become_runtime_errors(monkeypatch: pytest.MonkeyPatch, body) -> None:
    _serve(monkeypatch, body)
    with pytest.raises(RuntimeError):
        patches.fetch_news(GAME)


def test_news_items_and_unsafe_urls(monkeypatch: pytest.MonkeyPatch) -> None:
    payload = {"appnews": {"newsitems": [
        {"title": "Patch 1.2", "contents": "Fixes", "url": "https://store.steampowered.com/news/1"},
        {"title": "Evil", "contents": "x", "url": "file:///etc/passwd"},
    ]}}
    _serve(monkeypatch, json.dumps(payload).encode())
    notes = patches.fetch_news(GAME)
    assert [n.title for n in notes] == ["Patch 1.2", "Evil"]
    assert notes[0].url.startswith("https://") and notes[1].url == ""


def test_fetch_all_collects_errors_per_game(monkeypatch: pytest.MonkeyPatch, isolated_home: Path) -> None:
    monkeypatch.setattr(patches, "list_steam_games", lambda: [GAME])
    _serve(monkeypatch, ConnectionResetError("reset"))
    result = patches.fetch_all_news()
    assert result.errors and not result.notes
