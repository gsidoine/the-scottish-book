"""Exercise the static catalogue in Chromium using a local HTTP server.

Install scripts/requirements-website.txt and run playwright install chromium.
No external navigation or external network access is needed during the check.
"""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BASE = "https://github.com/gsidoine/the-scottish-book/blob/main/"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def check(browser, url, records, width, color_scheme):
    page = browser.new_page(viewport={"width": width, "height": 900},
                            color_scheme=color_scheme)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("requestfailed", lambda request: errors.append(request.url))
    page.goto(url, wait_until="load")
    rows = page.locator("#catalogue tr")
    count = page.locator("#count")
    n = len(records)

    def check_rows(chosen):
        expect(count).to_have_text(f"{len(chosen)} of {n} entries")
        expect(rows).to_have_count(len(chosen))
        actual = rows.evaluate_all(
            """rows => rows.map(row => [
                row.querySelector('th').textContent,
                ...Array.from(row.querySelectorAll('a'), a => a.href)
            ])""")
        expected = [[p["id"], BASE + p["file"], BASE + p["file"]]
                    for p in chosen]
        assert actual == expected, (actual, expected)

    check_rows(records)
    expect(page.locator(".eyebrow")).to_contain_text(f"P001–{records[-1]['id']}")
    for image in page.locator("img").all():
        image.scroll_into_view_if_needed()
        expect(image).to_have_js_property("complete", True)
        assert image.evaluate("(img) => img.naturalWidth > 0"), "Missing image"
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), \
        f"Page overflows at {width}px"
    assert page.evaluate("(dark) => matchMedia('(prefers-color-scheme: dark)').matches === dark",
                         color_scheme == "dark")
    if color_scheme == "dark":
        assert page.locator("body").evaluate("(el) => getComputedStyle(el).backgroundColor") \
            == "rgb(18, 25, 35)"

    latest = records[-1]
    page.locator("#search").fill(latest["id"])
    # IDs can also be mentioned in other entries' searchable descriptions.
    matching = rows.locator("th").all_text_contents()
    expect(rows.filter(has=page.get_by_role("link", name=latest["id"], exact=True))).to_have_count(1)
    assert latest["id"] in matching
    page.locator("#search").fill("__catalogue_no_match__")
    check_rows([])
    page.locator("#search").fill("")
    check_rows(records)

    proved = [p for p in records if p["status"] == "proved internally"]
    page.locator("#status").select_option("proved internally")
    check_rows(proved)
    page.locator("#status").select_option("")
    area = latest["area"]
    page.locator("#area").select_option(area)
    check_rows([p for p in records if p["area"] == area])
    page.locator("#area").select_option("")
    page.locator("#reward").select_option("none")
    check_rows([p for p in records if not p["rewards"]])
    page.locator("#reward").select_option("")

    prize = next(p for p in records if p["rewards"])
    kind = prize["rewards"][0]["kind"]
    page.locator("#reward").select_option(kind)
    page.locator("#area").select_option(prize["area"])
    page.locator("#status").select_option(prize["status"])
    check_rows([p for p in records
                if p["area"] == prize["area"] and p["status"] == prize["status"]
                and any(r["kind"] == kind for r in p["rewards"])])
    assert not errors, errors
    page.close()
    print(f"{width}px / {color_scheme}: {n} entries, images, filters and links passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium-executable", help="Use a locally installed Chromium")
    args = parser.parse_args()
    records = json.loads((ROOT / "data/problems.json").read_text(encoding="utf-8"))["problems"]
    assert json.loads((DOCS / "problems.json").read_text(encoding="utf-8"))["problems"] == records
    server = ThreadingHTTPServer(("127.0.0.1", 0),
                                 partial(QuietHandler, directory=str(DOCS)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as p:
            options = {"headless": True}
            if args.chromium_executable:
                options["executable_path"] = args.chromium_executable
            browser = p.chromium.launch(**options)
            try:
                for width, scheme in ((1440, "light"), (390, "light"), (1440, "dark")):
                    check(browser, f"http://127.0.0.1:{server.server_port}/",
                          records, width, scheme)
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    main()
