# Änderungsprotokoll

## 2026-12-31 – Kürzerer Seitenfuß (KI-unterstützt, Claude)

- **Prompt:**
  > bei dieser seite -  fehlt das menü. Weiters ist der foot aller seiten überladen. https://ai.dangulea.at/ und obsidian.dangulea.at sind nicht gut eingebaut und nicht überall verlinkt, wo sie es sein sollten und die menüs fehlen.
- `index.html`, `impressum.html`, `datenschutz.html`, `demonstrator/index.html`, `styles.css`: Der Seitenfuß enthält nur noch Kontakt, die beiden anderen Websites, Impressum, Datenschutz und die KI-Offenlegung; die Schrift ist größer und dunkler.
- Warum: Der Seitenfuß war überladen. Die Angaben zu Manus und zur Projektverantwortung stehen weiterhin in `AI_USAGE.md`, die Herkunftsnachweise in `PROVENANCE.md`.

## 2026-12-30 – Verweis auf das Governed Coding Playbook (KI-unterstützt, Claude)

- **Prompt:**
  > Könntest du das governed coding playbook artefakt so wie es jetzt aussieht auf einer dafür erstellten seite - beachte das erstellte design für die neue ressourcen-seite - veröffentlichen. Evtl. Auch auf digitalpath und den beiden coolwebtoday seiten.
- `index.html`: Laboreintrag DP—17 „Governed Coding Playbook“ mit Link auf die vollständige Fassung; Zähler angepasst.
- Warum: Der vollständige Text steht nur auf dangulea.at, damit es eine maßgebliche Fassung gibt. KI-Einsatz, Lizenz und offener Prüfstand sind im Eintrag genannt.

## 2026-12-24 – Virtual User AI als öffentliche Projektseite

- `virtual-user-ai.html`: eigenständige Projektbeschreibung mit nachvollziehbarem Teststand, Grenzen, Quellen, semantischen/strukturierten Daten, Canonical und Social-Media-Vorschau.
- `index.html`: bestehender DP—07-Laboreintrag verlinkt auf die Projektseite und benennt die Entwicklungsstufe. `sitemap.xml`: kanonische öffentliche URL ergänzt. `assets/og-virtual-user-ai.jpg`: lokale 1200×630 Konzeptgrafik.
- Der Betreiber genehmigte die Veröffentlichung als Entwicklungsprojekt, nicht als Produktrelease. Keine privaten Paket-Downloads, neue Integrationen oder Kontenänderungen. KI-gestützte Erstellung in `AI_USAGE.md` dokumentiert.

## 2026-12-22 – Link zu den freien Terminen

- `index.html`: Im Ablauf-Schritt „Termin“ führt der Link „Freie Termine ansehen“ zu https://www.coolwebtoday.org/termin.html. Dort stehen der aktuelle TERMINO-Link und das Formular für einen eigenen Terminvorschlag.
- Warum: Der TERMINO-Link ändert sich mit jeder neuen Buchungsliste. Er wird nur auf coolwebtoday.org gepflegt, digitalpath.at verlinkt auf die feste Terminseite.

## 2026-12-22 – Fragebogen für Digitalisierungsvorhaben als PDF (KI-unterstützt, Claude)

- `assets/fragebogen-digitalisierungsvorhaben.pdf`, `index.html`: ausfüllbares PDF, verlinkt im Bereich „Zusammenarbeit“.
- Datenschutz: Absatz zu Zweck, Rechtsgrundlage und Löschfrist der Angaben aus dem Fragebogen.
- Warum: Wer ein Vorhaben hat, kann es in etwa zehn Minuten strukturiert beschreiben. Das PDF ist ausfüllbar und überträgt selbst nichts; es wird per E-Mail zurückgeschickt.

## 2026-12-17 – Kauf anfragen und Ablauf in fünf Schritten

- `index.html`: Button „Kauf anfragen“ und E-Mail-Betreff „Kaufanfrage: …“ wie auf coolwebtoday.org. Unter dem Preishinweis stehen die fünf Schritte Kauf anfragen, Angebot, Annahme mit Vertragsbestätigung, Termin, Rechnung; dazu der Hinweis auf AGB und Widerrufsbelehrung von coolwebtoday.org.
- Warum: Beide Seiten beschreiben denselben Ablauf mit denselben Worten, passend zu AGB Punkt 2 und 4.

## 2026-12-17 – Direktkauf vorübergehend gesperrt, unverbindliche Anfrage

### Was geändert wurde

- `index.html`: Alle sieben Journeys haben statt „Auf Gumroad kaufen“ den Button „Unverbindlich anfragen“ (E-Mail) und das Schild „Unverbindliche Anfrage“. Der Preishinweis sagt, dass die Mindestpreise der Orientierung dienen, der verbindliche Gesamtpreis vor einem Vertragsabschluss mitgeteilt wird und der Direktkauf vorübergehend nicht freigegeben ist. Er verweist auf AGB und Widerrufsbelehrung von coolwebtoday.org. Der vorherige Eintrag (Direktkauf über Gumroad) ist damit überholt.

