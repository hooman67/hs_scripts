# Wave 2 — AI-assisted drug discovery: deep dive (AZN/Roche test, Schrödinger, landscape, Lilly, final sleeve)

Status: DONE — 2026-12-15 (report §1–11 above; raw evidence E1–E5 below). Research only; not advice; no trades placed.
Builds on `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/theme_reallocation_2027/data/wave1_drug_discovery.md` (prices 2026-12-11).

## Progress log (crash-recovery)
- 2026-12-15 batch 0: read Wave 1, SUMMARY §3, healthcare sleeve file, DECISIONS 2026-09-07/09-14/12-12/12-15. Next: yfinance pulls (prices, fundamentals, valuation history, correlations), then web evidence per pharma.
- 2026-12-15 batch 1 DONE: yfinance pulls saved below as E1–E3 (last US bar 2026-12-14; HK 2026-12-15). Next: web evidence (pharma AI claims, LLY Q3/guide, SDGR, SLP status, Insilico, ETFs, patent cliffs).
- 2026-12-15 batch 2 DONE: LLY Q3/guide + AI, SDGR financials, SLP taken private, RXRX FDA alignment, Insilico, HLTH saved as E4. Next: AI evidence for each big pharma (AZN, Roche, NVS, SNY, MRK, PFE, BMY, GSK, NVO, JNJ, AMGN, REGN, VRTX, TAK) + R&D-productivity evidence + patent cliffs.
- 2026-12-15 batch 3 DONE: big-pharma AI evidence, R&D-productivity papers (incl. 2026 Ph2 PoS 19.5%), patent cliffs, LLY news/consensus, ETF look-through, sleeve correlations saved as E5. Next: write report §1–11 above the raw log.
- 2026-12-15 batch 4 DONE: report §1–11 written; status DONE.

---
## 1. Bottom line (prices: last US close 2026-12-14; research only, Hooman decides)
- **The theme is real but slow.** AI clearly speeds up early chemistry. The best 2026 peer-reviewed count shows AI-made molecules pass Phase 1 more often (77.8%). It shows **no Phase-2 advantage yet** (19.5%, versus an industry norm of roughly 28%). Phase 2 is where most of the money is lost. No big pharma reports any profit that can be traced to AI. (E5)
- **Q1 — AZN and Roche survive the test, but narrowly.** They are best read as *quality pharma at fair prices with an AI call option*, not as proven AI winners. Across 15 large pharma and biotech names, they score highest once AI evidence, quality, valuation versus their own history, diversification against VHT, and patent-cliff risk are combined (§4). Sanofi and LLY are close behind. The concrete edges: Roche has data assets (Flatiron, Foundation Medicine), a GPU fleet, and a Recursion target it has now validated. AZN has the most quantified AI share of its pipeline, a $200M Tempus data commitment, and the cheapest P/E in its own 4-year history. Neither is in VHT. Both have a correlation near zero or negative with the AI basket.
- **Q2 — Schrödinger: keep it as a small, event-gated satellite, and tighten the price gate.** It is the only pure-play with recurring software revenue (ACV ≈ $227M, gross margin 75%), net cash of $373M and no debt. It co-designed zasocitinib, which beat the incumbent drug head-to-head in Phase 3 and has an FDA decision due Q1-2027. But at ~5.9× ACV the price already pays for part of the pipeline. It also trades with the AI basket (corr. 0.38, beta 1.7). **New gate: ≤$20 (≈5× ACV)**, replacing ≤$24.
- **Q3 — Landscape.** The ranking is: quality big pharma > SDGR (gated) > Certara (watch) > RXRX (lottery ticket) > everyone else. **No pure AI-drug-discovery ETF is worth owning.** ARKG and HLTH are healthcare-AI or genomics beta with a 0.51 correlation to the AI basket. The honest alternative is IXJ or VHT. It captures "pharma gets more productive" about as well as any stock picks, but IXJ correlates 0.97 with VHT, so it adds almost nothing to what Hooman already owns. A direct AZN + Roche pair correlates 0.70 with VHT and adds non-US exposure.
- **Q4 — LLY: not owned directly today**; only ~0.19% look-through via VHT. It is not in the AI sleeve: its AI is infrastructure, no Lilly molecule is publicly AI-originated, and its price is driven by obesity drugs. It belongs in the existing gated 1% **Healthcare** slot. The gate should roll with earnings, not stay at a fixed $1,050. **Tranche 1 at ≤22× FY27 consensus EPS (≈ $1,125 today); tranche 2 at ≤20× (≈ $1,020).** It is at 26.7× now, so it is not a buy. If the late-January FY27 guidance lifts EPS, the gates rise automatically.
- **Q5 — Sleeve (1.5%, sits on top of the 5.5% Healthcare sleeve, giving a 7.0% healthcare complex):**

| Name | Target | Buy now | Add rest when |
|---|---|---|---|
| AZN | 0.6% | 10 shares (~$1.8k) | ≤$169 |
| Roche (RHHBY) | 0.6% | 22 shares (~$1.2k) | ≤$53.4 |
| SDGR | 0.2% | none | ≤$20 plus the Feb-2027 print |
| RXRX | ≤0.1% | none | Phase 3 first patient dosed plus runway |

  Starter total ≈ $3.0k (0.48%). Every name stays far below the 2% cap. Changes versus the prior proposal are in §8.

## 2. Plain-English explainer — what "AI-assisted drug discovery" is and how an investor gets paid
**The problem it attacks.** A new medicine typically takes 10–15 years and >$2B including failures (widely cited Tufts/DiMasi estimate, ASSUMED). Roughly 9 in 10 drugs that enter human trials fail. The pipeline runs:
1. **Target ID**: pick the protein or gene to hit.
2. **Hit finding**: find any molecule that touches it.
3. **Lead optimization**: tune potency and safety, the "medicinal chemistry" loop.
4. **Preclinical**: animal and toxicology work.
5. **Clinical trials**: **Phase 1** (safety, small n), **Phase 2** (does it work? the big killer), **Phase 3** (large confirmatory trial).
6. **Approval**: the FDA's decision date is the **PDUFA** date.

**Where AI actually helps (strongest evidence → weakest):**

