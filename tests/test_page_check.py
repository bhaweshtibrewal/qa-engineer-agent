"""The page check on the invented sample page. Browser tests run only where Playwright is installed: set PLAYWRIGHT_DIR to a
folder that has it. Without it they say SKIPPED out loud. Everything stays on 127.0.0.1."""
import functools
import os
import pathlib
import shutil
import subprocess
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills/qa-engineer-agent/scripts"
NODE = shutil.which("node")
CLEAN = """<!doctype html><html lang=en><meta name=viewport content="width=device-width"><title>x</title><h1>Fern, "and" pot: 1,234.50</h1>
<p>Everything on this page is where it should be, on every screen.</p><a href="/">Home of the shop</a>"""


def run(*args):
    r = subprocess.run([NODE, str(SCRIPTS / "page_check.mjs"), *args], capture_output=True, text=True, timeout=180)
    return r.returncode, r.stdout + r.stderr


def have_browser():
    if not NODE:
        print("SKIPPED: no node here")
        return False
    code, out = run("http://127.0.0.1:1/")
    if "Playwright is not in this project" in out or "no browser starts" in out:
        print("SKIPPED: no Playwright or browser here, page_check.mjs was not tried on a page")
        return False
    return True


def serve(folder):
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


def test_bad_input_is_never_ok():
    if not NODE:
        return print("SKIPPED: no node here")
    for args in ((), ("example",), ("file:///x",), ("http://a.example/", "--what"), ("http://a.example/", "--state", "missing.json"),
                 ("http://a.example/", "--shots", str(SCRIPTS)), ("http://a.example/", "--max-links", "ten")):
        code, out = run(*args)
        assert code == 2 and "NOT CHECKED" in out, (args, out)


def test_sample_page_shows_every_planted_fault():
    if not have_browser():
        return
    srv, url = serve(SCRIPTS / "sample-page")
    with tempfile.TemporaryDirectory() as d:
        shots = pathlib.Path(d) / "shots, one"
        code, out = run(url, "--shots", str(shots))
        srv.shutdown()
        assert code == 1 and "1 page, 12 FAIL, 2 LOOK" in out, out
        for words in ('sideways: div "Large, 36 a month"', 'cut off: p.badge', "field without a label", "without a name", "too small to tap",
                      "picture does not load", "dead links: /a (404); /b (404)", 'button.buy "Start my box" (under div.cookie', "158 of 342", "does it tell the visitor"):
            assert words in out, words + "\n" + out
        assert (shots / "home-phone.png").stat().st_size > 1000


def test_clean_page_and_dead_server():
    if not have_browser():
        return
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "index.html").write_text(CLEAN, encoding="utf-8")
        srv, url = serve(d)
        code, out = run(url)
        assert code == 0 and "0 FAIL, 0 LOOK" in out and "Not seen" in out, out
        code, out = run(url + "gone")
        srv.shutdown()
        assert code == 2 and "answers 404" in out and "no page opened" in out, out
        srv.server_close()
        code, out = run(url)
        assert code == 2, out


LONG = """<!doctype html><html lang=en><meta name=viewport content="width=device-width"><title>x</title><style>body{margin:0}
.cookie{position:fixed;left:0;right:0;bottom:0;height:90px;background:#ddd}.panel{height:100px;overflow:auto}</style><h1>A long page about ferns</h1>
<p>Everything on this page can be read, on every screen.</p>
<button id=middle style="display:block;margin-top:1200px;height:40px">Read more ferns</button>
<div class=panel><p style="height:900px">Rules of the shop.</p><button id=inside style="height:40px">Print the rules</button></div>
<button id=buy style="display:block;margin-top:900px;height:40px">Buy the fern now</button>%s</html>"""


def test_a_covered_button_below_the_first_screen_is_found():
    # A blind reader of 2026-12-31: a cookie bar lay over the only Buy button at the end of the page and nothing was said.
    if not have_browser():
        return
    with tempfile.TemporaryDirectory() as d:
        page = pathlib.Path(d) / "index.html"
        page.write_text(LONG % "<div class=cookie>We use cookies.</div>", encoding="utf-8")
        srv, url = serve(d)
        code, out = run(url)
        page.write_text(LONG % "<div style='height:120px'></div><div class=cookie>We use cookies.</div>", encoding="utf-8")
        free, quiet = run(url)
        srv.shutdown()
    line = [x for x in out.splitlines() if "covered, cannot be pressed" in x]
    assert code == 1 and line and 'button#buy "Buy the fern now" (under div.cookie "We use cookies." at the end of the scroll)' in line[0], out
    assert "#middle" not in out and "#inside" not in out, out  # these come free when you scroll
    assert free == 0 and "covered" not in quiet, quiet
