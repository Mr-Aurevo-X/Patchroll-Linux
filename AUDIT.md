# Audit — Patchroll-Linux

Dépôt autonome tiré de `apps/patchroll` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Patchroll-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.patchroll.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.patchroll`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/patchroll/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Patchroll-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Patchroll — notes de patch Steam

**Vérifié** : page s'ouvre, 2 jeux factices détectés ; récupération testée avec réponses simulées (aucun appel réel pendant l'audit).

**Corrigé**
- Erreurs réseau non attrapées (`RemoteDisconnected`, `ConnectionResetError`, UTF-8 invalide, JSON non-objet) → thread mort, roue infinie, liste vidée. Erreurs collectées par jeu.
- Liens des news ouverts sans contrôle de schéma → http(s) uniquement.
- Appel `api.steampowered.com` (AppID installés envoyés) non mentionné dans le metainfo ni le texte légal (« Aucune télémétrie ») → annoncé.

**Reste** : requêtes séquentielles (24 × 15 s au pire), limite de 24 jeux silencieuse, BBCode brut, toutes les news (pas seulement les patchs).
