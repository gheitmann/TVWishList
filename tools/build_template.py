# -*- coding: utf-8 -*-
"""TVWishList 1.4.6.999: eigenes MpeIndex-Template (Client-Plugin, Sprache, TV-Server-Plugin)."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\TVWishList"
SECTIONS = r"C:\OpenCode\MPCleaner\packaging\sections.xml"
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("2f7f3c1a-8b1e-4e1a-9c3d-5d2f6a7b8c90")
VERSION = (1, 4, 6, 999)

FILES = [
    (r"build\x64\TvWishListMP.dll", "%Plugins%\\Windows\\TvWishListMP.dll", "MP client plugin (window plugin)"),
    (r"build\x64\TvWishListTV30.dll", "%TvServerPlugins%\\TvWishListTV30.dll", "TV Server plugin"),
]
LANG_DIR = os.path.join(ROOT, "TvWishList.Release", "language", "TvWishListMP")
for fn in sorted(os.listdir(LANG_DIR)):
    if fn.lower().endswith(".xml"):
        FILES.append((os.path.join("TvWishList.Release", "language", "TvWishListMP", fn),
                      "%Language%\\TVWishListMP\\" + fn, "language strings"))


def version(parent, major, minor, build, revision):
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items, kind, minimum, maximum, warn_only, message):
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


root = ET.Element("PackageClass")
ET.SubElement(root, "Version").text = "2.0"
deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
msg = "TvWishList 1.4.5.999 targets MediaPortal 1.39. Other MP1 releases are unverified."
dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, msg)

sections = copy.deepcopy(ET.parse(SECTIONS).getroot())
for el in sections.iter("Value"):
    if el.text:
        el.text = el.text.replace("MPCleaner", "TvWishList")
root.append(sections)

general = ET.SubElement(root, "GeneralInfo")
ET.SubElement(general, "Name").text = "TvWishList 1.4.6 (MP 1.39)"
ET.SubElement(general, "Id").text = str(NS)
ET.SubElement(general, "Author").text = "huha; 1.39 port by gheitmann"
ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/TVWishList"
ET.SubElement(general, "ForumPage").text = ""
ET.SubElement(general, "UpdateUrl")
version(ET.SubElement(general, "Version"), *VERSION)
ET.SubElement(general, "ExtensionDescription").text = (
    "TvWishList monitors the EPG against your wish list and records matching broadcasts, "
    "sends e-mail/EventGhost notifications and keeps result messages. Contains the MP client "
    "plugin (TvWishListMP) and the TV Server plugin (TvWishListTV30). Unofficial MediaPortal 1.39 port.")
ET.SubElement(general, "VersionDescription").text = (
    "1.4.6.999: MediaPortal 1.39 port of TvWishList 1.4.5 (huha001/TvWishList), now verified in the real "
    "MediaPortal 1.39 x64 TV Server service. Fix: TvWishListTV30.Stop() called NamedPipeClientStream.Connect() "
    "without timeout for its dummy pipe, which blocked TV Server shutdown whenever no pipe server was "
    "listening (service stayed in STOP_PENDING until killed). Connect(500) now bounds the wait; the TV "
    "Server stops cleanly in about 0.5 s. TV Server plugin AssemblyVersion 1.4.6.0 (AnyCPU). Both projects "
    "compiled against the 1.39 assemblies (.NET 4.7.2). Verified: client plugin loads in x64 and x86; TV "
    "Server plugin loads, starts and stops in TVService x64 v1.39.0.0.")
ET.SubElement(general, "DevelopmentStatus").text = "Stable"
ET.SubElement(general, "OnlineLocation")
ET.SubElement(general, "ReleaseDate").text = "2026-12-15T00:00:00"
ET.SubElement(general, "Tags").text = "tvwishlist,epg,wishlist,recording,notification"
ET.SubElement(general, "Location")
ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
for name, value, kind in (("Icon", "", "File"), ("Online Icon", "", "String"),
                          ("Configuration file", "%Plugins%\\Windows\\TvWishListMP.dll", "Template"),
                          ("Online Screenshots", "", "String"),
                          ("Force to uninstall on update", "no", "Bool")):
    param = ET.SubElement(params, "SectionParam", Name=name)
    ET.SubElement(param, "Value").text = value
    ET.SubElement(param, "ValueType").text = kind

items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
GROUPS = [("Client", "MediaPortal client plugin"),
          ("Language", "TvWishList language files"),
          ("TVServer", "TV Server plugin")]
for gname, gdesc in GROUPS:
    if gname == "Client":
        sel = [f for f in FILES if f[1].lower().startswith("%plugins%")]
    elif gname == "Language":
        sel = [f for f in FILES if f[1].lower().startswith("%language%")]
    else:
        sel = [f for f in FILES if f[1].lower().startswith("%tvserverplugins%")]
    group = ET.SubElement(items, "GroupItem", Name=gname)
    ET.SubElement(group, "ParentGroup")
    ET.SubElement(group, "DisplayName").text = gname
    ET.SubElement(group, "DefaulChecked").text = "true"
    ET.SubElement(group, "Description").text = gdesc
    file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
    for local, destination, _ in sel:
        full = os.path.join(ROOT, local)
        assert os.path.exists(full), full
        item = ET.SubElement(file_items, "FileItem", InstallType="CopyFile",
                             SystemFile="false", Modified="true")
        ET.SubElement(item, "Param1")
        ET.SubElement(item, "UpdateOption").text = "AlwaysOverwrite"
        ET.SubElement(item, "LocalFileName").text = "..\\" + local
        uid = uuid.uuid5(NS, local)
        ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, os.path.basename(local))
        ET.SubElement(item, "DestinationFilename").text = destination

os.makedirs(os.path.dirname(OUT), exist_ok=True)
ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
print("%d payload entries -> %s" % (len(FILES), OUT))
