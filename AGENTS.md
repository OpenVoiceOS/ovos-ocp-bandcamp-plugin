# AGENTS.md

OCP stream extractor plugin: it turns a Bandcamp link into a playable stream address with `py_bandcamp`.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_ocp_bandcamp_plugin/__init__.py` | `OCPBandcampExtractor`, the whole plugin |
| `ovos_ocp_bandcamp_plugin/config.py` | `OCPBandcampExtractorConfig` |
| `ovos_ocp_bandcamp_plugin/version.py` | Version, written by the release workflows |
| `test/test_extractor.py` | Unit tests |
| `pyproject.toml` | Dependencies and entry points |
| `docs/` | User and developer pages, and `check_examples.py` |
| `.github/workflows/` | CI, which calls `OpenVoiceOS/gh-automations` |

## Setup and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test/ -v          # build-tests.yml
uvx ruff check .                   # lint.yml, report only
python3 docs/check_examples.py     # docs against the source
```

## CI rules

- `build-tests.yml` runs the tests in `test/` on each pull request.
- `opm-check.yml` builds and installs the plugin, and reports in the pull request comment whether `ovos-plugin-manager` finds it. A plugin that is not found does not fail the job.
- `license_check.yml` and `pip_audit.yml` check the dependencies.
- `repo-health.yml` looks for `version.py`, the README, the license and the setup file.

## Code rules

- Do not edit `version.py`. `release_workflow.yml` and `publish_stable.yml` change it.
- `extract_stream` removes the `bandcamp//` prefix before it calls `py_bandcamp`. A test enforces this.
- A test fixes `supported_seis` to `["bandcamp"]`.
