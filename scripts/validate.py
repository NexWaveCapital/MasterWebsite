#!/usr/bin/env python3
"""Validate static page paths and local asset references without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re

ROOT=Path(__file__).resolve().parents[1]/"dist"
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get("id"):
            assert a["id"] not in self.ids, "Duplicate ID: "+a["id"]
            self.ids.add(a["id"])
        for key in ("href","src"):
            if a.get(key):
                self.links.append(a[key])

page=Page()
page.feed((ROOT/"index.html").read_text())
for link in page.links:
    u=urlsplit(link)
    if u.scheme or u.netloc:
        continue
    if u.fragment and not u.path:
        assert u.fragment in page.ids, "Missing anchor: "+link
    elif u.path:
        assert (ROOT/u.path).is_file(), "Missing asset: "+link
assert (ROOT/"index.html").stat().st_size>0
assert (ROOT/"assets/nexwave-logo-white.webp").read_bytes().startswith(b"RIFF")
assert (ROOT/"assets/nexwave-logo.webp").read_bytes().startswith(b"RIFF")
print("Validated website, local assets, and navigation.")
