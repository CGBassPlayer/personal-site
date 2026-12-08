from conftest import site_paths


def test_filter_chips_keep_shows_style(page, dev_url):
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(dev_url + "/shows/")
    chip = page.locator('.show-filters button[aria-pressed="false"]').first
    assert chip.bounding_box()["height"] >= 40
    assert chip.evaluate("e => getComputedStyle(e).backgroundColor") == "rgba(0, 0, 0, 0)"


def test_stack_chips_not_interactive_looking(page, dev_url):
    page.goto(dev_url + site_paths("dev", "projects")[0])
    chip = page.locator(".chips > *").first
    assert chip.evaluate("e => getComputedStyle(e).cursor") != "pointer"
