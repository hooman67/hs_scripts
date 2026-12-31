# Decisions

## 2026-12-27 — Security cameras: two-camera Reolink kit with a dedicated power bank (proposal)

Status: two cameras, lease mounting and the spare laptop are `[USER-CONFIRMED 2026-12-27]`. Device choice is a `[RESEARCHER PROPOSAL]`; nothing purchased.

Decision proposed: replace the one-camera proposal with the Reolink kit (Home Hub Mini + 2 × Argus 3 Pro + 2 solar panels, $186.99–219.99). Power the hub from a dedicated 245–288 Wh LiFePO4 station's 12 V DC output with pass-through charging. Keep the hub siren as the survival-critical alarm. Home Assistant on the spare laptop is an optional silent phone-alert layer.

Rationale/alternatives:
- The kit delivers two cameras for about the earlier one-camera price, within budget.
- The 5 W hub assumption gives 133 Wh/day, which is 24% of January's average output from the shared 200 W panel.
- A laptop plus router adds ~534 Wh/day, so phone alerts depend on hub-Wi-Fi operation without the router.

Next/revisit: Hooman verifies Mini AP mode with Reolink. Then run the return-window test in /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/security_cameras/SUMMARY.md and replace the assumed hub watts with the measured value.

## 2026-12-27 — Security cameras: local alarm path before camera choice

Status: requirements `[USER-CONFIRMED 2026-12-22]`; device choice is a `[RESEARCHER PROPOSAL]`; nothing purchased.

Decision proposed: one Reolink Argus 3 Pro (battery + solar) plus a Reolink Home Hub Mini indoors. The hub's local siren provides the in-house person alarm with internet down; clips go to hub and camera microSD. Keep the eufy E30s indoors. A second camera, Home Assistant Local Push or E30 + Frigate are later upgrades.

Rationale/alternatives: vendor phone pushes fail without internet, so the deciding factor is a local alert path. The Reolink hub documents offline operation, a camera-to-hub AP mode and a siren filtered by detection type; estimated load is ~133 Wh/day. E30 + router + Frigate server is estimated at ~667 Wh/day, exceeds average January 200 W solar, and is indoor-rated. Tapo hub camera triggers appear cloud-dependent; eufy SoloCam/Wyze/Blink/Ring lack an offline in-house alert.

Next/revisit: Hooman confirms the power-station Wh and DC port, lease mounting, and the one- versus two-camera sightline. After any purchase, run the internet-unplugged acceptance test in /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/security_cameras/SUMMARY.md.

## 2026-11-17 — Response mapping and availability-based priorities

Status: `[USER-AUTHORIZED DOCUMENT ADDITION COMPLETE]`; clinical options and P1/P2/P3 are `[RESEARCHER PROPOSALS]`.

Decision: Preserve the existing risk tables/text, add compact response tables with traceable IDs, and derive priorities from likely demand, shortage harm, urgency, treatment effectiveness and dependencies. Prescription status is not a demotion criterion. Systemic infection capability is P1; exact formulary/quantity is unresolved. Existing trauma inventory is not re-audited.

Rationale/alternatives: Shared responses are grouped to reduce table clutter. Separate antibiotic indications and child/IV/cold-chain dependencies give more real coverage than a generic drug bundle. Doctor availability is user-confirmed; equipment/facilities are not inferred. No doses, purchases or new diagnosis are recorded.

Next/revisit: Select exact formulations, stock counts and verified procurement options after deduplication. Revisit with actual clinical needs, source/formulation changes or confirmed equipment availability. Original text remains insertion-only and recoverable.

## 2026-11-17 — Medical risks before treatment options and shopping

Status: `[CONFIRMED BY USER — METHOD]`; likelihood bands and inventory are `[RESEARCHER PROPOSAL]`.

Decision: First list medical problems over 90 days, sort by probability, then build options addressing each problem and derive supplies. Doctors are available per the user; prescription/unsupervised-use status must not lower a treatment capability's medical importance. Human risks first, dog secondary; existing trauma-supply review deferred.

