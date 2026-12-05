"""Fetch YouTube transcripts for In the Money (@inthemoneypod) episodes newer than the
Oct 15 2026 Build Canada episode (FErNU1mQwEM). Uses youtube-transcript-api; YouTube
auto-captions (ASR) — names/tickers may be mis-transcribed. Run:
uv run --with youtube-transcript-api python fetch_transcripts.py
"""
import json, time, pathlib
from youtube_transcript_api import YouTubeTranscriptApi
here = pathlib.Path(__file__).parent
out = here / "transcripts"; out.mkdir(exist_ok=True)
api = YouTubeTranscriptApi()
for line in (here / "video_list.txt").read_text().splitlines():
    vid, dur, title = line.split("|", 2)
    if vid == "FErNU1mQwEM":
        break
    f = out / f"{vid}.txt"
    if f.exists():
        continue
    for attempt in range(3):
        try:
            t = api.fetch(vid, languages=["en"])
            body = "\n".join(f"[{int(s.start)//60:02d}:{int(s.start)%60:02d}] {s.text}" for s in t.snippets)
            f.write_text(f"# {title}\n# https://www.youtube.com/watch?v={vid}\n# duration_s={dur}; source=YouTube captions via youtube-transcript-api (ASR, may contain errors)\n\n{body}\n")
            print("OK", vid, title[:60], flush=True)
            break
        except Exception as e:
            print("ERR", vid, attempt, type(e).__name__, flush=True)
            time.sleep(300 * (attempt + 1))
    time.sleep(45)
print("DONE")
