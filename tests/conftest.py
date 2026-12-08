import functools
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

BUILD = Path(__file__).resolve().parent.parent / ".build"


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def _serve(root: Path) -> str:
    handler = functools.partial(_QuietHandler, directory=str(root))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}"


@pytest.fixture(scope="session")
def dev_url() -> str:
    return _serve(BUILD / "dev")


@pytest.fixture(scope="session")
def prod_url() -> str:
    return _serve(BUILD / "prod")


@pytest.fixture(scope="session")
def prod_html_files() -> list[Path]:
    return sorted((BUILD / "prod").rglob("*.html"))


def site_paths(build: str, section: str = "") -> list[str]:
    """URL paths of built pages, so tests follow the content instead of naming it."""
    root = BUILD / build
    paths = ["/" + f.parent.relative_to(root).as_posix().strip(".") for f in (root / section).rglob("index.html")]
    paths = sorted(p.rstrip("/") + "/" for p in paths)
    if section:
        paths = [p for p in paths if p != f"/{section}/"]
    assert paths, f"no built pages in {root / section}"
    return paths