### Warum

- Auf coolwebtoday.org hat der Betreiber am 17.12.2026 den Direktkauf gesperrt, bis Leistungsformat bei Gumroad, Vertragsrolle, Endpreis und Rücktrittsfunktion geklärt sind. digitalpath.at folgt dem, damit beide Seiten dasselbe sagen.
- Gumroad schließt laut seiner Hilfe Dienstleistungen vor Ort und länger dauernde Dienstleistungsverträge aus (https://gumroad.com/help/article/70-can-i-sell-services). Seit 1. Oktober 2026 verlangt § 13a FAGG für online geschlossene Verbraucherverträge eine Rücktrittsfunktion „Vertrag widerrufen“; Verträge, die nur per E-Mail geschlossen werden, sind davon nicht erfasst (WKO, „Der Widerrufsbutton im Webshop“, https://www.wko.at/internetrecht/e-commerce-widerrufsbutton-webshop). Im Gumroad-Checkout kommen für Käufe aus Österreich 20 % Umsatzsteuer zum angezeigten Preis dazu.

## 2026-12-17 – Journeys direkt auf Gumroad kaufen, Termin über TERMINO

### Was geändert wurde

- `index.html`: Alle sieben Journeys haben statt „Anfrage senden“ den Button „Auf Gumroad kaufen“ (Produktseite im Gumroad-Shop aladen.at) und das Schild „Direkt buchbar“ statt „Gumroad-Kaufbutton auf Anfrage“.
- `index.html`, Preishinweis: Statt Anfrage, Prüfung und Kaufbutton beschreibt er den Ablauf in drei Schritten: kaufen und im Checkout freiwillig Wunschtermine und Vorhaben eintragen; Termin auf TERMINO wählen, freigegeben jeweils eine Woche im Voraus, oder einen Vorschlag schicken; Bestätigung per E-Mail.

### Warum

- Der Betreiber hat festgelegt, dass Journeys direkt gekauft werden und der Termin danach über TERMINO vereinbart wird. coolwebtoday.org und die Gumroad-Produktseiten beschreiben denselben Ablauf.

## 2026-12-17 – Alle Journeys anfragbar, Hinweis zum Ideen-Steckbrief

### Was geändert wurde

- `index.html`: „Wissen zur Idee ordnen“ (105 €), „Einen klickbaren Prototyp bauen und testen“ (205 €) und „Die eigene Arbeit mitgestalten“ (155 €) stehen nicht mehr als „In Vorbereitung“ und „Noch nicht kaufbar“, sondern mit Mindestpreis pro Person, Status „Gumroad-Kaufbutton auf Anfrage“ und Button „Anfrage senden“ wie die übrigen Journeys.
- `index.html`: Bei „Eine Idee klären“ steht, dass der Ideen-Steckbrief auf coolwebtoday.org kostenlos selbst ausgefüllt werden kann und was die Journey darüber hinaus bietet.

### Warum

- Die drei Journeys waren im Gumroad-Shop aladen.at und auf coolwebtoday.org bereits buchbar, hier aber als „noch nicht kaufbar“ markiert. Der Betreiber hat festgelegt, dass alle Journeys über Gumroad buchbar sind und überall die Mindestpreise von aladen.at gelten.
- Der Ideen-Steckbrief führt kostenlos zum selben Ergebnis, das „Eine Idee klären“ verspricht. Der Hinweis macht den Unterschied sichtbar: die gemeinsame Prüfung der Annahmen und die Schärfung des ersten Schritts.

## 2026-11-16 – Hinweis „im Aufbau“

### Was geändert wurde

- `index.html`, `demonstrator/index.html`, `impressum.html`, `datenschutz.html`: Unter der Kopfzeile steht auf jeder Seite der Hinweis „Diese Website ist noch im Aufbau. Inhalte und Funktionen werden laufend ergänzt und verbessert.“, gleichlautend mit dangulea.at. Stile in `styles.css` und im eingebetteten CSS von `index.html`.

### Warum

- Auf Wunsch des Betreibers tragen alle eigenen Websites denselben Hinweis zum Entwicklungsstand. Das macht sichtbar, dass Inhalte und Funktionen sich noch ändern.

## 2026-11-16 – Satz zur Verbraucherschlichtung entfernt

### Was geändert wurde

- `impressum.html`: Der Abschnitt „Verbraucherschlichtung“ mit dem Satz „Ich bin weder bereit noch verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.“ ist entfernt.

### Warum

- Die Formulierung stammt aus dem deutschen Verbraucherstreitbeilegungsgesetz (§ 36 VSBG). Für ein österreichisches Einzelunternehmen gilt das Alternative-Streitbeilegung-Gesetz (AStG). Nach § 19 AStG muss nur informieren, wer sich zur Teilnahme an Schlichtungsverfahren verpflichtet hat oder gesetzlich dazu verpflichtet ist. Wer das nicht ist, braucht vorab keinen Hinweis auf der Website (WKO, „Alternative Streitbeilegung in Verbraucherangelegenheiten“).
- Ob im Einzelfall eine Schlichtung in Frage kommt, bleibt damit offen. Der Satz legte das vorab unnötig und schroff ablehnend fest. Kommt es zu einem konkreten Streitfall, der sich nicht direkt lösen lässt, ist dann zu sagen, ob man an einem Verfahren teilnimmt (§ 19 Abs. 3 AStG).
- Auf Rückfrage des Betreibers, der den Satz für unsicher und unpassend formuliert hielt.

## 2026-11-16 – Lokale Schriften, Impressum, Datenschutzerklärung, Datenschutzhinweis

### Was geändert wurde

- **Schriften lokal:** `demonstrator/index.html` lud DM Sans, Manrope und DM Mono von `fonts.googleapis.com`/`fonts.gstatic.com`. Die Schriften liegen jetzt unter `assets/fonts/` (Fontsource 5.3.0, je Latin und Latin Extended, SIL Open Font License 1.1 in `assets/fonts/OFL-*.txt`). `fonts.css` bindet sie ein, verwendet von der Startseite und vom Demonstrator. Die Startseite nutzte dieselben Schriftnamen bisher ohne Einbindung und fiel auf Systemschriften zurück; jetzt erscheint sie in der gestalteten Schrift.
- **Demonstrator speichert nicht mehr beim bloßen Aufruf:** `demonstrator/demonstrator.js` hat Beispieldaten beim ersten Öffnen sofort in den localStorage geschrieben. Jetzt bleiben sie im Arbeitsspeicher; gespeichert wird erst bei der ersten eigenen Aktion. Statustext und Erklärung im Demonstrator sind angepasst.
- **Impressum (`impressum.html`) und Datenschutzerklärung (`datenschutz.html`) neu**, verlinkt im Footer der Start- und der Demonstratorseite. Die Angaben entsprechen denen der übrigen eigenen Websites (Medieninhaber, Gewerbeberechtigungen, Behörde, Kammer, Kleinunternehmerregelung). Die Datenschutzerklärung beschreibt Hosting über GitHub Pages, lokale Schriften, die localStorage-Schlüssel des Demonstrators, den Datenschutzhinweis, Mitwirken über GitHub, E-Mail-Kontakt und Betroffenenrechte.
- **Datenschutzhinweis:** `script.js` zeigt am unteren Rand einen Hinweis ohne Einwilligungsabfrage. „Verstanden“ speichert im localStorage `dp.datenschutzhinweis.v1` = `geschlossen`. Stile in `styles.css` und im eingebetteten CSS von `index.html`.
- `README.md`: Abschnitt zu Webfonts und Aufbau aktualisiert.

### Warum

- Am 16.11.2026 wurden alle eigenen Websites live geprüft (Cookies, Browser-Speicher, angefragte Hosts). Anlass war, dass dangulea.at Schriftarten bis dahin von Google-Servern geladen hatte.
- **Google Fonts:** Beim Laden von Google-Servern erhält Google die IP-Adresse der Besucherinnen und Besucher. Gerichte (u. a. LG München I, 2022) haben das ohne Einwilligung als unzulässig bewertet. Lokal ausgelieferte Schriften vermeiden diese Übermittlung vollständig.
- **Speichern beim Aufruf:** Nach § 165 Abs. 3 TKG 2021 (Umsetzung von Art. 5 Abs. 3 der ePrivacy-Richtlinie 2002/58/EG) ist Speichern im Endgerät ohne Einwilligung nur zulässig, soweit es für einen ausdrücklich gewünschten Dienst unbedingt erforderlich ist. Beispieldaten beim bloßen Öffnen abzulegen, ist dafür nicht nötig. Jetzt geschieht es erst, wenn jemand den Demonstrator tatsächlich benutzt.
- **Impressum und Datenschutzerklärung fehlten:** Die Seite gab bisher weder Anbieterangaben (§ 5 ECG, § 25 MedienG) noch Informationen nach Art. 13 DSGVO (Hosting, Server-Logdaten, Drittlandübermittlung). Beide Seiten antworteten mit 404.
- **Datenschutzhinweis:** Auf Wunsch des Betreibers einheitlich auf allen eigenen Seiten eingeführt. Eine Einwilligung wird bewusst nicht abgefragt, weil die Seite nichts einsetzt, das eine erfordert. Das Merken des Schließens ist in der Datenschutzerklärung offengelegt.

### Offen

- Der neue Stand ist noch nicht ML-DSA-attestiert. Die Signatur erfolgt wie vorgesehen durch den Maintainer nach dem Merge (siehe `provenance/README.md`).
