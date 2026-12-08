import pytest
from conftest import site_paths


@pytest.mark.parametrize("theme", ["dark", "light"])
@pytest.mark.parametrize("width,height", [(1280, 900), (390, 844)])
def test_no_horizontal_overflow(page, dev_url, width, height, theme):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(dev_url + "/")
    page.evaluate(f"localStorage.setItem('theme', '{theme}')")
    overflowing = []
    for path in site_paths("dev"):
        page.goto(dev_url + path)
        assert page.locator("html").get_attribute("data-theme") == theme, path
        if not page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"):
            overflowing.append(path)
    assert not overflowing