Rationale: The previous OTC-oriented rank obscured systemic infection treatment and mixed procurement constraints with clinical need. Alternative rejected: re-rank the original medicines without auditing what emergencies they address. A qualitative, exposure-aware inventory is used because this bounded evidence set has no matched household incidence denominator.

Uncertainty: Likelihood bands are estimates; within-band ordering is not proven. Doctors' available equipment/facilities, actual exposure and future stock quantities remain unresolved. Prior November 15 priorities are historical proposals, superseded as the procurement basis.

Reversibility/revisit: Reorder for the actual hazard, changes in patient needs, or defensible local/household incidence evidence. Next: map options per risk before retailer selection.

Entries are newest first.

## 2026-11-15 — Prioritized medicine reserve; trauma supplies deferred

Status: `[CONFIRMED RESEARCH SCOPE; SHOPPING PROPOSAL NOT PURCHASED]`

Decision: Move from the completed food/water/cooking/navigation research discussion to medicines for occasional illnesses and minor injuries during approximately 90 days of disrupted access. Humans take priority; include separate veterinary information. The user wants Priority 1, 2, and 3 choices and prefers Amazon. Existing prescriptions and bleeding/trauma supplies are outside this batch; no fixed budget is imposed.

Researcher proposal: Use a small single-ingredient core for rehydration, adult/toddler pain relief, superficial-burn skin protection and essential measurement/irrigation. Add allergy, constipation and skin/eye symptom coverage, with narrower medicines and prescription standby treatment conditional on clinician plans. A 90-day access horizon is not 90 days of continuous medication.

Rationale and evidence: Current federal/pediatric/dermatology guidance and exact submitted US drug labels, with NHS breastfeeding cross-checks, are indexed in /Users/ana.rodrigues/Desktop/hooman/hs_scripts/claude/s_research/research/medicine/SUMMARY.md.

Alternatives considered: preassembled medicine kits, multi-symptom medicines, routine antibiotic/numbing burn creams, multiple sedating medicines and a universal antibiotic bundle. These add uncertainty or duplication without solving individual suitability.

Remaining uncertainty: pharmacist/pediatrician/clinician approval, exact product labels and received expiry, Amazon sellers/stock/price, actual illness consumption and any desired veterinary reserve. No purchase or prescription is inferred.

Reversibility: High before purchase; ordinary unopened OTC stock can be rotated according to its labels.

Revisit trigger: changed age/weight, feeding context, prescription, allergy/condition, label, package substitution, expiry, storage damage or actual usage beyond the illustrative reserve model.

## 2026-11-07 — Match food to the planned three-tank water horizon

Status: `[FOOD PURCHASE PARTIALLY IMPLEMENTED; ADD-ON PROPOSED]`

Decision: Treat the user-confirmed Costco purchase as 99,310 conservatively counted kcal before uncounted vegetables, then propose 153,300 additional kcal split between Costco and Target. The add-on emphasizes foods that require no added cooking water and restores the missing beans/chickpeas, fruit, and orange-vegetable categories. If bought as listed, total food is 252,610 kcal, or 42.10 days at 6,000 kcal/day.

Rationale: Three full 55-gallon tanks plus four assumed 40 × 16.9-fluid-ounce bottled-water cases would hold 186.125 gallons, or 41.36 days at 4.5 gallons/day. The food total modestly exceeds that duration while reducing dependence on water-intensive dry rice and beans.

Remaining uncertainty: The two new tanks are not filled; bottled-water package size, received food labels, best-by dates, local stock, price, and family meal acceptance remain unaudited. Add-on purchases are not inferred.

Revisit trigger: A different bottle-case configuration, product substitution, label-calorie change, dietary change, failed meal test, or decision to include dog food.

## 2026-11-07 — Expand the movable water reserve to three tanks

Status: `[CONFIRMED PURCHASE; PARTIALLY IMPLEMENTED]`

