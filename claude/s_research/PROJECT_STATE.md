# Project State

## Security cameras — 2026-12-30 (session closed; resume here)

Stopping point: the research batch is complete. The canonical summary is /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/security_cameras/SUMMARY.md. Read its "Update 2026-12-27" and "Follow-up 2026-12-27" sections first; they supersede the original one-camera proposal.

Purchase status:
- [USER-STATED 2026-12-27] Hooman said he was ordering the Reolink two-camera kit (Home Hub Mini + 2 × Argus 3 Pro + 2 Solar Panel Lite; $186.99 Newegg / $219.99 Walmart).
- He was considering the AGI TF138 256 GB microSD ($38.99 Newegg).
- Order completion, seller, delivery date and return deadline are NOT confirmed. Ask him.

Not yet bought or decided: dedicated camera power bank (shortlist EcoFlow RIVER 3 or BLUETTI EB3A; Anker C300 DC rejected, "UPS: No"), 12 V station-to-hub cable, mounts, optional 100 W panel, optional travel router.

Open items:
1. Whether the Home Hub Mini supports cameras on its own Wi-Fi ("Sync Home Hub Wi-Fi"; Reolink documents it only for Home Hub and Hub Pro). If not, the router must be powered (~267 Wh/day assumed). Hooman was given four questions to ask Reolink support.
2. Measured hub and router watts. The 5 W hub and 10 W router figures are assumptions; 12 V/1 A is the hub's maximum.
3. Main station model, and whether its "500 W" is maximum output or solar input.
4. Hub's DC plug size and polarity.
5. Earlier doc inconsistencies, flagged but not fixed:
   - README lists a missing COSTCO_14_DAY_SHOPPING_LIST.md.
   - The food 41-day .docx files are absent.
   - navigation.md and tools.md are not in the README file map.
   - AGENTS.md uses stale /home/colligo paths on this Mac.

Next exact step: confirm the order and return deadline with Hooman. On delivery, run the return-window test in the summary:
- f3 capacity check of the card, then format it in the hub.
- Firmware updates; Alarm Volume; Person-only siren.
- "Sync Home Hub Wi-Fi" check.
- Internet-off and router-off walk tests, day and night.
- 24 h metering of hub and router.
- A week of camera battery percentages.
Then size the camera power bank (hub-only ≈133 Wh/day vs hub+router ≈400 Wh/day) and pick mounts and the cable.

## Security cameras — 2026-12-27 late (kit being ordered; current checkpoint)

[USER-STATED] Hooman is ordering the Reolink two-camera kit (Home Hub Mini + 2 × Argus 3 Pro + solar). He is considering the AGI TF138 256 GB microSD ($38.99, Newegg). The researcher judged it acceptable for the hub's event-only recording, with a capacity test and monthly playback checks. If Mini AP mode fails, the router must be powered (proposals in the summary's follow-up section). Delivery and setup are not confirmed.

Next exact step: on delivery, run the return-window test in the summary: firmware, alarm volume, Person-only siren, "Sync Home Hub Wi-Fi", internet-off and router-off walk tests, and 24 h metering of hub and router watts. Then choose the camera battery size.

## Security cameras — 2026-12-27 (two-camera revision; current checkpoint)

[USER-CONFIRMED 2026-12-27] Main station: "2000 Wh total capacity", "supports up to 500 W"; it is shared for other uses, so the cameras need a dedicated power bank. Lease allows the mounts. **Two cameras are needed.** A spare Intel laptop is available. Hooman asked for check steps for Home Hub Mini AP mode and siren volume.

[RESEARCHER PROPOSAL] The Reolink two-camera kit (Home Hub Mini + 2 × Argus 3 Pro + 2 solar panels) costs $186.99 at Newegg or $219.99 at Walmart. With the hub microSD, mounts and a 12 V cable, the subtotal is ≈ $212–305.
- Dedicated power bank: a 245–288 Wh LiFePO4 unit with a 12 V DC output and pass-through charging (~$150–350, priced separately). That gives ~1.6–1.8 sunless days at an assumed 5 W hub draw.
- Optional: run Home Assistant on the spare laptop for silent phone alerts over the local network, using Local Push. It adds ~267 Wh/day around the clock, so it is energy-viable only if the laptop and phones can use the hub's Wi-Fi with the router off.
- Siren volume is documented (Settings → Sounds → Alarm Volume). Mini AP mode is UNVERIFIED: the "Sync Home Hub Wi-Fi" article names only the Home Hub and Home Hub Pro.
- Nothing purchased; no vendor contact.

