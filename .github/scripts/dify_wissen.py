"""Alle Markdown-Dateien des Repos → Dify-Wissen (Knowledge API). Läuft in der GitHub Action.

- Jede Datei wird ein Dokument, Name = Pfad mit „-“ statt „/“ (clan-img/ueber-uns.md → clan-img-ueber-uns.md).
- Vorhandene Dokumente mit gleichem Namen werden aktualisiert, neue angelegt.
- .md-Dokumente im Wissen, die es im Repo nicht mehr gibt, werden gelöscht. Andere Dateien (PDF …) bleiben.
- Leeres Wissen: erstes Dokument mit „Hohe Qualität“; ohne Embedding-Modell in Dify automatisch „Wirtschaftlich“.
"""
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

API = os.environ["DIFY_API_URL"].rstrip("/")
DATASET = os.environ["DIFY_DATASET_ID"].strip()
KEY = os.environ.get("DIFY_KNOWLEDGE_API_KEY", "").strip()
BASE = f"{API}/datasets/{DATASET}"
SKIP_DIRS = {".git", ".github"}


def call(method: str, url: str, body: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
        # Cloudflare vor dify.clan-img.net sperrt den Standard-User-Agent von Python (Fehler 1010)
        "User-Agent": "clan-img-docs-action/1.0 (+https://github.com/Clan-IMG/docs)", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            raw = res.read()
            return res.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as err:
        raw = err.read().decode(errors="replace")
        try:
            return err.code, json.loads(raw)
        except ValueError:
            return err.code, {"message": raw[:300]}


def documents() -> dict[str, str]:
    out, page = {}, 1
    while True:
        status, data = call("GET", f"{BASE}/documents?page={page}&limit=100")
        if status != 200:
            sys.exit(f"Dokumente lesen fehlgeschlagen ({status}): {data}")
        for doc in data.get("data") or []:
            out[str(doc.get("name") or "")] = str(doc["id"])
        if not data.get("has_more"):
            return out
        page += 1


def files() -> dict[str, str]:
    root = pathlib.Path(".")
    out = {}
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        out[str(path).replace("/", "-")] = path.read_text(encoding="utf-8")
    return out


def create(name: str, text: str) -> tuple[int, dict]:
    body = {"name": name, "text": text, "process_rule": {"mode": "automatic"}}
    status, info = call("GET", BASE)
    technique = info.get("indexing_technique") if status == 200 else None
    if technique:
        # Dify verlangt das Feld bei jedem Anlegen, nicht nur beim ersten Dokument.
        return call("POST", f"{BASE}/document/create-by-text", {**body, "indexing_technique": technique})
    status, data = call("POST", f"{BASE}/document/create-by-text", {**body, "indexing_technique": "high_quality"})
    if status == 400 and data.get("code") == "provider_not_initialize":
        print("Kein Embedding-Modell in Dify → Wissen nutzt „Wirtschaftlich“ (Stichwortsuche)")
        status, data = call("POST", f"{BASE}/document/create-by-text", {**body, "indexing_technique": "economy"})
    return status, data


def main() -> None:
    if not KEY:
        sys.exit("DIFY_KNOWLEDGE_API_KEY fehlt in der Umgebung „sync“ (Settings → Environments → sync → Secrets)")
    wanted = files()
    if not wanted:
        sys.exit("Keine Markdown-Dateien gefunden – nichts geändert")
    existing = documents()
    failed = 0
    for name, text in wanted.items():
        if name in existing:
            status, data = call("POST", f"{BASE}/documents/{existing[name]}/update-by-text", {"name": name, "text": text})
            action = "aktualisiert"
        else:
            status, data = create(name, text)
            action = "angelegt"
        if status >= 400:
            failed += 1
            print(f"FEHLER {name} ({status}): {data.get('code', '')} {data.get('message', '')}")
        else:
            print(f"{action}: {name}")
    for name, doc_id in existing.items():
        if name.endswith(".md") and name not in wanted:
            status, _ = call("DELETE", f"{BASE}/documents/{doc_id}")
            print(f"gelöscht: {name} ({status})")
    if failed:
        sys.exit(f"{failed} Datei(en) nicht übertragen")


if __name__ == "__main__":
    main()
