# TVWishList for MediaPortal 1.39

TvWishList watches the EPG against a wish list (keywords, title, genre, ...) and
records matching broadcasts, sends e-mail / EventGhost notifications and keeps
the result messages. It consists of two parts:

- **TvWishListMP** - the MediaPortal client plugin (window plugin with the
  wish-list configuration screens)
- **TvWishListTV30** - the TV Server plugin that evaluates the wishes against
  the EPG and triggers the recordings

This repository is an **unofficial MediaPortal 1.39 port** of TvWishList 1.4.5
(author huha; original source `github.com/huha001/TvWishList`).

## Version and package

| Item | Value |
|---|---|
| Version | **1.4.7.0** (upstream assembly 1.4.6.0) |
| Package | `dist/TVWishList-1.4.7.0-MP139.mpe1` - 12 payload files, 265.220 B, SHA-256 `80bd1a7b99cdd25ed8072ab196247df0a73855d47fa34538d9cd66a1e9adb7d4` |
| Client plugin | `%Plugins%\Windows\TvWishListMP.dll` - AnyCPU, 217.088 B, .NET 4.7.2 |
| TV Server plugin | `%TvServerPlugins%\TvWishListTV30.dll` - AnyCPU, 324.608 B |
| Languages | `%Language%\TVWishListMP\strings_{ca,de,en,es,fr,id,lt,nl,sk,sv}.xml` |

## Port changes

- HintPaths of both projects re-pointed to the 1.39 client / TV Server folders
  (`Gentle.*`, `MySql.Data`, `TvBusinessLayer`, `TvControl`, ...), .NET 4.0 -> 4.7.2,
  `GenerateSerializationAssemblies=Off`.
- Client `CompatibleVersion("1.39.0.0", "1.1.6.27644")`.
- Since 1.4.7.0 the package ships only the plugin payload (client DLL, TV Server DLL,
  10 language files); all `%Skin%` entries were removed and the maintained MediaPortal 1.39
  skins own the layouts.
- Minimal installer (upstream shipped an Install.exe bundle with binaries for
  MP 1.0-1.4.5, MP2 and old skins): client plugin, languages, TV Server plugin;
  MediaPortal dependency 1.4.0.0 - 1.999 (warning only).

## Verification

| Check | Result |
|---|---|
| Build x64 (MSBuild, Build Tools 18) | 0 errors - `TvWishListMP.dll` 0.6 warnings / `TvWishListTV30.dll` 0 errors, 6 warnings, both AnyCPU |
| Client x64 | `TvWishListMP.dll file version: 1.4.5.0`, all GUI windows initialise, `End loading` 553 ms (239 ms direct), no errors |
| Client x86 | same, `End loading` 715 ms, no errors |
| Package install (x64) | 22 files written; client plugin loads from the installed files |

Notes:
- TvWishListMP talks to the TV Server database through the TV Server libraries
  (`TvBusinessLayer.dll`, `Gentle.*`, `MySql.Data.dll`) that a normal MediaPortal
  installation puts next to `MediaPortal.exe`; the portable test client received
  those files from the installed 1.39 program folder. The language folder
  `%Language%\TVWishListMP` is required (the package installs it) - without it the
  windows log "Error initializing window ... Ein Teil des Pfades ... konnte nicht
  gefunden werden".
- The TV Server plugin compiles against the 1.39 TV Server libraries, but no
  TV Server runtime test was performed (no portable TV Server test setup).
- Skin files of the old package (Blue3/DefaultWide) are gone since 1.4.7.0; the maintained
  MediaPortal 1.39 skins supply their own `TvWishListMP*.xml`.

Origin and licence: see `NOTICE.md`.

## Real TV Server verification (1.39 x64, 1.4.6.999)

The TV Server plugin was tested in the real `TVService` x64 v1.39.0.0 (production install, allowed
for testing; restored afterwards): it loads (`PluginManager: Loaded TvWishList`), starts
(`Plugin: TvWishList started`, writes its settings to the Setting table) and - after the fix below -
stops cleanly.

**Bug fixed in 1.4.6.999:** `StopServer()` called `pipeClient.Connect()` on its dummy named pipe
*without timeout*. When no pipe server was listening anymore, `Connect()` waited forever, so
`TVService` hung in `STOP_PENDING` on every shutdown (reproduced: service alone with TvWishList
enabled blocked > 2 minutes). The call is now bounded (`Connect(500)`): the service stops in about
0.5 s (`TvWishList stopped` in its log, `TV Service: stopped`). The TV Server DLL is now built
AnyCPU (the project default `PlatformTarget x86` caused a `BadImageFormatException` in the x64
TVService).

## Skins

The package ships only the plugin payload and no `%Skin%` files. The maintained
MediaPortal 1.39 skins carry this plugin's layouts and media.

<!-- final-verification-screenshots -->
## Screenshots

Curated screenshots from the MediaPortal 1.39 end-to-end verification (TVWishList, x64, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Main window | ![TVWishList – Apollo – Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Apollo | Interaction state | ![TVWishList – Apollo – Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Ares | Main window | ![TVWishList – Ares – Main window](docs/screenshots/x64-Ares-main-01.png) |
| Ares | Interaction state | ![TVWishList – Ares – Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
