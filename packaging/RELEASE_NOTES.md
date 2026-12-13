# Patchroll 1.1.1

First release from the standalone `Patchroll-Linux` repository. Flatpak only: download
`io.github.mraurevox.patchroll.flatpak`, check its SHA-256, then
`flatpak install --user -y ./io.github.mraurevox.patchroll.flatpak` (needs `org.gnome.Platform//51` from Flathub).

Same application ID as before (`io.github.mraurevox.patchroll`): your settings and data are kept.

## Changes

- One game failing no longer stops the fetch; only http/https links are opened.
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Patchroll-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.
