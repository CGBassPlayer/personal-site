import re
from pathlib import Path

import pytest
from playwright.sync_api import expect

CARD = "a.show-card"
ROLE_NAMES = {
    re.search(r"^name:\s*(.+?)\s*$", f.read_text(), re.M)[1]
    for f in (Path(__file__).resolve().parent.parent / "data/roles").glob("*.yaml")
}

CARDS_JS = """cards => cards.map(c => ({
    href: c.getAttribute('href'),
    date: c.querySelector('time').getAttribute('datetime'),
    year: c.closest('.show-year').querySelector('h2').textContent.trim(),
    title: c.querySelector('.show-card__act').textContent.trim(),
    venue: c.querySelector('.show-card__venue').textContent.trim(),
    roles: c.dataset.roles.split(' ').filter(Boolean),
    chips: [...c.querySelectorAll('.role-chip')].map(e => e.textContent.trim()),
    posters: c.querySelectorAll('.poster').length,
}))"""


@pytest.fixture
def shows(page, dev_url):
    page.goto(dev_url + "/shows/")
    cards = page.locator(CARD).evaluate_all(CARDS_JS)
    assert cards
    return cards


def test_grouped_by_year_newest_first(page, shows):
    years = page.locator(".show-year h2").all_inner_texts()
    assert years == sorted(set(years), reverse=True)
    assert [c["date"] for c in shows] == sorted((c["date"] for c in shows), reverse=True)
    for c in shows:
        assert c["date"].startswith(c["year"]), c["href"]


def test_card_format(shows):
    for c in shows:
        assert re.fullmatch(r"\d{4}-\d\d-\d\d", c["date"]), c["href"]
        assert c["title"] and c["venue"], c["href"]
        assert c["posters"] == 1, c["href"]
        assert len(c["chips"]) == len(c["roles"]), c["href"]
        assert set(c["chips"]) <= ROLE_NAMES, f'{c["href"]}: unknown role in {c["chips"]}'


@pytest.mark.parametrize("width", [1280, 390])
def test_card_placement(page, dev_url, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(dev_url + "/shows/")
    cards = page.locator(CARD).all()
    assert cards
    boxes = []
    for c in cards:
        card, poster = c.bounding_box(), c.locator(".poster").bounding_box()
        title = c.locator(".show-card__act").bounding_box()
        assert poster["width"] / poster["height"] == pytest.approx(16 / 9, rel=0.02)
        assert poster["y"] + poster["height"] <= title["y"]
        assert card["x"] >= 0 and card["x"] + card["width"] <= width
        boxes.append(card)
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            assert (a["x"] + a["width"] <= b["x"] + 1 or b["x"] + b["width"] <= a["x"] + 1
                    or a["y"] + a["height"] <= b["y"] + 1 or b["y"] + b["height"] <= a["y"] + 1)


def test_filter_chips_hidden_without_js(browser, dev_url):
    ctx = browser.new_context(java_script_enabled=False)
    page = ctx.new_page()
    page.goto(dev_url + "/shows/")
    expect(page.locator(".show-filters")).to_be_hidden()
    total = page.locator(CARD).count()
    assert total
    expect(page.locator(f"{CARD}:visible")).to_have_count(total)
    ctx.close()


def test_filter_chips_filter(page, shows):
    filters = page.locator(".show-filters")
    expect(filters).to_be_visible()
    keys = [b.get_attribute("data-filter") for b in filters.locator("button").all()]
    assert keys[0] == "all"
    assert set(keys[1:]) == {r for c in shows for r in c["roles"]}
    for key in keys[1:] + ["all"]:
        filters.locator(f'[data-filter="{key}"]').click()
        expected = [c for c in shows if key == "all" or key in c["roles"]]
        visible = page.locator(f"{CARD}:visible")
        assert [a.get_attribute("href") for a in visible.all()] == [c["href"] for c in expected], key
        assert page.locator(".show-year:visible h2").all_inner_texts() == list(
            dict.fromkeys(c["year"] for c in expected)), key


def test_empty_state_only_without_shows(page, prod_url):
    page.goto(prod_url + "/shows/")
    expect(page.locator(".shows__empty")).to_have_count(0 if page.locator(CARD).count() else 1)
