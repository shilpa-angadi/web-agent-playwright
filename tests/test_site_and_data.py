"""Site data, HTML generation and the local server (no browser needed)."""

from __future__ import annotations

import urllib.request

from webagent.server import serve_site
from webagent.site import build_site, contact_ref
from webagent.site_data import by_name, categories, in_category


def test_data_helpers() -> None:
    assert by_name("Alpine Down Jacket") is not None
    assert by_name("Nope") is None
    assert len(in_category("Bags")) == 3
    assert categories() == ["Bags", "Jackets", "Footwear", "Accessories"]


def test_contact_ref_matches_page_formula() -> None:
    # The page computes 'CONF-' + name.length + '-' + message.length in JS.
    assert contact_ref("Dana", "Hello") == "CONF-4-5"


def test_build_site_writes_pages(tmp_path) -> None:
    build_site(tmp_path)
    catalog = (tmp_path / "catalog.html").read_text(encoding="utf-8")
    assert "Trailhead Daypack" in catalog
    assert 'data-price="220.00"' in catalog  # Alpine Down Jacket
    assert (tmp_path / "contact.html").exists()
    assert (tmp_path / "index.html").exists()


def test_server_serves_the_site(tmp_path) -> None:
    build_site(tmp_path)
    with serve_site(tmp_path) as base:
        html = urllib.request.urlopen(f"{base}/catalog.html", timeout=5).read().decode()
    assert "Catalog" in html
    assert "Camp Sandal" in html
