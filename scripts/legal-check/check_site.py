#!/usr/bin/env python3
"""Rechts- und Mindestangaben-Check für statische Websites (nur lesend).

Prüft je HTML-Seite: Link auf Impressum und Datenschutz, keine abweichenden
Kontaktadressen (eine Quelle: legal-check.json), keine extern geladenen
Skripte, Schriften, Stylesheets oder Frames ohne Freigabe. Prüft außerdem,
ob das Impressum die Mindestangaben nennt (ECG § 5, MedienG § 25) und ob die
KI-Offenlegung (Art. 50 KI-Verordnung, Transparenz) vorhanden und von der
Startseite verlinkt ist.

Der Check ersetzt keine rechtliche Prüfung. Er unterstützt menschliche
Reviewer: Standardmäßig meldet er nur Hinweise (Exit-Code 0); mit --strict
endet er bei Befunden mit Exit-Code 1.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
IGNORED_EMAIL_DOMAINS = ("example.invalid", "example.org", "example.com")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.resources: list[str] = []
        self.text: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("style", "script"):
            self._skip += 1
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "script" and a.get("src"):
            self.resources.append(a["src"])
        if tag in ("iframe", "img", "audio", "video", "source") and a.get("src"):
            self.resources.append(a["src"])
        if tag == "link" and a.get("href") and (a.get("rel") or "").lower() in ("stylesheet", "preload", "preconnect", "icon"):
            self.resources.append(a["href"])

    def handle_endtag(self, tag):
        if tag in ("style", "script") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.text.append(data)


def parse(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    return parser


def links_to(parser: PageParser, page: Path, root: Path, target: str) -> bool:
    for href in parser.links:
        clean = href.split("#")[0].split("?")[0]
        parts = urlparse(clean)
        if not clean or parts.scheme or parts.netloc:
            if clean.endswith("/" + target):
                return True
            continue
        # Ein führendes „/“ meint die Wurzel der Website, nicht die des Dateisystems.
        linked = root / clean.lstrip("/") if clean.startswith("/") else page.parent / clean
        if norm(linked) == norm(root / target):
            return True
    return False


def norm(path: Path) -> Path:
    """Gleichsetzen von `impressum/`, `impressum/index.html` und `impressum.html`."""
    resolved = path.resolve()
    if resolved.name == "index.html":
        resolved = resolved.parent
    return resolved.with_suffix("") if resolved.suffix == ".html" else resolved


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".", help="Wurzel der Website (Standard: aktuelles Verzeichnis)")
    ap.add_argument("--config", default="legal-check.json")
    ap.add_argument("--strict", action="store_true", help="bei Befunden mit Exit-Code 1 enden")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    cfg = json.loads((root / args.config).read_text(encoding="utf-8"))
    findings: list[str] = []
    ignore = tuple(cfg.get("ignorePaths", []))
    pages = sorted(p for p in root.rglob("*.html") if not str(p.relative_to(root)).startswith(ignore) and "/." not in str(p))

    imprint, privacy = cfg["imprintPage"], cfg["privacyPage"]
    for required in (imprint, privacy, cfg.get("aiDisclosure")):
        if required and not (root / required).exists():
            findings.append(f"Pflichtdatei fehlt: `{required}`")

    allowed_hosts = set(cfg.get("allowedExternalResourceHosts", []))
    contact = cfg["contactEmail"].lower()
    for page in pages:
        rel = page.relative_to(root)
        parser = parse(page)
        if norm(page) != norm(root / imprint) and not links_to(parser, page, root, imprint):
            findings.append(f"`{rel}`: kein Link auf das Impressum")
        if norm(page) != norm(root / privacy) and not links_to(parser, page, root, privacy):
            findings.append(f"`{rel}`: kein Link auf die Datenschutzerklärung")
        raw = page.read_text(encoding="utf-8", errors="replace")
        for mail in sorted({m.lower() for m in EMAIL.findall(raw)}):
            if mail != contact and not mail.endswith(IGNORED_EMAIL_DOMAINS):
                findings.append(f"`{rel}`: abweichende Kontaktadresse `{mail}` (Quelle: legal-check.json)")
        for res in parser.resources:
            host = urlparse(res).netloc
            if host and host not in allowed_hosts:
                findings.append(f"`{rel}`: extern geladene Ressource von `{host}` (Datenschutz prüfen)")

    imprint_path = root / imprint
    if imprint_path.exists():
        text = " ".join(parse(imprint_path).text)
        for group in cfg.get("imprintMustMention", []):
            if not any(term.lower() in text.lower() for term in group):
                findings.append(f"Impressum nennt keinen der Begriffe: {' / '.join(group)}")
        if contact not in text.lower():
            findings.append("Impressum nennt die Kontaktadresse aus legal-check.json nicht")

    ai = cfg.get("aiDisclosure")
    index = root / "index.html"
    if ai and index.exists() and not any(h.split("#")[0].endswith(ai) for h in parse(index).links):
        findings.append(f"Startseite verlinkt die KI-Offenlegung `{ai}` nicht")

    lines = ["## Rechts- und Mindestangaben-Check", "", f"Geprüfte Seiten: {len(pages)}", ""]
    if findings:
        lines += [f"Hinweise ({len(findings)}):", ""] + [f"- {f}" for f in findings]
    else:
        lines += ["Keine Hinweise."]
    lines += ["", "Automatischer Hinweis, keine Rechtsberatung. Befunde prüft ein Mensch."]
    report = "\n".join(lines)
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(report + "\n")
    if os.environ.get("GITHUB_ACTIONS"):
        for f in findings:
            print(f"::warning title=Rechtscheck::{f.replace('`', '')}")
    return 1 if (findings and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
