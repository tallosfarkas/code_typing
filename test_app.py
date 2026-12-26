import re
from concurrent.futures import ThreadPoolExecutor

import pytest

from app import ROOT, load_snippets, make_handler, run_code

ALL = load_snippets()
BUGS = [s for s in ALL if s["bug"]]
SNIPPETS = [s for s in ALL if not s["bug"]]
BLANK = re.compile("«(.*?)»")


def plain(code):
    return BLANK.sub(r"\1", code)


def test_every_solution_passes_its_tests():
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda s: run_code(plain(s["code"]), s["tests"]), ALL))
    failed = {s["id"]: r["output"] for s, r in zip(ALL, results) if not r["ok"]}
    assert not failed


def test_every_blank_matters():
    """An empty answer must fail, otherwise the tests do not check that blank."""
    jobs = []
    for s in SNIPPETS:
        blanks = list(BLANK.finditer(s["code"]))
        assert blanks, s["id"]
        for m in blanks:
            jobs.append((s, m[1], plain(s["code"][:m.start()] + s["code"][m.end():])))
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda j: run_code(j[2], j[0]["tests"]), jobs))
    assert not [(s["id"], blank) for (s, blank, _), r in zip(jobs, results) if r["ok"]]


def test_lesson_answers_are_what_python_prints():
    lessons = [s for s in SNIPPETS if s["learn"]]
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda s: run_code(s["predict"], ""), lessons))
    for s, r in zip(lessons, results):
        assert r == {"ok": True, "output": s["answer"]}, s["id"]
        assert "\n" not in s["answer"] and s["why"], s["id"]


def test_look_ahead_is_caught():
    mutants = {
        "vol-target": ("leverage.shift(1)", "leverage"),
        "backtest": ("shift(1).fillna(0.0)", "fillna(0.0)"),
        "expanding-zscore": ("x.shift(1).expanding", "x.expanding"),
        "momentum": ("prices.shift(1)", "prices"),
        "asof-merge": ("allow_exact_matches=False", "allow_exact_matches=True"),
    }
    by_id = {s["id"]: s for s in SNIPPETS}
    for slug, (good, bad) in mutants.items():
        code = plain(by_id[slug]["code"])
        assert good in code
        assert not run_code(code.replace(good, bad), by_id[slug]["tests"])["ok"], slug


def test_bugs_run_but_give_wrong_results():
    for s in BUGS:
        result = run_code(s["bug"], s["tests"])
        assert not result["ok"], s["id"]
        assert result["output"].splitlines()[-1].startswith("AssertionError: "), result["output"]
        assert s["why"], s["id"]


def test_reading_steps_point_at_real_code():
    folder = ROOT / "reading"
    if not folder.exists():
        pytest.skip("run get_reading.py first")
    pinned = (ROOT / "reading.txt").read_text()
    for s in ALL:
        if s["read"]:
            assert s["read"].keys() == {"repo", "package", "file", "find", "ask", "answer"}, s["id"]
            assert f"{s['read']['package']}==" in pinned
            text = (folder / s["read"]["file"]).read_text(encoding="utf-8")
            assert text.count(s["read"]["find"]) >= 1, s["id"]


def test_early_exit_is_not_a_pass():
    assert not run_code("import sys; sys.exit(0)", "assert False")["ok"]


def test_snippets_are_typeable():
    for s in ALL:
        assert plain(s["code"]).isascii() and "\t" not in s["code"], s["id"]


def test_progress_is_saved_to_a_file(tmp_path):
    import json
    import threading
    import urllib.request
    from http.server import ThreadingHTTPServer

    file = tmp_path / "progress.json"
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler("tok", 0, file))
    port = server.server_address[1]
    server.RequestHandlerClass = make_handler("tok", port, file)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}"

    def post(path, body, token="tok"):
        req = urllib.request.Request(url + path, json.dumps(body).encode(), {"X-Token": token, "Content-Type": "application/json"})
        try:
            return urllib.request.urlopen(req).status
        except urllib.error.HTTPError as e:
            return e.code

    try:
        assert 'id="progress" type="application/json">null<' in urllib.request.urlopen(url).read().decode()
        assert post("/save", {"layout": "us"}, token="wrong") == 403
        assert post("/save", [1, 2]) == 400
        assert post("/save", {"layout": "us", "note": "</script>"}) == 200
        assert json.loads(file.read_text())["layout"] == "us"
        page = urllib.request.urlopen(url).read().decode()
        assert '"layout": "us"' in page and "</script>\"" not in page
    finally:
        server.shutdown()
