---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-17T11:45:27+00:00"
---

# Design: Run the web app locally

- Feature issue: [#9](https://github.com/Arch-vile/agentic-sdlc-upskilling/issues/9)
- Spec author: [@Arch-vile](https://github.com/Arch-vile)
- Approved spec: [`spec/local-web-app/spec.md` at `838ddbc4e5ab4c33114772d5e16d1d91b5c05cdc`](https://github.com/Arch-vile/agentic-sdlc-upskilling/blob/838ddbc4e5ab4c33114772d5e16d1d91b5c05cdc/spec/local-web-app/spec.md), approved in [PR #11](https://github.com/Arch-vile/agentic-sdlc-upskilling/pull/11)
- Vision: [`docs/vision.md` at `5b531eeec1d8dec084b8a9b130627d8c0eee6c2a`](https://github.com/Arch-vile/agentic-sdlc-upskilling/blob/5b531eeec1d8dec084b8a9b130627d8c0eee6c2a/docs/vision.md)
- Architecture decision: [Web app stack](../adr/web-app-stack.md)

## Goal

A teammate with a fresh checkout follows the README, starts the app with one command, opens `http://localhost:8000`, and sees `Hello, world!` without signing in. The same setup becomes the base for the dashboard views described in the vision.

## Approach

A single-page React app built and served by Vite, on Node.js.

- `package.json` at the repository root, with a committed `package-lock.json`. Scripts:
  - `npm run dev` starts the Vite dev server on port 8000.
  - `npm run build` and `npm run preview` exist for later use; the spec only needs `dev`.
  - `npm run test:scenarios` runs the scenario check.
- `index.html`, `src/main.jsx` and `src/App.jsx`. `App` renders a heading with the text `Hello, world!`.
- `vite.config.js` sets `server.port` to 8000 with `strictPort: true`, so a busy port fails loudly instead of moving to another URL the README does not mention. The `PORT` environment variable overrides the default.
- Plain JavaScript (JSX), no TypeScript, to keep the first step small. TypeScript can come with the first dashboard feature if the team wants it.
- No authentication, no network calls, no GitHub integration.

The README gets a "Run the web app locally" section: prerequisites (Node.js 24 LTS with npm), `npm ci`, `npm run dev`, and the URL to open.

## Affected areas

| Area | Change |
| --- | --- |
| Repository root | New `package.json`, `package-lock.json`, `vite.config.js`, `index.html`, `playwright.config.js`, `.gitignore` entries for `node_modules/`, `dist/` and Playwright output |
| `src/` | New React entry point and `App` component |
| `tests/e2e/` | Browser check for the scenario |
| `tests/scenarios/local-web-app.json` | Scenario-to-command mapping for CI |
| `README.md` | Prerequisites, start command and URL |
| `.github/workflows/scenario-checks.yml` | Node and browser setup before scenario checks run (see below). This is a harness file: the implementation PR adds a `HARNESS-CHANGELOG.md` entry and needs maintainer review for that path. |

## Scope boundaries

In scope: the greeting page, the local start instructions and the automated scenario check.

Out of scope, as in the spec: dashboard views, GitHub integration, deployment, production builds as a supported workflow, and any sign-in.

## Scenario-to-check mapping

| Exact spec scenario | Automated check | Demo | Hands-on steps and expected result |
| --- | --- | --- | --- |
| Open the greeting from a local checkout | `tests/scenarios/local-web-app.json` maps the scenario to `["npx", "playwright", "test", "tests/e2e/local-web-app.spec.js"]`. Playwright's `webServer` option runs `npm run dev`, waits for `http://localhost:8000`, opens it in headless Chromium, and asserts that the page shows the visible text `Hello, world!` and contains no password field or sign-in prompt. The command exits nonzero if the server does not start, the text is missing, or a login form appears. | Screenshot of the browser at `http://localhost:8000` showing the greeting, attached to the implementation PR. | 1. Clone the repository into a new folder. 2. Install Node.js 24 LTS if missing. 3. Run `npm ci`, then `npm run dev`. 4. Open `http://localhost:8000`. Expected: the page shows `Hello, world!` and asks for nothing. |

The scenario CI runs each command from the repository root with a 120-second limit. To fit, the workflow installs dependencies and the Chromium browser in a setup step before the scenario step, so the check itself only starts the server and runs one test.

### CI setup change

Add these steps to `scenario-checks.yml`, before "Record PR-head scenario results", and run them only when `package.json` exists, so harness and docs PRs stay unaffected:

1. `actions/setup-node` with Node.js 24 and npm caching.
2. `npm ci`.
3. `npx playwright install --with-deps chromium`.

The workflow keeps `contents: read` permissions and gets no secrets.

## Alternatives and trade-offs

- **Python standard library server** (`http.server`). No new dependencies, and the runner already has Python. Rejected because the team chose Node.js and React for the dashboard, and starting with a different stack would mean a rewrite in the next feature.
- **Component test instead of a browser test** (Vitest, Testing Library, jsdom). Faster and lighter in CI, with no browser download. It checks that `App` renders the text, but not that the documented command starts a server a browser can reach, which is what the scenario says. It can be added later for component-level tests.
- **Create React App or Next.js.** CRA is no longer maintained. Next.js adds server rendering and routing the pilot does not need.

## Open decisions for the spec author

1. **Approve new dependencies and build tool.** Runtime: `react`, `react-dom`. Development: `vite`, `@vitejs/plugin-react`, `@playwright/test`. Build tool: Vite. Node.js 24 LTS and npm become prerequisites for contributors.
2. **Approve the CI setup change** to the harness workflow described above, including the Chromium download (roughly 150 MB per run, cached where possible).
3. **Port 8000** as the default, overridable with `PORT`. The team chose 8000; confirm it stays fixed with `strictPort`.

## Local run and test strategy

- Run: `npm ci`, then `npm run dev`, then open `http://localhost:8000`.
- Scenario check: `npm run test:scenarios`, which runs the same Playwright command as CI. Before opening the PR, run `python3 -B scripts/sdlc_scenarios.py --spec spec/local-web-app/spec.md` as a preflight. Neither replaces the GitHub CI run.
- Harness checks stay green: `python3 -B -m unittest discover -s scripts -p test_sdlc.py`.

## Tasks

- [ ] Add `package.json`, lockfile, Vite config on port 8000 and `.gitignore` entries. Verified by: `npm ci && npm run dev` serves `http://localhost:8000`.
- [ ] Add `index.html`, `src/main.jsx` and `src/App.jsx` rendering `Hello, world!`. Verified by: the page shows the greeting in a browser.
- [ ] Add the Playwright config, `tests/e2e/local-web-app.spec.js` and `tests/scenarios/local-web-app.json`. Verified by: the check passes locally, and fails when the greeting text is changed.
- [ ] Add the Node and Chromium setup to `scenario-checks.yml` and a `HARNESS-CHANGELOG.md` entry. Verified by: "Spec scenarios" passes on the implementation PR and reports the scenario as passed.
- [ ] Document prerequisites, start command and URL in `README.md`. Verified by: a teammate follows only the README on a fresh checkout and sees the greeting.
