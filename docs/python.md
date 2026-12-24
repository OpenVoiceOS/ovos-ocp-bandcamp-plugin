# Use from Python
<!-- agent-hint
covers: the extractor class, its methods, the loader and the entry points
source: ovos_ocp_bandcamp_plugin/__init__.py, ovos_ocp_bandcamp_plugin/config.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: stream-extraction.md
-->

This page is for a developer who calls the extractor from Python code.

## Example

The OVOS loader selects the extractor for a link:

```python
from ovos_plugin_manager.ocp import load_stream_extractors

extractors = load_stream_extractors()
meta = extractors.extract_stream("bandcamp//https://artist.bandcamp.com/track/some-song")
stream = meta["uri"]
```

Put the address of a real track page in place of the example address.

You can also call the plugin class:

```python
from ovos_ocp_bandcamp_plugin import OCPBandcampExtractor

extractor = OCPBandcampExtractor()
print(extractor.validate_uri("bandcamp//some-id"))  # True
print(extractor.validate_uri("https://youtube.com/watch?v=x"))  # False
```

## Class

`OCPBandcampExtractor(ocp_settings=None)` is a subclass of `OCPStreamExtractor`.

| Member | Result |
| :--- | :--- |
| `supported_seis` | `["bandcamp"]` |
| `validate_uri(uri)` | `True` when the text starts with `bandcamp` or contains `bandcamp.` |
| `extract_stream(url, video=True)` | A dictionary with the `uri` key and the track data |
| `is_bandcamp(url)` | `True` when the text contains `bandcamp.`, `False` for an empty value |

`extract_stream` returns a dictionary, not a string.
[Stream extraction](stream-extraction.md) lists its keys.

The constructor puts `ocp_settings["bandcamp"]` in `extractor.settings`, or an empty dictionary.
No method reads these settings.
The OVOS loader gives the class no `ocp_settings`.

## Entry points

| Group | Name | Object |
| :--- | :--- | :--- |
| `opm.ocp.extractor` | `ovos-ocp-bandcamp-plugin` | `OCPBandcampExtractor` |
| `opm.ocp.extractor.config` | `ovos-ocp-bandcamp-plugin.config` | `OCPBandcampExtractorConfig` |

`OCPBandcampExtractorConfig` is `{"bandcamp": {}}`.

---

[← Prev](stream-extraction.md) · [Home](index.md)
