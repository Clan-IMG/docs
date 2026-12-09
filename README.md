# Clan IMG – interne Doku für Sunny

Allgemeines Hintergrundwissen über **Clan IMG** und **OPSUCHT**. Sunny, die KI-Assistentin im Auftragschat,
schlägt hier nach, wenn jemand Fragen zum Clan, zu OPSUCHT oder zum Ablauf eines Auftrags hat.

## So kommt das Wissen zu Sunny

- Es gibt nur den Branch **`main`**. Änderungen direkt dort committen.
- Der Sync-Dienst (`api.clan-img.net`, Dienst `anythingllm-sync`) liest `main` alle 10 Minuten und legt jede
  Markdown-Datei als eigenes Dokument im Dify-Wissen „Clan IMG Wissen“ an (`clanimg-<ordner>-<datei>.md`).
  Geänderte Dateien werden aktualisiert, gelöschte auch in Dify gelöscht.
- Nicht übertragen wird diese `README.md`.

## Aufbau

| Datei | Inhalt |
| --- | --- |
| `clan-img/ueber-uns.md` | Wer ist Clan IMG, Gründung, Größe |
| `clan-img/was-wir-bauen.md` | Was Clan IMG baut (Häuser, Städte, Terraforming, Redstone …) |
| `clan-img/clanplot.md` | Wo das Clanplot ist und wie man hinkommt |
| `clan-img/mitglied-werden.md` | Bewerbung, Voraussetzungen, Builder-Stufen |
| `clan-img/immomarkt.md` | Der Immomarkt von Clan IMG |
| `opsucht/opsucht.md` | Was OPSUCHT ist, CityBuild, Grundstücke |
| `opsucht/clans.md` | Was ein Clan bzw. Bauclan auf OPSUCHT ist |
| `auftrag/auftrag-anlegen.md` | Auftrag auf clan-img.net anlegen, Chat mit Sunny, Wartezeit |
| `auftrag/ablauf.md` | Was nach der Anfrage passiert: Angebot, Bau, Abnahme, Rechnung |

## Schreibregeln (damit Sunny gute Antworten findet)

- Eine Datei = ein Thema. Kurze Dateien sind besser als eine lange.
- Überschriften (`##`) als Frage formulieren, so wie Kund:innen fragen würden. Darunter eine kurze, vollständige Antwort.
- Wichtige Begriffe ausschreiben, auch Varianten (z. B. „Clanplot / Grundstück / Plot“). Das Wissen sucht nach Wörtern.
- Nur Fakten, die stimmen. Zahlen mit Stand angeben („Stand Mai 2026“).
- Links als ganze Adresse (https://…).
- Keine Passwörter, Schlüssel oder persönlichen Daten – Sunny kann alles hier an Kund:innen weitergeben.
