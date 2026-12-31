# Revisionsgeschichte

## Zugriff auf Ressourcen über Gruppen

- [Kapitel 7](chapters/07-users-permissions.qmd) zeigt die aktualisierte Gruppenliste und die Symbole für interne Websites, SaaS-Websites und Arbeitsbereiche in der neuen Reihenfolge.
- [Kapitel 3](chapters/03-saas-browser.qmd), [Kapitel 5](chapters/05-multi-account.qmd), [Kapitel 6](chapters/06-inner-sites.qmd) und der [Anhang zur Fehlerbehebung](chapters/a-troubleshooting.qmd) nennen die aktuellen Schaltflächen zum Erteilen, Prüfen und Entziehen von Zugriffsrechten.

## Anmeldeberechtigungen für Agent-Konten

- [Kapitel 7](chapters/07-users-permissions.qmd) Anhand von ChatGPT Dot und Muse zeigen die Abbildungen, wie Sie Einmallinks, befristete Links und Gerätebindungen einrichten, prüfen und widerrufen.
- [Kapitel 11](chapters/11-mcp.qmd) Vollständige URL in `SA2_LOGIN_URL` eintragen, Geräteverzeichnis beibehalten und Anmeldefehler beheben.

## 2.0.0

- Die [didaktische Prüfung](REVIEW.md) führte zur Überarbeitung von 14 Kapiteln. Eine eigenständige Bestellsuche mit drei Bildschirmaufnahmen ergänzt die Übungen.

- Die Kapitel 16–23 sind neu. Die Dateipfade der Kapitel 1–15 und die vier Ausgabeformate von Quarto bleiben bestehen.
- Installation nach Plattform gegliedert und Angaben zu Anmeldedaten, Lizenzen, Ports und Browserversionen aktualisiert. Vor dem Upgrade werden die eingebundenen Verzeichnisse der Container geprüft und die Wiederherstellung in einer isolierten Umgebung geübt.
- Das Bestellsystem verdeutlicht den Unterschied zwischen Plattformbenutzern, Kontokategorien und der Anmeldung im Fachsystem. Neue Übungen behandeln die Anordnung freigegebener Elemente, Gruppenrechte, geteilte Ansichten und die Wiedergabe nach Ressource.
- Neue Beispiele für Netzwerkisolierung, DLP, Chat, Workflows, KI-Gateway, Wissensdatenbanken, manuelle Freigaben und WebAgents. Die Abschnitte zu MCP, Skript-API und Passkeys wurden aktualisiert.
- Bildschirmaufnahmen aus der offiziellen Dokumentation ergänzt, Cover und Lesewege angepasst und Zeilenumbrüche in Tabellen und langen Befehlen im PDF verbessert.

### Umfang der Überprüfung

- `sa_doc/docs/zh` basiert auf der lokalen Dokumentation, die Basisversion ist `26ba073`.
- `sa_admin` ist die Basislinie für `2a23e49`, überprüfen Sie den Standardport von Machines.vue, den Zugriff auf die Homepage des Benutzers und WebAgents Autorität, CleanupUserSessionJob Wiedergabefrist.
- `redom` ist die Basis für `ec0e19b` und überprüft SplitViewPanel, Split-Screen-Test-Fälle und Pageshaustausch-Schnittstellen AI.

## 1.0.0

- Das Projekt ist ein Quarto Book-Projekt zu bauen.
- Das offizielle chinesische Dokument Sa2web ist in 15 Kernkapitel umstrukturiert.
- Hinzugefügt wurde die Architektur SVG, die Konfiguration HTML/PDF/DOCX/EPUB und folgendes:
