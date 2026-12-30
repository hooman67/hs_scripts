"""Fetch YouTube auto-caption transcripts for tracked analyst videos.
Usage: uv run --with youtube-transcript-api python fetch_transcripts.py ID [ID ...]
Output: transcripts/<ID>.txt with [mm:ss] timestamps. ASR captions: names/tickers may be mis-transcribed.
Fallback if YouTube blocks captions: ../../inthemoneypod_picks/data/fetch_audio_asr.sh approach (yt-dlp + mlx-whisper)."""
import sys, time, pathlib
from youtube_transcript_api import YouTubeTranscriptApi
out = pathlib.Path(__file__).parent / "transcripts"; out.mkdir(exist_ok=True)
api = YouTubeTranscriptApi()
for vid in sys.argv[1:]:
    f = out / f"{vid}.txt"
    if f.exists():
        print("SKIP", vid); continue
    try:
        t = api.fetch(vid, languages=["en"])
        body = "\n".join(f"[{int(s.start)//60:02d}:{int(s.start)%60:02d}] {s.text}" for s in t.snippets)
        f.write_text(f"# https://www.youtube.com/watch?v={vid}\n# source=YouTube captions via youtube-transcript-api (ASR, may contain errors)\n\n{body}\n")
        print("OK", vid, len(body.split()), "words", flush=True)
    except Exception as e:
        print("ERR", vid, type(e).__name__, str(e)[:150], flush=True)
    time.sleep(8)