| Step | What the AI does | Evidence today |
|---|---|---|
| Lead optimization / molecule design | Physics simulation of binding (Schrödinger's **FEP+**, free-energy perturbation, predicts how tightly a molecule binds), generative chemistry that proposes new molecules, ML prediction of **ADMET** (absorption, distribution, metabolism, excretion, toxicity) | **Good.** Fewer molecules synthesized; company-reported 50–75% fewer design rounds (Novo) and a backup molecule in 7 months vs >2 years (Roche). Higher Ph1 pass rates (77.8–90%). |
| Structure prediction | AlphaFold-style protein structures | Good as a research tool; it is now a commodity (open models) |
| Target discovery | Mining genetics, cell images and patient data for new biology (Recursion maps, Regeneron Genetics Center, Flatiron/Tempus) | **Early.** 37% of AI assets hit novel targets; Phase-2 success not yet better (19.5%) |
| Trials and operations | Patient selection from real-world data, trial-site choice, document drafting, drug-safety monitoring | Plausible cost savings; little audited data |

**How an investor can make money from it (five routes):**
1. **Own the drug-makers** that use AI best. The gain arrives slowly, as more approvals per R&D dollar and better margins. Low risk, low "theme purity." (AZN, Roche, LLY)
2. **Sell the picks and shovels**: software, simulation, compute. Recurring revenue, but AI may commoditise it. (SDGR, Certara, NVDA — excluded)
3. **Own the data**: patient and genomic records that train models. (Roche/Flatiron/FMI, Tempus, Illumina)
4. **AI-native biotechs**: their own drugs plus partner milestones and royalties. Binary, cash-burning, high-beta. (RXRX, Insilico, Absci, Relay)
5. **CROs and tools** (outsourced R&D, lab instruments): indirect. (IQVIA, TMO, DHR)

**Jargon used below:**
- **ACV**: annual contract value of software subscriptions.
- **LOE / patent cliff**: loss of exclusivity, when generics or biosimilars arrive.
- **ROIC**: return on invested capital.
- **PoS**: probability of success.
- **Fwd P/E**: price ÷ next-year consensus EPS.
- **Look-through**: exposure held inside an ETF.
- **AI4**: an equal-weight NVDA/MSFT/ORCL/AVGO basket.
- **β**: beta to the S&P 500.

## 3. Landscape map and master comparison table
**Map (where each player sits):**

| Layer | Who | Theme purity | Investable for Hooman? |
|---|---|---|---|
| Large pharma users | AZN, Roche, LLY, NVS, SNY, MRK, PFE, BMY, GSK, NVO, JNJ, AMGN, REGN, VRTX, TAK | low (AI is an input) | Yes. The core |
| Software / simulation | SDGR, CERT; SLP (taken private at $18.50) | high | SDGR gated; CERT watch |
| AI-native biotechs | RXRX (+Exscientia), ABSI, RLAY, ABCL (Canadian), GENB, IAM, Insilico (3696.HK), XtalPi (2228.HK) | high, binary | RXRX ≤0.1% gated; rest watch/drop |
| Data / diagnostics | TEM, ILMN, Flatiron and FMI (inside Roche) | medium | Via Roche; TEM/ILMN no |
| Tools / CRO | TMO, DHR, IQV, VEEV, TWST, DNA, EVO | low | Not as a theme (VHT already holds TMO) |
| Compute / models | NVDA (BioNeMo), GOOGL (Isomorphic), MSFT | high but general-AI | **Excluded by mandate** (ADBE concentration) |
| Private | Isomorphic ($7.7B raised, no drug in humans), Xaira, Generate (now GENB), Iambic (now IAM) | — | Note only |
| ETFs | ARKG, Tema HLTH; IXJ, VHT, XBI, IBB | low | None for the theme |

**Master comparison — 15 large pharma and biotech names.**
Sources: E1–E5. Score columns are my judgment (ASSUMED), each 0–3 where higher is better. AI = AI evidence; Q = quality; Val = valuation vs own history; Div = diversification vs VHT and AI4; Cliff = LOE safety.

| Co. | AI evidence (best verifiable item) | AI-origin molecule in clinic? | ROIC~ / op margin / FCF margin | Main LOE risk | Fwd P/E; vs own history | corr AI4 / ADBE / VHT | AI | Q | Val | Div | Cliff | **Σ /15** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AZN** | >90% of SM discovery AI-enabled; Tempus $200M 2027–31 (8-K); ~1,000 AI pilots | None named publicly | 16% / 26% / 15% | Farxiga/Brilinta now (absorbed: 9M rev +7%) | 16.0; **cheapest P/E of 4-yr range** | −0.11 / 0.13 / 0.60 | 3 | 2 | 3 | 3 | 2 | **13** |
| **Roche** | >3,500 Blackwell GPUs; lab-in-a-loop ~90% of SM programs; Flatiron ~6M patients + FMI; Genentech validated first Recursion target | None named (target preclinical) | 30% / 33% / 21% | Ocrevus, Tecentriq ~2029–30 | 16.6; **above own P/S range** | −0.02 / 0.10 / 0.62 | 3 | 3 | 1 | 3 | 2 | **12** |
| LLY | LillyPod 1,016 B300 GPUs; NVIDIA lab ≤$1B; TuneLab; Isomorphic | None disclosed | 39% / 51% / 9% (capex) | Minimal before mid-2030s (ASSUMED) | 26.7; low end of own P/E, high absolute | −0.08 / 0.20 / **0.74** | 3 | 3 | 1 | 1 | 3 | 11 |
| SNY | Most disclosures (46); Earendil biologics deals; Recursion option; OpenAI/Formation | Recursion-designed candidate optioned (early) | 7% / 22% / 17% | **Dupixent ~2031**; debt-funded Insmed deal | 10.5; low on P/S | −0.12 / 0.19 / 0.56 | 3 | 1 | 3 | 3 | 1 | 11 |
| NVS | Isomorphic partner | None in humans | 22% / 34% / 28% | Entresto generics; mid-cycle LOEs | 15.0; above own P/S | −0.12 / 0.09 / 0.69 | 2 | 3 | 1 | 2 | 2 | 10 |
| REGN | Genetics Center (huge exome dataset) + AI | None disclosed | 18% / 30% / 28% | Eylea biosimilars | 14.2; upper-mid after +30% 60d | 0.03 / 0.12 / 0.49 | 2 | 3 | 2 | 2 | 1 | 10 |
| TAK | **Owns zasocitinib** (Nimbus/Schrödinger computational design; beat deucravacitinib in Ph3; PDUFA Q1-27) | **Yes — the most concrete** | ~0% ⚠ artifact / 17% / 14% | Entyvio early 2030s (ASSUMED); high debt | 13.7; above own P/S after +56% 1y | −0.27 / 0.16 / 0.49 | 2 | 1 | 1 | 3 | 2 | 9 |
| NVO | Gefion supercomputer; Valo up to 20 programs; amylin design −50–75% rounds (claim) | None named | 37% / 51% / ⚠ | Semaglutide ex-US generics now; US ~2031–32 | 12.2; de-rated | 0.22 / 0.24 / 0.38 | 2 | 2 | 3 | 1 | 1 | 9 |
| BMY | 30 disclosures | None named | 16% / 32% / 27% | **~47% of revenue at risk by 2030** (Eliquis, Opdivo) | 8.2; cheap | −0.13 / 0.17 / 0.62 | 2 | 2 | 3 | 2 | 0 | 9 |
| VRTX | Few (4) | None | 33% / 38% / 27% | CF franchise long-dated (ASSUMED) | 26.6; top of range | −0.02 / 0.21 / 0.68 | 1 | 3 | 0 | 2 | 3 | 9 |
| MRK | Isomorphic oncology deal 2026-11-19 | None | 22% / 35% / 19% | **Keytruda ~49–56% of sales, 2028** | 15.5; above own P/S | −0.17 / 0.05 / 0.65 | 2 | 3 | 1 | 2 | 0 | 8 |
| GSK | 22 disclosures; genetics-led R&D | None named | 23% / 31% / 15% | Dolutegravir ~2028–29 (ASSUMED) | 10.4; top of own P/S | −0.16 / 0.14 / 0.66 | 2 | 2 | 1 | 2 | 1 | 8 |
| JNJ | Isomorphic 2026-01-20 | None | 25% / 27% / 21% | Stelara already; Darzalex ~2029 (ASSUMED) | 23.0; **above range** | −0.27 / 0.08 / 0.65; 8.4% of VHT | 2 | 3 | 0 | 1 | 2 | 8 |
| AMGN | Generative biology | None named | 19% / 34% / 23% | Prolia/Xgeva biosimilars | 18.9; above range | −0.03 / 0.15 / **0.75** | 2 | 2 | 0 | 1 | 2 | 7 |
| PFE | GENESIS safety AI | None | 6% / 29% / 15% | **~33% at risk by 2030** | 9.5; cheap, shrinking | −0.09 / 0.24 / 0.59 | 1 | 1 | 3 | 2 | 0 | 7 |

Read: no candidate shows an AI-origin molecule *that it discovered itself* in late-stage trials. The best "AI-validated" big-pharma asset (zasocitinib) was bought by Takeda from Nimbus. The AI column therefore separates names only weakly. The ranking is driven by quality, valuation and diversification, which is exactly why this is a *quality-pharma sleeve with an AI tilt*.

## 4. Q1 — Why AZN and Roche (tested, not defended)
**What the test shows:**
1. **AI evidence is roughly a tie at the top.** LLY, Roche, AZN, Sanofi and Novo all show real compute, platforms and partnerships. Disclosure counts (Sanofi 46, AZN 28, LLY 14, Roche 12) measure PR volume, not capability. Roche discloses little but owns the best *data*: Flatiron is about 2 in 5 US cancer patients, plus Foundation Medicine genomics. Data is the scarce input once models are commoditised. AZN gives the most *quantified* pipeline claim (>90% of small-molecule discovery AI-enabled) and has a contracted $200M data spend (Tempus 8-K, VERIFIED).
2. **Does AI measurably raise R&D productivity? Not yet, beyond early chemistry.**
   - Peer-reviewed counts show a higher Phase-1 pass rate (77.8–90%). That is consistent with better molecule design.
   - The 2026 *Cancer Treatment Reviews* paper finds **Phase-2 success of 19.5%** across 129 AI-enabled assets. That is no better, and possibly worse, than the industry's ~28%. Only 5 assets had reached Phase 3.
   - The older Jayatunga 2024 paper found ~40% Phase-2 success on a small n.
   - Cycle-time wins are company claims only.
   - **Evidence quality:** Phase 1 = moderate (peer-reviewed, small n, selection bias); Phase 2 = weak or contradictory; speed = anecdotal.
   - **So no pharma should be bought for AI alone.**
3. **Quality.** Roche (ROIC ~30%, op margin 33%) and LLY (39%/51%) are the best compounders. AZN is solid (16%/26%; ROIC depressed by Alexion goodwill). Merck, BMS and Pfizer fail on patent cliffs (≈56%, ≈47% and ≈33% of revenue exposed by ~2030, SECONDARY). Novo fails on GLP-1 share loss. Sanofi fails on 7% ROIC and Dupixent concentration.
4. **Valuation vs own history.**
   - AZN at 16.0× FY27 is at the cheapest P/E of its 4-year range.
   - Roche at 16.6× FY27 is fair in absolute terms but above its own P/S range. This is Roche's weak spot, so keep its starter small (0.2%) and its add gate at ≤$53.4 (16×).
   - Sanofi (10.5×) and BMY (8.2×) are cheaper but lower quality.
   - JNJ, AMGN, VRTX and LLY are at or above the top of their own ranges.
5. **Correlation fit.**
   - AZN and Roche are the *least* VHT-like pharma (0.60/0.62, versus LLY 0.74 and AMGN 0.75).
   - Neither is in VHT. VHT is US-only; AZN is UK, Roche is Swiss.
   - Their correlation with the AI4 basket is ≈0 or negative (−0.11/−0.02), and with ADBE only 0.10–0.13.
   - The 50/50 pair: −0.08 to AI4, 0.13 to ADBE, 0.70 to VHT.
   - This is the decisive practical argument: they diversify both the ADBE/AI concentration *and* the existing VHT.

**Verdict:** keep AZN and Roche as the core. **Alternates** for the unfilled core if their gates don't fill:
- Sanofi at ≤$48 (≈9.5× forward, per Wave 1);
- Novartis at ≤$140;
- Takeda as a watch-name (it owns the best computational asset, but is after a +56% run, has weak ROIC and high debt; no gate set because ADR EPS consensus was not pulled, UNVERIFIED).

Do not add LLY here (see §7), and keep the core to 2–3 names.

**Practical notes (ASSUMED; verify with the broker):**
- RHHBY is an OTC ADR (1 ADR = ⅛ Roche share). Swiss dividend withholding is 35%, partly reclaimable under tax treaties.
- AZN's NYSE line has been ordinary shares since 2026-02-02, and the $169 gate is per ordinary share.

## 5. Q2 — Schrödinger (SDGR) deep dive
**Business model (two engines).**
1. **Software** (~78% of FY25 revenue).
   - Physics-based simulation (FEP+) plus ML, sold to pharma, biotech and materials companies as subscriptions.
   - Increasingly "hosted" (Schrödinger runs the compute): hosted revenue was $17.2M in Q3 (+49%), 45% of software revenue.
   - Q3 ACV $44.7M (+17%); trailing-4-quarter ACV $214M; FY26 ACV guide $222–232M (+12–17%); software gross margin 75%.
   - Long-range target: 10–15% ACV growth a year, majority hosted by 2028, gross margin back to the high-70s, positive adjusted EBITDA by end-2028 (VERIFIED company targets).
2. **Drug discovery.**
   - Collaborations paying milestones and royalties: FY26 drug-discovery revenue guide $75–85M; baseline ≈$50M a year.
   - Equity stakes and spin-outs (Structure Therapeutics milestone, Tectora).
   - Its own clinical asset, SGR-1505 (MALT1 inhibitor): Phase 1 response rate 83% (10/12) in Waldenström's macroglobulinemia, 12% in CLL (ASH 2026, VERIFIED). Early, small n; needs a partner.
   - Proof of platform: co-invented **zasocitinib** with Nimbus. It beat deucravacitinib in Phase 3 (PASI 100 36.5% vs 13.9%, VERIFIED); FDA decision due Q1-2027.
   - Schrödinger has already received ≈$147.3M from the 2023 Takeda deal (VERIFIED). Its share of Takeda's future sales milestones ($1B at $4B and $1B at $5B of annual sales) is **UNVERIFIED**. Treat it as upside, not base case.

**Financials and burn.**
- 9M-26 operating cash flow −$96.5M. That includes a −$43.5M non-cash unwind of deferred revenue, partly offset by +$67.5M from selling equity stakes.
- Adjusted EBITDA −$85.5M for 9M-26. Opex is falling (Q3 −13%).
- Cash plus securities $373M at 2026-09-30, no financial debt (the "debt" is $104.6M of leases).
- Runway: at a ~$100–130M a year underlying burn that is ≈3 years. The company targets breakeven by end-2028 (calc/ASSUMED). Dilution risk is moderate, not acute.

**Valuation scenarios** (calc; 75.0M shares; cash $373M; FY26 software revenue ≈$220M ASSUMED from ACV):

| Case | Assumption | Equity value per share |
|---|---|---|
| Bear | Software valued like Certara (3.8× revenue), minus ~$150M burn, pipeline ≈0 | **≈$14** |
| Base | 5.5× software, minus ~$200M burn to breakeven, +$150M pipeline/stakes | **≈$20** |
| Bull | 8× software (hosted growth at 15%), +$400M pipeline (SGR-1505 partnered; zasocitinib milestones) | **≈$34** |

At $22.65 (EV ≈ $1.33B ≈ 5.9× ACV) the price sits between base and bull. **It is not a value buy today.** At ≤$20 (≈5× ACV) the bear-to-bull range is roughly −30%/+70%, which is acceptable for a 0.2% satellite.

**Competitive position.**
- **Strengths:**
  - FEP+ is the most-cited commercial binding-affinity method (ASSUMED industry consensus).
  - Large installed base across top pharma.
  - Zasocitinib and lirafugratinib-style successes validate computation-led design.
  - The Bunsen agentic "co-scientist" now runs ~80% of internal high-throughput calculations.
- **Threats** (ASSUMED, judgment):
  - Open-source structure and affinity models (AlphaFold-class, Boltz-style) and free NVIDIA BioNeMo tools can commoditise parts of the workflow.
  - Isomorphic (IsoDDE) and in-house pharma AI (Roche, LLY, AZN) reduce seat demand.
  - Competitors include Cadence/OpenEye, XtalPi and Iambic.
  - Pharma R&D budget cuts.
- **Peers:**
  - Certara is profitable, at 3.8× EV/revenue with FCF of $66M, but growing only 4% and sells PK/biosimulation rather than discovery.
  - Simulations Plus is gone (private at $18.50).
  - Recursion and Insilico are drug companies, not software vendors.
  - **SDGR is the only listed, scaled, net-cash discovery-software vendor.**

**Why own it at all?** It is the cleanest way to own the *tooling* layer without general-AI names. Revenue is recurring, there is real platform validation, and at 0.2% × 70.6% vol it contributes ≈0.14 pp of stand-alone portfolio volatility (calc).
**Why so small and gated?**
- It trades as AI/high-beta: correlation 0.38 with AI4, beta 1.7, 24.8% short interest.
- It loses money.
- Its 0.2% ($1.25k) size reflects the small-cap-exception rule.

**Gate:**
- After the FY26 print (≈late Feb 2027), ACV ≥$222M (inside guidance), FY27 ACV guide ≥+10%, cash ≥$330M, **and** price ≤$20.
- **Exit:** ACV growth <8% for two consecutive quarters, cash <$250M with no plan, or an equity raise.

## 6. Q3 — Other players, and why the winners rank where they do
**Ranking for Hooman's sleeve** (quality-first value investing, ADBE-heavy, 2% cap). Facts from E1–E5; verdicts are judgment (ASSUMED).

| # | Name | Why it ranks here | Key numbers | Verdict |
|---|---|---|---|---|
| 1 | **AZN** | Cheapest vs own history; quantified AI use; contracted data spend; not in VHT | 16.0× FY27; 9M core EPS +14%; corr AI4 −0.11 | **CORE** |
| 2 | **Roche** | Best compounder plus the best proprietary data (Flatiron, FMI); largest pharma GPU fleet | ROIC ~30%; 16.6×, above own P/S | **CORE** (small starter) |
| 3 | Sanofi | Most AI deal flow, cheapest | 10.5×; ROIC 7%; Dupixent ~2031 | ALTERNATE ≤$48 |
| 4 | Novartis | High quality, Isomorphic partner | 15.0×; above own P/S | ALTERNATE ≤$140 |
| 5 | **SDGR** | Only scaled, net-cash discovery-software vendor; zasocitinib proof point | EV ≈5.9× ACV; cash $373M; corr AI4 0.38 | **SATELLITE, gated ≤$20** |
| 6 | Certara (CERT) | Profitable biosimulation; cheapest software multiple; low AI correlation | EV/rev 3.8; FCF $66M; growth +4%; corr AI4 0.09, ADBE 0.30 | WATCH. Needs revenue growth ≥8% to be more than a value trap |
| 7 | Takeda | Owns the best computation-designed late asset | +56% 1y; weak ROIC/high debt | WATCH (PDUFA Q1-27) |
| 8 | Insilico (3696.HK) | Strongest *self-discovered* AI-origin asset: rentosertib Ph3 (n=320, China) | HK$19B; revenue deal-driven; readout ≥2028 | WATCH. HK access, China/BIOSECURE risk |
| 9 | **RXRX** | Largest US AI-native; FDA-agreed Ph3 design for REC-4881 (2026-11-18) | $1.71B; FCF −$203M; $2.77 < $3.25 Oct raise; corr AI4 0.50 | **LOTTERY ≤0.1%, gated** |
| 10 | AbCellera (ABCL, Vancouver) | Canadian; good cash ($0.76B); but the rally is a known-target antibody (NK3R), not AI proof | EV/rev ≈43; +199% 1y; corr AI4 0.38 | WATCH. The Build Canada preference does not override a 43× revenue multiple |
| — | Relay (RLAY) | Lirafugratinib approved (computational design), but $5B single-asset oncology after +144% | cash $0.85B | DROP (biotech bet) |
| — | Absci, GENB, IAM | Pre-revenue; new issues; financing risk (Absci cash $0.17B) | | DROP |
| — | Tempus (TEM) | Real data business (AZ $200M commitment) but op margin −18%; trades as AI beta | corr AI4 0.42 | DROP |
| — | XtalPi, Evotec, Ginkgo | Revenue falling / distressed | 2228.HK revenue −24%, op margin −125% | DROP |
| — | Simulations Plus | Taken private at $18.50 | | N/A |
| — | IQV | Best-value tools name (18.3×, FCF $2.1B), but the AI link is indirect and corr with ADBE is 0.38 | | Not theme |
| — | TMO / DHR | Already in VHT (TMO 3.3%); ~24× | | Not theme |
| — | VEEV / ILMN | VEEV corr ADBE **0.68** (SaaS factor); ILMN 34× | | AVOID |
| — | GOOGL / NVDA / MSFT | Real enablers (Isomorphic, BioNeMo, Azure), but they are general-AI risk. Hooman has ~57% of net worth in ADBE and an AI basket already; the mandate allows only MSFT/GOOGL/AMZN at their own valuation gates, outside this sleeve | | EXCLUDED |
| — | Private: Isomorphic, Xaira | Isomorphic has raised ~$7.7B with no drug in humans yet; Xaira private | | Note only |

**ETFs:**
- No liquid, pure AI-drug-discovery ETF exists (re-checked 2026-12-15).
- **Tema HLTH** is broad healthcare-AI (TXG, ISRG, GH, STOK, TMO top holdings), AUM $26.6M, ER 0.75%: closure risk, not drug discovery.
- **ARKG** is genomics plus AI beta (TWST, TEM, TXG, CRSP, ABSI top holdings), ER 0.75%, corr AI4 **0.51**: the opposite of what an ADBE-heavy holder needs.
- XBI and IBB are generic biotech.

**The honest "you don't need to pick AI winners" case.** If AI raises pharma productivity, the tools are sold to *everyone*: Isomorphic works with LLY, NVS, J&J and MRK; NVIDIA with LLY and Roche. Any single company's AI edge is therefore hard to hold onto, and the gains accrue broadly, which a quality pharma basket captures. Three options:
- **Option A (recommended):** AZN + Roche direct, 1.2% core. You get non-US pharma that VHT lacks, corr 0.70 with VHT and ≈0 with AI4, and the cheapest valuations among the quality names.
- **Option B:** IXJ for the 1.2% core. One ticker, global, holds AZN 3.2%, Roche 3.8% and NVS 3.1%. But it correlates **0.97** with VHT and carries 11.5% LLY. That is mostly more VHT at a 0.38% ER.
- **Option C:** no sleeve. The existing 5.5% Healthcare sleeve already owns "pharma with AI" through VHT (LLY 14.7%, JNJ 8.4%, MRK 4.8%).
- **Honest verdict:** Option C is a perfectly defensible answer to the *AI* question. Option A is justified mainly as *better healthcare diversification at fair prices*. The AI label is a tie-breaker, not the thesis.

## 7. Q4 — Eli Lilly decision
**Status.** Lilly is **not owned directly**. It was sold from the RRSP on 2026-08-25 at $1,235.56. Look-through via VHT is ≈$1.2k ≈ **0.19%** of the portfolio today and ≈0.37% at the 2.5% VHT target. VTI adds a little (1.65% LLY weight). No assumption was made that LLY is "already owned": the 2026-09-07 sleeve gave it a *gated* 1.0% Healthcare slot, and that gate has not triggered.

**Facts (E4/E5):**
- Price $1,363.35 (2026-12-14), 94% of its 52-week high, +10% above the August sale.
- 52-week range $851–1,443. It was at $1,138 on 2026-09-14, close to the gate.
- Q3-26 revenue $24.4B (+39%; volume +53%, price −15%). FY26 guide raised to $91–92B revenue and $35–36 non-GAAP EPS.
- FY27 consensus EPS **$51.05** (up from $47.24 three months ago) → **26.7×**. That is at the low end of its own 4-year P/E history (normalized 41–62×) but high in absolute terms, and above every other quality pharma.
- Catalysts:
  - retatrutide beat Zepbound head-to-head (25.7% vs 20.3% weight loss);
  - Foundayo approved for type 2 diabetes (2026-12-11);
  - FY27 guidance ≈ late Jan 2027.
- Risks: GLP-1 price erosion (ex-US realized price −29%), competition, and a stretched multiple (sell-side targets span $1,100–1,700).

**AI evidence:** the strongest *infrastructure* in pharma — LillyPod with 1,016 B300 GPUs, the NVIDIA co-innovation lab (≤$1B over 5 years), TuneLab (federated models offered to biotechs) and the Isomorphic deal. But **no Lilly molecule is publicly AI-originated**, and AI is immaterial to EPS through at least 2028 (ASSUMED). LLY's price is an obesity-franchise bet.

**Decision: Healthcare sleeve only, not the AI sleeve, and not now.**
- Putting LLY in the AI sleeve would double-count Healthcare.
- It would add the most VHT-like name (corr 0.74).
- It would buy AI exposure that doesn't drive the stock.

**Gates (rolling, replacing the fixed ~$1,050):**

| Tranche | Size | Gate | Today's level | ≈ $ |
|---|---|---|---|---|
| T1 | 0.5% | ≤ **22× FY27 consensus EPS** | 22 × $51.05 = **≈$1,125** | ~$3.1k (e.g. 3 shares ≈ $3.4k) |
| T2 | +0.5% | ≤ **20×** | ≈ **$1,020** | ~$3.1k (e.g. 2 shares ≈ $2.0k) |

- **Re-base after the late-Jan FY27 guide.** If consensus moves to ~$55, the gates become ~$1,210 and ~$1,100. From mid-2027, use FY28 EPS.
- **Cap:** direct LLY ≤1.0%. Direct plus look-through ≈ 1.0 + 0.37 + VTI ≈ **≤1.5% < 2% cap**. If the VHT target is ever raised above ~4%, cap direct LLY so that the total stays ≤2%.
- **Exit/trim once owned:** forward P/E >35×, or an FY guide cut driven by incretin price erosion.
- **Not recommended, but disclosed:** a 1-share "anchor" now (~$1.4k ≈ 0.22%) to avoid missing out entirely. It breaks the valuation discipline that is the point of the gate. VHT already gives 0.19–0.37% participation.

## 8. Q5 — Final AI-drug-discovery sleeve (1.5%; on top of the 5.5% Healthcare sleeve)
1% = $6,275. Prices are 2026-12-14 closes. No orders placed.

| Name | Role | Target % (≈$) | Starter now | Add the rest when | Stop adding / exit trigger |
|---|---|---|---|---|---|
| **AZN** (NYSE ord.) | Core | 0.60% ($3,765 ≈ 21 sh) | **0.30%: 10 sh ≈ $1,805** | ≤ **$169** (15.0× FY27 $11.25) **or** FY26 results (≈Feb-27) reaffirm low-double-digit core EPS growth and the $80B 2030 ambition, at ≤$185 (~16.5×) | Stop adding >20× fwd. Exit if the 2030 ambition is withdrawn or FY27 core EPS guide falls below mid-single-digit growth |
| **Roche** (RHHBY) | Core | 0.60% ($3,765 ≈ 68 sh) | **0.20%: 22 sh ≈ $1,223** | ≤ **$53.4** (16× FY27 $3.34) **or** FY26 print (late Jan-27) guides FY27 sales ≥ mid-single-digit CER at ≤$57 | Stop adding >20× fwd. Exit on an FY27 sales guide below low-single-digit, or a major Ph3 failure that leaves the 2030 LOE gap unfilled |
| **SDGR** | Satellite (small-cap exception) | 0.20% ($1,255 ≈ 62 sh at $20) | none | After the FY26 print (≈late Feb-27): ACV ≥$222M, FY27 ACV guide ≥+10%, cash ≥$330M, **price ≤$20** | Exit: ACV growth <8% two quarters running; cash <$250M; or any equity raise |
| **RXRX** | Lottery ticket (optional) | ≤0.10% (≤$628 ≈ 226 sh) | none | REC-4881 Ph3 **first patient dosed** (guided 2H-27) **and** runway ≥24 months, with no raise below $3 since | Exit: Ph3 slips beyond 2028, a raise below $3, or REC-4881 safety/efficacy setback |
| **Total** | | **1.50% ($9.4k)** | **≈$3.0k (0.48%)** | | Spec = 0.3% max |

**Alternates for the unfilled core** (keep to 2–3 names max): Sanofi ≤$48 and Novartis ≤$140 (Wave 1 gates, unchanged). Takeda is watch-only.

**On top of or inside Healthcare?** On top: Healthcare 5.5% + this 1.5% = a **7.0% healthcare complex**, reviewed together.
- **Why on top:** these names do something VHT can't. VHT is US-only and holds no AZN or Roche, so the direct overlap with VHT is ≈0. SDGR and RXRX sit only as trace small-cap weights inside VHT (ASSUMED).
- **The overlap is factor overlap, not holdings overlap:** the sleeve correlates 0.70 with VHT. Treat the complex as one defensive block whose correlation with the AI basket is ≈0 (VHT 0.00; sleeve 0.15 including SDGR) and with ADBE 0.19–0.27.
- **If Hooman prefers to cap healthcare at 5.5%,** put AZN and Roche *inside* it by cutting the VHT target from 2.5% to 1.3%. This also lowers LLY look-through. SDGR and RXRX then stay tiny satellites.

**Changes vs the prior (2026-12-12) proposal:**
1. SDGR price gate tightened from ≤~$24 to **≤$20** (≈5× ACV), with new conditions: FY27 ACV guide ≥+10% and cash ≥$330M.
2. The RXRX gate's first condition (an FDA-agreed registrational path) was **already met on 2026-11-18**. The gate is moved forward to Phase 3 first patient dosed plus runway.
3. LLY gate is now **rolling (22×/20× FY27 ≈ $1,125/$1,020)** instead of a fixed $1,050, and stays in Healthcare.
4. Takeda added as a watch-name.
5. Evidence downgrade: 2026 peer-reviewed Phase-2 success of 19.5% supersedes the 41% figure. So there is no case for a larger speculative allocation.
6. AZN and Roche targets, starters and gates are unchanged (now with explicit secondary price caps on the results-based adds).

**Sleeve-level review (Q1-2028).** If neither AZN nor Roche has published a quantified AI productivity metric (cycle time, cost per candidate, phase success rates), and no AI-origin molecule has succeeded in Phase 3, drop the "AI" label. Keep AZN and Roche only on their merits as Healthcare holdings.

## 9. Red team
1. **The theme may not touch the expensive part of R&D.** Phase 2 (biology) is where money dies, and the best 2026 count shows AI assets at 19.5% Phase-2 success. If that holds, "AI drug discovery" is a cost-and-speed story worth a few margin points, not a re-rating.
2. **"AZN/Roche as AI winners" is storytelling.** Their stock prices will move on Enhertu/Imfinzi, China, US MFN pricing and tariffs (AZN), and on Ocrevus/Tecentriq erosion and the CHF (Roche), not on AI. The defence is that we are buying them as quality pharma at fair prices; the AI is optional upside.
3. **Roche is above its own P/S history.** Its 2025–26 re-rating may revert. Roche is also an OTC ADR with 35% Swiss withholding (reclaim paperwork). AZN's China exposure and the 2026 NYSE line change add idiosyncratic noise. AZN's FY27 consensus has only 3 analysts on Yahoo.
4. **The LLY discipline may cost money.** LLY is the highest-quality name in the space with obvious catalysts, and consensus EPS keeps rising (+8% in 3 months). The gate may never fill. Mitigation: the gates roll with EPS, and VHT already gives exposure.
5. **SDGR could be a value trap.** Open models and in-house pharma AI could cap seat growth. The 24.8% short interest says many disagree with the bull case. Zasocitinib economics for SDGR are unverified.
6. **Statistics.** Correlations come from one year of daily data (251 days) and rise in crashes. ROIC and history multiples are Yahoo-derived approximations (E2 caveats). Scores in §3 are judgment.
7. **Concentration in a defensive block.** A 7% healthcare complex is a sector tilt. It is fine as an ADBE/AI diversifier, but pharma policy risk (MFN pricing, tariffs, IRA negotiation) hits all of it at once (ASSUMED).

## 10. What would change the recommendation
- **Raise the speculative basket toward 0.5%** if an AI-origin molecule wins a Phase 3 (rentosertib, zovegalisib, GB-0895) **and** a peer-reviewed update shows Phase-2 success above the industry's ~28%.
- **Swap Roche for Sanofi** if SNY is ≤$48 while Roche is >$60 (≥18×).
- **Stop or trim AZN/Roche** if forward P/E exceeds 20×, or on guidance cuts (§8 triggers).
- **LLY:** buy at the rolling gates. A stronger FY27 guide raises them. A >20% drawdown on GLP-1 pricing news, with EPS intact, is the opportunity the gate is designed for.
- **SDGR:** FDA approval of zasocitinib plus disclosed milestone/royalty economics for SDGR, or hosted growth >40% from the Bunsen launch → reassess the bull case and possibly the $20 cap. Any raise or ACV miss → drop it.
- **Canadian option (ABCL):** reconsider as the speculative satellite instead of RXRX if EV/revenue falls below ~10× **or** a platform-originated (novel-target) antibody reaches Phase 2 with data.
- **Mandate:** if ADBE falls well below ~57% of net worth, revisit excluding GOOGL (Isomorphic) and NVDA (BioNeMo); they are the purest enablers.

## 11. Sources (accessed 2026-12-15 unless noted; publication date in brackets)
**Reproducible data:** yfinance `yf.download(..., auto_adjust=True)`, `.info` (fwd P/E, market caps, consensus EPS/revenue via `earnings_estimate`/`revenue_estimate`), annual statements, and `funds_data.top_holdings` for all tickers in E1–E5. Last US bar 2026-12-14; HK 2026-12-15. Run as `uv run --with yfinance --with pandas python3`.
1. Lilly Q3-26 8-K ex-99 [2026-10-29]: https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/q326lillysalesandearningsp.htm
2. Lilly TRIUMPH-5 PR [2026-12-07]: https://investor.lilly.com/news-releases/news-release-details/lillys-retatrutide-first-therapy-deliver-superior-weight-loss-vs ; AJMC: https://www.ajmc.com/view/retatrutide-beats-tirzepatide-on-weight-loss-in-head-to-head-trial
3. Foundayo T2D approval [2026-12-11]: https://investor.lilly.com/news-releases/news-release-details/fda-approves-lillys-foundayo-orforglipron-once-daily-glp-1-pill ; https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-oral-glp-1-treatment-type-2-diabetes-mellitus
4. NVIDIA–Lilly co-innovation lab [2026-01-12]: https://investor.lilly.com/news-releases/news-release-details/nvidia-and-lilly-announce-co-innovation-ai-lab-reinvent-drug ; LillyPod [2026-02-26]: https://blogs.nvidia.com/blog/lilly-ai-factory-live/
5. AstraZeneca 9M/Q3-26 [2026-10-29]: https://www.astrazeneca.com/media-centre/press-releases/2026/9m-and-q3-2026-results.html ; AZ R&D AI page: https://www.astrazeneca.com/r-d/science-and-technologies.html ; AR-2025 summary: https://imagine.ai/enterprise-ai-diffusion-report/astrazeneca
6. Tempus–AZ 8-K [2026-11-18]: https://www.sec.gov/Archives/edgar/data/1717115/000119312526466240/d138111d8k.htm
7. Roche Q3-26 [2026-10-22]: https://assets.roche.com/f/176343/x/374d2ca862/221026_mr_q3_roche-2026_en.pdf ; Roche AI factory [2026-03-16]: https://www.roche.com/media/releases/med-cor-2026-03-16
8. Recursion–Genentech first neuroscience target [2026-08-05]: https://ir.recursion.com/news-releases/news-release-details/recursion-reports-second-quarter-financial-results-genentech
9. Recursion REC-4881 FDA alignment [2026-11-18]: https://hk.marketscreener.com/news/recursion-announces-alignment-with-fda-on-registrational-phase-3-trial-design-for-rec-4881-in-famili-ce785eddd98af420 ; Q3-26 8-K: https://www.sec.gov/Archives/edgar/data/1601830/000160183026000144/exhibit991-q0326.htm
10. MSD–Isomorphic [2026-11-19]: https://www.msd.com/news/msd-and-isomorphic-labs-enter-strategic-research-collaboration/
11. Takeda zasocitinib H2H [2026-09-30]: https://www.takeda.com/newsroom/newsreleases/2026/zasocitinib-superior-efficacy/ ; topline [2026-06-11]: https://www.takeda.com/newsroom/newsreleases/2026/zasocitinib-outperforms-deucravacitinib-study/ ; Priority Review [2026-09-14]: https://www.takeda.com/newsroom/newsreleases/2026/fda-priority-review-zasocitinib-psoriasis/
12. Schrödinger Q3-26 8-K ex-99.1 [2026-11-04]: https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20260930x8kxexx991.htm ; FY25 results [2026-02-25]: https://www.businesswire.com/news/home/20260225969788/en/Schrdinger-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results ; Nimbus distribution [2023-02-14]: https://ir.schrodinger.com/press-releases/news-details/2023/Schrdinger-Receives-111.3-Million-Distribution-from-Sale-of-Nimbuss-TYK2-Inhibitor-to-Takeda-02-14-2023/default.aspx
13. SGR-1505 ASH 2026 abstract: https://ashpublications.org/blood/article/148/Supplement%201/240/578158/A-Phase-1-study-of-SGR-1505-an-oral-potent-MALT1
14. Simulations Plus closing PR: https://www.sec.gov/Archives/edgar/data/1023459/000102345926000092/closingpr.htm
15. Insilico rentosertib/H1-26: https://www.eurekalert.org/news-releases/1143340 ; Ph3 FPI [2026-09-10]: https://insilico.com/news_sc/isn1009262-rentosertib-genesis-ipf-3
16. Jayatunga et al. 2024, Drug Discovery Today: https://pubmed.ncbi.nlm.nih.gov/38692505/
17. AI-enabled clinical pipeline review, Cancer Treatment Reviews 2026: https://pubmed.ncbi.nlm.nih.gov/42874241/ (also https://www.sciencedirect.com/science/article/pii/S0305737226001374)
18. ASCO 2026 abstract 11072 (117 AI assets/63 cos): https://ascopubs.org/doi/pdf/10.1200/JCO.2026.44.16_suppl.11072
19. FDA lirafugratinib approval [2026-09-23]: https://www.fda.gov/drugs/cancer-approvals/fda-approves-lirafugratinib-previously-treated-unresectable-locally-advanced-or-metastatic
20. Pharma AI Tracker [2026-12-06]: https://hristosbilis.ai/pharma-ai-tracker/
21. Oliver Wyman LOE [2026-06-18]: https://www.oliverwyman.com/ow-v2/en/our-expertise/perspectives/health/2026/jun/portfolio-discipline-the-key-to-pharma-growth.html
22. DrugPatentWatch: https://www.drugpatentwatch.com/blog/from-pill-to-platform-the-pre-loe-device-playbook/ ; https://www.drugpatentwatch.com/blog/when-blockbusters-fall-business-development-rises-win-the-patent-cliff/
23. Tema HLTH: https://temaetfs.com/hlth ; ARKG holdings: https://assets.ark-funds.com/fund-documents/funds-etf-csv/ARK_GENOMIC_REVOLUTION_ETF_ARKG_HOLDINGS.csv
24. Certara Q3-26: https://www.certara.com/pressrelease/certara-reports-third-quarter-2026-financial-results/
25. Wave 1 sources (Recursion, Absci, Relay, AbCellera, XtalPi, Isomorphic, Sanofi, Thermo): `/Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/fin_research/portfolio/research/theme_reallocation_2027/data/wave1_drug_discovery.md` §8.

**Not verified this session:**
- Schrödinger's share of zasocitinib sales milestones and royalties.
- Takeda ADR consensus EPS.
- Roche's multi-year multiple history (Yahoo gap).
- Exact LOE dates marked ASSUMED in §3.
- Insilico OFAC/BIOSECURE status.
- Any AI-attributable revenue or margin for any pharma.

---
## Raw evidence log (appended as gathered)

### E1. Prices — yfinance auto-adjusted closes, last US bar 2026-12-14 (Mon), HK bar 2026-12-15; pulled 2026-12-15 (VERIFIED reproducible)
Method: `yf.download(T, start='2025-12-01', end='2026-12-16', auto_adjust=True)['Close']`; 1y = last vs last close ≤365d earlier; 60d likewise; %52wH = last / max close in trailing 365d.

| Ticker | Close | 1y % | 60d % | % of 52wH | 52w low–high |
|---|---|---|---|---|---|
| AZN | 180.50 | +1.5 | +8.3 | 86.5 | 155.62–208.62 |
| RHHBY | 55.57 | +14.6 | −2.1 | 90.6 | 47.39–61.32 |
| LLY | 1363.35 | +33.5 | +9.1 | 94.4 | 847.50–1443.50 |
| NVS | 149.52 | +16.2 | −0.6 | 90.6 | 131.04–164.98 |
| SNY | 52.92 | +14.7 | +31.3 | 96.8 | 39.12–54.65 |
| MRK | 138.99 | +42.6 | −4.3 | 89.4 | 96.28–155.53 |
| PFE | 27.96 | +15.4 | −3.6 | 92.1 | 22.93–30.35 |
| BMY | 54.87 | +9.4 | −9.4 | 81.4 | 51.06–67.39 |
| GSK | 49.64 | +5.3 | +2.2 | 84.0 | 45.86–59.07 |
| NVO | 39.51 | −17.3 | +0.7 | 64.8 | 34.33–60.94 |
| JNJ | 259.54 | +25.3 | +3.0 | 91.3 | 200.08–284.33 |
| AMGN | 474.83 | +53.4 | +10.0 | 97.8 | 312.48–485.35 |
| REGN | 1034.47 | +40.2 | +30.0 | 97.5 | 599.35–1060.48 |
| VRTX | 529.50 | +17.1 | +4.1 | 93.9 | 423.24–564.12 |
| TAK | 22.33 | +55.8 | +14.8 | 96.6 | 14.47–23.12 |
| SDGR | 22.65 | +25.5 | −11.1 | 67.8 | 11.07–33.39 |
| RXRX | 2.77 | −36.0 | −33.4 | 55.8 | 2.45–4.96 |
| ABSI | 10.28 | +182.4 | +15.8 | 85.0 | 2.30–12.10 |
| RLAY | 19.58 | +143.8 | +13.2 | 94.4 | 7.35–20.75 |
| ABCL | 10.82 | +198.9 | −14.7 | 73.0 | 2.78–14.82 |
| CERT | 9.98 | +16.3 | +3.3 | 81.7 | 4.48–12.22 |
| SLP | 18.50 (last bar 2026-10-05 — no trades since; status to verify) | n/a | n/a | n/a | n/a |
| TEM | 54.82 | −22.4 | −22.9 | 64.4 | 41.55–85.08 |
| TWST | 98.34 | +217.9 | −31.9 | 48.0 | 31.07–205.00 |
| DNA (Ginkgo) | 6.40 | −31.5 | −45.6 | 42.7 | 5.48–14.98 |
| EVO (Evotec ADR) | 1.46 | −51.5 | +2.8 | 37.7 | 1.32–3.87 |
| GENB | 11.25 | n/a (IPO 2026-02-27) | −13.9 | 55.2 | 9.54–20.38 |
| IAM | 21.09 | n/a (IPO 2026-10-15) | +11.5 | 88.6 | 10.17–23.81 |
| 2228.HK XtalPi (HKD) | 4.72 | −49.2 | −20.4 | 33.8 | 4.39–13.97 |
| 3696.HK Insilico (HKD) | 32.34 | n/a (IPO 2025-12-30) | −17.3 | 42.1 | 29.12–76.85 |
| TMO | 672.39 | +17.9 | −3.5 | 93.2 | 437.57–721.63 |
| DHR | 223.59 | −0.5 | −3.4 | 92.9 | 161.29–240.61 |
| IQV | 256.59 | +15.4 | −5.3 | 91.8 | 156.66–279.36 |
| ILMN | 200.84 | +48.9 | −25.0 | 68.4 | 114.44–293.69 |
| VEEV | 265.19 | +18.8 | −15.3 | 82.1 | 151.43–323.04 |
| ARKG | 42.15 | +39.6 | −14.4 | 74.2 | 24.82–56.77 |
| HLTH (Tema) | 26.19 | n/a (2026-07-21) | −6.4 | 85.7 | 23.69–30.57 |
| XBI | 155.89 | +27.1 | +4.1 | 91.9 | 118.66–169.55 |
| IBB | 217.43 | +28.6 | +4.8 | 95.2 | 160.38–228.32 |
| VHT | 331.80 | +17.1 | +0.8 | 94.5 | 263.65–351.23 |
| NVDA | 123.62 | −29.1 | −43.0 | 51.8 | 123.62–238.86 |
| MSFT | 428.19 | −9.8 | −20.5 | 77.2 | 351.49–554.73 |
| ORCL | 98.60 | −47.4 | −26.7 | 40.0 | 94.80–246.38 |
| AVGO | 348.12 | −2.6 | +1.1 | 72.5 | 291.53–479.94 |
| ADBE | 204.93 | −42.5 | −18.6 | 57.3 | 193.41–357.53 |
| GOOGL | 266.59 | −13.6 | −23.6 | 66.3 | 265.09–401.81 |

### E2. Quality and valuation vs own history — yfinance `.info` + annual statements, pulled 2026-12-15 (SECONDARY: Yahoo-aggregated; ASSUMED-approx method)
Method notes: ROIC ≈ FY2025 EBIT × (1 − tax rate) ÷ (Invested Capital − cash & ST investments) from Yahoo's balance sheet; acquisition goodwill depresses ROIC for serial acquirers (AZN, SNY, PFE, BMY, TAK, DHR) — that is economically real but not "operating" ROIC. FCF margin = FY2025 FCF ÷ revenue. History multiples = FY-end price × CURRENT share count ÷ FY revenue or Yahoo "Normalized Income" (ignores buybacks/dilution → approximate). Foreign names priced in their reporting currency (SAN.PA EUR, GSK.L GBP, NOVO-B.CO DKK, 4502.T JPY; RHHBY converted USD→CHF at FY-end FX). Fwd P/E = Yahoo consensus next-FY EPS. Sanity flags: NVO "R&D 7% / FCF margin 4%" and Takeda ROIC ~0% are Yahoo line-item artifacts or one-offs (UNVERIFIED); MRK TTM P/E 124 reflects acquired-IPR&D charges.

| Co. | Mkt cap | Fwd P/E | ROIC~ FY25 | Op margin TTM | FCF margin FY25 | R&D/rev | 3y rev CAGR | P/S FY22/23/24/25 → TTM | P/NormE FY22/23/24/25 → TTM | Read vs own history |
|---|---|---|---|---|---|---|---|---|---|---|
| AZN | $280B | 16.0 | 16% | 26% | 15% | 24% | 10% | 4.7/4.6/3.8/4.9 → 4.5 | 54/33/28/29 → 25 | mid/low of range; cheapest P/E of its 4-yr history |
| Roche (RHHBY) | CHF307B | 16.7 | 30% | 33% | 21% | 21% | −1% (FY22 COVID base) | 3.5/3.2/3.2/4.1 → 4.8 on FY25 revenue (CHF, approx; Yahoo has no Roche quarterlies) | 18/17/24/20 → 23 on FY25 norm. income | **above own range on P/S** (re-rated in 2025–26) |
| LLY | $1,214B | 26.7 | 39% | 51% | 9% (capex build) | 20% | 32% | 11.4/15.2/15.3/14.7 → 14.0 | 42/62/49/41 → 35 | low end of its own P/E range, but absolute 27× fwd |
| NVS | $282B | 15.0 | 22% | 34% | 28% | 21% | 9% | 4.1/4.2/3.7/4.8 → 5.1 | 28/22/15/18 → 28 | above own P/S range |
| Sanofi (SAN.PA) | €118B | 10.5 | 7% | 22% | 17% | 18% | 5% | 2.9/2.8/2.7/2.3 → 2.5 | 13/16/16/13 → 16 | low on P/S; cheapest large pharma |
| GSK (GSK.L) | £79B | 10.4 | 23% | 31% | 15% | 23% | 4% | 2.0/1.9/1.7/2.3 → 2.4 | 13/11/14/12 → 18 | top of own P/S range |
| Novo (NOVO-B.CO) | DKK1.2T | 12.2 | 37% | 51% | (4% ⚠) | (7% ⚠) | 17% | 4.5/5.1/4.0/2.0 → 3.6 | 35/37/27/15 → 11 | de-rated; GLP-1 share loss |
| MRK | $343B | 15.5 | 22% | 35% | 19% | 24% | 3% | 4.6/4.5/3.8/4.0 → 5.1 | 17/—/14/14 → n/m | above own P/S range |
| PFE | $159B | 9.5 | 6% | 29% | 15% | 17% | −15% | 2.9/2.8/2.4/2.3 → 2.5 | 8/31/13/10 → 11 | cheap, shrinking |
| BMY | $112B | 8.2 | 16% | 32% | 27% | 21% | 1% | 3.2/2.4/2.4/2.3 → 2.3 | 18/12/—/10 → 10 | cheap; patent cliff |
| JNJ | $625B | 23.0 | 25% | 27% | 21% | 16% | 6% | 5.3/4.4/3.9/5.3 → 6.3 | 25/27/17/23 → 30 | **above own range** |
| AMGN | $257B | 18.9 | 19% | 34% | 23% | 21% | 12% | 5.7/5.8/4.4/5.0 → 6.9 | 22/23/34/23 → 27 | above own range |
| REGN | $107B | 14.2 | 18% | 30% | 28% | 43% | 5% | 6.3/7.2/5.4/5.9 → 6.7 | 16/21/17/21 → 22 | upper-mid after +30% 60d |
| VRTX | $134B | 26.6 | 33% | 38% | 27% | 34% | 10% | 8.2/10.5/9.3/9.6 → 10.4 | 22/29/—/27 → 34 | top of range |
| Takeda (4502.T) | ¥11.4T | 13.7 | ~0% ⚠ | 17% | 14% | 15% | 4% | 1.7/1.6/1.5/2.0 → 2.4 (FY Mar) | n/m (one-offs) | above own range after +56% 1y |
| TMO | ~$249B (W1 12-11) | 24.2 (W1) | 10% | 19% | 14% | 3% | 0% | 4.5/4.6/4.5/4.8 → 5.3 | 28/30/29/31 → 34 | above own range |
| DHR | ~$156B (W1 12-11) | 23.9 (W1) | 6% | 22% | 21% | 7% | −3% | 6.2/6.8/6.8/6.6 → 6.1 | 25/37/41/42 → 35 | slightly below own range |
| IQV | not pulled | n/a | 10% | — | 13% | — | 4% | 2.3/2.5/2.1/2.3 → 2.4 | 30/26/23/26 → 27 | mid-range |
| SDGR | $1.7B | neg | n/m | −50% | 5% (FY25, incl. deal cash) | 68% | 12% | 7.8/12.4/7.0/5.2 → 6.3 | n/m | mid/low |

### E3. Correlation of daily returns, 251 trading days 2025-12-15 → 2026-12-14 (VERIFIED reproducible; yfinance auto-adjusted). AI4 = equal-weight daily mean of NVDA, MSFT, ORCL, AVGO. β = beta to SPY.
| | NVDA | MSFT | ORCL | AVGO | **AI4** | **ADBE** | **VHT** | XBI | β SPY |
|---|---|---|---|---|---|---|---|---|---|
| AZN | −0.02 | −0.01 | −0.14 | −0.15 | **−0.11** | 0.13 | 0.60 | 0.36 | 0.20 |
| RHHBY | 0.03 | 0.04 | −0.01 | −0.10 | **−0.02** | 0.10 | 0.62 | 0.43 | 0.38 |
| LLY | −0.06 | −0.02 | −0.05 | −0.10 | **−0.08** | 0.20 | **0.74** | 0.39 | 0.29 |
| NVS | −0.01 | 0.00 | −0.17 | −0.15 | −0.12 | 0.09 | 0.69 | 0.40 | 0.31 |
| SNY | −0.10 | −0.01 | −0.07 | −0.15 | −0.12 | 0.19 | 0.56 | 0.36 | 0.21 |
| MRK | −0.05 | −0.08 | −0.14 | −0.21 | −0.17 | 0.05 | 0.65 | 0.36 | 0.23 |
| PFE | −0.04 | 0.06 | −0.07 | −0.17 | −0.09 | 0.24 | 0.59 | 0.32 | 0.19 |
| BMY | −0.05 | 0.08 | −0.16 | −0.19 | −0.13 | 0.17 | 0.62 | 0.34 | 0.25 |
| GSK | −0.06 | −0.01 | −0.20 | −0.18 | −0.16 | 0.14 | 0.66 | 0.32 | 0.25 |
| NVO | 0.15 | 0.24 | 0.21 | 0.08 | 0.22 | 0.24 | 0.38 | 0.34 | 0.87 |
| JNJ | −0.15 | −0.11 | −0.24 | −0.27 | −0.27 | 0.08 | 0.65 | 0.27 | −0.03 |
| AMGN | 0.08 | 0.03 | −0.12 | −0.05 | −0.03 | 0.15 | 0.75 | 0.46 | 0.46 |
| REGN | 0.05 | 0.10 | 0.01 | −0.04 | 0.03 | 0.12 | 0.49 | 0.39 | 0.37 |
| VRTX | 0.06 | 0.06 | −0.02 | −0.13 | −0.02 | 0.21 | 0.68 | 0.51 | 0.42 |
| TAK | −0.14 | −0.09 | −0.24 | −0.31 | −0.27 | 0.16 | 0.49 | 0.20 | −0.02 |
| SDGR | 0.24 | 0.27 | 0.39 | 0.21 | **0.38** | 0.16 | 0.30 | 0.48 | 1.71 |
| RXRX | 0.35 | 0.31 | 0.47 | 0.34 | **0.50** | 0.13 | 0.38 | 0.64 | 2.81 |
| ABSI | 0.32 | 0.13 | 0.36 | 0.23 | 0.36 | −0.06 | 0.28 | 0.62 | 2.93 |
| RLAY | 0.19 | 0.05 | 0.21 | 0.28 | 0.26 | −0.08 | 0.29 | 0.58 | 1.43 |
| ABCL | 0.26 | 0.21 | 0.43 | 0.19 | 0.38 | 0.06 | 0.34 | 0.58 | 2.28 |
| CERT | 0.00 | 0.22 | 0.14 | −0.06 | 0.09 | 0.30 | 0.24 | 0.16 | 0.41 |
| TEM | 0.30 | 0.24 | 0.41 | 0.27 | 0.42 | 0.11 | 0.33 | 0.49 | 2.37 |
| TWST | 0.31 | 0.21 | 0.34 | 0.28 | 0.39 | −0.03 | 0.32 | 0.52 | 2.69 |
| TMO | 0.18 | 0.24 | 0.19 | 0.09 | 0.23 | 0.19 | 0.52 | 0.40 | 0.65 |
| DHR | 0.11 | 0.21 | 0.12 | −0.03 | 0.13 | 0.19 | 0.52 | 0.34 | 0.54 |
| IQV | 0.09 | 0.21 | 0.19 | 0.02 | 0.16 | 0.38 | 0.44 | 0.27 | 0.62 |
| ILMN | 0.22 | 0.17 | 0.28 | 0.17 | 0.29 | 0.04 | 0.28 | 0.37 | 1.14 |
| VEEV | 0.06 | 0.43 | 0.25 | −0.02 | 0.22 | **0.68** | 0.23 | 0.09 | 0.45 |
| ARKG | 0.40 | 0.27 | 0.49 | 0.32 | **0.51** | 0.06 | 0.48 | 0.76 | 1.92 |
| XBI | 0.34 | 0.16 | 0.33 | 0.25 | 0.37 | 0.02 | 0.62 | 1.00 | 1.08 |
| IBB | 0.29 | 0.16 | 0.24 | 0.15 | 0.29 | 0.10 | 0.78 | 0.93 | 0.82 |
| VHT | 0.04 | 0.11 | 0.00 | −0.13 | 0.00 | 0.27 | 1.00 | 0.62 | 0.36 |
Read: every large pharma has ≈0 or negative correlation with the AI4 basket; pure-plays and ARKG carry 0.36–0.51 AI4 correlation (they trade as "AI/high-beta" risk assets). Among pharma, LLY is the most VHT-like (0.74 — it is ~13% of VHT); AZN/RHHBY/SNY are the least VHT-like (0.56–0.62) — they diversify VHT more. VEEV correlates 0.68 with ADBE (SaaS factor) → poor fit for an ADBE-heavy holder.

### E4. Company facts gathered 2026-12-15 (web; labels per item)
**Eli Lilly**
- Q3-26 (8-K ex-99, 2026-10-29, VERIFIED https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/q326lillysalesandearningsp.htm): revenue $24.4B (+39%; volume +53%, realized price −15%); non-GAAP EPS $7.48 incl. $4.57 acquired-IPR&D charge; Mounjaro $10.7B (+65%), US Zepbound $5.3B (+48%); non-GAAP gross margin 84.4%. **FY26 guide raised: revenue $91.0–92.0B (midpoint +$5.5B); non-GAAP EPS $35.00–36.00** (underlying raised $4.07 at midpoint, offset by $4.57 IPR&D). Ex-US realized price −29% (price pressure real).
- Yahoo consensus forward (FY27) EPS **$51.05** → 26.7× at $1,363.35 (E2; SECONDARY). Sep-2026 gate assumed $47.26 FY27 EPS → consensus has risen ~8%.
- AI: LillyPod — DGX SuperPOD, **1,016 Blackwell Ultra GPUs, >9,000 PF**, "most powerful AI factory wholly owned by a pharma", live Feb-2026 (NVIDIA blog 2026-02-26, SECONDARY-vendor https://blogs.nvidia.com/blog/lilly-ai-factory-live/). NVIDIA–Lilly co-innovation lab, **up to $1B over 5 years** (Lilly IR 2026-01-12, VERIFIED company PR https://investor.lilly.com/news-releases/news-release-details/nvidia-and-lilly-announce-co-innovation-ai-lab-reinvent-drug). **TuneLab**: federated platform giving biotechs access to Lilly models trained on proprietary data "generated at a cost of over $1 billion" (NVIDIA blog). Isomorphic deal Jan-2024 ($45M upfront, ≤$1.7B milestones) (W1 R5, SECONDARY). **No Lilly molecule publicly attributed to AI origin in the clinic was found** (UNVERIFIED absence; Lilly does not disclose).
**Schrödinger (SDGR)** — Q3-26 8-K ex-99.1 (2026-11-04, VERIFIED https://www.sec.gov/Archives/edgar/data/1490978/000149097826000075/sdgr-20260930x8kxexx991.htm):
- Q3: ACV $44.7M (+17%; ex-contribution +24%), trailing-4Q ACV $214M; software rev $38.2M (+6%); hosted $17.2M (+49%, 45% of software); drug-discovery rev $24.2M (Structure Therapeutics milestone); total rev $64.5M (+19%); software GM 75%; opex $64.4M (−13%); net loss $37.7M; adj. EBITDA −$16.8M (9M: −$85.5M).
- Balance sheet 9/30/26: cash $247.0M + marketable securities $119.4M (+$7.0M restricted) = **$373M; no financial debt** (the "$0.10B debt" in W1 = operating-lease liabilities $104.6M). Equity investments $27.1M. Shares: 65.86M common + 9.16M limited common = **75.0M** (fully diluted 74.9M per call).
- 9M-26 operating cash flow **−$96.5M** (incl. −$43.5M deferred-revenue unwind from prior upfronts); +$67.5M from selling equity stakes.
- FY26 guide (raised): ACV $222–232M (+12–17%); drug-discovery rev $75–85M; opex < 2025.
- Long-range targets (FY25 8-K, 2026-02-25, VERIFIED via BusinessWire https://www.businesswire.com/news/home/20260225969788/en/Schrdinger-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results): ACV growth 10–15%/yr; majority hosted by 2028; software GM back to high-70s; ~$50M/yr drug-discovery baseline; **positive adjusted EBITDA by end-2028**. FY25: revenue $255.9M (+23%), software rev $199.5M (+10.6%), net loss $103.3M, cash $402.3M.
- Pipeline: SGR-1505 (MALT1) Ph1, n=79, ORR 83% (10/12) in Waldenström, 12% CLL; mDoR 12.5 mo (ASH 2026 abstract, Blood 148 Suppl 1:240, data cut 2026-06-01, VERIFIED https://ashpublications.org/blood/article/148/Supplement%201/240/578158/A-Phase-1-study-of-SGR-1505-an-oral-potent-MALT1). Two early programs spun into Tectora (Sept-2026, equity + milestones/royalties). Bunsen agentic "co-scientist" in early access; predictive-toxicology product (80+ off-targets).
- **Zasocitinib (TAK-279)**: TYK2 inhibitor co-invented by Schrödinger and Nimbus (FEP+/ML, ~13,000 designs evaluated computationally — SECONDARY postcutoff/PharmaVoice); Takeda NDA accepted with **Priority Review, PDUFA Q1-2027** (Takeda PR 2026-09-14, VERIFIED https://www.takeda.com/newsroom/newsreleases/2026/fda-priority-review-zasocitinib-psoriasis/). Takeda paid Nimbus $4B upfront + up to $2B sales milestones ($1B each at $4B and $5B annual sales) (SECONDARY). Schrödinger's remaining economic interest in those milestones: NOT verified this session (it received a ~$147M Nimbus distribution in 2023 per prior knowledge — UNVERIFIED).
**Simulations Plus (SLP)** — **taken private by Altaris at $18.50 cash/share (~$375M)**; announced 2026-06-16, closed (SEC closing PR, VERIFIED https://www.sec.gov/Archives/edgar/data/1023459/000102345926000092/closingpr.htm). No longer investable.
**Recursion (RXRX)** — **FDA alignment on registrational Ph3 design for REC-4881 in FAP announced 2026-11-18**: ~200 post-colectomy patients, randomized double-blind placebo-controlled, composite event-free-survival endpoint, start **2H-2027**, prespecified interim (company PR via MarketScreener, SECONDARY https://hk.marketscreener.com/news/recursion-announces-alignment-with-fda-on-registrational-phase-3-trial-design-for-rec-4881-in-famili-ce785eddd98af420 ; CEO Najat Khan at Citi conf., Yahoo 2026-12-07). **This meets the Wave-1 RXRX entry gate's first condition** (missed in W1). Stock $2.77 is below the $3.25 Oct-2026 offering price.
**Insilico (3696.HK)** — HKEX-listed (ticker 3696, IPO 2025-12-30). Rentosertib (TNIK, IPF) Ph3 GENESIS-IPF-3 (NCT07687459), n=320, 47 sites in China, 52-wk FVC endpoint; Ph2a 60mg QD FVC +98.4 mL vs −20.3 mL placebo at 12 wk; company says Ph3→approval 3–4 years "under favorable conditions"; H1-26 revenue ~$106M (+287%), adjusted net profit >$51M (company PR via EurekAlert, SECONDARY-issuer https://www.eurekalert.org/news-releases/1143340).
**Tema HLTH** — AUM $26.6M (2026-12-11), ER 0.75%; top holdings 12-14: TXG 6.0, ISRG 5.4, GH 5.0, STOK 4.7, TMO 4.6, DXCM 4.3, NTRA 4.3, ILMN 4.3, CAH 4.2, TWST 3.9 (issuer page, VERIFIED https://temaetfs.com/hlth). Self-described "only pure-play" healthcare-AI ETF — but it is healthcare-AI broadly, not drug discovery.

### E5. Batch 3 — big-pharma AI evidence, R&D productivity, patent cliffs, Lilly news, ETF look-through (gathered 2026-12-15; labels per item)
**Lilly news / price path**
- Price path (yfinance closes): 2026-04-29 52w low ≈$851 (soft Foundayo obesity launch per Motley Fool, SECONDARY); 2026-08-25 $1,233.66 (RRSP sale at $1,235.56); 2026-09-14 $1,138.28; 2026-10-29 $1,373.70; 2026-11-13 high $1,443.50; 2026-12-14 $1,363.35 (VERIFIED reproducible).
- Consensus (Yahoo, 2026-12-15, SECONDARY): FY26 EPS $35.62; **FY27 EPS $51.05** (range $43.35–59.81, n=29); FY27 revenue $107.1B (+16.7%). FY27 EPS consensus was $47.24 three months earlier. FY27 guidance due with Q4 results ≈ late Jan/early Feb 2027.
- TRIUMPH-5 (2026-12-07): retatrutide beat Zepbound head-to-head at 80 weeks, 25.7% vs 20.3% overall (28.9% vs 23.5% without diabetes); AE discontinuation 7.9% vs 3.9% (Lilly PR VERIFIED https://investor.lilly.com/news-releases/news-release-details/lillys-retatrutide-first-therapy-deliver-superior-weight-loss-vs ; AJMC https://www.ajmc.com/view/retatrutide-beats-tirzepatide-on-weight-loss-in-head-to-head-trial).
- FDA approved Foundayo (orforglipron) for type 2 diabetes on 2026-12-11 (already approved for obesity); 2 of 3 largest PBMs covering (Lilly PR VERIFIED https://investor.lilly.com/news-releases/news-release-details/fda-approves-lillys-foundayo-orforglipron-once-daily-glp-1-pill ; FDA https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-new-oral-glp-1-treatment-type-2-diabetes-mellitus).
- Sell-side spread (SECONDARY, Yahoo 2026-12-15): Wells Fargo $1,700 Buy; HSBC $1,100 Sell.

**ETF look-through (yfinance funds_data 'Holding Percent', 2026-12-15, SECONDARY)**
- VHT top 10: LLY 14.7%, JNJ 8.4, ABBV 6.7, UNH 4.8, MRK 4.8, TMO 3.3, AMGN 3.3, GILD 2.7, ABT 2.4, PFE 2.2. **No AZN, Roche, Novartis, Sanofi, GSK, Novo, Takeda** (US-listed domestic only).
- Held VHT: 24 sh, $7,862 basis (PROJECT_STATE, 2026-11-11). At $331.80 ≈ $7,963 → LLY look-through ≈ $1,170 ≈ **0.19%** of $627.5k (calc). At 2.5% VHT target ($15.7k) → LLY look-through ≈ **0.37%** (calc).
- VTI: LLY 1.65%. VXUS: Novartis 0.7%, Roche 0.8%. JQUA: JNJ 1.6%, no LLY in top holdings.
- IXJ (iShares Global Healthcare): ER 0.38%, AUM $4.67B; LLY 11.5, JNJ 6.7, ABBV 5.3, MRK 4.0, Roche 3.8, UNH 3.6, AZN 3.2, NVS 3.1, TMO 2.9, AMGN 2.9. Daily-return corr with VHT **0.97**, vol 16.7% (251d, VERIFIED reproducible).

**Sleeve correlations (251 trading days to 2026-12-14; daily-rebalanced weights; VERIFIED reproducible)**
| Mix | corr AI4 | corr ADBE | corr VHT | ann. vol |
|---|---|---|---|---|
| 40/40/20 AZN/RHHBY/SDGR | 0.15 | 0.19 | 0.70 | 25.3% |
| 50/50 AZN/RHHBY | −0.08 | 0.13 | 0.70 | 24.1% |
Single-name vol: AZN 28.4% (inflated by the 2026-02-02 ADR→ordinary-share switch), RHHBY 26.7%, LLY 35.3%, VHT 16.8%, SDGR 70.6%.

**AstraZeneca**
- NYSE "AZN" has been **ordinary shares since 2026-02-02** (formerly ADS, 2 ADS = 1 ord). E1 price $180.50 and Yahoo FY27 EPS **$11.25** (n=3, SECONDARY) are both per ordinary share → $169 gate = 15.0× (consistent).
- 9M-26: revenue $46.9B (+7% CER); core EPS $8.00 (+14%); Oncology $21.9B (+16%); CVRM −14% (Farxiga/Brilinta LOE, China VBP); "four new medicine approvals and 12 positive Ph3 readouts" YTD (AZ PR 2026-10-29, VERIFIED https://www.astrazeneca.com/media-centre/press-releases/2026/9m-and-q3-2026-results.html). FY26 guide: revenue mid-to-high single digit, core EPS low double digit; $80B 2030 ambition reiterated.
- AI: >90% of small-molecule discovery AI-enabled (AZ R&D page, VERIFIED claim, W1 src 13); 85% of SM programmes used AI/data science by Feb-2025, ~1,000 AI pilots, Enterprise AI unit Dec-2025 (imagine.ai summary of AR 2025, SECONDARY https://imagine.ai/enterprise-ai-diffusion-report/astrazeneca); REINVENT/ChatInvent generative chemistry (SECONDARY).
- **Tempus 8-K (2026-11-18): AZ committed $200M in fees over 2027–2031 (≥$32M/yr)** for multimodal oncology data, Lens platform and compute (VERIFIED https://www.sec.gov/Archives/edgar/data/1717115/000119312526466240/d138111d8k.htm).
- No named AZ clinical molecule publicly attributed to AI origin found (UNVERIFIED absence).

**Roche**
- 9M-26: sales CHF 46.5B (+6% CER), Q3 +7%; FY26 guide: sales mid-single-digit CER growth, core EPS high-single-digit (Roche PR 2026-10-22, VERIFIED https://assets.roche.com/f/176343/x/374d2ca862/221026_mr_q3_roche-2026_en.pdf).
- Consensus RHHBY EPS FY26 $3.09, FY27 $3.34 (Yahoo, SECONDARY) → 16.6× FY27 at $55.57; $53.4 gate = 16.0×.
- LOE: Ocrevus and Tecentriq ≈2029–30, Hemlibra early 2030s; Xolair already losing share (SECONDARY, medgadget/industry; dates ASSUMED approximate).
- Data assets: Flatiron Health ≈6M oncology patient journeys, ≈2 in 5 US cancer patients; Foundation Medicine genomic profiling (AJMC 2026-06, SECONDARY). Compute: >3,500 Blackwell GPUs (Roche PR 2026-03-16, VERIFIED, W1 src 14). Genentech "lab in a loop": ~90% of eligible SM programs use AI; a backup molecule in 7 months vs >2 years (company claim).
- **Genentech exercised the first Validated Target Option in the Recursion neuroscience collaboration** (target from a whole-genome CRISPR map on >1 trillion iPSC neurons; now in small-molecule hit generation) (Recursion PR 2026-08-05, SECONDARY-issuer https://ir.recursion.com/news-releases/news-release-details/recursion-reports-second-quarter-financial-results-genentech).

**Other pharma**
- Public AI-disclosure counts (Pharma AI Tracker, 2026-12-06, SECONDARY; counts announcements, not capability; https://hristosbilis.ai/pharma-ai-tracker/): Bayer 47, Sanofi 46, Takeda 37, Novo 33, BMS 30, Merck 29, AZN 28, Novartis 23, GSK 22, Pfizer 21, J&J 19, Amgen 16, LLY 14, Roche 12, Vertex 4, Regeneron 3.
- Merck–Isomorphic oncology small-molecule collaboration, 2026-11-19 (upfront + milestones + royalties, undisclosed) (MSD PR VERIFIED https://www.msd.com/news/msd-and-isomorphic-labs-enter-strategic-research-collaboration/). J&J–Isomorphic 2026-01-20 (SECONDARY). Isomorphic raised $5B Nov-2026 (~$7.7B in 20 months), no drug in humans yet (SECONDARY).
- Novo: Gefion supercomputer; Valo Health deal up to 20 programs; AI cut amylin design rounds 50–75% (company claim via novapharmanews, SECONDARY); nference deal Nov-2026 (SECONDARY).
- Sanofi: Earendil AI-biologics deals ($1.7B 2025 + $2.5B Jan-2026 headline values, SECONDARY); Recursion option; OpenAI/Formation trial tool (W1 src 15).
- Regeneron: AI on Regeneron Genetics Center sequencing data; Pfizer: GENESIS pharmacovigilance AI (Q3 call); Amgen: generative biology (all SECONDARY, not quantified).
- **Takeda zasocitinib (TAK-279)**, the TYK2 inhibitor computationally designed by Nimbus with Schrödinger: LATITUDE Atlas head-to-head Ph3, **PASI 100 at wk 16: 36.5% (n=301) vs 13.9% deucravacitinib (n=303), p<0.001** (Takeda PR 2026-09-30, VERIFIED https://www.takeda.com/newsroom/newsreleases/2026/zasocitinib-superior-efficacy/ ; topline 2026-06-11 https://www.takeda.com/newsroom/newsreleases/2026/zasocitinib-outperforms-deucravacitinib-study/). PDUFA Q1-2027 (E4).

**Patent cliffs**
- Keytruda ≈56% of Merck revenue (2024), primary US expiry 2028; Merck, BMS, Pfizer have the highest absolute 2025–30 exposure; BMS/Pfizer/Regeneron >30% of revenue at risk (DrugPatentWatch 2026, SECONDARY https://www.drugpatentwatch.com/blog/from-pill-to-platform-the-pre-loe-device-playbook/ ; https://www.drugpatentwatch.com/blog/when-blockbusters-fall-business-development-rises-win-the-patent-cliff/).
- Top-12 pharmas face ≈$400B LOE exposure 2026–2032, ~3× the prior 7 years (Keytruda, Dupixent, Ozempic, Rinvoq) (Oliver Wyman 2026-06-18, SECONDARY https://www.oliverwyman.com/ow-v2/en/our-expertise/perspectives/health/2026/jun/portfolio-discipline-the-key-to-pharma-growth.html).

**R&D-productivity evidence (the key question: does AI measurably raise success rates?)**
- Jayatunga et al., *Drug Discovery Today* 2024 (peer-reviewed, PubMed 38692505 https://pubmed.ncbi.nlm.nih.gov/38692505/): AI-discovered molecules Ph1 success 80–90%, Ph2 ≈40% (n small) — "comparable to historic averages" in Ph2.
- **2026 peer-reviewed update (*Cancer Treatment Reviews*, PubMed 42874241 https://pubmed.ncbi.nlm.nih.gov/42874241/): 129 AI-enabled assets, 69 companies; 79.8% small molecules; 57.3% oncology; observed probability of success Ph1 77.8%, Ph2 19.5%; only 5 assets had entered/completed Ph3; 37.2% hit novel targets** (VERIFIED abstract). This conflicts with the W1 "Ph2 41% (9/22)" figure (SECONDARY via Axis/Oliver Wyman) and is the stronger source.
- ASCO 2026 abstract (JCO 44:16 suppl 11072, https://ascopubs.org/doi/pdf/10.1200/JCO.2026.44.16_suppl.11072): 117 AI-enabled assets from 63 companies; as of 2025-12-01, 60 had completed Ph1 and 8 Ph2; median Ph1 n=50 (VERIFIED abstract).
- Approvals: lirafugratinib (Relay computational design, partnered with Elevar) FDA-approved 2026-09-23 (W1 src 10, VERIFIED). Generate's GB-0895 asthma antibody in Ph3 (~1,600 patients, SECONDARY). No approved drug yet whose molecule was generated end-to-end by generative AI (SECONDARY reviews).
- Cycle-time evidence is company-reported only: Roche 7 months vs >2 years for a backup molecule; Novo 50–75% fewer design rounds; Insilico ~18 months to preclinical candidate (all UNVERIFIED by third parties).

**Schrödinger additions**
- Nimbus/Takeda distributions to Schrödinger: $111.3M (2023-02) + ≈$36M (Q2-23) = **≈$147.3M** total from Takeda's $4B upfront (Schrödinger PR 2023-02-14, VERIFIED https://ir.schrodinger.com/press-releases/news-details/2023/Schrdinger-Receives-111.3-Million-Distribution-from-Sale-of-Nimbuss-TYK2-Inhibitor-to-Takeda-02-14-2023/default.aspx). Its share of Takeda's future $1B+$1B sales milestones remains UNVERIFIED.
- Market cap ≈ 75.0M sh × $22.65 = $1.70B; EV ≈ $1.70B − $0.373B = **$1.33B ≈ 5.9× FY26 ACV midpoint $227M** (calc). Short interest ≈24.8% of float (SECONDARY, alphaspread/Yahoo). Consensus EPS FY26 −$1.52, FY27 −$1.21 (thin coverage, SECONDARY). Q3 call: Bunsen runs ~80% of internal high-throughput calculations; open beta later (SECONDARY transcript).

**Pure-play / tools snapshot (yfinance .info 2026-12-15, SECONDARY)**
CERT mkt cap $1.54B, EV/rev 3.8, rev +4%, FCF $66M, fwd P/E 25.9 · RXRX $1.71B, cash $0.55B (+Oct raise; W1 pro forma $0.75B), FCF −$203M · ABCL $3.55B, EV/rev ≈43 · ABSI $1.30B, cash $0.17B · RLAY $5.01B, cash $0.85B · TEM $11.05B, rev $1.51B (+23%), op margin −18% · GENB $1.47B · IAM $0.94B · 3696.HK HK$18.97B, rev +287% (deal-driven), FCF negative · 2228.HK HK$20.37B, rev −24%, op margin −125% · EVO $0.52B · DNA $0.41B · TWST $6.95B · IQV $42.6B, fwd P/E 18.3, FCF $2.1B · VEEV $43.2B, fwd 25.7, op margin 30% · ILMN $32.0B, fwd 34 · TMO $246B, fwd 23.9 · DHR $156B, fwd 23.8.
