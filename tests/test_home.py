from datetime import datetime

import pytest


def test_intro_and_halves_have_content(page, prod_url):
    page.goto(prod_url + "/")
    for selector in ["h1", ".home__intro", ".half--day .half__heading", ".half--day .half__text",
                     ".half--night .half__heading", ".half--night .half__text"]:
        assert page.locator(selector).inner_text().strip(), selector
    items = page.locator(".toolkit__item").all()
    assert items
    for item in items:
        name = item.locator("strong").inner_text().strip()
        assert name and item.inner_text().replace(name, "").strip()


def test_public_projects_first(page, prod_url):
    page.goto(prod_url + "/projects/")
    private = dict(page.locator(".project-list__item").evaluate_all(
        "es => es.map(e => [e.getAttribute('href'), !!e.querySelector('.project-list__private')])"))
    page.goto(prod_url + "/")
    rows = [a.get_attribute("href") for a in page.locator(".half--day a.half__row").all()]
    public = sum(not p for p in private.values())
    assert len(rows) == min(6, len(private))
    flags = [private[href] for href in rows]
    assert flags == sorted(flags) and flags.count(False) == min(6, public)


def test_recent_shows_are_newest(page, prod_url):
    page.goto(prod_url + "/shows/")
    dates = [t.get_attribute("datetime") for t in page.locator(".show-card time").all()]
    page.goto(prod_url + "/")
    night = page.locator(".half--night")
    shown = [datetime.strptime(m.rsplit("·", 1)[1].strip(), "%b %d, %Y").date().isoformat()
             for m in night.locator(".recent-show .half__row-meta").all_inner_texts()]
    assert shown == sorted(dates, reverse=True)[:2]
    assert night.locator(".half__empty").count() == (not dates)


@pytest.mark.parametrize("width", [1280, 390])
def test_halves_placement(page, prod_url, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(prod_url + "/")
    day = page.locator(".half--day").bounding_box()
    night = page.locator(".half--night").bounding_box()
    if width > 1000:
        assert day["x"] + day["width"] <= night["x"] + 1
        assert day["y"] == pytest.approx(night["y"], abs=1)
    else:
        assert day["y"] + day["height"] <= night["y"] + 1
