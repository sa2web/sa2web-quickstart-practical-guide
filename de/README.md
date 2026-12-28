# Sa2web Schnellstart und Praxisleitfaden · Zweite Auflage

Beginnen Sie mit der [Einführung](index.qmd). Begleiten Sie ein Supportteam beim Einrichten des Bestellsystems, beim Prüfen von Berechtigungen und Sitzungen und beim Automatisieren von Suchanfragen.

## Bestellsuche

Öffnen Sie die [Übungsseite](labs/orders.html) und suchen Sie nach A100, B200 und Z999. Die Daten sind frei erfunden. Beim Neuladen der Seite wird der Entwurf gelöscht. Für Aufzeichnungen und Agenten benötigen Sie einen Testserver, den die Browserinstanz erreichen kann.

## Wegweiser

| Teil | Kapitel | Übungen und Referenzen |
|---|---|---|
| Bereitstellung und Anwendungszugriff | 1–7 | [Sa2web installieren und Lizenz registrieren](chapters/01-install-deploy.qmd) · [Keeper verbinden und Cloud-Browsing aktivieren](chapters/02-cloud-browser.qmd) · [Dem Support Zugriff auf Bestellungen geben](chapters/03-saas-browser.qmd) |
| Zugriffsschutz und Anpassung | 8–13 | [Zieladressen schützen](chapters/08-target-url-protection.qmd) · [Sitzungen aufzeichnen und prüfen](chapters/10-record-replay.qmd) · [Einen externen Agenten über MCP anbinden](chapters/11-mcp.qmd) |
| Entwicklung und Authentifizierung | 14–15 | [Referenz der Skript-API](chapters/14-script-api.qmd) · [Mit Passkey anmelden und Gerät wechseln](chapters/15-passkey.qmd) |
| Netzwerk, Datenschutz und Zusammenarbeit | 16–18 | [Isolierte Netzwerke und Proxy-Routen prüfen](chapters/16-network.qmd) · [Datenabfluss mit DLP verhindern](chapters/17-dlp.qmd) · [Chat und Benachrichtigungen aktivieren](chapters/18-chat.qmd) |
| Automatisierung und Agenten | 19–22 | [Abläufe aufzeichnen und automatisieren](chapters/19-workflow.qmd) · [KI-Gateway anbinden und die aktuelle Seite bearbeiten](chapters/20-agent.qmd) · [Antworten mit der Wissensdatenbank entwerfen und freigeben lassen](chapters/21-knowledge.qmd) · [Mit WebAgents Meldungen zweier Websites vergleichen](chapters/22-webagents.qmd) |
| Betrieb und Anhänge | 23 + A, B | [Überwachung, Sicherungen und Upgrades testen](chapters/23-operations.qmd) · [Fehlerbehebung](chapters/a-troubleshooting.qmd) · [Glossar](chapters/b-glossary.qmd) |

Prüfen Sie bei vorhandenen Installationen den Installationspfad und den Keeper-Port. Bei Neuinstallationen ist `6061` voreingestellt.

## Buch prüfen und erstellen

Führen Sie den Befehl im Verzeichnis `de/` aus. Quarto speichert HTML, PDF, DOCX und EPUB in `_book/`. Für PDF benötigen Sie XeLaTeX, fvextra, Noto Sans und Noto Sans Mono.

```bash
bash scripts/render.sh
```

Für HTML allein genügt `quarto render --to html`. Mit `--no-clean` bleiben die übrigen Formate erhalten. Die lokale Vorschau starten Sie mit `quarto preview`.

## Quellen und Überarbeitung

[Originaldokumentation](https://www.sa2web.com/docs/zh/) · [Didaktische Prüfung](REVIEW.md) · [Änderungsverlauf](CHANGELOG.md)
