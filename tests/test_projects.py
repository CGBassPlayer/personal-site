import re

from conftest import site_paths
from playwright.sync_api import expect

# PR data comes from the live GitHub API at build time; set GITHUB_TOKEN to avoid the 60 req/hr limit.


def test_every_project_page_format(page, dev_url):
    for path in site_paths("dev", "projects"):
        page.goto(dev_url + path)
        main = page.locator("main")
        assert main.locator("a.back-link").get_attribute("href") == "/projects/", path
        assert main.locator("h1").inner_text().strip(), path
        assert main.locator(".project__summary").inner_text().strip(), path
        expect(page.get_by_role("complementary", name="Project facts")).to_be_visible()
        repo = main.get_by_role("link", name="Repository")
        assert repo.count() + main.locator(".project__note").count() == 1, path
        if repo.count():
            assert re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", repo.get_attribute("href")), path


def test_pr_rows_format(page, dev_url):
    checked = 0
    for path in site_paths("dev", "projects"):
        page.goto(dev_url + path)
        for row in page.locator(".pr-list a").all():
            assert re.fullmatch(r"#\d+", row.locator(".pr-list__number").inner_text().strip()), path
            assert row.locator(".pr-list__title").inner_text().strip(), path
            assert re.fullmatch(r"https://github\.com/.+/pull/\d+", row.get_attribute("href")), path
            checked += 1
    assert checked


def test_list_matches_project_pages(page, dev_url):
    page.goto(dev_url + "/projects/")
    items = page.locator(".project-list__item").evaluate_all(
        "es => es.map(e => [e.getAttribute('href'), !!e.querySelector('.project-list__private')])")
    assert sorted(href for href, _ in items) == site_paths("dev", "projects")
    for href, private in items:
        page.goto(dev_url + href)
        assert page.get_by_role("link", name="Repository").count() == (not private), href
