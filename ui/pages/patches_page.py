# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core.patches import FetchResult, fetch_all_news
from suite_common.compat import open_external_uri
from suite_common.steam_library import list_steam_games
from suite_common.steam_status_widget import steam_status_label


class PatchesPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("patches_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        howto = Gtk.Label(label=i18n.t("patches_howto"))
        howto.set_wrap(True)
        howto.set_xalign(0)
        howto.add_css_class("dim-label")
        self.append(howto)

        self.append(steam_status_label())

        self._games_label = Gtk.Label(label="")
        self._games_label.set_wrap(True)
        self._games_label.set_xalign(0)
        self.append(self._games_label)
        self._refresh_games_label()

        actions = Gtk.Box(spacing=8)
        refresh_btn = Gtk.Button(label=i18n.t("refresh_games"))
        refresh_btn.connect("clicked", self._refresh_games_label)
        fetch_btn = Gtk.Button(label=i18n.t("fetch"))
        fetch_btn.add_css_class("suggested-action")
        fetch_btn.connect("clicked", self._fetch)
        actions.append(refresh_btn)
        actions.append(fetch_btn)
        self.append(actions)

        self._spinner = Gtk.Spinner()
        self.append(self._spinner)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._list = Gtk.ListBox()
        self._list.add_css_class("boxed-list")
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        scroll.set_child(self._list)
        self.append(scroll)

        self._status = Gtk.Label(label=i18n.t("patches_hint"))
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

    def _refresh_games_label(self, *_args: object) -> None:
        games = list_steam_games()
        if not games:
            self._games_label.set_text(i18n.t("no_games_detected"))
            return
        names = ", ".join(game.name for game in games[:8])
        extra = len(games) - 8
        if extra > 0:
            names = f"{names} (+{extra})"
        self._games_label.set_text(i18n.t("games_detected", count=len(games), sample=names))

    def _fetch(self, _btn: Gtk.Button) -> None:
        self._spinner.start()
        self._status.set_text(i18n.t("fetching"))
        while child := self._list.get_first_child():
            self._list.remove(child)

        def work():
            try:
                return fetch_all_news()
            except Exception as exc:  # noqa: BLE001 — never leave the spinner running
                return FetchResult(errors=[str(exc)])

        def done(result) -> None:
            self._spinner.stop()
            self._refresh_games_label()
            if result.errors:
                self._status.set_text("\n".join(result.errors))
            elif result.notes:
                self._status.set_text(i18n.t("found_news", count=len(result.notes)))
            else:
                self._status.set_text(i18n.t("no_news"))
            for note in result.notes:
                subtitle = note.body[:240] + ("…" if len(note.body) > 240 else "")
                row = Adw.ActionRow(title=f"{note.game} — {note.title}", subtitle=subtitle)
                if note.url:
                    btn = Gtk.Button(label=i18n.t("open"))
                    btn.connect("clicked", self._open, note.url)
                    row.add_suffix(btn)
                row.set_activatable(False)
                self._list.append(row)

        def thread_main() -> None:
            result = work()
            GLib.idle_add(done, result)

        threading.Thread(target=thread_main, daemon=True).start()

    def _open(self, _btn: Gtk.Button, url: str) -> None:
        open_external_uri(url)
