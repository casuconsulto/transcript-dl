#!/usr/bin/env python3
"""transcript downloader: youtube url/id -> txt/md/srt/vtt/json.
usage: transcript.py <url-or-id> [--format txt|md|srt|vtt|json] [--lang en] [-o file]
"""
import argparse, json, re, sys
from youtube_transcript_api import YouTubeTranscriptApi

def video_id(s):
    m = re.search(r'(?:v=|youtu\.be/|shorts/|live/|embed/)([A-Za-z0-9_-]{11})', s)
    if m: return m.group(1)
    if re.fullmatch(r'[A-Za-z0-9_-]{11}', s): return s
    sys.exit(f"can't find a youtube video id in: {s}")

def stamp(sec, comma=False):
    ms = int(round((sec - int(sec)) * 1000)); sec = int(sec)
    return f"{sec//3600:02d}:{sec%3600//60:02d}:{sec%60:02d}{',' if comma else '.'}{ms:03d}"

def render(snips, fmt, vid):
    if fmt == 'json':
        return json.dumps([{'start': s.start, 'duration': s.duration, 'text': s.text} for s in snips], indent=1)
    if fmt == 'srt':
        return '\n\n'.join(f"{i+1}\n{stamp(s.start,True)} --> {stamp(s.start+s.duration,True)}\n{s.text}" for i,s in enumerate(snips)) + '\n'
    if fmt == 'vtt':
        return 'WEBVTT\n\n' + '\n\n'.join(f"{stamp(s.start)} --> {stamp(s.start+s.duration)}\n{s.text}" for s in snips) + '\n'
    if fmt == 'md':
        head = f"# transcript — https://www.youtube.com/watch?v={vid}\n\n"
        return head + '\n'.join(f"[{int(s.start)//60}:{int(s.start)%60:02d}] {s.text}" for s in snips) + '\n'
    return ' '.join(s.text.replace('\n',' ') for s in snips) + '\n'

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('video'); ap.add_argument('--format', default='md', choices=['txt','md','srt','vtt','json'])
    ap.add_argument('--lang', default='en'); ap.add_argument('-o','--out')
    a = ap.parse_args(); vid = video_id(a.video)
    api = YouTubeTranscriptApi()
    try:
        snips = api.fetch(vid, languages=[a.lang])
    except Exception:
        # fall back to any available track, translated if needed
        listing = api.list(vid)
        track = next(iter(listing), None)
        if track is None: sys.exit('no captions available for this video')
        snips = track.fetch()
    out = render(list(snips), a.format, vid)
    if a.out:
        open(a.out,'w').write(out); print(f"{a.out}: {len(list(snips))} lines", file=sys.stderr)
    else:
        sys.stdout.write(out)

if __name__ == '__main__':
    main()