Decision: Hooman bought two more 55-gallon WaterPrepared tanks and intends to stop at three tanks total. Four cases of bottled water are also on hand. The two new tanks will be inspected, sanitized, filled, labeled, and leak-checked after arrival.

Rationale: The modular system limits a single-container failure and, when complete, supplies about 41.4 days at the existing household floor under the current bottle-case assumption.

Remaining uncertainty: Delivery condition, completed sanitation/fill, leak checks, exact bottle count and size, and site-specific seismic restraint.

Revisit trigger: Shipping damage, leak, contamination concern, case-size correction, changed household demand, or the six-month rotation dates.

## 2026-10-28 — First 55-gallon water module filled

Status: `[CONFIRMED BY USER]`

Decision and implementation: Hooman confirmed completing the prescribed repeat sanitation, potable-water rinse, final placement, potable municipal-water fill, closure, and labeling sequence for the new WaterPrepared 55-gallon tank. The stored water is scheduled for replacement by 2027-04-28.

Remaining uncertainty: The immediate and next-day leak-check outcomes were not separately reported. The approximately 16-gallon factory-sealed complementary reserve remains unconfirmed.

Revisit trigger: Any leak, damaged cap or valve, contamination concern, visible growth, unusual odor or appearance, public-health advisory affecting the fill source, or the six-month replacement date.

## 2026-10-28 — Exact 14-day Costco-first food proposal

Status: `[PROPOSAL — NOT YET PURCHASED]`

Decision proposed: Use an exact package list built around brown rice, oats, pasta, smooth peanut butter, whole-grain crackers, olive oil, ready lentils, single-serving shelf-stable milk, chicken, salmon, beef, applesauce, corn, and green beans from Costco San Jose #148. Current conservative package calculations project 93,910 kcal, including 31,420 no-cook kcal.

Rationale: This clears the 84,000- and 18,000-kcal targets with useful margins, honors the brown-rice preference and separate meat preferences, avoids formula and dog-food calories, and uses ordinary foods that can be rotated. The no-cook count does not depend on whole nuts or dried fruit, reducing toddler-choking and dog-exposure failure modes.

Remaining uncertainty: Live warehouse #148 shelf inventory and price, the exact labels and best-by dates on received packages, family acceptance, and measured water/fuel use. The calculation remains a proposal until the products are purchased and their labels are recorded.

Revisit trigger: Missing item, label change that reduces the total below target, dietary change, failed meal test, or decision to include dog consumption.

## 2026-10-07 — Propane-first emergency cooking system and mixed 90-day fuel target

Status: `[CONFIRMED BY USER]`

Decision: Hooman purchased a Coleman Triton two-burner propane camping stove for primary outdoor emergency, vehicle-evacuation, and camping cooking. Defer both a rocket stove and a backpacking stove. Build toward a mixed 90-day cooking-fuel reserve totaling three full 20-pound propane cylinders, four 1-pound propane cylinders, and 80 pounds of plain charcoal briquettes for the existing Weber kettle.

Implementation status: The Triton purchase is complete. The propane cylinders, Coleman-compatible bulk-cylinder hose, charcoal inventory, outdoor cylinder-storage solution, and fuel purchases are not yet confirmed. Acquire the reserve in two stages: first two 20-pound cylinders, four 1-pound cylinders, and 40 pounds of charcoal; after a two- or three-day household cooking test, add the third 20-pound cylinder and the second 40 pounds of charcoal.

Rationale: The Triton supplies two independently controlled burners for full-family meals and is more controllable and fire-restriction-compatible than biomass cooking. The Weber provides a separate solid-fuel failure domain. Under the planning estimate of 0.50-0.75 pound of propane per day, 60 pounds supplies approximately 80-120 cooking days before losses; 80 pounds of charcoal adds approximately 27-40 daily Weber sessions at an assumed 2-3 pounds per session. The one-pound cylinders preserve evacuation portability and direct-connect redundancy.

