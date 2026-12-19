# transcript-dl

youtube transcript downloader. url or id in, transcript out.

    .venv/bin/python transcript.py <url-or-id> [--format md|txt|srt|vtt|json] [--lang en] [-o file]

default format md with [m:ss] timestamps. falls back to any available
caption track when the requested language is missing.

note: youtube blocks cloud-provider ips (ec2 gets RequestBlocked);
this runs fine from the vm. no cookies, ever — cookie auth gets
accounts banned per upstream docs.
