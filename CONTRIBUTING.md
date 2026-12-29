# Contributing

Contributions to this custom integration are welcome. The built-in Home Assistant implementation is maintained separately in [Herbertmt978/ScorpionTrack-Integration](https://github.com/Herbertmt978/ScorpionTrack-Integration); do not mix Core changes into a pull request for this repository.

## Before starting

- Search existing issues and pull requests.
- Use the bug or feature issue form for changes that need discussion.
- Never publish live credentials, share tokens, registrations, identifiers, alert contents, alert screenshots, or location data.
- Keep compatibility with existing config entries, entity unique IDs, and device identifiers.
- Treat portal behaviour as private and unstable. Do not expose a writable control until its endpoint behaviour has been verified in both directions.

## Development environment

The test environment overrides Home Assistant's cryptography and PyJWT pins
with 50.0.1 and 2.15.0 respectively, aiohttp with 3.14.4 and its yarl
dependency with 1.25.1, and Pillow with 13.0.0. It also uses certifi 2026.10.23,
uv 0.13.5 and urllib3 2.8.0 in the lockfile. The historical fixture's yarl
pin cannot satisfy patched aiohttp's requirements. Tests retain the Home
Assistant 2026.8.0 compatibility baseline but do not use its stock dependency
set. These changes apply to development and CI; Marketplace installs use the
dependencies provided by the user's Home Assistant installation.

Install [uv](https://docs.astral.sh/uv/) and Python 3.14.2 or later in the
Python 3.14 series, then create a locked environment:

```bash
uv sync --locked --all-groups --python 3.14
```

Run the same quality checks used by CI:

```bash
uv run --locked --all-groups ruff check .
uv run --locked --all-groups ruff format --check --diff .
uv run --locked --all-groups mypy
uv run --locked --all-groups pytest tests/test_config_flow.py \
  --cov=custom_components.scorpiontrack_portal.config_flow \
  --cov-report=term-missing \
  --cov-fail-under=100
uv run --locked --all-groups pytest tests \
  --cov=custom_components.scorpiontrack_portal \
  --cov-report=term-missing
```

Home Assistant tests require Linux; Windows contributors should run them under
WSL. Native Windows can still create the environment and run Ruff. CI runs the
suite with Home Assistant 2026.8.0 from the lockfile on Python 3.14.

## Tests and fixtures

- Add regression tests for behaviour changes.
- Test successful, unavailable, and invalid-data paths where relevant.
- Use synthetic fixture data only.
- Diagnostics and logging changes require explicit tests proving that secrets, identity, and location data are absent.
- Do not weaken the 100% config-flow or 95% overall coverage gates.

## Pull requests

- Keep each pull request focused.
- Explain user-visible behaviour and compatibility implications.
- State whether portal-account mode, shared-link mode, or both were tested.
- Update the README and changelog when behaviour changes.
- Let every required check finish before merge. The maintainer may ask a coding
  agent to read the reviews and merge; see [RELEASING.md](RELEASING.md#merge-a-pull-request).
- Dependabot may queue individual stable patch/minor updates to the allowlisted
  GitHub Actions or Ruff for auto-merge after every required check passes.
  The policy accepts only the expected dependency files, excludes groups and
  maintainer-edited PRs, and never approves reviews or bypasses protections.
- Home Assistant test-fixture changes, client/runtime pins, dependency overrides,
  major/prerelease upgrades and all other changes remain maintainer-reviewed.
  Publishing releases and updating live installations are separate manual steps.

All contributed code is provided under the repository's [MIT Licence](LICENSE).

The uv tooling range and CI pin both require the patched 0.13 series. Keep the
lockfile compatible with that range; changing the tooling range or CI pin
remains a manually reviewed change.
