# Deep dive — Energy/resources guests: Benoit Gervais (Mackenzie) & Jeff Currie (ex-Goldman)

**Research only — NOT financial advice. No trades placed or recommended for execution.**
Prepared 2026-12-05 for Hooman. He is a Canadian citizen resident in California with Adobe at ≈57% of net worth, and his framing is quality-first value ("good companies that are cheap"). The spec is `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/DEEP_DIVE_SPEC.md`.

**Episodes**

| Guest | Episode | ID | Published | Transcript |
|---|---|---|---|---|
| Gervais | Pro Picks | `HAiPwbSalk8` | 2026-11-10 | YouTube captions |
| Gervais | Full interview | `rF43Jc1Xsec` | 2026-11-10 | Local Whisper ASR, `data/transcripts/rF43Jc1Xsec.txt` |
| Currie | Pro Picks | `3SCJDVisw7Y` | 2026-11-17 | — |
| Currie | Full interview | `anPcNYc2riw` | 2026-11-17 | — |

The extractions are in `data/picks/batch4.md` (Gervais) and `data/picks/batch3.md` (Currie).

**Labels**
- **VERIFIED** = read in a primary filing or issuer release.
- **SECONDARY** = data vendor (yfinance) or press.
- **ASSUMED** = my arithmetic or judgement on stated inputs.
- **UNVERIFIED** = guest or host claim, or allegations not checked against primary evidence.

**Prices and FX**
- **Prices:** yfinance closes on 2026-12-04; European lines use 2026-12-03 closes (SECONDARY [S30]).
- **FX:** EURUSD 1.0813, CADUSD 0.7025, USDBRL 5.6585.
- **Currency:** each company is valued in one currency, its reporting currency.

**Working files**

