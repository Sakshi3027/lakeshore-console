"""Serve the console against a running lakeshore pipeline.

    ../lakeshore/.venv/bin/python live/serve.py            # then open http://localhost:8800/prototype/?live=1

Samples lakeshore's status every two seconds with the same sampler `lakeshore status`
uses, keeps fifteen minutes of history, and serves the console with /api/status.
Needs the lakeshore package importable (run it with lakeshore's virtualenv).
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import threading
import time
from dataclasses import asdict
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from model import build

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"


class Live:
    def __init__(self, every: float, threshold: float):
        from lakeshore import status  # noqa: PLC0415 - only needed when serving live

        self.sampler = status.Sampler()
        self.every, self.threshold = every, threshold
        self.history = collections.deque(maxlen=int(900 / every))
        self.latest = None
        self.lock = threading.Lock()

    def run(self):
        while True:
            t0 = time.time()
            try:
                raw = self.fill(asdict(self.sampler.sample()))
                model = build(raw, threshold=self.threshold)
            except Exception as exc:  # noqa: BLE001 - keep serving whatever we can
                model = {"error": f"{type(exc).__name__}: {exc}"}
            with self.lock:
                self.latest = model
                if "tables" in model:
                    self.history.append({"t": t0, "tables": {r["name"]: r["behind"] for r in model["tables"]}})
            time.sleep(max(0.0, self.every - (time.time() - t0)))

    def fill(self, raw):
        """When the lake can't be read, its freshness is unknown, but not unbounded: the lake
        holds at least what it held at the last good sample. Measure from that and say "at least"."""
        import datetime as dt  # noqa: PLC0415

        if raw.get("writer"):
            self.known = {"writer": raw["writer"], "mirrors": raw.get("mirrors", {})}
            return raw
        known = getattr(self, "known", None)
        src = raw.get("source_newest")
        if not known or not src:
            return raw
        src_t = dt.datetime.fromisoformat(src)
        def since(ts):
            return round(max(0.0, (src_t - dt.datetime.fromisoformat(ts)).total_seconds()), 3) if ts else None
        raw["freshness"] = {"changelog": since(known["writer"].get("newest_commit"))}
        raw["freshness"] |= {t: since(m.get("newest_commit")) for t, m in known["mirrors"].items()}
        raw["writer"] = known["writer"]
        raw["estimated"] = True
        return raw

    def payload(self):
        with self.lock:
            return {"model": self.latest, "history": list(self.history)}


def handler(live: Live):
    class H(SimpleHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            if self.path.startswith("/api/status"):
                body = json.dumps(live.payload()).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)
                return
            super().do_GET()

        def log_message(self, *_):
            pass

    return partial(H, directory=str(DOCS))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8800)
    ap.add_argument("--every", type=float, default=2.0)
    ap.add_argument("--threshold", type=float, default=30.0, help="seconds behind before a table counts as behind")
    args = ap.parse_args()
    live = Live(args.every, args.threshold)
    threading.Thread(target=live.run, daemon=True).start()
    print(f"console: http://localhost:{args.port}/prototype/?live=1")
    ThreadingHTTPServer(("", args.port), handler(live)).serve_forever()


if __name__ == "__main__":
    main()
