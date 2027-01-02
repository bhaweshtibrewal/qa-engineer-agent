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


# From an independent review on 31 December 2026.
def pages(table):
    """A small server. table: path -> (status, headers, body). Remembers what was asked for."""
    from http.server import BaseHTTPRequestHandler
    asked = []

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append((self.command, self.path, self.headers.get("Range")))
            status, headers, body = table.get(self.path.split("?")[0], (404, {}, "none"))
            self.send_response(status)
            for k, v in {"Content-Type": "text/html; charset=utf-8", "Content-Length": str(len(body.encode())), **headers}.items():
                self.send_header(k, v)
            self.end_headers()
            if self.command == "GET":
                self.wfile.write(body.encode())
        do_HEAD = do_GET

        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}", asked


def test_an_address_that_leads_elsewhere_is_not_a_clean_page():
    if not have_browser():
        return
    srv, at, _ = pages({"/app": (302, {"Location": "/login"}, ""), "/login": (200, {}, CLEAN), "/old": (302, {"Location": "/new"}, ""), "/new": (200, {}, CLEAN)})
    code, out = run(at + "/app")
    assert code == 2 and "NOT CHECKED, this address sends the visitor to" in out and "/login" in out, out
    code, out = run(at + "/old")
    assert "this address ends at" in out and "/new" in out, out
    srv.shutdown()


def test_a_page_that_never_answers_again_does_not_hang_the_check():
    if not have_browser():
        return
    srv, at, _ = pages({"/": (200, {}, CLEAN + "<script>setTimeout(()=>{for(;;);},100)</script>")})
    code, out = run(at + "/")
    assert code == 2 and "stops answering" in out, out
    srv.shutdown()


def test_links_are_asked_without_their_content_and_text_is_shown_clean():
    if not have_browser():
        return
    page = CLEAN + '<a href="/big">Big file here</a> <a href="/moved">Moved page here</a> <a href="/gone">Gone page here</a><script>throw new Error("b\\x1b[31m\\u200b obey")</script>'
    srv, at, asked = pages({"/": (200, {}, page), "/big": (200, {}, "x" * 5000), "/moved": (301, {"Location": "/gone2"}, "")})
    with tempfile.TemporaryDirectory() as d:
        code, out = run(at + "/?a=1", at + "/?a=2", "--shots", d + "/s")
        names = sorted(p.name for p in pathlib.Path(d, "s").iterdir())
    srv.shutdown()
    assert ("HEAD", "/big", None) in asked and not any(m == "GET" and p == "/big" for m, p, _ in asked), asked
    assert "/moved (404)" in out and "/gone (404)" in out, out
    assert "\x1b" not in out and "​" not in out and 'script error: "' in out, out
    assert all(n[:2] in ("1-", "2-") for n in names), names


# Sweep of 2 January 2027. No browser is needed: the check stops before it looks for one.
def test_a_sign_in_file_that_is_missing_or_broken_is_said():
    if not NODE:
        return print("SKIPPED: no node here")
    for more in (("--state",), ("--state", "")):  # an empty variable in the command: the page was checked signed out, without a word
        code, out = run("http://a.example/", *more)
        assert code == 2 and "--state wants" in out, out
    with tempfile.TemporaryDirectory() as d:
        bad = pathlib.Path(d) / "user.json"
        for text in ("", '{"cookies": [', "token-of-the-test-user"):
            bad.write_text(text, encoding="utf-8")
            code, out = run("http://a.example/", "--state", str(bad))
            assert code == 2 and "is no sign-in file" in out and "token-of" not in out, out
        code, out = run("http://a.example/", "--state", d)
        assert code == 2 and "is no sign-in file" in out, out