Everything is in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/energy_gervais_currie/`.

| Type | Files |
|---|---|
| Extracted numbers | `notes.md` |
| Price data | `pull_yf.py` → `yf_raw_latest.json` |
| Peer multiples | `peers.py` → `peers_2026-12-04.json` |
| Track record | `track_record.py` → `track_record.json`, `track_prices.csv` |
| Filing fetchers | `edgar.py`, `sec_text.py`, `fetch_text.py`, `pdfpages.py` |
| Filing texts and page images | `raw/` |

**Scope notes**
- **SU and CNQ** are covered in `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/inthemoneypod_picks/data/deep_dives/baldwin.md`. Both are WATCH there: SU with a gate ≤C$80, CNQ with a gate ≤C$58. They are referenced here, not redone.
- **1947 Oil & Gas plc** (LSE AIM) is out of scope (see §2.12).

### Disclosures and conflicts (read first)
- **Gervais is talking his book.**
  - All three Pro Picks (PRIO3, VG, VOE) are held in the **Mackenzie Core Resources ETF (MORE)**; the host stated this and Gervais confirmed it on air.
  - He also said on air that he owns WMB, Barrick, TTE and CVE (CVE now below benchmark weight).
  - He said he does **not** own VLO, SCR or uranium.
  - Personal holdings were not stated.
- **Currie is an insider or founder of every pick. Treat all three as promotional.**

  | Company | Role | Status |
  |---|---|---|
  | Abaxx | Non-Executive Chairman, appointed after Q3-26 | Stated on air; consistent with the Abaxx Q3-26 release (VERIFIED [S20]) |
  | Borr Drilling | Director since 2023-10-16 | VERIFIED [S22]; re-elected at the 2026 AGM (SECONDARY [S23]) |
  | 1947 Oil & Gas | Co-founder | VERIFIED, LSE release per batch3 |

**Overlap with Hooman's holdings**
- **Spec list:** JQUA, NVDA, LRCX, AMZN, ANET, CGY.TO, EFX.TO, BDGI.TO, VNP.TO, FTG.TO, WPM, GEV, SHOP.TO, VHT, IEMG, NLR.
- **Direct overlap with this file's picks:** none.
- **Thematic overlap:**
  - **WPM** is precious-metals exposure, like Barrick.
  - **EFX.TO** is energy services, like BORR and WMB.
  - **GEV** turbines power VG's AI "island-mode" plan.
  - **NLR** is uranium, which Gervais holds none of.
  - **IEMG** already holds Brazilian equities, which may include PRIO, so PRIO adds to an existing position (ASSUMED).
- **Older snapshot:** `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/holdings_snapshot.md` (2026-07-07, possibly stale) showed **oil & gas at ≈30% of non-cash across 9 names, including CVE, CNQ and XOM**.
  - If that is still true, any new energy name **adds to an already ~3–4× market-weight concentration**.
  - Confirm current CVE, CNQ and XOM holdings before acting (UNVERIFIED as of December).

### Ticker resolutions and traps
- **"Cincú" = CNQ.**
  - The ASR mangled "CNQ". In the full interview Gervais discusses CNQ as a half-index-weight holding with an "8–9–10%" FCF yield, then contrasts PRIO's ~20% with "what we said earlier about Cincú … eight or nine".
  - Resolution: HIGH (ASSUMED from transcript context).
- **"Synovus" in the ASR = Cenovus (CVE).**
- **"Mark Hill" = Barrick's CEO.** VERIFIED in the Q3-26 release [S10].
- **VOE is a ticker trap.** In US listings VOE is the *Vanguard Mid-Cap Value ETF*. The pick is **voestalpine AG, Vienna "VOE" (VOE.VI)**. A US OTC ADR line (VLPNY) may exist (UNVERIFIED).
- **VG** = Venture Global Inc. (NYSE, IPO 2025). VG was formerly the Vonage ticker (delisted 2022).
- **B** = Barrick Mining Corp. on the NYSE (formerly "GOLD"); ABX on the TSX.
- **PRIO3** = PRIO S.A. ordinary shares on B3 (São Paulo, BRL). Hooman needs a broker with B3 access; IEMG gives only indirect exposure.
- **ABXX** = Abaxx Technologies on Cboe Canada; **ABXXF** is the US OTC line. The yfinance ABXX.NE quote was thin (1 data point), so ABXXF is used for history.
- **BORR** = Borr Drilling Ltd., listed on the NYSE and Oslo.

---

## 1. Comparison

Valuation abbreviations: P/E = price/earnings (TTM = trailing twelve months, fwd = forward, ann. = annualized), EV/EBITDA = enterprise value / EBITDA, ND = net debt, FCF = free cash flow, P/B = price/book. Valuations are rebuilt in §2 (ASSUMED arithmetic on VERIFIED filing figures plus SECONDARY prices).

| Company | Guest | Price | Valuation | Quality | Verdict | Entry gate / what flips it |
|---|---|---|---|---|---|---|
| PRIO (PRIO3) | Gervais | R$60.00 | EV/EBITDA ≈3.8× LTM; P/E 7.9 TTM / 5.7 fwd; FCF yield ≈19.5% (9M ann.) | Medium-High: lifting cost $7.9/bbl, ND/EBITDA 1.1× | **SPECIAL SITUATION** (cheap × medium; Brazil/fiscal/oil-price risk) | Only as a ≤1–2% satellite, as the guest himself sizes it. Flips to PASS if Brent < ~$65 sustained or the export tax is raised |
| Venture Global (VG) | Gervais | $12.24 | EV/EBITDA ≈7.4× FY26 guide; ND/EBITDA ≈4.1×; FCF TTM −$7.5B | Medium: world-class assets, but leverage, litigation and governance | **SPECIAL SITUATION** | Wait for the BP damages award (hearing May 2027) and CP2 first LNG (mid-2027); revisit if FCF turns positive and the BP award is ≤$2B |
| voestalpine (VOE.VI) | Gervais | €33.70 | EV/EBITDA ≈4.3× FY guide; P/B 0.72; P/E 11.3 TTM | Medium: cyclical, ROE ~5%, gearing 17% | **WATCH** | H2 FY26/27 FCF ≥€250M and EBITDA guidance held at €1.6–1.7B; price ≤€36 |
| Williams (WMB) | Gervais (held) | $73.10 | EV/EBITDA 15.7×; P/E 28.8; FCF negative | High: regulated-like gas midstream | **PASS** (expensive) | Revisit at ≤12–13× EBITDA (≈$49–56) |
| Barrick (B / ABX) | Gervais (held) | $37.96 / C$53.99 | P/E 9.4 TTM / 9.1 fwd; FCF yield 7.9%; net cash | Medium-High: Tier-1 assets, mixed governance | **WATCH** | ABGC IPO terms (price and governance) published; ≤$34 (≈8.5× TTM earnings); WPM already gives precious-metals exposure |
| Cenovus (CVE) | Gervais (trimmed) | C$40.29 | EV/EBITDA ≈4.3×; P/E ≈8.5; FCF yield 14.3% (TTM, peak crack) | Medium-High | **WATCH** | Prefer SU/CNQ per Baldwin. Gate ≤C$33 (≈10% FCF yield on ~C$6B normalized FCF, ASSUMED) after Athabasca closes; check existing holding |
| Valero (VLO) | Gervais (doesn't own) | $356.38 | P/E 8.1 TTM but 47× FY25; ≈8.8× mid-cycle EV/EBITDA | High operator, deeply cyclical | **PASS** (peak earnings) | ≤$230 (≈5.7× mid-cycle EV/EBITDA, ≈2.3× book) |
| TotalEnergies (TTE) | Gervais (held) | $87.42 ADR | P/E 8.6 TTM; EV/EBITDA 4.1×; FCF yield 11.8%; dividend yield 4.5% | High: gearing 9.1%, integrated | **WATCH** | ≤$74 ADR (≈12× FY25 earnings) or evidence that 2026 refining margins persist |
| Strathcona (SCR) | Gervais (doesn't own; avoid-lean) | C$35.46 | P/E 13.1 TTM / 7.5 fwd; FCF yield ≈15.5% (Q3 ann.) | Low-Medium governance (controlled; related-party deal) | **PASS** | Minority-protective terms on the Greenfire deal (e.g. majority-of-minority vote) — not expected |
| Abaxx (ABXX) | Currie (chairman) | C$14.52 | Net revenue C$89K/quarter; EV ≈C$470M; ~4 quarters of cash runway | Low: pre-revenue, short-seller allegations | **PASS** | Net trading revenue (after liquidity credits) > C$5M/quarter and an independent audit of incentive programmes |
| Borr Drilling (BORR) | Currie (director) | $4.61 | EV/EBITDA ≈11.8× Q3 ann.; ND/EBITDA ≈7×; 9M net income −$309M | Low: high leverage, rig loss | **PASS** (speculative) | ND/EBITDA < 4× and positive net income for 2 quarters |
| 1947 Oil & Gas (1947 LN) | Currie (co-founder) | — | — | — | **OUT OF SCOPE** (AIM micro-cap; founder conflict) | — |
| *Suncor / CNQ* | (context) | — | see Baldwin | — | WATCH / WATCH | SU ≤C$80; CNQ ≤C$58 (baldwin.md) |

**Bottom line (ASSUMED)**
- **Gervais.** His actual Pro Picks are cheap, but each comes with a question mark:
  - PRIO: Brazilian fiscal and political risk.
  - VG: leverage and the BP arbitration.
  - VOE: a cyclical steelmaker with a guidance cut.
  - None is a clean "good + cheap" shortlist name for a quality-first investor.
  - The best quality-at-a-price idea in his set is **TTE**, which he holds and prefers to XOM, but it is pricing near-peak refining. Wait for the gate.
  - VOE is the most interesting cheap cyclical (P/B 0.72 after −19% since the episode), pending H2 FCF evidence.
- **Currie.** All of his picks are conflicted, and the Abaxx revenue claim he made on air is **materially misleading** (gross fees before rebates). PASS on all.

---

## 2. Company evidence

### 2.1 PRIO S.A. (PRIO3, B3) — Gervais Pro Pick
**Business**
- Brazil's largest independent offshore oil producer. It buys mature Campos Basin fields from Petrobras and majors (Frade, Albacora Leste, Peregrino, Polvo/TBMT) and cuts their lifting costs.
- Reports in **USD under IFRS**; the shares trade in BRL. **Valued here in USD.**

**Valuation** (3Q26 earnings release PDF, pages 12/15/17/19 rendered as images; VERIFIED [S1])

| Item | Value |
|---|---|
| Market cap | 791.6M shares × R$60.00 = R$47.5B = **US$8.39B** (SECONDARY [S30]) |
| Net debt (company definition, excludes leases) | **$3.46B**: loans $2.91B + debentures $1.79B − cash $1.23B. Down from $4.05B (2Q26) and $4.31B (4Q25) |
| Leases | $0.12B (excluded) |
| Abandonment (ARO) provision | $1.09B, a debt-like liability |
| **EV** | **≈$11.85B**, or ≈$12.9B including ARO (ASSUMED) |
| Adjusted EBITDA ex-IFRS16 | Q3 **$1,070.5M** (78% margin); 9M26 $2,801.4M (9M25 $1,042.6M — the Peregrino acquisition and higher Brent) |
| LTM EBITDA | Company reports ND/EBITDA 1.1×, implying ≈$3.1B (ASSUMED) |
| EV/EBITDA | **≈3.8× LTM**; ≈2.8× on Q3 annualized (ASSUMED) |
| P/E | Q3 net income $521.1M; 9M $1,394.4M. yfinance trailing P/E 7.86 / forward 5.68 (SECONDARY) |
| FCF | Q3 operating cash flow $986M − capex $243M = **$743M** (VERIFIED), about 35% annualized at Q3's $94 realized Brent. Using 9M BRL figures (OCF R$10.75B − capex R$3.80B = R$6.94B), the annualized yield is **≈19.5%** (SECONDARY) |
| Shareholder returns | No dividend. Q3 buyback $71M (6.1M shares) |
| Operations | Production 191.6 kbpd; **lifting cost $7.9/bbl** |
| Peer | Petrobras (PETR4): P/E 3.7, EV/EBITDA 3.1 (SECONDARY [S31]) |

**5-year history**
- Year-end prices: R$14.02 (2020) → R$37.15 (2022) → R$41.42 (2025) → R$60.00, so the stock has re-rated about +45% in 2026.
- EBITDA has scaled with acquisitions, so the multiple history is not comparable.

**Quality**
- **Positives:** a very low-cost operator (sub-$8/bbl lifting), fast deleveraging, and buybacks.
- **Risks:**
  - Pure oil-price exposure.
  - M&A-driven growth (lumpy: Q4-25 capex was R$10.6B including the 40% Peregrino purchase).
  - Brazilian fiscal risk: the **export tax since 2026-03-12** plus domestic taxes cost **$119M in Q3** (VERIFIED [S1]).
  - Single-country, single-basin concentration.

**Guest-claim check**

| Guest claim | Evidence | Status |
|---|---|---|
| Sustainable FCF yield ~20% | 9M annualized ≈19.5% at ~$90+ Brent; Q3 annualized higher. "Sustainable" depends on Brent ≥$80 and no new taxes | **VERIFIED at current prices / ASSUMED forward** |
| CNQ ("Cincú") yields 8–9% by contrast | See baldwin.md CNQ section | VERIFIED context (Baldwin) |
| Brazilian real rates high single digits | Not checked against BCB data | UNVERIFIED |
| Dislikes the windfall tax | Export tax confirmed [S1] | VERIFIED (tax exists) |
| Brazil re-rate "got it and gave it back" after the election | Stock flat since the episode (R$60.02 → R$60.00) | Consistent |
| Size 1–2% | Sizing advice | ASSUMED (sensible) |

**Red team**
- At $65 Brent, EBITDA falls by roughly 35–40% (ASSUMED: roughly $25/bbl × 70 Mbbl/yr net ≈ $1.7B revenue sensitivity).
- Brazil could widen the export tax.
- Management may chase another large acquisition at a high price.
- BRL depreciation reduces the dollar value for a USD-based investor, although revenue is in USD (a partial hedge).

**What changes the verdict**
- A dividend policy plus net debt below 0.5× EBITDA would push it toward WATCH/SHORTLIST at the current price.
- A new tax or Brent below $65 would make it PASS.

**Verdict: SPECIAL SITUATION** (Cheap × Medium). Only as a satellite of ≤1–2%, which Gervais also recommends. B3 access is required, and IEMG may already hold PRIO indirectly (ASSUMED).

### 2.2 Venture Global (VG, NYSE) — Gervais Pro Pick
**Business**
- US Gulf Coast LNG developer and operator: Calcasieu Pass, Plaquemines (Phase 1 commercial operation 2026-10-31) and CP2 (first LNG mid-2027).
- It sells some cargoes at spot and the rest on 20-year contracts, so earnings rise when global gas prices rise.

**Valuation** (USD; Q3-26 10-Q and earnings release, VERIFIED [S2][S3])

| Item | Value |
|---|---|
| Shares | Class A 548M + Class B 1,969M = 2,517M |
| Market cap | **$30.8B** |
| Debt | **$44.6B** |
| Cash | $3.42B, plus $1.7B restricted |
| NCI / VGLNG Series A preferred | $3.43B |
| Operating leases | ≈$1.0B (excluded) |
| **EV** | **≈$75.4B** (yfinance $76.6B) |
| Adjusted EBITDA | FY26 guidance **$10.0–10.3B** (9M $6.45B) |
| EV/EBITDA | **≈7.4×** on guidance |
| Net debt / EBITDA | ≈4.1× |
| P/E | Diluted EPS TTM $2.07, so P/E ≈5.9, **flattered by a $1.37B pre-tax Q3 swap gain** (VERIFIED) |
| FCF | OCF TTM $6.85B − capex $14.37B = **−$7.5B** |
| Dividend | $0.04/quarter |
| Peer | Cheniere (LNG): EV/EBITDA 12.3×, forward P/E 14.1 (SECONDARY [S31]) |

**Quality**
- **Positives:** low-cost modular liquefaction and very fast builds.
- **Negatives:**
  - Heavy leverage, and still building.
  - Controlled: the founders hold Class B shares, which are 78% of the share count (ASSUMED structure from the 10-Q). This explains the host's "~70% insider" figure against yfinance's 2.6%, which counts Class A only.
  - **Customer-trust damage:**
    - **BP** won a liability award. The damages hearing is in **May 2027**, and BP seeks **$3.7B to more than $6.0B**, about 12–20% of market cap. VG does not expect the liability cap to apply to BP (VERIFIED, 10-Q [S2]).
    - **Galp** won a breach award, capped at $170M.
    - A **third customer** claims more than $2B; VG argues a $255M cap.

**Guest-claim check**

| Guest/host claim | Evidence | Status |
|---|---|---|
| Price "~$12" | $12.00 on 2026-11-10; $12.24 now | VERIFIED |
| Host: "$16.12 now", below IPO | Wrong on the price (52-week range $5.89–17.46). It is below the $25 IPO price | **REVISE** |
| Debt ~$42B now, peaking at $50–60B | $44.6B at 9/30 [S2]; the peak is a forecast | REVISE (higher already) / ASSUMED |
| #1 or #2 liquefier next to Qatar by 2030 | Depends on CP2 and expansion final investment decisions (FIDs early/mid-2027) | ASSUMED forecast |
| 2030 earnings power $10–12B − $3–4B interest − ~$1B capex − ~$1B tax ≈ $3/share | His own arithmetic gives $4–7B ÷ 2.52B shares = **$1.6–2.8/share**. $3 needs the top end plus fewer shares. FY26 EBITDA guidance is already $10–10.3B, so the "earnings power" is EBITDA-like | **REVISE** (closer to $2–2.8) |
| "Doubles or triples"; 3-year horizon | — | ASSUMED forecast |
| Host: ~70% insider | Class B ≈78% of shares | Plausible (ASSUMED) |

**Red team**
- The BP damages award alone could equal 1–2 years of FCF once capex rolls off.
- Global LNG oversupply in 2027–29 (Qatar North Field, US wave) compresses spot margins, which is exactly when VG's leverage peaks (2028–29 per the guest).
- Controlled-company governance.

**Verdict: SPECIAL SITUATION** (Cheap-ish × Medium). A "show-me" name. Gates: the BP award (≤$2B would be a relief), CP2 first LNG on time, and FCF turning positive. Thematic link to Hooman's **GEV**, whose turbines power VG's "island-mode" plan (VERIFIED, VG release [S3]).

### 2.3 voestalpine AG (VOE.VI, Vienna) — Gervais Pro Pick
**Business**
- Austrian high-grade steel and processing group serving automotive, rail and energy.
- Its "greentec" electric arc furnaces (EAFs) start in H1 2027.
- Fiscal year ends in March. **Valued in EUR.**

**Valuation** (H1 FY26/27 release 2026-11-11 and key-figures page, VERIFIED [S4][S5])

| Item | Value |
|---|---|
| Market cap | 171.45M shares × €33.70 = **€5.78B** |
| Net financial debt | **€1.39B** (company figure, excludes pensions) |
| EV | **≈€7.17B** |
| Equity | €8.03B; **gearing 17.3%** |
| H1 results | Revenue €7,655M; **EBITDA €846M** (about €100M one-offs, incl. the Böhler Profil sale); EBIT €470M; profit after tax €290M; diluted EPS €1.65 |
| Q2 vs Q1 EBITDA | **€351M vs €495M** — weakening |
| H1 cash | **Operating cash flow €394M** (vs €783M); investment €530M; **FCF €24M** (includes about €150M one-off) |
| FY guidance | **EBITDA €1.60–1.70B** (top cut from €1.85B); EBIT €830–930M |
| EV/EBITDA | **≈4.3×** guidance |
| EV/EBIT | ≈8.1× |
| P/B | **0.72** |
| P/E | yfinance trailing EPS 2.97 (P/E 11.3); forward EPS 4.91 (SECONDARY) |
| Peers (SECONDARY [S31]) | SSAB P/B 1.27; Outokumpu P/B 0.46; thyssenkrupp P/B 0.72 |

**5-year history**
- Year-end prices: €24.17 (2020) → €17.57 (2024) → €37.10 (2025) → €33.70.
- Annual EBITDA: €2.61B (FY22/23), €1.74B, €1.40B, €1.53B (FY25/26).
- At ~€1.65B, FY26/27 EBITDA is mid-range. A P/B of 0.72 is low versus the 2025 level, though not a trough.

**Quality**
- A cyclical with modest returns: ROE ≈5% on H1 annualized profit (ASSUMED).
- High-end niches (rail systems, tooling steel) are better than commodity steel.
- **FCF is weak during the EAF capex phase.**
- Insiders/employee foundation and Oberbank hold about 28.5% (SECONDARY).

**Since the episode: −18.9%** (€41.56 → €33.70).
- It fell −7.7% on results day and hit a 52-week low of €31.78.
- Brokers: Jefferies upgraded to Buy (TP €48); Morgan Stanley is equal-weight (TP €48). Severance talks were reported (SECONDARY [S6]).

**Guest-claim check**

| Guest claim | Evidence | Status |
|---|---|---|
| Steel ~$0.30/lb vs copper $5–6/lb and aluminum $1+/lb, so a local-supply premium is cheap | Order of magnitude plausible (EU hot-rolled coil ≈ €600/t ≈ $0.29/lb); not checked against a primary price series | UNVERIFIED |
| Regional premia from tariffs, CBAM and security | EU steel safeguard / CBAM are directionally real | ASSUMED |
| Hard for Canadians to buy directly | Vienna listing | VERIFIED (practical) |

**Red team**
- The guidance cut is fresh.
- Q2 EBITDA fell 29% QoQ.
- European auto demand is weak.
- EAF transition costs keep FCF near zero through 2027.
- Possible restructuring charges.

**What changes the verdict:** H2 FCF ≥ €250M and guidance held. A cheap price and a fixable question make it a WATCH.

**Verdict: WATCH** (Cheap × Medium). Gate: price ≤€36 **and** FY26/27 results (May 2027) confirm EBITDA ≥ €1.6B with positive H2 FCF. No overlap with Hooman's holdings. The July snapshot showed XME as the only steel exposure.

### 2.4 Williams Companies (WMB) — Gervais holding (short card)
**Business:** the largest US natural-gas pipeline system (Transco). Valued in USD from the Q3-26 release (VERIFIED [S7]).

| Item | Value |
|---|---|
| Market cap | **$91.4B** |
| Net debt | **$32.2B** |
| NCI | $5.76B |
| EV | **≈$129.4B** |
| Adjusted EBITDA TTM | $8.25B (FY guidance $8.3–8.5B) |
| EV/EBITDA | **15.7×** |
| P/E | 28.8 GAAP (TTM EPS $2.54) |
| FCF TTM | OCF $6.06B − capex $7.64B = **−$1.58B** (growth capex $7.3–7.9B guided) |
| Leverage | 3.8× |
| Dividend yield | 2.8%; covered 2.4× by adjusted funds from operations |
| Peer | Kinder Morgan (KMI) 14.0× EV/EBITDA |

- **5-year history:** year-end prices $15.34 (2020) → $73.10; it has roughly quintupled. Annual EBITDA went from $5.7B (2022) to $7.4B (2025), so the multiple has expanded sharply.
- **Guest claim:** "our pure pipeline holding" (held). VERIFIED stance.
- **Verdict: PASS** (Expensive × High). Revisit at ≤12–13× EBITDA (≈$49–56 after $38B debt+NCI, ASSUMED).

### 2.5 Barrick Mining (B / ABX) — Gervais holding
**Business:** gold and copper major (Nevada Gold Mines JV, Pueblo Viejo, Loulo-Gounkoto, Reko Diq, Lumwana). Valued in USD from the Q3-26 6-K (VERIFIED [S10]).

| Item | Value |
|---|---|
| Q3 production and costs | Gold **816 koz**; all-in sustaining cost (AISC) **$1,911/oz** |
| Q3 earnings | Adjusted EPS $0.82 |
| Q3 cash | Attributable FCF $0.64B; **net cash $0.9B**; buyback $761M |
| Dividend | $0.175/quarter plus a year-end top-up (50% of attributable FCF) |
| Market cap | $61.8B |
| TTM P/E | **9.4** (net income $6.54B) |
| Forward P/E | 9.1 |
| FCF yield | **7.9%** ($4.88B) |
| Peers (SECONDARY [S31]) | Newmont (NEM) P/E 13.3, EV/EBITDA 6.6; Agnico Eagle (AEM) 14.5, 8.45 |

**5-year history:** year-end prices $19.34 (2020) → $14.86 (2024) → $42.64 (2025) → $37.96.

**American Barrick Gold Corp ("ABGC", NYSE proposed)** (VERIFIED, 6-K/S-11 [S11])
- Holds the North American assets, including 61.5% of NGM.
- It is a minority IPO: Barrick retains the majority, so ABGC will use the NYSE **"controlled company" exemption** from board-independence rules.
- Proceeds are expected to be returned to Barrick shareholders. Size and price are not set.

**Guest stances** (full interview 26:18–30:10, ASR)

| Stance | Status |
|---|---|
| Owns it as "deep value" | VERIFIED stance |
| Nevada IPO is a "terrible idea" | Opinion; the governance concern matches the controlled-company structure |
| Wants Chairman Thornton out | UNVERIFIED: Thornton's chair role was not confirmed in the filing read (ASSUMED) |
| Possible Newmont take-over optionality | ASSUMED speculation |
| Cut gold from mid-30s% to low teens%; favourite is Endeavour | Stance only |

**Red team**
- Sum-of-parts value could be diluted for Barrick holders if ABGC prices cheaply.
- Exposure to Mali and other jurisdictions.
- AISC is rising.
- Gold-price retracement (Currie sees a squeeze below $4,000 near term).

**Verdict: WATCH** (Cheap × Medium-High). Gate: ≤$34 (≈8.5× TTM, ASSUMED) **and** published ABGC terms that do not discount Nevada. **Thematic overlap with WPM** (precious metals), so it would add to existing PM concentration.

### 2.6 Cenovus Energy (CVE) — Gervais trimmed (below benchmark)
**Business:** integrated Canadian oil sands producer with US refining. Valued in CAD from the Q3-26 release (VERIFIED [S8]).

| Item | Value |
|---|---|
| Q3 adjusted funds flow | **C$5.02B** (Q3-25 C$2.47B) |
| Q3 free funds flow | C$3.57B |
| Q3 net income | C$3.36B |
| Net debt | **C$3.0B** (Q2 C$5.4B) |
| Q3 returns | C$1.9B, incl. C$1.5B buyback |
| Buyback authorization | New normal-course issuer bid (NCIB) for about 126.5M shares |
| Market cap | C$74.1B |
| TTM P/E | ≈8.5 |
| FCF yield | ≈**14.3%** (C$10.6B) |
| EV/EBITDA | ≈4.3× (SECONDARY TTM) |

- **5-year history:** year-end prices C$6.77 (2020) → C$22.84 (2025) → C$40.29 (+76% in 2026). TTM figures embed **peak 2026 refining cracks**.
- **Athabasca Oil acquisition** (announced 2026-10-05; about C$12/share; EV C$5.7B; +45 MBOE/d; closing December 2026) (VERIFIED [S8]). This matches Gervais' "bought Athabasca at too high a price" (35:09–36:50).
- **Verdict: WATCH.**
  - Gervais trimmed it, and Baldwin's SU/CNQ are preferred integrated or long-life alternatives.
  - Gate ≤C$33 (ASSUMED: ≈10% FCF yield on ~C$6B normalized FCF, about 55–60% of the peak-crack TTM).
  - **Possible existing holding:** the July snapshot showed CVE +83.6%. Confirm the position before adding.

### 2.7 Valero (VLO) — Gervais does NOT own it (short card)
- **Correction to the extraction:** Gervais owns **MPC, PSX and DINO**, not VLO (38:33–41:20). VLO was a host/description framing.
- **Valuation** (XBRL plus release, VERIFIED [S9]):

| Item | Value |
|---|---|
| TTM diluted EPS | **$43.97** vs FY25 $7.57 |
| P/E | 8.1× TTM vs 47× on FY25 |
| EV | ≈$102–104B depending on lease treatment |
| TTM EBITDA | ≈$21.1B |
| EV/EBITDA | ≈4.9× TTM; **≈8.8× on 2022–25 average EBITDA ($11.8B)** |
| Buybacks TTM | $7.3B |

- **History:** the stock is +123% year to date (FY25 year-end $159.83).
- **Peers:** MPC 5.5×, PSX 7.3×, DINO 2.9×.
- **Verdict: PASS** (Expensive on mid-cycle × High operator). Gate ≤$230 (≈5.7× 2022–25 average EBITDA, ASSUMED).

### 2.8 TotalEnergies (TTE) — Gervais holding ("Total is our name" over XOM/CVX, 41:32–42:10)
Valued in USD (ADR) from the Q3-26 6-K (VERIFIED [S12]).

| Item | Value |
|---|---|
| 9M adjusted net income | **$20.5B** (9M25 $11.75B) |
| Refining & Chemicals adjusted net operating income | **×5.1** (European refining margin $19.4/bbl vs $5.7) — peak refining |
| Gearing | **9.1%** |
| Q3 buyback | $1.5B |
| Interim dividend | €0.90 (+5.9%); policy of >5%/yr dividend growth to 2030 |
| Production | 2,474 kboe/d |
| TTM net income (SECONDARY) | $22.4B, so **P/E 8.6** |
| FCF (SECONDARY) | $22.5B, an **11.8% yield** |
| EV | ≈$224B, **4.1× EBITDA** |
| Peers (SECONDARY [S31]) | XOM P/E 16.7 / EV/EBITDA 8.9; CVX 15.5 / 7.6; SHEL 8.4 / 4.75 |

- **5-year history:** ADR year-end $30.38 (2020) → $63.97 (2025) → $87.42 (+37% in 2026). FY22–25 EBITDA was $59.0B, $50.8B, $42.3B and $38.9B, so 2026 is cyclically high again.
- **Guest claim (TTE better value than XOM/CVX): VERIFIED on multiples.** TTE is at roughly half XOM's P/E and EV/EBITDA.
- **Red team:**
  - Earnings normalize when refining margins mean-revert (2025 net income was $13.1B).
  - French/EU windfall-tax risk.
  - Mozambique LNG and other project risk.
- **Verdict: WATCH** (Fair-to-Cheap × High). Gate **≤$74 ADR** (12× FY25 EPS ≈$6.13, ASSUMED), or wait for 2027 guidance to show refining margins holding. Best quality-at-a-price idea in Gervais' set.

### 2.9 Strathcona Resources (SCR) — Gervais avoids (short card)
**Business:** heavy oil and Montney producer. Q3-26 release, valued in CAD (VERIFIED [S13]).

| Item | Value |
|---|---|
| Production | 123.5 Mboe/d |
| Operating earnings | C$371M |
| FCF | C$286M (≈15.5% yield annualized on C$7.37B market cap) |
| Debt | ≈C$1.7B |
| Dividend | C$0.32/quarter (+7%) |
| P/E | 13.1 TTM / 7.5 forward (SECONDARY) |

**Governance**
- Waterous Energy Fund (WEF) owns **57% of SCR and 72% of Greenfire**, so it sits on both sides of the Greenfire acquisition (VERIFIED [S14]).
- The deal is up to C$740M cash plus 43–60M SCR shares, taking WEF to 60–64% post-deal.
- Gervais: "we don't own it", citing governance (31:47–34:07).

**Verdict: PASS** (Cheap × Low governance).

### 2.10 Abaxx Technologies (ABXX / ABXXF) — Currie Pro Pick (he is chairman)
**Business:** Singapore-based commodity futures exchange and clearing house (LNG, carbon, battery metals, gold). It also has an ID/"smarter markets" tech unit. **Valued in CAD** from the Q3-26 release; table images are saved in `raw/` (VERIFIED [S20]).

| C$ thousands | Q3-26 | Q2-26 |
|---|---|---|
| Transaction and clearing fees | 7,002 | 4,496 |
| Liquidity-related credits (rebates) | **(6,994)** | (4,495) |
| **Net trading and clearing revenue** | **8** | 2 |
| Royalty | 81 | — |
| **Total revenue** | **89** | 2 |
| Net loss | (20,400) | (28,800) |
| Net cash spend | (16,800) | (16,300) |
| Cash | 68,100 | 95,100 |

**Other numbers**
- **Volume:** 1.52M contracts (+71% QoQ). **Average daily open interest was only 782 contracts.**
- **Market cap:** ≈C$538M (37.1M shares × C$14.52; SECONDARY).
- **EV:** ≈C$470M.
- **Runway:** about **4 quarters**, so another financing is likely in 2027 (ASSUMED).

**Short report:** Viceroy Research, 2026-06-11 (SECONDARY [S21]). The stock fell −13.8% that day. These are **allegations, UNVERIFIED**:
- incentive-driven wash or churn volume;
- undisclosed related parties (Kilo Capital, Ivanhoe);
- CBOE quietly exiting its Abaxx Singapore preferred shares on 2026-03-24.

**Guest-claim check**

| Currie claim | Evidence | Status |
|---|---|---|
| "Trading revenue ~$7M last quarter, +56% QoQ" | C$7.0M is **gross** fees; after C$6.99M of rebates, net trading revenue was **C$8K**. The 56% is gross fee growth (7,002 / 4,496 = +55.7%) | **REVISE — materially misleading** |
| Liquidity incentives are "effectively capex" | Accounting treats them as contra-revenue; economically they are a customer-acquisition cost with no evidence yet of self-sustaining liquidity (open interest 782) | UNVERIFIED / opinion |
| $16–17 is a "fantastic entry" | Now C$14.52 (−9% to −15%); ABXXF −70% over 1 year | Fact check only |
| Chairs the disclosure committee | Insider | Conflict |

**Verdict: PASS** (Expensive × Low; conflicted promoter).

### 2.11 Borr Drilling (BORR) — Currie Pro Pick (he is a director)
**Business:** modern shallow-water jack-up driller (Middle East, Mexico, West Africa, Southeast Asia). Valued in USD from the Q3-26 6-K, 2026-11-18 (VERIFIED [S24]).

| Item | Value |
|---|---|
| 9M adjusted EBITDA | **$211.2M** (9M25 $364.9M, −42%) |
| 9M net income | **−$309.1M** |
| Q3 | Revenue $263.1M; adjusted EBITDA $78.9M |
| Net debt | ≈**$2.29B** (debt $2.49B, cash $0.20B) |
| Market cap | $1.43B |
| EV | ≈$3.72B |
| EV/EBITDA | **≈11.8×** on Q3 annualized |
| ND/EBITDA | ≈7× |
| Insiders | 17.6% (SECONDARY) |
| Broker | Fearnley Buy, TP $3.80 (below the current price) |

**Prospector 5 sinking** (VERIFIED [S24]; deaths SECONDARY)
- The rig sank off Gabon on 2026-10-24: a total loss, with four deaths reported.
- Hull insurance is $200M (net book value $94.8M), but there is **no loss-of-hire cover**.

**Guest claim:** post-war Middle East re-drilling demand. This is an ASSUMED forecast; 2026 EBITDA is falling, not rising.

**Verdict: PASS** (Expensive on leverage × Low).

### 2.12 1947 Oil & Gas plc (1947 LN) — out of scope
An AIM micro-cap (about £65M at its 2026-09-28 admission) that Currie co-founded. His "67% FCF yield, 0.8× EBITDA" claim is UNVERIFIED and promotional. No further work.

### 2.13 Reference: Suncor (SU) and Canadian Natural (CNQ)
- Covered in baldwin.md: both **WATCH**, SU gate ≤C$80, CNQ gate ≤C$58.
- Gervais holds CNQ at about half index weight and cites an 8–10% FCF yield.

---

## 3. Guest track records

### 3.1 Benoit Gervais (Mackenzie)
**Credentials**
- MSc, CFA. Managing Director and co-head of the Mackenzie Resources & Energy Evolution team; joined Mackenzie in 2001 (batch4, VERIFIED via description and Mackenzie PDF).
- Team AUM ≈$14B (host claim, UNVERIFIED). Fund lineage goes back to 1978.

**Fund proxy: MORE.TO** (yfinance adjusted, SECONDARY [S30]; `track_record.py`)
- Since inception (2024-09-10): **+94.9%**, vs:
  - XEG +82.2%;
  - XMA +107.3%;
  - 50/50 XEG/XMA ≈ **+94.8%**;
  - XIC +62.8%.
- On this crude proxy he **matched** a passive energy/materials blend, i.e. no clear alpha, while beating the broad TSX by about 32 points (ASSUMED interpretation).
- Mackenzie's MORE page claims 1-year **41.9% vs benchmark 26.7%** and since-inception annualized 39.2% vs 34.2% (issuer, likely as of 2026-10-31, SECONDARY [S25]).
- Fees: 0.81% MER; ~$117M AUM (SECONDARY).

**Dated picks:** none found (no BNN Market Call record, and no past-pick recap in either episode). Returns since the 2026-11-10 episode are 4 weeks only, i.e. noise:

| Set | Returns | Equal-weight | XEG |
|---|---|---|---|
| Pro Picks | PRIO 0.0%, VG +2.0%, **VOE −18.9%** | **−5.6%** | +0.8% |
| Holds discussed | B −3.9%, CVE +2.4%, TTE −0.5%, WMB +8.4% | +1.6% | +0.8% |

**Admitted mistake:** playing the Brazil re-rate and giving it back.

**One-line read (ASSUMED):** a credible, benchmark-aware resource PM whose ETF tracks a blended energy/materials index. The picks are idiosyncratic and cheap, but no long verifiable pick record exists.

### 3.2 Jeff Currie
**Credentials:** former Goldman Sachs global head of commodities research. He was then Carlyle Chief Strategy Officer for Energy Pathways and is now a Senior Advisor (VERIFIED per batch3).

**Macro call record** (SECONDARY [S30][S26])
- **"New commodity supercycle"** (Goldman, October 2020), proxied by GSG:
  - +149.7% to the 2022-06-08 peak vs SPY +24.5%;
  - **+208.6% to now** vs SPY +134.2%.
  - A genuine, large, correct call.
- Also known for calling $100+ oil in the 2000s and "lower for longer" in the 2010s (SECONDARY).

**Pick record (all conflicted)**
- **BORR since he joined the board (2023-10-16): −29.1% vs OIH +10.2%.**
- Since the 2026-11-17 episode (2.5 weeks, noise): ABXXF +15.2%, BORR +45.0%, XLE −0.7%.

**One-line read (ASSUMED):** an excellent macro strategist with a strong supercycle call, but his *stock* picks here are his own boardrooms. The one with history (BORR) has badly lagged, and his Abaxx revenue claim on air was misleading.

---

## 4. Sources (accessed 2026-12-04/05)
- [S1] PRIO 3Q26 earnings release (PDF): https://filemanager-cdn.mziq.com/published/cecb3d3e-6bd6-4edd-b9b3-3cacde780cac/f133038c-aacc-4ec3-9eb8-7567bf306016
- [S2] Venture Global 10-Q Q3-26: https://www.sec.gov/Archives/edgar/data/2007855/000200785526000088/vg-20260930.htm
- [S3] Venture Global Q3-26 earnings release: https://www.sec.gov/Archives/edgar/data/2007855/000200785526000091/vgincq32026earningsrelease.htm
- [S4] voestalpine H1 2026/27 release (2026-11-11): https://www.voestalpine.com/group/static/sites/group/.downloads/en/publications-2026-27/2026-11-11-voestalpine-with-solid-results-in-the-first-half-of-2026-27.pdf
- [S5] voestalpine key figures Q2 26/27: https://reports.voestalpine.com/2627/qr/2/the-group/key-figures.html
- [S6] voestalpine broker actions, 52-week low and severance talks (newscase, 2026-11-22; SECONDARY). URL not retained; search "voestalpine Jefferies upgrade November 2026".
- [S7] Williams Q3-26 earnings release: https://www.sec.gov/Archives/edgar/data/107263/000010726326000035/wmb_20260930xer.htm
- [S8] Cenovus Q3-26 news release: https://www.sec.gov/Archives/edgar/data/1475260/000147526026000041/q32026newsrelease.htm
- [S9] Valero Q3-26 earnings release: https://www.sec.gov/Archives/edgar/data/1035002/000162828026066795/a9302026exh9901earningsrel.htm
- [S10] Barrick Q3-26 6-K: https://www.sec.gov/Archives/edgar/data/756894/000119312526453391/d141003dex991.htm and https://www.sec.gov/Archives/edgar/data/756894/000119312526453391/d141003dex992.htm
- [S11] Barrick 6-K on the American Barrick Gold Corp S-11: https://www.sec.gov/Archives/edgar/data/756894/000119312526455707/d111970dex991.htm (also ex99.2, ex99.3)
- [S12] TotalEnergies Q3-26 6-K: https://www.sec.gov/Archives/edgar/data/879764/000110465926119833/tm2628392d1_ex99-1.htm and https://www.sec.gov/Archives/edgar/data/879764/000110465926119833/tm2628392d1_ex99-2.htm
- [S13] Strathcona Q3-26 release: https://www.strathconaresources.com/strathcona-resources-ltd-reports-third-quarter-2026-financial-and-operating-results-and-announces-quarterly-dividend/
- [S14] Strathcona–Greenfire acquisition announcement (2026-11-08): https://www.greenfireres.com/news-releases/strathcona-resources-ltd-announces-agreement-to-acquire-greenfire-resources-ltd/
- [S20] Abaxx Q3-26 results (2026-11-12): https://investors.abaxx.tech/press-releases/abaxx-technologies-inc-reports-third-quarter-2026-results
- [S21] Viceroy Research short report on Abaxx (2026-06-11), via Investing.com and activ8insights coverage (SECONDARY; allegations). URL not retained.
- [S22] Borr Drilling 6-K ex99-1, Currie appointed director: https://www.sec.gov/Archives/edgar/data/1715497/000114036123049487/ef20013154_ex99-1.htm
- [S23] Borr Drilling 2026 AGM results (FT announcement, 2026-05-20; SECONDARY). URL not retained.
- [S24] Borr Drilling Q3-26 6-K: https://www.sec.gov/Archives/edgar/data/1715497/000162828026074853/q320266-k.htm
- [S25] Mackenzie Core Resources ETF (MORE) product page (issuer performance; SECONDARY): https://www.mackenzieinvestments.com/en/products/etf/mackenzie-core-resources-etf
- [S26] Jeff Currie biography and supercycle call (Wikipedia/Wikiwand; SECONDARY): https://en.wikipedia.org/wiki/Jeff_Currie
- [S30] Yahoo Finance via yfinance (prices to 2026-12-04, statements, FX), saved in `energy_gervais_currie/yf_raw_latest.json`, `track_prices.csv` and `track_record.json`; e.g. https://finance.yahoo.com/quote/PRIO3.SA
- [S31] Peer multiples, yfinance `.info` 2026-12-04, in `energy_gervais_currie/peers_2026-12-04.json`.
- Transcripts: `data/transcripts/rF43Jc1Xsec.txt` (Gervais full interview, ASR). Extractions: `data/picks/batch4.md` and `data/picks/batch3.md`.
