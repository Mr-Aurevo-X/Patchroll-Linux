# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_patches": {"fr": "Patchs", "en": "Patches"},
    "patches_intro": {
        "fr": "Affiche les notes de patch Steam (API publique) pour chaque jeu installé détecté sur ton système.",
        "en": "Shows Steam patch notes (public API) for each installed game detected on your system.",
    },
    "patches_howto": {
        "fr": "1) Monte le SSD externe avant d'ouvrir Patchroll. 2) Vérifie le bandeau Steam ci-dessous. 3) Clique Récupérer. Les jeux viennent de libraryfolders.vdf (toutes bibliothèques).",
        "en": "1) Mount external SSD before opening Patchroll. 2) Check Steam status below. 3) Click Fetch. Games come from libraryfolders.vdf (all libraries).",
    },
    "patches_hint": {
        "fr": "Connexion Internet requise. Certains jeux n'ont pas de news Steam.",
        "en": "Internet required. Some games have no Steam news.",
    },
    "refresh_games": {"fr": "Actualiser la liste", "en": "Refresh game list"},
    "games_detected": {
        "fr": "{count} jeu(x) détecté(s) : {sample}",
        "en": "{count} game(s) detected: {sample}",
    },
    "no_games_detected": {
        "fr": "Aucun jeu installé détecté — monte le SSD, lance Steam, ou consulte Diskloom → Bibliothèques.",
        "en": "No installed games detected — mount SSD, launch Steam, or check Diskloom → Libraries.",
    },
    "fetch": {"fr": "Récupérer les patch notes", "en": "Fetch patch notes"},
    "fetching": {"fr": "Récupération en cours…", "en": "Fetching…"},
    "no_news": {
        "fr": "Aucune actualité Steam pour les jeux détectés.",
        "en": "No Steam news for detected games.",
    },
    "found_news": {"fr": "{count} notes trouvées", "en": "{count} notes found"},
    "open": {"fr": "Ouvrir", "en": "Open"},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
