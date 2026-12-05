# Pick-extraction spec (shared by all extraction agents)

Context: Hooman (Canadian citizen, California resident; Adobe ~57% of net worth) wants the companies
picked on Amber Kanwar's "In the Money" podcast (youtube.com/@inthemoneypod) researched to find
GOOD companies that are CHEAP (benchmark: Build Canada research at
/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/build_canada/SUMMARY.md).
This step ONLY extracts what guests said. No valuation work yet. Not financial advice.

Transcripts: ../transcripts/<video_id>.txt (YouTube auto-captions = ASR; company names/tickers are
often mis-transcribed — resolve them carefully, e.g. by context, exchange, sector, web_search; mark
uncertain resolutions UNVERIFIED). Video URL = https://www.youtube.com/watch?v=<id>.

For each episode pair (Pro Picks short + full interview of the same guest; confirm pairing):
1. Episode metadata: title, video id(s), publish date (get from web_fetch of the watch page raw HTML
   `"publishDate"`/`"uploadDate"`, or BNN Bloomberg / podcast listing via web_search; label source),
   guest name, firm, role, fund(s) managed.
2. Every company the guest recommends/owns/likes (BUY/OWN/ADD), plus explicit AVOID/SELL/short calls
   and names the host raises that the guest endorses. For each: company, ticker + exchange (resolved),
   country, approx size class (large/mid/small/micro – ASSUMED from quick knowledge is OK, flagged),
   sector, call type (Top Pro Pick / held / mentioned positively / avoid / short), timestamp(s),
   2–4 sentence paraphrase of the thesis incl. any numbers the guest claimed (valuation multiple,
   growth, catalyst, price target) — numbers are guest claims, label "GUEST CLAIM".
3. Scope tag per pick: IN-SCOPE = US/Canada/international mid & large caps, Canadian small caps,
   REITs/real estate. OUT-OF-SCOPE = junior / pre-production miners (list them but mark excluded),
   ETFs/commodities themselves (list as macro views, not picks).
4. Past-pick review segment (Pro Picks "past picks" recap): list prior picks named, dates, and the
   returns stated on air (GUEST/HOST CLAIM). These feed the guest track-record check later.
5. Guest's macro thesis in 3–5 bullets; any admitted mistakes; disclosures (owns it personally/fund).

Output: write `<batch_name>.md` in this picks folder (human-readable, one section per episode pair,
a pick table per pair), plus `<batch_name>.json` = list of objects
{episode_ids, publish_date, guest, firm, company, ticker, exchange, country, size_class, sector,
 call_type, scope, thesis, guest_numbers, timestamps, resolution_confidence}.
Keep tool outputs small (<14k tokens per call; read transcripts in chunks with view_range).
Return to the caller: a ≤200-word summary listing in-scope picks as `TICKER (exchange) — guest`.