Next exact step: Hooman asks Reolink the four pre-purchase questions in the summary's update section and decides whether to buy. After purchase, run the return-window test (internet-off, router-off, 24 h power metering) before Jan 31 if buying at Walmart. Main station model is still useful, to tell whether 500 W is solar input or output.

## Security cameras — 2026-12-27 (first batch complete; current checkpoint)

[RESEARCH BATCH COMPLETE] Canonical: /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/security_cameras/SUMMARY.md. It covers 12 factors, E30 limits (indoor-rated, USB-only, cloud-dependent pushes, stock RTSP H.264 1080p unverified for this firmware), tiered options, 41-day power calculations, geometry, failure modes and the acceptance test. Proposal only: 1 × Reolink Argus 3 Pro + solar and a Reolink Home Hub Mini (~$185–215) for the offline in-house siren. A second camera, Home Assistant Local Push or E30 + Frigate are later upgrades. Nothing purchased; no vendor contact.

Next exact step: Hooman answers the summary's open questions (power-station Wh/model and 12 V DC port, lease mounting, one- versus two-camera sightline, Hub Mini AP mode and siren volume, any spare Intel computer). Then finalize the shopping proposal. After a confirmed purchase, run the internet-unplugged acceptance test and record measured hub W and camera battery drain.

## Security cameras — 2026-12-22 (active; current checkpoint)

[USER-CONFIRMED REQUIREMENTS] Up to 2 cameras (garage door; front door + backyard gate, ~10 ft apart, possibly one camera), rental (adhesive/clamp preferred, drilling possible), mounted outdoors under a covered eave, blackout-capable on battery/power bank, no subscription, budget $100-250 one-time, 41-day runtime target matching water reserve. Must-have: person/motion alerts inside the house with internet down, plus person/motion-triggered clips. Everything else is bonus. Always-on local DIY box (Pi/mini PC) acceptable. Existing: two eufy Indoor Cam E30 (T8417), both same model. Power: 200 W solar charging a "2000" power station (Wh vs W rating to verify). Door light is motion-activated.

Bounded batch: verify E30 specs/power/RTSP/offline behavior; no-subscription battery outdoor alternatives and their offline alert behavior; local alert stacks (Frigate/Home Assistant/HomeKit), router power and 41-day energy budget. Serial number and address stay out of tracked files.

Next exact step: complete source batch, then write research/security_cameras/SUMMARY.md and insert README/DECISIONS/LEARNINGS entries. Storage: real local macOS checkout /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch, remote backup not claimed.

## Medical response mapping — 2026-11-17 (complete; current checkpoint)

[USER-AUTHORIZED ADDITION COMPLETE] Added compact prevention/recognition, medicine/treatment and equipment/resource tables beside the risk inventory, with all 46 main and 10 newborn/postpartum IDs covered exactly once across 51 grouped response rows. Added clinician antibiotic candidate formulary, real formulation/cold-chain/procedure dependencies, veterinary options, service levels and derived P1/P2/P3 categories. Systemic infection treatment is P1; prescription status is separate from priority. All options/quantities remain proposals, not purchases or individual prescriptions.

Evidence: 36 response URLs retrieved/inspected November 17; IDSA 2014 and historical disaster-wound review are explicitly dated. Current NLM/NICE/ADA/AAP/NHS guidance supports roles/dependencies; earlier OTC label dates retained. Pediatric mixed-liquid short life/refrigeration and infant/advanced-care resources are visible. Original canonical bytes restored exactly after removing the two insertions.

Canonical: /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/medicine/SUMMARY.md. Structured map: /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/medicine/data/response_options_20261117.json.

Next exact step: use the new priority modules to deduplicate against confirmed supplies, select exact licensed-pharmacy adult/child formulations and complete prescribed-course quantities, then inspect actual current Amazon/licensed-pharmacy listings, package labels, expiry and price. Keep individual clinical cards private and products proposed until confirmed. The older pending mapping/audit steps below are historical and superseded by this completion.

Storage: real local macOS checkout /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch or external changes, remote backup not claimed.

## Medical response options — 2026-11-17 (active)

