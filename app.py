from __future__ import annotations

import argparse
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from src.lineage_guard.analyzer import analyze_catalog
from src.lineage_guard.datahub_client import load_datahub_catalog


ROOT = Path(__file__).resolve().parent
SAMPLE_PATH = ROOT / "data" / "sample_metadata.json"
WEB_ROOT = ROOT / "web"


def load_catalog(use_datahub: bool = False) -> dict:
    if use_datahub:
        return load_datahub_catalog()
    return json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def do_GET(self) -> None:
        route = urlparse(self.path).path
        if route == "/api/report":
            self.send_json(analyze_catalog(load_catalog()))
            return
        if route == "/api/catalog":
            self.send_json(load_catalog())
            return
        super().do_GET()

    def send_json(self, payload: dict) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def print_report(use_datahub: bool) -> None:
    report = analyze_catalog(load_catalog(use_datahub=use_datahub))
    print(json.dumps(report, indent=2))


def serve(host: str, port: int) -> None:
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Lineage Guard running at http://{host}:{port}")
    server.serve_forever()


def main() -> None:
    parser = argparse.ArgumentParser(description="DataHub Lineage Guard")
    subparsers = parser.add_subparsers(dest="command", required=True)

    report_parser = subparsers.add_parser("report", help="Print risk report JSON")
    report_parser.add_argument("--datahub", action="store_true", help="Load datasets from DATAHUB_GMS_URL")

    serve_parser = subparsers.add_parser("serve", help="Run local dashboard")
    serve_parser.add_argument("--host", default="127.0.0.1")
    serve_parser.add_argument("--port", default=8765, type=int)

    args = parser.parse_args()
    if args.command == "report":
        print_report(use_datahub=args.datahub)
    elif args.command == "serve":
        serve(host=args.host, port=args.port)


if __name__ == "__main__":
    main()
