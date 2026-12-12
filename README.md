# web-agent-playwright

A **keyless, rule-driven browser agent** that completes web tasks against a bundled local site using
Playwright, measured by **task success rate** on a held-out task set. There is no LLM: each task kind
maps to a fixed, auditable sequence of browser actions. The whole thing runs offline and in CI.

## Why it is built this way

An agent that drives a browser is easy to demo and hard to trust. So the "site" is generated from data
in this repo, the gold answers come from that same data (they cannot drift apart), and every task is
checked against a known-correct answer in a real headless browser. A deterministic agent on a known
site should complete every task — so the gate demands a **100% success rate**; anything less is a bug.

## The tasks

| kind | what the agent does | example |
|------|---------------------|---------|
| `find_price` | open the catalog, locate a product, read its price | "the price of Alpine Down Jacket" → 220.00 |
| `count_category` | use the catalog's category **filter**, count visible rows | "how many products in Bags" → 3 |
| `products_over` | read the whole table, return names priced over a threshold | "products over 100" → 4 names |
| `submit_contact` | fill and submit the contact **form**, read the confirmation ref | "contact as Dana" → CONF-4-… |
| robustness | ask for a product that does not exist | agent returns **not found**, never invents a price |

The site has a catalog with a working JS category filter and a contact form with a deterministic
confirmation reference, so the agent exercises real interaction (select, fill, click, wait), not just
reading static HTML.

## Results

Held-out task set, headless Chromium, measured with `uv run webagent eval`:

| metric | value |
|--------|-------|
| tasks | 13 |
| **success rate** | **1.000 (13/13)** |

This is a functional-correctness number (like end-to-end tests), not a noisy accuracy — it says the
agent's action plans are correct against this site. The CI **`eval`** job installs Chromium and runs it
on every push; the gate fails below 100%.

## Run it

```bash
uv sync
uv run playwright install chromium
uv run webagent eval          # run every task in a headless browser, show pass/fail
uv run webagent eval --check  # the CI gate (100% required)
uv run webagent serve         # serve the demo site locally to look at it
```

## Scope and honesty

- **Rule-based, not an LLM agent.** The planning is hand-written per task kind. That is the point —
  it is deterministic and auditable. A natural-language front-end (map a free-form instruction to a
  task kind) is the obvious extension and would need a model and keys.
- **Bundled site, not the open web.** Tasks run against a generated local site, so the success rate
  measures the agent's action plans, not robustness to arbitrary real-world pages (anti-bot walls,
  shifting DOMs, logins). That robustness is explicitly out of scope.
- **Unit tests are browser-free; the browser run is the `eval` job.** The fast test matrix covers the
  site, server, gold answers and gate without a browser; the real browser drive is a separate gated CI
  job, so a broken action plan fails CI.