[USER-AUTHORIZED ADDITION] Add prevention, recognition, medicine/treatment options, equipment and supporting resources for each risk, then derive shopping priorities. Keep tables compact and every existing document byte unchanged. No new diagnostic questions: the household, horizon, available doctors and requested method were already answered in this thread.

Batch design: use the 46 main risks and 10 newborn/postpartum overlays as the fixed coverage set. Inspect current authoritative infection/antibiotic, emergency-care, pediatric and existing label guidance; retain source age/access/scope limits. Group only rows with genuinely shared responses. Separate common household supplies from clinician treatment infrastructure without penalizing prescription status. Avoid patient-specific regimens, inferred facilities, numerical risk scores and automatic all-antibiotic shopping bundles.

Completion: one insertion beside the risk inventory, complete risk-ID mapping and compact P1/P2/P3 availability categories; underlying structured options/source audit; insertion-only and coverage verification. Product prices, live Amazon listings and final stock quantities follow as a separate procurement batch, with no purchase inferred. Storage: local macOS real checkout /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch used, remote backup not claimed.

Next exact step: collect/inspect the bounded response-source set, draft risk-to-response tables and deduplicated priorities, then verify full coverage and preservation of original bytes.

## Medical risk inventory — 2026-11-17 (first draft complete; current checkpoint)

[USER-CONFIRMED METHOD] Risk inventory before options before shopping, with doctors available and medicine/equipment availability potentially limiting. [RESEARCHER PROPOSAL] Canonical medicine summary now has 46 human risk categories in approximate relative-likelihood bands plus 10 newborn/postpartum overlays and a separate dog appendix. A/B/C are qualitative planning judgments, not measured probabilities; D is exposure-dependent and can move to the top. Frequency, severity, progression and timing remain separate. No new stock quantities/products are proposed.

Completed: inspected WHO hazards, NIH/AAP/NHS/SAMHSA/AirNow clinical/health guidance, California earthquake observational abstracts and historical disaster wound/outbreak full texts; retained denominator, access and applicability limitations. Sources retrieved November 17 and structured risks are indexed in the medicine summary. Contaminated-wound infection and sepsis are explicit; prescription status no longer serves as a rank criterion. The November 15 shopping priorities and both older next steps below are superseded as procurement guidance, with all original text retained.

Canonical result: /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/medicine/SUMMARY.md

Next exact step: use research/medicine/data/risk_register_20261117.json stable IDs to map response options per problem: prevention, recognition, treatment, medicines, non-drug supplies, patient formulation, water/power/cold-chain/procedure/transport dependencies and consequences of shortage. Derive availability-oriented P1/P2/P3 only after that mapping, then resume retailer/formulation/quantity verification. Do not treat the draft likelihood order or any purchases as user-confirmed.

Storage: real local macOS Git checkout /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch used, remote backup not verified. Insertion-only update checked by restoring all prior bytes after removing the new section; no precise child ages/weights, credentials or private clinical records saved.

## Medical risk inventory — 2026-11-17 (active; replaces the shopping-priority audit as the next task)

[USER-CONFIRMED METHOD] First enumerate medical problems during a 90-day disaster/full utility outage, sort by probability, then build options addressing each problem. Doctors are available; medicine availability is the intended procurement criterion. Pause product reranking and shopping work until the risk inventory is complete. The earlier November 17 audit below is retained as history, with its next step superseded by this entry.

Bounded batch: create a broad human medical-risk register covering ordinary illnesses plus earthquake, sanitation failure, prolonged outage, heat, wildfire smoke, disrupted care and evacuation. Human coverage first, separate small veterinary appendix. Use the updated newborn/toddler household roles; do not copy exact ages, weights or private clinical details into tracked files.

Method: inspect primary public-health and medical sources and disaster-health observational evidence; distinguish observed hazards from household probability estimates. No numerical probabilities or precise within-band ordering without a matched denominator. Use qualitative relative-likelihood bands, exposure-dependent promotions, severity and time window. Include both first events and downstream complications without treating them as independent counts. Challenge the competing assumption that earthquake clinic attendance or global disaster outbreak statistics predict this household's 90-day risk. Record prevention/diagnostic/medicine/equipment/transport dependencies only as a template for the next phase, not a new product proposal.

Completion gate: inspectable sources, traceable broad inventory, explicit newborn/postpartum and serious time-critical risks, visible uncertainty, insertion-only canonical update and recoverable next step. Storage preflight: Darwin/macOS; real Git checkout /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch used, remote backup not verified.

