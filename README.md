# OCP Bandcamp Plugin
<!-- agent-hint
covers: what the plugin does, install, configuration and a Python example
source: ovos_ocp_bandcamp_plugin/__init__.py, ovos_ocp_bandcamp_plugin/config.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin lets the media player play a Bandcamp link.
It is an OCP (OVOS Common Play) stream extractor.
At playback time it reads the Bandcamp page and gives the player the address of the MP3 stream.
The plugin does not search Bandcamp.

## Install

```bash
uv pip install --prerelease=allow ovos-ocp-bandcamp-plugin
```

The `--prerelease=allow` option is necessary.
The newest stable release on PyPI requires `ovos-plugin-manager` below 1.0.0.
The releases that accept later versions are prereleases.

Install the plugin in the Python environment that runs OpenVoiceOS, then restart OpenVoiceOS.
The plugin needs an internet connection.

## Configuration

The plugin has no settings, and it needs no `mycroft.conf` entry.
`ovos-plugin-manager` finds the plugin through its `opm.ocp.extractor` entry point.

## Example

```python
from ovos_ocp_bandcamp_plugin import OCPBandcampExtractor

extractor = OCPBandcampExtractor()
print(extractor.validate_uri("https://artist.bandcamp.com/album/x"))  # True
print(extractor.validate_uri("https://youtube.com/watch?v=x"))  # False
```

To get a stream, give `extract_stream` the address of a real track page:

```python
data = extractor.extract_stream("bandcamp//https://artist.bandcamp.com/track/some-song")
stream = data["uri"]
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Stream extraction](docs/stream-extraction.md) | The links that the plugin takes, the data that it returns, and its limits |
| [Use from Python](docs/python.md) | The class, its methods, the OVOS loader and the entry points |
| [OCP plugins, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/ocp-plugins/) | The stream extractor plugins of OpenVoiceOS |

## Related projects

- [LeMetadatarr/py_bandcamp](https://github.com/LeMetadatarr/py_bandcamp): the Bandcamp scraper that reads the page.
- [OpenVoiceOS/ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager): defines the `OCPStreamExtractor` template and loads the plugin.
- [OpenVoiceOS/ovos-media-provider-bandcamp](https://github.com/OpenVoiceOS/ovos-media-provider-bandcamp): searches Bandcamp for the OCP pipeline.
- [OpenVoiceOS/ovos-ocp-youtube-plugin](https://github.com/OpenVoiceOS/ovos-ocp-youtube-plugin): the stream extractor plugin for YouTube.

## License

[Apache-2.0](LICENSE)
