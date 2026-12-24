# Stream extraction
<!-- agent-hint
covers: accepted links, the returned data, failures and limits
source: ovos_ocp_bandcamp_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: python.md
-->

This page tells you which links the plugin takes, what it returns, and what occurs when it gets no stream.

## Example

A media result can give a Bandcamp link in one of these two forms:

```text
bandcamp//https://artist.bandcamp.com/track/some-song
https://artist.bandcamp.com/track/some-song
```

The first form names the plugin with its stream extractor id (SEI), `bandcamp`.
The second form is the page address.

## Steps

```mermaid
flowchart LR
    A[Bandcamp link] --> B[ovos-plugin-manager loader]
    B --> C[this plugin]
    C --> D[py_bandcamp reads the page]
    D --> E[stream address and track data]
```

1. The media player gives the link to the stream extractor loader of `ovos-plugin-manager`.
2. The loader selects this plugin for the link.
3. The plugin removes the `bandcamp//` prefix, if the link has it.
4. `py_bandcamp` downloads the page and reads its data.
5. The plugin returns a dictionary. The `uri` key holds the stream address.

## Links that the plugin takes

The plugin takes a link in each of these cases:

- The link starts with `bandcamp`, for example `bandcamp//<page address>`.
- The link contains `bandcamp.`, for example `https://artist.bandcamp.com/album/x`.

The plugin removes only the full `bandcamp//` prefix.

A page on a custom domain can have no `bandcamp.` in its address.
Put `bandcamp//` before such a link.

## Returned data

The `get_stream_data` function of `py_bandcamp` reads the page.
The plugin renames its `stream` key to `uri` and keeps the other keys.
The [source of `get_stream_data`](https://github.com/LeMetadatarr/py_bandcamp/blob/dev/py_bandcamp/utils.py) gives the full set.

| Key | Content |
| :--- | :--- |
| `uri` | The address of the 128 kbit/s MP3 stream (`mp3-128`) |
| `title` | The name in the page data |
| `artist` | The artist name |
| `album_name` | The album name for a track link. `None` for an album link, where `title` holds the album name |
| `image` | The image in the page data |
| `url` | The page address |
| `tags` | The keywords and tags of the page |
| `categories` | The type of the page data |

The plugin ignores the `video` argument. The stream is audio.

## When there is no stream

`extract_stream` raises an exception when the page has no MP3 stream, or when `py_bandcamp` cannot read the page.

The loader of `ovos-plugin-manager` catches the exception and logs an error.
It then returns the link unchanged.

## Limits

- One link gives one stream. The plugin does not return the list of tracks of an album.
- For an album link, `py_bandcamp` can return the stream of the first track in the track list of the page.
- The plugin needs an internet connection.

---

[Home](index.md) · [Next →](python.md)
