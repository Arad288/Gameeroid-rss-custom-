#!/usr/bin/env python3
"""Fetch GameeRoid's Telegram RSS feed and publish a clean branded RSS copy."""
import os
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCE = "https://rsshub.rssforever.com/telegram/channel/gameeroid"
OUT = Path("docs/index.xml")
TITLE = "GameeRoid"
SITE = "https://gameeroid.com/news/"

# Preserve namespaces used by RSSHub (for example content:encoded and atom:link).
with urllib.request.urlopen(
    urllib.request.Request(
        SOURCE,
        headers={"User-Agent": "GameeRoidCustomRSS/1.0 (+GitHub Actions)"},
    ),
    timeout=45,
) as response:
    raw = response.read()

for _, ns in ET.iterparse(__import__("io").BytesIO(raw), events=("start-ns",)):
    prefix, uri = ns
    try:
        ET.register_namespace(prefix or "", uri)
    except ValueError:
        pass

root = ET.fromstring(raw)
channel = root.find("channel")
if channel is None:
    raise RuntimeError("The source did not return an RSS channel.")

def set_text(parent, tag, value):
    node = parent.find(tag)
    if node is None:
        node = ET.SubElement(parent, tag)
    node.text = value

set_text(channel, "title", TITLE)
set_text(channel, "link", SITE)
set_text(channel, "description", "اخبار بازی و تکنولوژی از گیمی‌روید")
set_text(channel, "generator", "GameeRoid Custom RSS")

# Replace the source's Telegram-branded channel image with our own neutral icon.
repo = os.environ.get("GITHUB_REPOSITORY", "")
if "/" not in repo:
    raise RuntimeError("GITHUB_REPOSITORY is missing; run this from GitHub Actions.")
owner, name = repo.split("/", 1)
icon_url = f"https://{owner}.github.io/{name}/gameeroid.svg"

image = channel.find("image")
if image is None:
    image = ET.SubElement(channel, "image")
for child in list(image):
    image.remove(child)
ET.SubElement(image, "url").text = icon_url
ET.SubElement(image, "title").text = TITLE
ET.SubElement(image, "link").text = SITE

# Remove the source generator label if it still advertises the Telegram bridge.
set_text(channel, "generator", "GameeRoid")

OUT.parent.mkdir(parents=True, exist_ok=True)
tree = ET.ElementTree(root)
tree.write(OUT, encoding="utf-8", xml_declaration=True)
print(f"Wrote {OUT} ({len(root.findall('./channel/item'))} items)")
