"""Fetch the newest available Gareth Soloway "My Trading Game Plan" transcript for /fin-check.

Usage:
  uv run -q --with yt-dlp --with youtube-transcript-api python3 ~/.claude/scripts/soloway_gameplan.py [--n 1]

Lists the public game-plan playlist (newest first), skips episodes whose captions are not yet
available (live/upcoming or still processing), caches transcripts under the fin_research
analyst_tracking topic, and prints one line per episode: STATUS|video_id|title|path.
Captions are YouTube ASR: tickers and levels may be mis-transcribed. Member-only videos are not
accessible.
"""
import argparse
import pathlib
import subprocess

from youtube_transcript_api import YouTubeTranscriptApi

PLAYLIST = "https://www.youtube.com/playlist?list=PLOfMzX_5qjB53vqip38BdRJ0Or9soHyoH"
OUT = pathlib.Path(__file__).resolve().parents[2] / (
    "fin_research/portfolio/research/analyst_tracking/data/transcripts"
)


def playlist(limit):
    res = subprocess.run(
        ["yt-dlp", "--flat-playlist", "--playlist-end", str(limit), "--print", "%(id)s|%(title)s", PLAYLIST],
        capture_output=True, text=True, check=True,
    )
    return [line.split("|", 1) for line in res.stdout.splitlines() if "|" in line]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1, help="number of available episodes to return")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    api, found = YouTubeTranscriptApi(), 0
    for vid, title in playlist(args.n + 5):
        f = OUT / f"{vid}.txt"
        if not f.exists():
            try:
                t = api.fetch(vid, languages=["en"])
            except Exception as e:
                print(f"UNAVAILABLE|{vid}|{title}|{type(e).__name__}")
                continue
            body = "\n".join(f"[{int(s.start)//60:02d}:{int(s.start)%60:02d}] {s.text}" for s in t.snippets)
            f.write_text(
                f"# {title}\n# https://www.youtube.com/watch?v={vid}\n"
                f"# source=YouTube captions via youtube-transcript-api (ASR, may contain errors)\n\n{body}\n"
            )
        print(f"OK|{vid}|{title}|{f}")
        found += 1
        if found >= args.n:
            break


if __name__ == "__main__":
    main()
