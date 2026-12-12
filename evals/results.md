# Results — browser task success

**Agent:** keyless rule-driven (`webagent.agent.BrowserAgent`). **Site:** generated locally from
`webagent.site_data`, served on 127.0.0.1, driven by headless Chromium. **Measured with**
`uv run webagent eval`; deterministic.

| metric | value |
|--------|-------|
| tasks | 13 |
| **success rate** | **1.000 (13/13)** |

Breakdown: 4 price look-ups, 4 category counts (via the catalog filter), 2 filtered extractions,
2 contact-form submissions (fill + submit + read confirmation ref), 1 robustness case (a product that
does not exist → the agent returns "not found", it does not invent a price).

## How to read this

This is a **functional-correctness** gate, like end-to-end tests — a deterministic agent on a known
site either completes a task or has a bug, so the gate is a full 1.0. It is not an accuracy metric and
does not measure robustness to real-world pages (that is out of scope; see README). The browser run is
the CI `eval` job (installs Chromium); it fails the build below 100%.

## Gate

`webagent eval --check` fails below a 1.0 success rate and lists the failing task goals. Current: PASS.