Next exact step: fetch and inspect hazard/health sources, synthesize the ordered likelihood bands into research/medicine/SUMMARY.md while preserving every existing byte, then verify the diff and record the next options-mapping phase.

## Medicine priority audit — 2026-11-17 (in progress)

The user challenged the original ordering using earthquake wounds/infection/sepsis and clarified that doctors are available. Current assumption: the limiting resource is medicine/equipment availability after disrupted resupply; clinical expertise is available. Prescription status and unsupervised-use suitability must not lower a capability's preparedness priority.

Bounded question: which available treatment capabilities prevent serious harm after earthquake injuries or common post-disaster illnesses, and where did the November 15 OTC-oriented ranking obscure that distinction? Check primary wound-infection/tetanus and medical-society infection guidance, preserve uncertainty about event frequencies, then record a revised availability-first ranking. Keep patient-specific prescriptions and actual purchases unresolved.

Current work: examine wound infection prevention versus established infection/sepsis, clinician-selected antibiotic formulations, urgent-treatment dependencies, and a severity-based reclassification of all existing items. No hospital equipment, vaccine cold chain or parenteral-care capability is inferred solely from nearby doctors.

Next exact step: integrate the retrieved infection/tetanus sources into a dated correction beside the medicine priority definitions; preserve the original text and dates, and explicitly identify any superseded rankings.

## Current checkpoint — 2026-11-15: medicine reserve

[USER-CONFIRMED SCOPE] Hooman considers food/water/cooking/navigation research complete for now and requested a medicine shopping proposal for approximately 90 days of disrupted access. Existing prescriptions and bleeding/trauma supplies are outside this batch. No additional prior-topic purchase or physical completion is inferred.

[RESEARCH COMPLETE; PURCHASES PROPOSED] Medicine M0–M3 is complete: current safety/label review, Priority 1–3 quantities and product selectors, explicit neonatal/pediatric boundaries, breastfeeding/interaction screening, optional clinician-only antibiotics/antiemetics, veterinary information, water dependencies, and an audit of accessible/blocked sources. Amazon sellers, stock, price and received expiry remain unverified; links are clearly labelled Amazon searches.

Canonical result: /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/medicine/SUMMARY.md

Next exact step: privately have a pharmacist screen the Priority 1–2 list against current prescriptions and feeding context; obtain a pediatrician-written dose card for the exact selected liquid concentrations and a newborn urgent-care plan; decide with a clinician whether any prescription standby medicines are appropriate. Before purchase/use, verify package labels, seller, expiry and counts. No medicine purchase, prescription or individual clinical approval is inferred.

Storage: local macOS checkout resolves to /Users/ana.rodrigues/Desktop/hooman/hs_scripts; no Pluto scratch is used. Remote backup of this new batch and Pluto host storage verification are not claimed. Precise child ages/weights and private health information are not added to tracked files.

The unchanged sections below retain the previous checkpoint and action history.

As of: 2026-11-07

## Current status

The initial water and food research batches are complete. Hooman has implemented the first 55-gallon WaterPrepared outage-reserve module and bought two more identical tanks; the two new tanks have not arrived or been sanitized and filled. He also confirmed four bottled-water cases. Assuming 40 × 16.9-fluid-ounce bottles per case, the completed three-tank system will hold about 186.1 gallons, or 41.4 days at 4.5 gallons/day. Hooman bought the counted Costco food basket with three Horizon milk cases except canned beans/chickpeas, mandarin cups, and orange/dark-green vegetables, which were unavailable. That purchase carries a conservative 99,310-kcal planning count before uncounted vegetables. Two illustrated add-on lists now propose another 153,300 kcal, which would bring food to about 42.1 days at 6,000 kcal/day. Hooman has also purchased a Coleman Triton two-burner propane stove and confirmed a mixed 90-day cooking-fuel target.

## Inputs reviewed

- Complete global research playbook: `/home/colligo/.codex/RESEARCH_RULES.md`.
- User-provided household, location, hazard, service-level, and maintenance constraints in the current session.
- Shared memory index; no prior survival-preparedness project was identified.

## Completed batches

