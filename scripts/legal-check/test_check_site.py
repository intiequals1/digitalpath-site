#!/usr/bin/env python3
"""Tests für die Link-Erkennung in check_site.py.

Aufruf: python3 -B scripts/legal-check/test_check_site.py
"""
import tempfile
import unittest
from pathlib import Path

from check_site import links_to, parse


class LinksToImprint(unittest.TestCase):
    def found(self, href: str, page: str = "404.html") -> bool:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / page
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f'<a href="{href}">Link</a>', encoding="utf-8")
            return links_to(parse(path), path, root, "impressum.html")

    def test_link_from_site_root(self):
        self.assertTrue(self.found("/impressum.html"))
        self.assertTrue(self.found("/impressum.html#kontakt", "unter/seite.html"))
        self.assertTrue(self.found("/impressum/"))

    def test_relative_link(self):
        self.assertTrue(self.found("impressum.html"))
        self.assertTrue(self.found("../impressum.html", "unter/seite.html"))

    def test_absolute_url(self):
        self.assertTrue(self.found("https://www.example.org/impressum.html"))

    def test_other_targets_are_not_accepted(self):
        self.assertFalse(self.found("/"))
        self.assertFalse(self.found("/datenschutz.html"))
        self.assertFalse(self.found("/unter/impressum.html"))
        self.assertFalse(self.found("impressum.html", "unter/seite.html"))
        self.assertFalse(self.found("//example.org/datenschutz.html"))


if __name__ == "__main__":
    unittest.main()
