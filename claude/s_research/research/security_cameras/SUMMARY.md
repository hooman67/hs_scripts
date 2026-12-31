# Blackout-Capable Security Cameras

As of: 2026-12-27 (sources retrieved 2026-12-22 to 2026-12-23)

Research status: first evidence batch and option comparison complete. Every product is a `[RESEARCHER PROPOSAL]`. Nothing has been purchased, mounted or tested. The acceptance test below must pass before the system counts as blackout capability.

## Table of contents

- [Update 2026-12-27 — Hooman's answers and revised two-camera proposal](#update-2026-12-27--hoomans-answers-and-revised-two-camera-proposal)
- [Scope and requirements](#scope-and-requirements)
- [Confidence legend](#confidence-legend)
- [Executive synthesis](#executive-synthesis)
- [Factors to weigh](#factors-to-weigh)
- [What your existing eufy E30 cameras can and cannot do](#what-your-existing-eufy-e30-cameras-can-and-cannot-do)
- [Options by service level](#options-by-service-level)
- [Power budget calculations](#power-budget-calculations)
- [Coverage geometry](#coverage-geometry)
- [Failure modes](#failure-modes)
- [Acceptance test and maintenance](#acceptance-test-and-maintenance)
- [Rejected or weaker paths](#rejected-or-weaker-paths)
- [Open questions](#open-questions)
- [Sources](#sources)

## Update 2026-12-27 — Hooman's answers and revised two-camera proposal

This section supersedes the one-camera recommendation, the "second camera is over budget" note and open questions 2, 3 and 5 below. The earlier text is kept unchanged for history.

### Answers

`[USER-CONFIRMED, 2026-12-27]`:

1. The main power station is "2000 Wh total capacity" and "supports up to 500 W". It is Hooman's general-purpose station, so the cameras need their own dedicated power bank.
   - `[ASSUMED]` 2,000 Wh capacity. Whether 500 W is the maximum output or the maximum solar input is `UNVERIFIED`; the model name would settle it.
2. The lease allows the mounts.
3. **Two cameras are needed.**
4. A spare Intel laptop is available.
5. Hooman asked for steps to check Home Hub Mini AP mode and siren volume (see [Pre-purchase checks](#pre-purchase-checks-and-return-window-test)).

### Revised proposal: Reolink two-camera kit (Home Hub Mini + 2 × Argus 3 Pro + 2 solar panels)

`[RESEARCHER PROPOSAL]` — not purchased.

| Item | Price seen 2026-12-27 (`VENDOR-CLAIM`) | Notes |
|---|---|---|
| Kit: Home Hub Mini + 2 × Argus 3 Pro + 2 × Solar Panel Lite | $186.99 (Newegg, "Free 30-day Returns" in listing snippet) to $219.99 (Walmart, sold by ReolinkUSOnline, "Free Holiday returns until Jan 31") | Same core hardware as the earlier recommendation, at about the earlier one-camera price. The Walmart listing states 2560 × 1440. Reolink's spec page states 2880 × 1620. Resolution is `UNVERIFIED` until checked on the device. |
| microSD for the hub (high-endurance) | ~$15–25 (`UNVERIFIED`) | Required for hub clip storage. Camera cards are optional backup copies. |
| Two adhesive or clamp mounts | ~$0–50 (`UNVERIFIED`) | Choose after the sightline test. |
| 12 V cable from station to hub | ~$10 (`UNVERIFIED`) | Match the plug size and polarity printed on the hub's included adapter before buying. |
| **Camera-system subtotal** | **≈ $212–305** | The $250 budget is met at the Newegg price with low-cost mounts. |

The dedicated power bank is costed separately below. Whether it counts against the $250 camera budget is for Hooman to decide.

How the must-haves are met is unchanged from the [moderate tier](#moderate--recommended-proposal-reolink-argus-3-pro--home-hub-mini-185215):

- The hub's in-house siren fires on person detection.
- Clips are stored on the hub.
- A phone can view live video over the local network or the hub's own Wi-Fi.
- Each camera runs on its own battery and solar panel.

The second camera adds no station load, because cameras do not draw from the hub.

Placement:

- One camera on the garage door.
- One covering the front door and backyard gate.
- Each camera should be at least 8 ft from the targets it must cover: coverage width = 2.606 * d, so 8 ft gives ≈ 21 ft.
- Mount the solar panels where the eave edge gets sun. The panel cable length must be checked against the mount positions.

### Dedicated camera power bank

`[ASSUMED]`:

- The hub draws 5 W typical and 12 W at its 12 V / 1 A input maximum.
- DC conversion efficiency is 0.90.
- Usable capacity is 85% of nameplate.

Daily hub energy is 5 W * 24 h / 0.90 = **133 Wh/day**, or 12 W * 24 h / 0.90 = **320 Wh/day** in the worst case.

| Candidate class (all LiFePO4, 12 V DC output) | Nameplate | Usable (×0.85) | Days at 5 W | Days at 12 W | Price snapshots (`UNVERIFIED`, aggregators) |
|---|---|---|---|---|---|
| EcoFlow RIVER 3 | 245 Wh | 208 Wh | 1.6 | 0.65 | $249 (EcoFlow US, 2026-12-24 per aggregator) |
| BLUETTI EB3A | 268 Wh | 228 Wh | 1.7 | 0.71 | ~$146–159 (eBay third-party seller; verify seller and warranty) |
| Anker SOLIX C300 DC | 288 Wh | 245 Wh | 1.8 | 0.77 | $349.99 list; seen at $189.99–249.99 on sale |

Selection criteria:

1. LiFePO4 chemistry.
2. A 12 V DC output (car socket or 5.5 mm barrel), so the hub runs without the inverter.
3. Pass-through charging, so the hub runs on the station every day and a blackout causes no interruption.
4. Solar input.
5. 250–300 Wh is enough for about 1.6–1.8 sunless days at 5 W.

Verify chemistry, DC-port pass-through and warranty on the exact listing before buying.

`VENDOR-CLAIM`, official product pages checked 2026-12-27:

- EcoFlow RIVER 3 lists "<20 ms UPS".
- BLUETTI EB3A lists "24/7 EPS", a car outlet (120 W max) and 200 W solar input.
- **Anker SOLIX C300 DC lists "UPS: No"**, so it fails criterion 3. The AC model C300 lists <10 ms UPS.

The proposal shortlist is the RIVER 3 or EB3A.

Recharging over 41 days:

- **Shared 200 W panel:** January output is about 561 Wh/day (Section [Power budget](#power-budget-calculations)). The hub's 133 Wh/day is 24% of that. Example: give the panel to the camera station for part of a sunny day.
- **Optional dedicated 100 W panel:** 100 W * 3.74 h * 0.75 = 280 Wh/day in January, a 2.1× margin over 133 Wh/day. It does not cover the 12 W worst case (320 Wh/day). Panel siting is constrained by the unroofed-backyard limitation.
- **Main station top-up:** use DC-to-DC from its 12 V output where possible, to avoid inverter losses.

Over 41 days the hub uses 133 * 41 = **5.5 kWh** (5 W case), or 320 * 41 = 13.1 kWh (12 W case). Measure the real watts during the test.

Camera batteries:

- Each holds ≈ 21.6 Wh, and a full recharge costs ~25 Wh from a station.
- Solar trickle charging should cover them if the panels get direct sun. Under a fully shaded eave, plan on one USB-C recharge per camera every few weeks to months (`VENDOR-CLAIM` "about 5 months" at light activity; `UNVERIFIED` at blackout activity levels).

### Spare Intel laptop — optional silent phone-alert layer

`[RESEARCHER PROPOSAL]`: run Home Assistant on the laptop, with the Reolink integration (pointed at the hub's local IP) and the iOS/Android Companion app's Local Push. Phones then get alerts with the internet down.

The benefit is a **silent alert**: a vibration instead of the 110 dB siren, which matters with a newborn. The hub siren remains the survival-critical layer.

The laptop does not need Frigate. Battery cameras behind the hub send their own person events, and continuous video decoding would only cost energy.

Energy (`ASSUMED` 10 W laptop idle with the lid closed, USB-C powered at 0.90):

- 10 * 24 / 0.90 = **267 Wh/day** around the clock.
- 133 Wh/day if run only 12 hours overnight.
- If the laptop charges only via a barrel AC adapter, the station inverter's idle overhead adds more.

Network:

- If the router must stay on, add the earlier router estimate (~267 Wh/day). Hub + laptop + router ≈ 667 Wh/day, the same problem as the earlier E30 + Frigate option.
- Therefore the phone-alert layer is only energy-viable if the laptop and phones can join the **hub's own Wi-Fi** with the router off (`UNVERIFIED`). Otherwise, limit it to overnight hours.

Laptop data on the laptop battery and SSD stays local. No ports should be exposed to the internet.

### Pre-purchase checks and return-window test

`[RESEARCHER PROPOSAL]`. Evidence status of each question:

- **Siren volume:** `VENDOR-CLAIM`, documented. The Reolink article "How to Adjust Notification and Alarm Volume for Reolink Home Hub Devices" says: Reolink app → Home Hub → gear icon → **Sounds** → **Alarm Volume** slider. The hub plays the sound as you adjust it.
- **Camera-to-hub Wi-Fi (AP mode) without a router:**
  - The Home Hub Series FAQ claims it for the series.
  - Reolink's Wi-Fi article shows a camera option **"Sync Home Hub Wi-Fi"** but names only the Home Hub and Home Hub Pro.
  - The Home Hub Mini product page describes an Ethernet connection to the router.
  - For the Mini, this is **`UNVERIFIED`**.

Steps before ordering (Hooman performs these; the researcher does not contact vendors):

1. In the Reolink support chat or by email, ask:
   - (a) "Can Argus 3 Pro cameras join the Home Hub **Mini's** own Wi-Fi ('Sync Home Hub Wi-Fi') so that the system works with the router powered off?"
   - (b) "With no internet, does the Mini's siren still sound on Person detection, and are clips saved?"
   - (c) "Can a phone or laptop join the Mini's Wi-Fi to view live video and playback, and can Home Assistant reach the Mini there?"
   - (d) "What is the Mini's typical power draw in watts, and what are its DC plug size and polarity?"
2. Save the answers in this folder (no serial numbers).
3. Order from a seller whose return window covers the test. Confirm the window at checkout:
   - Walmart: Jan 31 on the listing.
   - Newegg: 30 days per the listing snippet.

Return-window test, one evening plus 24–48 hours, before mounting permanently:

1. Set up with the internet on (first activation needs it). Update the firmware of the hub and both cameras. Confirm both cameras appear under the hub.
2. Volume: set Sounds → Alarm Volume. Test it from the bedroom with doors closed. Pick the lowest level that reliably wakes an adult.
3. Siren rule: set the hub siren to Person only, with the desired schedule.
4. Camera Wi-Fi: in each camera's Wi-Fi settings, look for "Sync Home Hub Wi-Fi".
   - If present, switch both cameras to the hub's Wi-Fi and confirm Current Wi-Fi shows the hub's network.
   - If absent on the Mini, record that. AP mode is then unavailable, and the router must stay powered.
5. **Internet-off test:** unplug the modem or WAN cable and leave the router on. Walk up to each target, by day and at night with the porch light off. Pass requires all of:
   - the siren sounds;
   - a clip is saved on the hub;
   - a phone on the home Wi-Fi can play the clip.
6. **Router-off test** (only if step 4 worked): power off the router and repeat step 5. The phone, and the laptop if testing Home Assistant, join the hub's Wi-Fi.
7. **Power:** run the hub from the candidate station's 12 V output for 24 hours. Record the Wh used (station display or inline meter) and compute average W. Recompute the table above.
8. **Decision:** if step 5 fails, return the kit. If step 6 fails, keep the kit only if the router energy (~267 Wh/day) is acceptable. Otherwise return it.

### Follow-up 2026-12-27 — order, memory card and router fallback

`[USER-STATED 2026-12-27]` Hooman is ordering the two-camera kit. Delivery and setup are not yet confirmed.

**microSD for the hub.**

Reolink requirements (`VENDOR-CLAIM`, "How to Choose microSD Card for Reolink Device"):
- Class 10 or higher.
- Only cards up to 256 GB are officially guaranteed for non-PoE models.
- Format the card in the device.

The hub records events only, not continuously. Assuming 100 clips/day × 30 s × 3 Mbps, that is ≈ 1.1 GB/day. A 256 GB card then holds ≈ 230 days, and overwrite handles the rest.

Endurance-rated cards are expensive in December 2026 (`UNVERIFIED`, aggregators):
- SanDisk High Endurance 256 GB: ~$65–70.
- Samsung PRO Endurance 256 GB: ~$150 (marketplace).

The AGI TF138 256 GB (U3/V30/A2; $38.99 at Newegg, sold by AGI) meets the stated requirements. It is not endurance-rated, but the write load is light.

Mitigations:
- Verify the true capacity with a full write/read test, e.g. `f3write`/`f3read`, before use.
- Format the card in the hub.
- Check playback monthly.
- Keep a spare card when prices allow.

**If the Mini cannot run cameras on its own Wi-Fi (router-off test fails).** The router must stay powered; the modem can stay off.

`[ASSUMED]` The router draws 10 W:
- Router: 10 * 24 / 0.90 = 267 Wh/day.
- Hub + router: ≈ 400 Wh/day.
- A 245–268 Wh camera station lasts only ≈ 0.5 days.

Proposals (measure the router's watts first; many routers take 12 V DC and can skip the inverter):
- (a) Run the router from the main 2,000 Wh station. About 400 Wh/day is ≈ 71% of January's average 200 W solar output.
- (b) Buy a larger dedicated station (~1 kWh).
- (c) Use a low-power travel router (`ASSUMED` 2–4 W) as a blackout-only network, configured with the same SSID and password as the home Wi-Fi so the cameras rejoin it. Move the hub's Ethernet cable to it during a blackout. Camera rejoin and the Home Assistant IP address are `UNVERIFIED` until tested.

## Scope and requirements

`[USER-CONFIRMED, 2026-12-22]`:

- Watch the garage door and the front door plus backyard gate. The two areas are about 10 ft apart, so one well-placed camera may be enough. Maximum two cameras.
- Rental: adhesive or clamp mounts preferred; drilling is possible. Mount location is under a covered eave or porch. Mounts are chosen after the device.
- Must work in a blackout. Power: 200 W solar panel charging a "2000" power station. A dedicated camera power bank has not been bought.
- No subscription. One-time budget $100–250.
- Runtime target: 41 days, matching the stored-water reserve.
- Must-have: motion or person alarms **inside the house with the internet down**, plus motion/person-triggered clips. Everything else is bonus.
- An always-on DIY computer (Raspberry Pi / mini PC) is acceptable.
- Existing hardware: two eufy Indoor Cam E30 (model T8417). The door light is motion-activated, so it will be dark during a blackout.

`[ASSUMED]`: "2000" means about 2,000 Wh of storage, about 85% usable (≈1,700 Wh). If it is actually a 2,000 W output rating, recompute the runtimes below. Home internet and cell data may both fail. The goal is early warning and deterrence, not police-grade evidence.

## Confidence legend

- `VERIFIED`: inspected primary source or independently corroborated reliable sources.
- `VENDOR-CLAIM`: manufacturer or seller specification or price, not independently tested.
- `ASSUMED`: transparent planning assumption awaiting measurement.
- `UNVERIFIED`: plausible but not established enough for a decision.
- `USER-CONFIRMED`: provided directly by Hooman.

## Executive synthesis

1. **The deciding factor is the alert path, not the camera.** With the internet down, phone push notifications from eufy, Reolink and Tapo apps do not arrive.
   - `VERIFIED` for Reolink (official table), eufy (official statement) and Tapo (vendor FAQ).
   - Any in-house alarm therefore has to come from a device in the house: a hub siren or a local server.
2. **Recommended proposal (moderate tier, ≈$185–215): one Reolink Argus 3 Pro with solar panel, one Reolink Home Hub Mini, and microSD cards.**
   - Reolink documents that the Home Hub works without internet, and that cameras can join the hub's own Wi-Fi access point with no router (`VENDOR-CLAIM`, Home Hub Series FAQ).
   - The hub's built-in siren (up to 110 dB on the Mini) sounds when a connected camera detects an event. The siren can be filtered by detection type, such as person, and by schedule (`VENDOR-CLAIM`).
   - The camera runs on its own 6,000 mAh battery. The hub is the only load on the power station.
   - Estimated hub load is about 133 Wh/day (`ASSUMED` 5 W draw). That is about 5.5 kWh over 41 days, roughly 24% of January's average 200 W solar output.
3. **Reusing the E30s outdoors is possible but is the weaker blackout design.**
   - They are indoor-rated (0–40 °C) and have no battery.
   - Alarms without internet require a router plus a Frigate/Home Assistant computer.
   - The whole stack draws about 25 W, roughly 667 Wh/day. That exceeds January's average 200 W solar output and drains the station in about 2.5 days without sun.
   - With 2026 memory-driven Raspberry Pi prices, it also tends to exceed the budget unless Hooman already owns a suitable spare computer.
4. **The siren in the hub and the vendor's no-internet behavior are documented claims, not tested facts for this house.** The [acceptance test](#acceptance-test-and-maintenance) (internet unplugged, day and night walk tests, power metering) is the gate before relying on it.

## Factors to weigh

| # | Factor | Why it matters in a blackout | What to look for |
|---|---|---|---|
| 1 | **Alert path without internet** | Vendor phone pushes need the cloud. An in-house alarm must be generated locally. | Hub with a local siren, or a local server (Home Assistant Local Push). Test with the internet unplugged. |
| 2 | **Energy per day** | Always-on Wi-Fi cameras + router + computer draw continuously. PIR battery cameras sleep until motion. | Wh/day versus a 1,700 Wh usable station and winter solar (see [calculations](#power-budget-calculations)). |
| 3 | **What must stay powered** | A router-dependent design adds 5–15 W. | Prefer designs where the hub is the access point, so the router can stay off. |
| 4 | **Weather and temperature rating** | Indoor cameras are not rated for moisture, dust or eave heat. | IP65 or better; operating range covering San Jose summer heat under the eave. |
| 5 | **Night vision when the porch light is dead** | The motion light runs on grid power. | IR range ≥ distance to targets. A camera spotlight helps color ID. Avoid IR through glass or enclosure windows (reflection). |
| 6 | **Detection quality and false alarms** | A siren for every cat, car or the family dog causes alarm fatigue and wakes the newborn. | On-camera person classification, a person-only siren filter, a night schedule, adjustable sensitivity. |
| 7 | **Local storage and theft** | Footage inside a stolen camera is lost. | Clips copied to a hub kept indoors, plus a microSD card in the camera. |
| 8 | **Setup dependency** | First activation of Reolink cameras needs internet; firmware updates need internet. | Set up, update and test **now**, while the internet works. |
| 9 | **Rental mounting** | No permanent changes. | Light cameras (Argus 3 Pro 330 g, `VENDOR-CLAIM`) suit adhesive or clamp mounts. Check the lease. |
| 10 | **Privacy and vendor trust** | eufy's 2022 local-only claims were contradicted by researchers. Anker then acknowledged web-portal issues and promised audits. | Ability to block a device's internet access and keep working (Reolink HA docs say its integration keeps working when blocked). |
| 11 | **Recording law** | California restricts recording confidential conversations without consent (Penal Code §632). | Consider disabling audio recording. Aim only at your own property. General information, not legal advice. |
| 12 | **Cost model** | No subscription, one-time ≤$250. | Free on-device person detection; no cloud plan needed for clips. |

## What your existing eufy E30 cameras can and cannot do

- **Model:** T8417 = eufy Indoor Cam E30, 4K pan/tilt (`VERIFIED` via FCC ID 2AOKB-T8417 lookup and eufy product page).
- **Power:** 5 V / 2 A USB-C adapter; no battery (`VENDOR-CLAIM`). Actual draw is reported as 1.8–5.6 W by a review summary of unverified method (`UNVERIFIED`).
- **Environment:** indoor-only; 0–40 °C (32–104 °F) recommended; no IP rating (`VENDOR-CLAIM`).
- **Detection and storage:** on-device person, pet, motion, audio and crying detection; microSD up to 128 GB; 2.4 GHz Wi-Fi only (`VENDOR-CLAIM`).
- **RTSP:**
  - eufy's own NAS/RTSP guide says eufy RTSP is forced to H.264 1080p, with event-only or continuous streaming and up to 4 clients (`VERIFIED`, eufy support).
  - The guide does not name the E30. A community firmware project documents stock E30 RTSP as "H.264 only, hidden once HomeKit is paired" (`UNVERIFIED` for your firmware; check the app for an "RTSP/NAS" storage option).
- **Internet down:**
  - Phone pushes do not work (`VERIFIED`, eufy says pushes need internet).
  - microSD recording probably continues (`UNVERIFIED` for E30).
  - App live view over LAN is not established for the stock E30 (`UNVERIFIED`).
- **Apple Home:** supported. HomeKit Secure Video requires iCloud+ and uploads clips to iCloud, so it is not offline or subscription-free. Apple does not guarantee same-LAN motion notifications during an internet outage (`VERIFIED` Apple docs; behavior `UNVERIFIED`).
- **Unofficial custom firmware** (`eufy-e30-enhanced`) adds 4K RTSP, plain MP4 and ONVIF motion events. It rewrites flash and can brick the camera. It is documented for firmware 1.2.2.2 and Apple Silicon Macs only. It is a hobby path, not a preparedness dependency.

**Best use of the E30s:** keep them as indoor cameras, or use them in Option B below if Hooman wants a DIY server and accepts its energy cost.

## Options by service level

Prices are `VENDOR-CLAIM`/retailer listings seen 2026-12-06 to 2026-12-23 and will change. Nothing is purchased.

### Survival minimum — keep E30s indoors; optional battery driveway alarm (~$0–90)

- **What:** no outdoor camera. Optionally add a wireless battery PIR "driveway alarm" sensor at the doors with an indoor receiver/chime.
  - Example: Guardline, up to 500 ft range, weather-resistant sensor (`VENDOR-CLAIM`). Current price and battery life are `UNVERIFIED`.
- **Pros:** no Wi-Fi, router or hub; very low power; cheapest in-house alert.
- **Cons:** no video, no person classification, so false alarms from animals and cars are likely. The receiver probably needs AC or batteries (check).
- **Good as:** a redundant alert layer that keeps working even if the camera system fails.

### Moderate — recommended proposal: Reolink Argus 3 Pro + Home Hub Mini (~$185–215)

| Item | Key specs (`VENDOR-CLAIM`) | Price seen |
|---|---|---|
| Reolink Argus 3 Pro + 3 W solar panel | 5 MP (2880 × 1620) at 15 fps; 105° horizontal FOV; PIR up to 10 m, 100° horizontal; person/vehicle/animal detection; IR 10 m (850 nm) + 2 spotlights; IP65; −10 to 55 °C; 6,000 mAh, "about 5 months" per charge; USB-C charging; microSD ≤ 512 GB; built-in siren | $99.99 (Newegg, 2026-12-06) |
| Reolink Home Hub Mini | Up to 8 cameras; microSD ≤ 1 TB; speaker/siren up to 110 dB; 12 V / 1 A DC input; Ethernet WAN; RTSP/ONVIF listed | $68.94 (Walmart) to $85.99 (Best Buy) |
| 2 × microSD (camera + hub) | High-endurance card recommended | ~$15–30 total (`UNVERIFIED`) |

How it meets the must-haves:

1. **In-house alarm, internet down:**
   - The camera detects a person, and the hub (placed indoors) sounds its siren. The siren is configurable by detection type and schedule (`VENDOR-CLAIM`, Reolink siren article).
   - The hub works offline (`VENDOR-CLAIM`, Home Hub Series FAQ). That the siren specifically fires offline is `UNVERIFIED` until tested.
2. **Clips:** event clips are saved to the hub's microSD and the camera's microSD (`VENDOR-CLAIM`, FAQ: alarm recording continues in the hub; continuous recording is disabled for hub-connected cameras).
3. **Live view during an outage:** a phone joined to the hub's AP (or to the same router) can configure the hub and view it (`VENDOR-CLAIM`). Remote access from outside the house does not work offline.
4. **Power:** the camera battery needs no station energy. The hub runs from the station's 12 V DC output with the inverter off.

Costs and tradeoffs:

- **Budget:** one camera ≈ $185–215. A second Argus 3 Pro (+$99.99) brings the total to ≈ $285–315, which is over budget. Start with one camera, because the two targets are only ~10 ft apart (see [geometry](#coverage-geometry)).
- **Firmware compatibility:** Reolink says some Argus 3 Pro hardware versions need updated firmware for Home Hub, RTSP and ONVIF support. Confirm compatibility at setup.
- **Battery is built-in:** it is not swappable. Recharge by taking the camera to a USB-C charger (~25 Wh per full charge from the station), or let the solar panel trickle-charge if any part of the eave edge gets sun.

Bonus upgrade (later): a Home Assistant server with the Reolink integration can send **Local Push** alerts to iPhones over the LAN without the internet.

- Home Assistant documents that its Reolink integration keeps working when Reolink devices are blocked from the internet. Battery cameras connect to it through the Home Hub.
- Local Push on iOS requires being on a configured home SSID through the internal URL.
- This adds a server's ~5–8 W and probably the router, so it is a comfort feature rather than survival-critical.

### Higher comfort / DIY — reuse E30s with a local Frigate + Home Assistant server (~$0–300+)

- **Path:**
  - E30 RTSP (H.264 1080p) feeds Frigate, whose detector does person detection.
  - Frigate sends events over MQTT to Home Assistant.
  - Home Assistant sends iOS/Android Local Push and drives a local siren or speaker.
  - Each component is `VERIFIED` in Frigate/HA docs. The end-to-end chain on E30 is `UNVERIFIED`.
- **Hardware:**
  - **Raspberry Pi 5:** the 4 GB board is ~$110 after the 2026 memory-driven price increases (third-party price table; Raspberry Pi news confirms the increases). Add an AI accelerator (Hailo, price `UNVERIFIED`), PSU and storage.
  - **Pi 5 decode limit:** Frigate documents hardware video decoding only for Pi 3/4, so a Pi 5 decodes the H.264 streams in software. That is more CPU and more watts.
  - **Intel N100 mini PC:** Frigate's favorite server. Decodes in hardware and runs OpenVINO detection, but draws ~12–14 W idle and costs ~€409 in a December 2026 listing.
  - **Cheapest path:** an Intel computer Hooman already owns (6th-gen or newer with an iGPU); a laptop also has a built-in battery.
- **Outdoor use of E30:** needs a covered spot, shade from afternoon sun (rated only to 40 °C) and an enclosure with an IR-transparent window, or IR reflections ruin night images. The enclosure must be chosen after physical measurement.
- **Pros:** reuses owned cameras; continuous recording possible; best detection quality; phone alerts with no internet.
- **Cons:**
  - 41-day solar energy is not sustainable in winter (below).
  - Most failure points: router, server, two always-on cameras, Wi-Fi streaming. Frigate also warns that Wi-Fi cameras have less reliable streams.
  - Indoor-rated cameras; setup effort.

### Other no-subscription battery cameras considered

| Camera | Price seen | Offline LAN view | Offline in-house alarm | Notes |
|---|---:|---|---|---|
| Tapo C425 V2 / C460 + H200 hub | $64.99–84.99 + $39.99 | Yes (`VENDOR-CLAIM`) | Doubtful: TP-Link says camera-based hub triggers need cloud (`VENDOR-CLAIM`, community post) | Cheapest; test before relying |
| eufy SoloCam S220 | $99.99 list | Not established | No (pushes need cloud) | IP67, 8 GB built-in, no RTSP |
| eufy SoloCam E30 (outdoor) | $149.99 list | Not established | No | Over per-camera budget |
| Wyze Battery Cam Pro | $79.99 | Not established | No | Person alerts need Cam Plus subscription |
| Blink / Ring | — | No | No | Smart alerts and clips mostly need plans |

## Power budget calculations

Inputs:

- **Station:** usable energy `2,000 Wh × 0.85 = 1,700 Wh` (`ASSUMED`).
- **DC-output efficiency:** 0.90 (`ASSUMED`). Never run small loads through the AC inverter, whose standby alone can be 10–25 W (`UNVERIFIED` third-party guide).
- **Solar, 200 W panel:** NREL PVWatts average peak-sun-hours for San Jose, south-facing at 37° tilt: Jan 3.74, Dec 3.95, Jun 6.85 (`VERIFIED` model output). With an illustrative 25% panel/charging loss:
  - January `200 × 3.74 × 0.75 = 561 Wh/day`
  - December `593 Wh/day`
  - June `1,028 Wh/day`
- **Cloudy weeks give far less.** Monthly averages are not guarantees.

Option A — Argus 3 Pro + Home Hub Mini (`ASSUMED` hub draw 5 W typical; 12 W is the adapter maximum):

- **Hub:** `5 W × 24 h ÷ 0.90 = 133 Wh/day` → `133 × 41 = 5,467 Wh` over 41 days. Worst case at 12 W: `320 Wh/day` → `13.1 kWh`.
- **Station alone, no sun:** `1,700 ÷ 133 = 12.8 days` (typical) or `1,700 ÷ 320 = 5.3 days` (worst case).
- **With solar:** the hub uses `133 ÷ 561 = 24%` of January's average solar (typical) or `57%` (worst case). The rest remains for phones, lights and other loads.
- **Camera battery:** `6,000 mAh × 3.6 V (ASSUMED nominal) = 21.6 Wh`.
  - Reolink's "about 5 months" implies `21.6 ÷ 150 ≈ 0.14 Wh/day`.
  - Lasting 41 days without recharge allows `21.6 ÷ 41 = 0.53 Wh/day`, about 3.7 × the vendor's implied activity.
  - Heavy traffic or nightly spotlight use could need a mid-period recharge of `21.6 ÷ 0.85 ≈ 25 Wh` from the station.
- **Router (optional, only if not using hub AP mode):** add `10 W × 24 ÷ 0.90 = 267 Wh/day` (`ASSUMED` 10 W; typical routers are 5–15 W).

Option B — two E30s + router + Pi 5 with accelerator (`ASSUMED` 4 W per camera, 10 W router, 7 W server):

- **Total:** `(2 × 4 + 10 + 7) W = 25 W` → `25 × 24 ÷ 0.90 = 667 Wh/day` → `27.3 kWh` over 41 days.
- **Station alone, no sun:** `1,700 ÷ 667 = 2.5 days`.
- **Average January deficit:** `667 − 561 = 106 Wh/day` even before any other household load.
- **Night-only operation (12 h):** `333 Wh/day`, which is feasible but leaves daytime unmonitored.

Conclusion: in winter, Option A can sustain 41 days with a wide energy margin. Option B can only do it with duty-cycling or more solar.

## Coverage geometry

Argus 3 Pro horizontal FOV 105°. Coverage width at distance `d` is `2 × d × tan(52.5°) = 2.606 × d`.

- **Minimum distance:** covering the garage door and front door/gate (≈10 ft apart, `USER-CONFIRMED`) plus ~5 ft margin on each side (≈20 ft wide) needs `d ≥ 20 ÷ 2.606 = 7.7 ft` straight-on (`ASSUMED` layout).
- **At d = 12 ft:**
  - Width is `31.3 ft`.
  - Pixel density is `2,880 ÷ 31.3 ≈ 92 px/ft`.
  - An adult face (~0.5 ft wide) spans about 46 px: enough to recognize a person, marginal for identification.
- **At d = 20 ft:** about 55 px/ft.
- **Detection limits:** PIR detects to about 33 ft within 100° horizontal (`VENDOR-CLAIM`). Keep both doors inside that cone, and avoid pointing it at the street, where passing cars and heat cause false triggers.

If the eave layout forces the two doors onto opposite sides of a corner, a second camera becomes necessary. Measure before buying.

## Failure modes

| Failure | Effect | Mitigation |
|---|---|---|
| Hub loses power (station off, cable unplugged, low-voltage cutoff) | No alarm, no hub clips | Dedicated 12 V DC cable; check daily; station low-battery alarm; optional driveway alarm as an independent layer |
| Hub Mini lacks AP mode or AP range is too short for the eave | Router must stay on (+267 Wh/day) | Verify AP mode and signal strength at the mount during setup |
| Camera battery depleted | No detection | Check % weekly; recharge at ≤ 30%; solar panel if the eave edge gets sun |
| False alarms (cats, dog, cars, headlights, heat) | Alarm fatigue; newborn woken | Person-only siren filter; night schedule; sensitivity and zones; quieter ringtone if available (`UNVERIFIED`) |
| Missed person at night or at range | Late warning | IR test at night with the porch light off; keep targets ≤ 33 ft |
| Firmware changes after setup | Hub/camera behavior differs | Update now while online; repeat the acceptance test after each update |
| Camera stolen or knocked down by earthquake | Lost view | Hub keeps clips; secure mount with safety tether; keep the hub indoors |
| Heat, ash, rain on lens | Degraded image | Mount under the eave out of direct afternoon sun; wipe the lens after smoke events |
| Cloudy multi-day winter weather | Solar shortfall | Prioritize hub load; ~12.8-day station-only reserve at the 5 W assumption |
| SD card failure | Lost clips | High-endurance cards; check playback monthly |

## Acceptance test and maintenance

Do this before counting the system as blackout capability:

1. **Set up while online:** activate the camera, create a local admin password, update camera and hub firmware, insert and format microSD cards.
2. **Connect for blackout mode:** join the camera to the **hub's AP** if supported, so the router is not needed. Otherwise use the router and include it in the power budget.
3. **Configure the siren:** enable the Home Hub siren, set Detection Type = person, set the schedule (e.g., 21:00–07:00), choose the ringtone, and place the hub where adults will hear it.
4. **Meter the power:** run the hub from the power station's **12 V DC output** (inverter off) through an inline meter for 24 h. Record the real W and Wh/day and replace the 5 W assumption.
5. **Simulate the outage:** unplug the internet (WAN) for at least 24 h. If using hub AP mode, also switch the router off.
6. **Walk tests:**
   - Day and night (porch light off) at each door.
   - Confirm the siren sounds, a clip is saved to the hub and phone live view works on the hub AP.
   - Walk the dog past the camera to check for false alarms.
7. **Battery check:** record camera battery % daily for one week and project the days to 30%.
8. **Record the results** in this file as `USER-CONFIRMED` or `VERIFIED` local tests.

Maintenance: check camera battery weekly during a blackout and monthly otherwise; test the siren and clip playback monthly; repeat the outage test after firmware updates and every 6 months; replace microSD cards per manufacturer endurance or on errors.

## Rejected or weaker paths

- **E30 indoors behind a window:** IR reflects off the glass, and a blackout removes the porch light. Daytime view only. Rejected as the primary night solution.
- **Relying on any vendor phone push:** fails when the internet is down (`VERIFIED` for Reolink, eufy and Tapo).
- **HomeKit Secure Video:** needs iCloud+ and uploads to iCloud. Not offline and not subscription-free.
- **ntfy on iPhone with no internet:** instant iOS delivery relies on an upstream relay through APNs; not dependable offline.
- **Frigate's built-in browser push:** needs the vendor's internet push service.

## Open questions

1. Is the power station's "2000" figure 2,000 Wh of capacity? Model? Does it have a 12 V DC port (car socket or 5.5 mm barrel)?
2. Does the lease permit adhesive or clamp mounts at the eave?
3. Can one eave position see both doors within about 8–20 ft (the straight-on 105° view)? Photos or a sketch would settle one camera versus two.
4. Does the Home Hub Mini specifically support the camera-to-hub AP mode documented for the "Home Hub series"? Can its siren volume be lowered? Ask the seller or check the manual before buying.
5. Does Hooman own a spare Intel computer that would make Option B nearly free?

## Sources

All retrieved 2026-12-22 to 2026-12-23 unless noted.

eufy:

- eufy Indoor Cam E30 product page: https://www.eufy.com/products/t8417121
- FCC ID 2AOKB-T8417 lookup: https://www.fccidlookup.com/fccid-e/2AOKB-T8417
- eufy NAS/RTSP configuration guide: https://service.eufy.com/article-description/Device-NAS-RTSP-Configuration-Guide
- eufy on cameras without internet: https://www.eufy.com/au/story/security-camera/security-cameras-without-wifi
- E30 microSD specification: https://service.eufy.com/article-description/Indoor-Cam-E30-Compatible-MicroSD-Card-Specifications
- E30 manual (temperature): https://manuals.plus/m/924595653473763e4ff277ce2171e9347a1f230134f00c896b59915807e0c607
- E30 power review summary (unverified method): https://manualsee.com/video/eufy-indoor-cam-e30-review_9774
- eufy-e30-enhanced (unofficial firmware; stock behavior table): https://github.com/jameshmcvay/eufy-e30-enhanced
- eufy SoloCam S220: https://www.eufy.com/products/e8171122
- eufy SoloCam E30: https://www.eufy.com/products/t8171121
- Anker 2023 eufy security response: https://www.theverge.com/23573362/anker-eufy-security-camera-answers-encryption
- eufy security coverage: https://www.macrumors.com/2023/01/31/anker-eufy-camera-security/

Reolink:

- Battery cameras without internet: https://support.reolink.com/articles/360006943713-Whether-Reolink-Battery-powered-Cameras-Can-Work-without-WiFi-or-Internet-Connection/
- Home Hub Series FAQ: https://support.reolink.com/articles/33952740443161-Reolink-Home-Hub-Series-FAQ/
- Home Hub siren alarm: https://support.reolink.com/articles/31648203172249-Introduction-to-the-Reolink-Siren-Alarm-of-Home-Hub-Series/
- Adding cameras to Home Hub: https://support.reolink.com/articles/30121826721817-How-to-Add-Reolink-Camera-to-Home-Hub-Series/
- Home Hub product page: https://reolink.com/us/product/reolink-home-hub/
- Home Hub Mini specifications: https://business.reolink.com/ee/product/home-hub-mini/
- Home Hub Mini support: https://support.reolink.com/c/home-hub-mini/
- Argus 3 Pro specifications: https://business.reolink.com/US/product/argus-3-pro/
- RTSP/ONVIF support list: https://support.reolink.com/articles/900000617826-Which-Reolink-Products-Support-CGI-RTSP-ONVIF/
- Home Hub compatibility: https://support.reolink.com/articles/32379509281561-Reolink-Home-Hub-Compatibility/

Prices:

- Home Hub Mini, Walmart: https://www.walmart.com/ip/Reolink-Home-Hub-Mini-Security-System-Wi-Fi-Centralized-Management-Supports-up-to-8-Cameras-1TB-Local-Storage-MicroSD-not-Included/20087201301
- Home Hub Mini, Best Buy: https://www.bestbuy.com/product/reolink-home-hub-mini-wireless-security-center-centralized-management-local-storage-no-fees-support-battery-wifi-cam-white/CZWLJYT9X9
- Argus 3 Pro price aggregator: https://en.smarterashop.com/US/g/reolink-argus-3-pro
- Reolink Argus prices, Newegg: https://www.newegg.com/p/pl?d=Reolink+Argus+solar

Tapo:

- Tapo without internet FAQ: https://www.tp-link.com/nordic/support/faq/2742/
- Tapo H200: https://www.tp-link.com/us/home-networking/cloud-camera/tapo-h200/
- Tapo hub local smart actions (camera triggers need cloud): https://community.tp-link.com/us/smart-home/stories/detail/502154
- Tapo C425 V2: https://www.tp-link.com/us/home-networking/cloud-camera/tapo-c425/v2/
- Tapo C460: https://www.tp-link.com/us/home-networking/cloud-camera/tapo-c460/

Wyze, Blink and Ring:

- Wyze Battery Cam Pro microSD: https://support.wyze.com/hc/en-us/articles/19688961353371-Using-MicroSD-Cards-with-Wyze-Battery-Cam-Pro
- Wyze Battery Cam Pro specifications: https://support.wyze.com/hc/en-us/articles/17496828536987-Wyze-Battery-Cam-Pro-Tech-Specs
- Blink subscription features: https://support.blinkforhome.com/en_US/plans/subscription-plan-features
- Ring plans: https://ring.com/plans

Local server stack:

- Frigate hardware: https://docs.frigate.video/frigate/hardware/
- Frigate hardware video decoding: https://docs.frigate.video/configuration/hardware_acceleration_video/
- Frigate notifications: https://docs.frigate.video/configuration/notifications/
- Frigate Home Assistant integration: https://docs.frigate.video/integrations/home-assistant/
- Home Assistant Local Push: https://companion.home-assistant.io/docs/notifications/notification-local/
- Home Assistant Reolink integration: https://www.home-assistant.io/integrations/reolink
- ntfy iOS instant notifications: https://docs.ntfy.sh/config/#ios-instant-notifications
- Apple HomeKit Secure Video: https://support.apple.com/en-is/guide/iphone/iph7bc5df9d9/ios
- Apple home hub: https://support.apple.com/en-us/105042

Hardware prices and power:

- Raspberry Pi memory-driven price rises: https://www.raspberrypi.com/news/more-memory-driven-price-rises/
- Raspberry Pi further price rises: https://www.raspberrypi.com/news/a-new-3gb-raspberry-pi-4-for-83-75-and-more-memory-driven-price-increases/
- Raspberry Pi cost table (third-party): https://selfhostinghq.com/getting-started/raspberry-pi-cost/
- Raspberry Pi 5 power (third-party): https://www.poepi.net/blog/raspberry-pi-5-power-consumption
- N100 mini-PC power (third-party): https://minilabhq.com/posts/n100-mini-pc-power-consumption/
- Beelink EQ13 price: https://www.testbericht.de/produkte/beelink-eq13-n10016gb500gb
- Router power (third-party): https://homebackupplan.com/watts/wifi-router/
- Inverter idle draw (third-party): https://www.powerdecklab.com/guides/inverter-idle-draw-and-usable-capacity-loss/

Solar and law:

- NREL PVWatts v8 (San Jose, 200 W, 37° tilt, south): https://developer.nlr.gov/api/pvwatts/v8.json?api_key=DEMO_KEY&lat=37.3382&lon=-121.8863&system_capacity=0.2&azimuth=180&tilt=37&array_type=0&module_type=0&losses=14
- California Penal Code §632: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=632

Driveway alarm:

- Guardline listing (vendor/retailer claim): https://business.walmart.com/ip/Guardline-500-Foot-Range-Wireless-Driveway-Alarm-Outdoor-and-Weather-Resistant-Motion-Sensor-Detector-1-Receiver-1-Sensor/186716960

Added 2026-12-27 (two-camera revision; retrieved 2026-12-27):

- Reolink two-camera kit, Walmart ($219.99; holiday returns until Jan 31): https://www.walmart.com/ip/Reolink-Argus-3-Pro-WiFi-Solar-Security-Camera-System-2-Pack-Smart-Detection-Home-Hub-Mini/20412513580
- Reolink two-camera kit, Newegg ($186.99 in search snippet; 30-day returns): https://www.newegg.com/argus-3-pro-reolink-solar-panel/p/2P0-0059-001G9
- Reolink Home Hub alarm and notification volume: https://support.reolink.com/articles/33911877070361-How-to-Adjust-Notification-and-Alarm-Volume-for-Reolink-Home-Hub-Devices/
- Reolink camera Wi-Fi change, including "Sync Home Hub Wi-Fi" (names Home Hub and Home Hub Pro only): https://support.reolink.com/gb/articles/360003610813-How-to-Change-Wi-Fi-for-Reolink-Wi-Fi-Cameras/
- Home Hub Mini product page (router Ethernet setup): https://reolink.com/ee/product/home-hub-mini/
- Reolink and Home Assistant local events through a hub (third-party guide, `UNVERIFIED`): https://electronicenzo.com/guides/reolink-cameras-home-assistant/
- EcoFlow RIVER 3 price snapshot (aggregator): https://www.askwhys.com/ecoflow-river-3-us-price/
- Anker SOLIX C300 DC price history (aggregator): https://comparepowerstations.com/product/anker/c300-dc/
- BLUETTI EB3A listing (third-party eBay seller): https://www.ebay.com/itm/127937402436
- EcoFlow RIVER 3 official page: https://us.ecoflow.com/products/river-3-portable-power-station
- BLUETTI EB3A official page: https://www.bluettipower.com/products/bluetti-eb3a-portable-power-station
- Anker SOLIX C300 DC official page (UPS: No): https://www.ankersolix.com/products/c300-dc
- Reolink microSD selection (Class 10+, 256 GB guaranteed for non-PoE): https://support.reolink.com/articles/360005143453-How-to-Choose-microSD-Card-for-Reolink-Device/
- SanDisk High Endurance 256 GB price history (aggregator): https://procardprices.com/products/sandisk-high-endurance-microsdxc-256gb
