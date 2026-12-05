import sys, time, mlx_whisper
vid, src, dst, title = sys.argv[1:5]
t0 = time.time()
r = mlx_whisper.transcribe(src, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="en")
lines = [f"[{int(s['start'])//60:02d}:{int(s['start'])%60:02d}] {s['text'].strip()}" for s in r["segments"]]
open(dst, "w").write(f"# {title}\n# https://www.youtube.com/watch?v={vid}\n# source=publisher audio, local ASR (mlx-whisper large-v3-turbo); YouTube captions were IP-blocked. Names/tickers may be mis-transcribed.\n\n" + "\n".join(lines) + "\n")
print("ASR done", vid, round(time.time() - t0), "s", len(lines), "segments")
