# TvWishList 1.4.5 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/huha001/TvWishList` (letzter Push 2016-02-03), Klon nach `C:\OpenCode\TVWishList` (depth 1) |
| Projekte | Client `TvWishList.Source/TvWishListMP1.6/TvWishListMP` (1.4.5.0) und TV Server `TvWishList.Source/TvWishList3.0/TvWishList` (TvWishListTV30, 1.4.5.0); aeltere Staende 1.0.1-2.0 und MP2 im Repo belassen |
| Paket | `TvWishList.Source/MPEI2/TvWishList.xmp2` = Install.exe-Bundle (201 Ziele: DLLs fuer MP1.0-1.4.5, MP2, Blue3/DefaultWide-Skins) -> unbrauchbar fuer 1.39 |

## Buildhuerden und Fixes

1. HintPaths aller Referenzen auf 1.39 umgebogen (`mp-tools/tvwishlist_paths.py`, 10 + 14 Ersetzungen, 0 nicht gefunden): Client-DLLs aus `C:\Program Files\Team MediaPortal\MediaPortal`, TV-Server-DLLs (`Gentle.*`, `MySql.Data`, `TvBusinessLayer`, `TvControl`, `TVDatabase`, ...) aus `...\MediaPortal TV Server`. Ziel-Framework v4.0 -> v4.7.2, `GenerateSerializationAssemblies=Off`.
2. Client `CompatibleVersion("1.4.5.0", "1.1.6.27644")` -> `("1.39.0.0", "1.1.6.27644")`.
3. Build x64: Client 0 Fehler/12 Warnungen, TV-Server-Plugin 0 Fehler/6 Warnungen; `TvWishListMP.dll` 217.088 B AnyCPU, `TvWishListTV30.dll` 324.608 B AnyCPU.
4. Laufzeit x64 (erster Lauf): `Error initializing window ... Ein Teil des Pfades "...\data\language\TVWishListMP" konnte nicht gefunden werden` -> Sprachordner aus `TvWishList.Release/language/TvWishListMP` bzw. Paket nach `data\language\TvWishListMP` installiert.
5. Laufzeit x64 (zweiter Lauf): `Die Datei oder Assembly "TvBusinessLayer, Version=1.39.0.0, ..."` nicht gefunden -> portable Testclients haben die TV-Server-Bibliotheken nicht (die echte MP-Installation legt sie neben MediaPortal.exe ab); `Gentle.*`, `MySql.Data.dll`, `TvBusinessLayer.dll`, `TvControl.dll`, `TVDatabase.dll`, `log4net.dll` aus dem 1.39-Programmordner in die Testclients kopiert. Danach: Client laedt fehlerfrei (`End loading` 239 ms).
6. Eigenes Paket (`tools/build_template.py`, MpeIndex `installable=12`, `tools/package.py`): 3 Gruppen (Client, Language, TVServer), Version 1.4.5.999, MP-Dependency 1.4.0.0-1.999 WarnOnly, `%TvServerPlugins%\TvWishListTV30.dll` als Ziel. `mpei_install.py` (x64): 22 Dateien geschrieben, 2 uebersprungen (TV-Server-Ziel wird im Client-Test nicht abgebildet).

## Tests

| Lauf | Ergebnis |
|---|---|
| Build x64 | 0 Fehler, beide DLLs AnyCPU |
| x64 Client | `TvWishListMP.dll file version: 1.4.5.0`, keine Fehler, `End loading` 553,5 ms (Paketinstall) / 239,3 ms (direkt) |
| x86 Client | dito, 714,6 ms |
| Paketinstall x64 | 22 Dateien, Client-Plugin laedt |

Nicht getestet: TV-Server-Plugin im laufenden TV Server (kein portabler TV-Server-Testclient); Funktion der eigentlichen EPG-Pruefung.

## Paket

Version 1.4.5.999, 12 Nutzdateien (2 DLLs + 10 Sprach-XMLs), 264.288 B, SHA-256
`18b5ecd99607cf5fff3c289e2e23c0972248f159f8578272a6cf251ba4bef89d`.
