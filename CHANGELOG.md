# Changelog

2026-12-12 | initial build | keyless rule-driven Playwright browser agent over a bundled, generated local site (catalog with JS filter + contact form). Task kinds: find_price, count_category, products_over, submit_contact, plus a not-found robustness case. Held-out eval (13 tasks) scored in headless Chromium: success 1.000 (13/13). Browser-free unit tests in the matrix; browser eval in a dedicated CI job. CI: lint / test (3.12+3.13) / eval (Chromium) / attribution / secrets.