- B0: project charter, operating rules, research structure, and initial water research design.
- B1: federal/international authority guidance on quantity, storage, treatment, contamination, and rotation.
- B2: independently checked 90-day survival, moderate-conservation, higher-comfort, and heat-sensitivity calculations.
- B3: architecture and failure-mode comparison.
- B4a: initial current product/cost screening for new potable IBCs, purpose-built tanks, modular bricks, and five-year pouches.
- B4b: live 2026-10-05 comparison of 35-, 55-, 160-, and 275-gallon new containers, including purchase paths, stated food-contact claims, accessories, dimensions, filled weights, and current prices.
- Food B0-B2: household diagnostic, authority review, calorie model, Costco San Jose #148 identification, current package screening, and an exact proposed 14-day Costco-first list.
- Cooking B0-B1: existing-system comparison, propane-versus-biomass decision, Triton selection, fuel-use model, local refill-price check, and mixed 90-day fuel target.

## In progress

- Water preparedness: the first 55-gallon tank is filled and labeled. Two additional purchased tanks await delivery, inspection, sanitation, filling, labeling, and leak checks. Four bottled-water cases are confirmed, but their exact bottle count and size have not been audited.
- Food preparedness: 99,310 counted kcal are user-confirmed purchased on a planning basis; received Nutrition Facts panels and best-by dates remain unaudited. The Costco and Target add-on documents propose 153,300 kcal, all requiring no added cooking water, for a projected 252,610 kcal total and 42.1-day duration. Beans/chickpeas, fruit, orange vegetables, ready brown rice, and heat-and-eat meals fill the known operational and nutrition gaps.
- Cooking preparedness: the Coleman Triton has been purchased. The confirmed target is three full 20-pound propane cylinders, four 1-pound cylinders, and 80 pounds of plain charcoal, acquired in two stages around a measured cooking test. Fuel, hose, and storage purchases remain pending.
- Longer-term 90-day expansion: delivered bulk-tank pricing, exact potable-contact documentation, and seismic-restraint requirements remain unresolved.

## Open evidence gaps

- Exact site conditions remain Hooman's responsibility and are no longer a prerequisite to recommending the movable phase-one container.
- The official 1991-2020 San Jose outdoor normal daily high reaches 81.4°F in August; no defensible public-data calculation can establish the temperature inside Hooman's garage.
- Delivered San Jose price and exact wetted-component potable documentation remain open for a later 275-gallon purchase.
- Site-specific seismic-restraint and vehicle-impact protection design.
- Actual appliance flow/use specifications for household-specific comfort calculations.
- Accessible location for the proposed 75-80 gallon modular reserve.
- Food: current Costco/Target shelf stock and price, received package labels and best-by dates, family-tested emergency menus, measured fuel use, and whether dog consumption should eventually be modeled.
- Cooking: actual propane and charcoal consumption for representative family meals; current dry charcoal already on hand; confirmation of the Coleman-compatible high-pressure bulk hose; and a site-specific, code-compliant shaded/ventilated outdoor cylinder-storage location.

## Action items

- Check the exact bottle count and size on all four bottled-water cases.
- Inspect both new tanks on arrival for shipping damage and potable/food-contact markings; sanitize, fill, label, and leak-check each independently.
- Confirm that all filled tanks pass immediate and next-day leak checks; inspect caps, spigots, threads, and surrounding floors.
- If Hooman instead chooses 275 gallons now, obtain the exact delivered NTO T275 quote before ordering and add an opaque cover, potable hose, and correct outlet adapter.
- Refine the household comfort model using actual appliance specifications.
- Food: use the two illustrated add-on lists; before checkout, replace a missing product only by matching its role and package-label calories. After purchase, record labels and best-by dates and verify at least 248,167 total calories, with the proposed basket targeting 252,610.
- Food: create one 18,000-calorie no-cook bin and test three representative outage meals before scaling to 30 or 90 days.
- Cooking: acquire the first-stage fuel reserve only after identifying compliant cylinder storage: two full 20-pound cylinders, four 1-pound cylinders, and 40 pounds of plain charcoal.
- Cooking: run a two- or three-day outdoor meal test, weighing propane and charcoal before and after; use the measured daily consumption to validate or revise the final third cylinder and second 40-pound charcoal lot.

## Next exact step

For food, take the two add-on documents to Costco San Jose #148 and Target San Jose East #2238, check live stock and labels, and recalculate substitutions before checkout; no add-on purchase is inferred. For water, inspect, sanitize, fill, label, and leak-check the two new tanks after delivery and verify the bottled-water case sizes. For cooking, acquire the Coleman bulk hose and first-stage refillable-cylinder reserve, then conduct the measured meal test.
