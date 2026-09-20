# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.patches_page import PatchesPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(
            application,
            default_page="patches",
            nav_items=[("patches", "page_patches")],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "patches":
            return PatchesPage(self)
        raise KeyError(key)
