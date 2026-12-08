import re
from pathlib import Path

import pytest
from playwright.sync_api import expect

REPO = Path(__file__).resolve().parent.parent
# Untracked on purpose: the words themselves are private. One per line.
FORBIDDEN = REPO / "tests/forbidden.local"


def test_dark_default_in_markup(prod_url):
    html = (REPO / ".build/prod/index.html").read_text()
    assert re.search(r'<html[^>]*\bdata-theme="?dark"?', html)


def test_nav_links(page, prod_url):
    page.goto(prod_url + "/")
    nav = page.get_by_role("navigation", name="Main")
    for name, href in [("Home", "/"), ("Projects", "/projects/"), ("Shows", "/shows/")]:
        expect(nav.get_by_role("link", name=name, exact=True)).to_have_attribute("href", href)
    expect(nav.get_by_role("button", name="Switch to light mode")).to_be_visible()
    configured = bool(re.search(r"^\s+resume:\s*\S", (REPO / "config.yaml").read_text(), re.M))
    assert nav.get_by_role("link", name="Résumé").count() == configured


def test_css_is_fingerprinted_scss(page, prod_url):
    page.goto(prod_url + "/")
    href = page.locator('link[rel="stylesheet"][href*="/css/main"]').get_attribute("href")
    assert re.search(r"main\.min\.[0-9a-f]{64}\.css$", href)
    css = page.request.get(prod_url + href if href.startswith("/") else href).text()
    assert "--night-bg" in css


def test_footer_mailto_only_when_configured(page, prod_url):
    page.goto(prod_url + "/")
    configured = bool(re.search(r"^\s+email:\s*\S", (REPO / "config.yaml").read_text(), re.M))
    assert page.locator('footer a[href^="mailto:"]').count() == configured


def test_no_forbidden_copy(page, prod_url, prod_html_files):
    if not FORBIDDEN.exists():
        pytest.skip("no tests/forbidden.local")
    words = [w for w in FORBIDDEN.read_text().splitlines() if w.strip()]
    assert words
    root = REPO / ".build/prod"
    assert prod_html_files
    for f in prod_html_files:
        page.goto(prod_url + "/" + str(f.relative_to(root)))
        body = page.inner_text("body")
        for word in words:
            assert word not in body, f"{word} in {f}"


def test_toggle_persists(page, prod_url):
    page.goto(prod_url + "/")
    page.get_by_role("button", name="Switch to light mode").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    page.goto(prod_url + "/projects/")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.get_by_role("button", name="Switch to dark mode")).to_be_visible()


def test_no_js_is_dark(browser, prod_url):
    ctx = browser.new_context(java_script_enabled=False)
    page = ctx.new_page()
    page.goto(prod_url + "/")
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.get_by_role("navigation", name="Main")).to_be_visible()
    ctx.close()


def test_no_aafu_left():
    for p in ["package.json", "package-lock.json", "tailwind.config.js", "postcss.config.js",
              "theme.toml", "layouts", "static/css", "static/js", "assets/main.css"]:
        assert not (REPO / p).exists(), p


def test_main_fills_container(page, dev_url):
    page.set_viewport_size({"width": 1280, "height": 900})
    for path in ["/projects/", "/shows/"]:
        page.goto(dev_url + path)
        assert page.locator("main.container, main .container").first.bounding_box()["width"] == 1200, path
