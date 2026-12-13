# Patchroll

Patch notes and news for the games installed in your Steam library. Part of the [Mr-Aurevo-X Linux Flatpak Suite](../../README.md).

[![Latest release](https://img.shields.io/github/v/release/Mr-Aurevo-X/linux-flatpak-releases?style=flat-square&label=&color=e53935)](https://github.com/Mr-Aurevo-X/linux-flatpak-releases/releases)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=flat-square)](../../LICENSE)
![Platform: Linux (Flatpak)](https://img.shields.io/badge/platform-Linux%20%7C%20Flatpak-informational?style=flat-square)

## Features

- Lists your installed Steam games and fetches their latest news from the public Steam Web API.
- Fetching happens only when you click **Fetch patch notes**.
- Opens the full article in your browser (http/https links only).
- French and English interface, light and dark themes.

## Install (Flatpak only)

Download `io.github.mraurevox.patchroll.flatpak` from [linux-flatpak-releases](https://github.com/Mr-Aurevo-X/linux-flatpak-releases/releases), check it against the SHA-256 published with the release, then:

```bash
flatpak install --user -y flathub org.gnome.Platform//51
flatpak install --user -y ./io.github.mraurevox.patchroll.flatpak
flatpak run io.github.mraurevox.patchroll
```

Build from source: see [Build from source](../../README.md#build-from-source) (`apps/patchroll/io.github.mraurevox.patchroll.json`).

## Privacy

- No telemetry, no account, no analytics.
- No network access at startup. **Check for updates** sends one anonymous request to `api.github.com` (public releases list), only when you click it or if you turn on **Settings → Check for updates on startup** (off by default).
- Patchroll sends the AppIDs of your installed games to `api.steampowered.com` when you click **Fetch patch notes**. No account, no API key.
- Settings and data stay on this computer, under `~/.var/app/io.github.mraurevox.patchroll/`.

Details: [PRIVACY.md](../../PRIVACY.md).

## License

GPL-3.0-or-later, see [LICENSE](../../LICENSE). Provided as is, without warranty of any kind.
