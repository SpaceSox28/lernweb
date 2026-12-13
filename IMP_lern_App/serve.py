#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kleiner lokaler Server fuer die Lernwebsite (nur fuer die Entwicklung).

Aufruf:
    python3 serve.py
    python3 serve.py --no-open
    python3 serve.py --port 8080

Baut content/index.json bei jedem Start und bei jedem Abruf der Liste neu.
Auf GitHub Pages erledigt das die GitHub-Action .github/workflows/pages.yml.
"""

import argparse
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))

from build_index import build_index  # noqa: E402


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):  # noqa: N802
        # Datei in content/ legen -> Browser neu laden -> fertig.
        if self.path.split("?")[0] == "/content/index.json":
            try:
                build_index(quiet=True)
            except Exception:
                pass
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 64


def main():
    parser = argparse.ArgumentParser(description="Lokaler Server fuer die Lernwebsite")
    parser.add_argument("--port", type=int, default=8000, help="Startport (Standard: 8000)")
    parser.add_argument("--no-open", action="store_true", help="Browser nicht oeffnen")
    args = parser.parse_args()

    print()
    print("  Lernwerk wird gestartet ...")
    build_index()
    print()

    server = None
    port = args.port
    for kandidat in range(args.port, args.port + 20):
        try:
            server = Server(("127.0.0.1", kandidat), Handler)
            port = kandidat
            break
        except OSError:
            continue

    if server is None:
        print("  Kein freier Port gefunden. Bitte mit --port einen anderen Port waehlen.")
        return

    url = "http://127.0.0.1:%d/" % port
    print("  Adresse:  %s" % url)
    print("  Beenden:  Strg + C")
    print()

    if not args.no_open:
        threading.Timer(0.7, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server beendet. Bis zum naechsten Mal!")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
