# NOTICE

TVWishList for MediaPortal 1.39 is an unofficial community port of TvWishList
1.4.5 by huha.

## Original project

- Name: TvWishList (TvWishListMP client plugin + TvWishList TV Server plugin)
- Source: https://github.com/huha001/TvWishList (last push 2016-02-03; HEAD of the
  depth-1 clone used here)
- Author: huha (huha001)
- Licence: see `License.txt` in the original repository (unchanged, redistributed in the repo).

## Changes made for this port

1. Both project files (`TvWishListMP1.6\TvWishListMP\TvWishListMP.csproj` and the
   TV Server plugin `TvWishList3.0\TvWishList\TvWishList.csproj`): every HintPath
   re-pointed to the MediaPortal 1.39 client folder or the 1.39 TV Server folder
   (`Gentle.*`, `MySql.Data`, `TvBusinessLayer`, `TvControl`, ...); target
   framework raised from .NET 4.0 to .NET 4.7.2;
   `GenerateSerializationAssemblies=Off`.
2. Client `AssemblyInfo.cs`: `CompatibleVersion("1.39.0.0", "1.1.6.27644")`
   (was `("1.4.5.0", "1.1.6.27644")`; a lower designedForVersion makes the 1.39
   PluginManager reject the assembly as incompatible).
3. New installer package (the upstream package is a pile of Install.exe helper
   files with DLLs for MP 1.0-1.4.5, MP2 and old skins):
   `tools/build_template.py`, `MpeIndex`, `tools/package.py`. It ships only the
   1.39 builds: `%Plugins%\Windows\TvWishListMP.dll`,
   `%Language%\TVWishListMP\strings_*.xml` (10 languages) and
   `%TvServerPlugins%\TvWishListTV30.dll`.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