Alternatives considered: relying entirely on the Weber; buying a rocket stove now; adding a backpacking canister stove now; propane-only 90-day storage; and charcoal-only 90-day storage.

Remaining uncertainty: Actual family-menu fuel use, wind and cookware effects, current charcoal inventory, whether the Coleman 5-foot high-pressure hose/adapter model 2000035049 has been acquired, the garage's attached/detached status, and the exact compliant outdoor cylinder-storage arrangement. Fuel-duration figures remain planning assumptions until a household cooking test is weighed.

Safety boundary: Both the Triton and Weber are outdoor-only. Store bulk cylinders upright, with valves closed, protected from heat, direct sun, impact, children, and enclosed spaces; do not infer that an attached garage or sealed deck box is acceptable. Charcoal must remain dry and separate from ignition sources. Check current local fire restrictions before use.

Reversibility: High. The staged acquisition allows the final quantity to be adjusted after measuring actual consumption.

Revisit trigger: Measured use falls outside 0.50-0.75 pound propane/day, applicable San Jose storage/fire rules limit the proposed arrangement, the household menu changes materially, or wildfire restrictions make charcoal materially less usable.

## 2026-10-05 — Fourteen-day food reserve first

Status: `[PROPOSAL — NOT YET CONFIRMED]`

Decision proposed: Build a rotating 14-day reserve of at least 84,000 audited package-label calories before expanding to 30 or 90 days or buying commercial long-life meal buckets. Protect at least 18,000 calories as a no-cook three-day layer.

Rationale: The Red Cross uses a two-week home-supply benchmark; the staged reserve can be tested and rotated through familiar foods. A no-cook layer remains operable if utility gas and safe outdoor combustion are unavailable.

Alternatives considered: immediate 90-day bulk purchase, commercial freeze-dried meal kits, and a dry-rice-and-beans-only reserve.

Remaining uncertainty: Actual product labels and local prices, family acceptance, cooking water/fuel, pantry/garage volume, and whether future modeling will include calories consumed by the dog.

Reversibility: High; the proposed foods are ordinary grocery items that can be consumed normally.

Revisit trigger: Dietary change, failed meal test, storage limitation, materially different actual calorie requirement, or decision to include dog food.

## 2026-10-05 — Food household constraints

Status: `[CONFIRMED BY USER]`

Decision: Favor rice, beans, meat, and dairy; provide separate red-meat options for Hooman and chicken/fish options for his wife; minimize but do not prohibit canned/retort foods. Use pantry and garage storage. Exclude infant formula and a separate dog-food plan.

Rationale: These are the household's stated eating patterns and scope choices.

Remaining uncertainty: Exact weekly consumption, brands, food allergies not reported, local prices, and actual storage allocation.

Safety boundary: Charcoal and any future rocket stove are outdoor-only. The calorie total excludes the dog; feeding the dog from it reduces duration.

## 2026-10-05 — Start with a movable outage reserve

Status: `[PARTIALLY CONFIRMED BY USER]`

Decision: Hooman purchased one new 55-gallon WaterPrepared emergency-water tank before committing to a 275-gallon bulk tote. He intends to buy the proposed approximately 16 gallons of factory-sealed bottled water on 2026-10-05, but completion has not yet been confirmed.

Rationale: The combination stores about 71 gallons, or 15.8 days at the modeled 4.5-gallon/day household floor. It can be obtained quickly, uses an integrated spigot, fits through a doorway, and limits the first purchase to roughly $186 plus bottled water while preserving a separate immediately accessible reserve.

Alternatives considered: a new 275-gallon NTO IBC at $350 before freight, a $699 WaterPrepared 160-gallon tank, an approximately $140 Augason Farms 55-gallon drum requiring separately verified dispensing hardware, a 35-gallon RomoTech tank, and other Uline/Global Industrial IBCs.

Remaining uncertainty: Final paid price, seller, delivery condition, inspection of the received food-contact markings, and whether the bottled-water reserve was also purchased.

