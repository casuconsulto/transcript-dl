# transcript-dl

a small command-line tool that downloads a YouTube video's transcript
(captions). give it a URL or a bare video id; it prints the transcript
or writes it to a file.

## setup

requires Python 3 and one package:

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## use

```
.venv/bin/python transcript.py <url-or-id> [--format md|txt|srt|vtt|json] [--lang en] [-o file]
```

- `--format` defaults to `md`: a heading with the video URL, then one
  `[m:ss] text` line per caption. `txt` is plain flowing text, `srt`
  and `vtt` are subtitle files, `json` is the raw
  start/duration/text list.
- `--lang` defaults to `en`. if the requested language has no caption
  track, it falls back to any available track.
- `-o file` writes to a file instead of stdout.
- accepted inputs: watch URLs, `youtu.be` links, shorts/live/embed
  URLs, or the 11-character video id alone.

## notes

YouTube blocks requests from some cloud-provider IP ranges, so this
may fail from a cloud server while working fine from a home connection
or other VM. it never uses cookies — cookie authentication gets
accounts banned, per the upstream library's docs.

## structure

```
transcript.py      the whole tool
requirements.txt   youtube-transcript-api
```
