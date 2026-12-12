"""Render the bundled demo site into a directory, from PRODUCTS.

Three pages: an index, a catalog with a working category filter, and a contact
form whose confirmation carries a deterministic reference. Generating the HTML
from the same data the gold answers use keeps them in sync automatically.
"""

from __future__ import annotations

from pathlib import Path

from webagent.site_data import PRODUCTS, categories


def contact_ref(name: str, message: str) -> str:
    """The confirmation reference; computed identically here and in the page's JS."""
    return f"CONF-{len(name)}-{len(message)}"


_INDEX = """<!doctype html><html><head><meta charset="utf-8"><title>Outfitter</title></head>
<body><h1>Outfitter</h1>
<nav><a id="to-catalog" href="catalog.html">Catalog</a> | <a id="to-contact" href="contact.html">Contact</a></nav>
</body></html>"""


def _catalog() -> str:
    opts = "".join(f'<option value="{c}">{c}</option>' for c in categories())
    rows = "".join(
        f'<tr class="product" data-category="{p.category}">'
        f'<td class="name">{p.name}</td>'
        f'<td class="category">{p.category}</td>'
        f'<td class="price" data-price="{p.price:.2f}">${p.price:.2f}</td>'
        f"</tr>"
        for p in PRODUCTS
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Catalog</title></head>
<body><h1>Catalog</h1>
<label>Filter: <select id="category"><option value="all">all</option>{opts}</select></label>
<table><tbody id="rows">{rows}</tbody></table>
<script>
const sel = document.getElementById('category');
sel.addEventListener('change', () => {{
  const want = sel.value;
  document.querySelectorAll('tr.product').forEach(tr => {{
    tr.style.display = (want === 'all' || tr.dataset.category === want) ? '' : 'none';
  }});
}});
</script>
</body></html>"""


_CONTACT = """<!doctype html><html><head><meta charset="utf-8"><title>Contact</title></head>
<body><h1>Contact us</h1>
<form id="contact">
  <input id="name" name="name" placeholder="name">
  <input id="email" name="email" placeholder="email">
  <textarea id="message" name="message" placeholder="message"></textarea>
  <button id="send" type="submit">Send</button>
</form>
<div id="confirmation" hidden></div>
<script>
document.getElementById('contact').addEventListener('submit', (e) => {
  e.preventDefault();
  const name = document.getElementById('name').value;
  const message = document.getElementById('message').value;
  const ref = 'CONF-' + name.length + '-' + message.length;
  const div = document.getElementById('confirmation');
  div.textContent = 'Thanks, ' + name + '. Ref: ' + ref;
  div.hidden = false;
});
</script>
</body></html>"""


def build_site(directory: str | Path) -> Path:
    """Write the three pages into directory; return the directory path."""
    d = Path(directory)
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(_INDEX, encoding="utf-8")
    (d / "catalog.html").write_text(_catalog(), encoding="utf-8")
    (d / "contact.html").write_text(_CONTACT, encoding="utf-8")
    return d