Reversibility: High; the 55-gallon unit remains useful as a redundant module if the system later expands.

Revisit trigger: Unavailable inventory, materially changed delivered price, failed product inspection, or preference to proceed directly to 275 gallons.

## 2026-10-05 — Garage instrumentation is not a project prerequisite

Status: `[CONFIRMED BY USER]`

Decision: Do not require taped footprints, photos, or temperature logging before giving the starter recommendation. Hooman will determine the exact physical placement details.

Rationale: Hooman explicitly withdrew that requested next step and asked to begin with a smaller outage reserve using typical San Jose/ Evergreen climate context.

Remaining uncertainty: Public outdoor climate normals cannot determine the temperature in this particular garage; the final location still needs common-sense separation from sunlight, heat, toxic chemicals, vehicles, and child access.

Reversibility: Yes.

## 2026-10-01 — Initial 625-630 gallon hybrid system

Status: `[PROPOSAL — NOT YET CONFIRMED]`

Decision proposed: Eventually build toward two independent new 275-gallon potable-documented IBC totes plus 75-80 gallons of commercially bottled modular water in the garage. This is now a later expansion concept rather than the immediate purchase.

Rationale: This exceeds the 500-gallon 90-day baseline, preserves approximately two weeks in rapidly accessible small containers, avoids a one-tank failure domain, and is the lowest-cost screened bulk architecture.

Alternatives considered: one 500-gallon tank, purpose-built 160-gallon tanks, 55-gallon tanks, WaterBricks, all-commercial bottled water, and five-year emergency pouches.

Remaining uncertainty: Garage temperature and geometry, slab/restraint design, chemical separation, exact potable certification of wetted parts, and delivered price.

Reversibility: High before purchase; moderate afterward.

Revisit trigger: Failed site check, unacceptable freight/installation quote, inability to isolate chemicals, or preference for the 900-gallon sustained-heat design.

## 2026-10-01 — Six-month self-filled rotation remains controlling

Status: `[RESEARCHER DECISION]`

Decision: Use CDC's six-month replacement rule for self-filled water unless stronger applicable authority evidence supports a different interval.

Rationale: Inspected manufacturer claims of multi-year preservation do not override current CDC and Ready.gov guidance.

Alternatives considered: proprietary copper/silver treatment claims and manufacturer-recommended annual or five-year schedules.

Remaining uncertainty: Whether a particular sealed commercial bulk product has an independently supported longer labeled life.

Reversibility: Yes if stronger evidence is found.

Revisit trigger: Current primary-source standard, product approval, or authoritative local health guidance directly applicable to the selected system.

## 2026-10-01 — Three water service levels

Status: `[CONFIRMED BY USER]`

Decision: Model 90 days at three levels: survival minimum, moderate conservation, and higher comfort including materially greater sanitation use.

Rationale: A single generic gallon target would hide the difference between biological survival and household-function goals.

Remaining uncertainty: Exact service assumptions and capacity targets remain research questions.

Reversibility: High; models can be recalculated.

Revisit trigger: New household member, pet, medical need, or changed storage space.

## 2026-10-01 — Hazard scope

Status: `[CONFIRMED BY USER]`

Decision: Address earthquake, water contamination, power outage, wildfire, supply disruption, and complete utility loss rather than optimize for only one event.

Rationale: User explicitly requested coverage of every listed hazard.

Remaining uncertainty: Some architectures may require hazard-specific redundancy rather than one universally optimal system.

Reversibility: High.

Revisit trigger: Material change in residence or risk priorities.

## 2026-10-01 — Low-maintenance objective

Status: `[CONFIRMED BY USER]`

Decision: Optimize toward the longest safely defensible maintenance interval, while showing cost-conscious alternatives.

Rationale: User prefers "store and forget" but wants to start with an economical, survival-effective configuration.

Remaining uncertainty: Acceptable upfront budget and space allocation will be decided after options are priced.

Reversibility: High until purchase.
