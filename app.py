"""Quant Python typing trainer. Run `python app.py`, then use the page it opens.

The server listens on this computer only. It runs the code you write in the
practice page, so requests need a per-start token and a localhost Host header.
"""

import argparse
import json
import re
import secrets
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 20
MAX_BODY = 200_000
MAX_PROGRESS = 5_000_000
PROGRESS = ROOT / "progress.json"

RUNNER = """\
import re
ns = {"__name__": "__main__"}
sources = {}
for name in ("your_code.py", "checks.py"):
    with open(name, encoding="utf-8") as f:
        sources[name] = f.read()
# Importing pandas is slow, so skip it for code that does not mention np or pd.
if re.search(r"\\b(np|pd)\\b", "".join(sources.values())):
    import numpy as np
    import pandas as pd
    ns.update(np=np, pd=pd)
for name, source in sources.items():
    exec(compile(source, name, "exec"), ns)
print("MARKER")
"""


def load_snippets(folder: Path = ROOT / "snippets") -> list[dict]:
    """Parse the snippet files; the format is described in the README."""
    snippets = []
    for path in sorted(folder.glob("*.txt")):
        topic = path.stem.split("_", 1)[1].replace("_", " ")
        for block in re.split(r"^=== ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
            head, *parts = re.split(r"^--- (\w+)\n", block, flags=re.M)
            part = {name: text.strip("\n") for name, text in zip(parts[::2], parts[1::2])}
            first, *fields = head.splitlines()
            slug, title = (part.strip() for part in first.split("|", 1))
            meta = dict(line.split(": ", 1) for line in fields)
            snippets.append({
                "id": slug, "title": title, "topic": topic,
                "prompt": meta["prompt"], "r": meta.get("r", ""),
                "code": part["code"], "tests": part["tests"],
                # Lessons have the first four, bug hunts have why and bug.
                **{k: part.get(k, "") for k in ("learn", "predict", "answer", "why", "bug")},
                "read": dict(line.split(": ", 1) for line in part.get("read", "").splitlines()),
            })
    ids = [s["id"] for s in snippets]
    if len(ids) != len(set(ids)):
        raise ValueError("snippet ids must be unique")
    return snippets


def run_code(code: str, tests: str) -> dict:
    """Run code and then its tests in a fresh Python process."""
    marker = secrets.token_hex(8)
    with tempfile.TemporaryDirectory() as tmp:
        files = {
            "your_code.py": code, "checks.py": tests,
            "run_checks.py": RUNNER.replace("MARKER", marker),
        }
        for name, text in files.items():
            (Path(tmp) / name).write_text(text, encoding="utf-8")
        try:
            done = subprocess.run(
                [sys.executable, "-X", "utf8", "run_checks.py"], cwd=tmp, timeout=TIMEOUT,
                capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL,
            )
        except subprocess.TimeoutExpired:
            return {"ok": False, "output": f"Stopped after {TIMEOUT} seconds. Is there an endless loop?"}
    ok = done.returncode == 0 and done.stdout.rstrip().endswith(marker)
    output = done.stdout.replace(marker, "").strip()
    if not ok:
        # Drop the runner's own frame, so the traceback starts at the user's code.
        error = re.sub(r'  File "[^"]*run_checks\.py".*\n(?:    .*\n)*', "", done.stderr)
        output = f"{output}\n{error.strip()}".strip() or "The code exited before the tests ran."
    return {"ok": ok, "output": output[-6000:]}


def read_progress(path: Path = PROGRESS) -> str:
    """The saved progress as JSON text, or "null" if there is none yet."""
    try:
        text = path.read_text(encoding="utf-8")
        return text if isinstance(json.loads(text), dict) else "null"
    except (OSError, ValueError):
        return "null"


def write_progress(data: dict, path: Path = PROGRESS) -> None:
    """Replace the progress file in one step, so a crash never leaves half a file."""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data), encoding="utf-8")
    tmp.replace(path)


def make_handler(token: str, port: int, progress: Path = PROGRESS):
    snippets = load_snippets()
    by_id = {s["id"]: s for s in snippets}
    data = json.dumps({"token": token, "snippets": snippets}).replace("<", "\\u003c")
    page = (ROOT / "index.html").read_text(encoding="utf-8").replace("__DATA__", data)
    lock = threading.Lock()
    hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status: int, body: bytes, kind: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            if self.headers.get("Host") not in hosts:
                self.reply(403, b"forbidden", "text/plain")
            elif self.path == "/":
                with lock:
                    saved = read_progress(progress).replace("<", "\\u003c")
                self.reply(200, page.replace("__PROGRESS__", saved).encode(), "text/html")
            else:
                self.reply(404, b"not found", "text/plain")

        def do_POST(self) -> None:
            sent = self.headers.get("X-Token", "")
            if self.headers.get("Host") not in hosts or not secrets.compare_digest(sent.encode(), token.encode()):
                return self.reply(403, b"forbidden", "text/plain")
            try:
                size = int(self.headers.get("Content-Length", 0))
                if not 0 < size <= (MAX_PROGRESS if self.path == "/save" else MAX_BODY):
                    raise ValueError("bad size")
                body = json.loads(self.rfile.read(size))
                if self.path == "/save":
                    if not isinstance(body, dict):
                        raise TypeError("progress must be an object")
                    with lock:
                        write_progress(body, progress)
                    return self.reply(200, b"{}", "application/json")
                snippet, code = by_id[body["id"]], str(body["code"])
            except (ValueError, KeyError, TypeError):
                return self.reply(400, b"bad request", "text/plain")
            result = run_code(code, snippet["tests"])
            self.reply(200, json.dumps(result).encode(), "application/json")

        def log_message(self, *args) -> None:
            pass

    return Handler


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    try:
        import numpy, pandas, pytest  # noqa: F401, E401
    except ImportError as e:
        sys.exit(f"{e}. Run: {sys.executable} -m pip install -r requirements.txt")
    handler = make_handler(secrets.token_urlsafe(24), args.port)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"Typing trainer on {url} (Ctrl+C to stop)", flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
