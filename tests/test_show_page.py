import re

import pytest
from conftest import site_paths

DATE = re.compile(r"(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day, [A-Z][a-z]+ \d{1,2}, \d{4}")


def test_every_show_page_format(page, dev_url):
    for path in site_paths("dev", "shows"):
        page.goto(dev_url + path)
        main = page.locator("main")
        assert main.locator("a.back-link").get_attribute("href") == "/shows/", path
        assert main.locator("h1").inner_text().strip(), path
        assert DATE.fullmatch(main.locator(".show__date").inner_text().strip()), path
        assert main.locator(".show__poster .poster").count() == 1, path
        facts = dict(main.locator(".show__facts > div").evaluate_all(
            "ds => ds.map(d => [d.querySelector('dt').textContent.trim(),"
            " d.querySelector('dd').textContent.trim()])"))
        assert facts.get("Venue"), path
        roles = sum(label.endswith(" duties") for label in facts)
        if roles:
            assert ("My roles" if roles > 1 else "My role") in facts, path
        described = main.locator(".show-description").count()
        assert main.locator(".show-description__heading").count() == described, path
        if described:
            assert main.locator(".show-description").inner_text().strip(), path


@pytest.mark.parametrize("width", [1280, 390])
def test_hero_placement(page, dev_url, width):
    page.set_viewport_size({"width": width, "height": 900})
    for path in site_paths("dev", "shows"):
        page.goto(dev_url + path)
        poster = page.locator(".show__poster").bounding_box()
        info = page.locator(".show__info").bounding_box()
        if width > 1000:
            assert poster["x"] + poster["width"] <= info["x"], path
        else:
            assert poster["y"] + poster["height"] <= info["y"], path


def test_photos_match_card_count(page, dev_url):
    page.goto(dev_url + "/shows/")
    counts = page.locator("a.show-card").evaluate_all(
        "cs => cs.map(c => [c.getAttribute('href'),"
        " parseInt(c.querySelector('.show-card__photos')?.textContent || '0')])")
    assert counts
    for path, count in counts:
        page.goto(dev_url + path)
        links = [a.get_attribute("href") for a in page.locator(".photo-grid a:has(img)").all()]
        assert len(links) == count, path
        assert page.get_by_role("heading", name="Photos", level=2).count() == bool(count), path
        for href in links:
            assert not href.rsplit("/", 1)[-1].lower().startswith("poster"), path
            assert page.request.get(dev_url + href).ok, href
    if not any(n for _, n in counts):
        pytest.skip("no show has photos")
