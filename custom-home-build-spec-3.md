# Custom Home — Master Build & Design Specification (v3, BIM-ready)

*Revised June 2026. Merges the Build Specification and the Design Elements doc into a single, build-ready brief structured for an AI agent generating BIM assets (Revit/IFC/ArchiCAD) and for architect/builder review. Nothing final until confirmed in writing.*

---

## 0. How to use this document (for the modeling agent)

1. **Precedence of inputs:** (1) governing code — California Residential/Building Code, Title 24 Part 6, CALGreen, Palo Alto Municipal Code + reach codes; (2) confirmed requirements in §§1–17; (3) the Assumptions & Decisions Register in §1B; (4) sensible architectural defaults. Where a requirement conflicts with code, code wins and you flag it.
2. **Confirmed vs. assumed:** items marked **[CONFIRMED]** come from the owner. Items marked **▶ ASSUMED (confirm)** are reasonable defaults I set so the model is buildable — surface them for owner sign-off; do not treat them as final.
3. **Priority tags:** **(M)** Must-have / non-negotiable, **(S)** Should-have, **(C)** Could-have / nice-to-have. When trade-offs are forced (budget, FAR, structure), preserve (M) first.
4. **Dimensions are design intent.** Target areas and heights are starting geometry to be refined with the architect, structural/geotechnical engineer, and Title 24 consultant. Model them as parametric where possible.
5. **Glossary** (§1C) defines canonical room/object names — use these exact names for BIM object naming.

---

## 1. Project Summary

### 1A. Design north star
Traditional architecture with a **garden-estate feeling** — classic, warm, and layered, not a modern box. Honey-toned woods, divided-light windows, shingle-and-brick exterior, and seamless indoor-outdoor entertaining. A genuinely healthy home (Building Biology–informed) that is also resilient (solar + storage, hardened safe room, clean water, all-electric).

### 1B. Assumptions & Decisions Register

**Owner-confirmed (from review):**
- **[CONFIRMED] Location:** Palo Alto, CA area. Governs climate (CA Climate Zone 4 / IECC 3C), seismic, code, and water source.
- **[CONFIRMED] Lowest level:** comfortable, fully finished basement **plus one hardened safe room**.
- **[CONFIRMED] Safe-room scope:** a **week-capable hardened shelter** (not a panic room, not a full CBRN/blast bunker) supporting **3 people + 2 cats for ~7 days** of shelter-in-place — earthquake aftermath, extended grid-down, civil unrest, and airborne/smoke events. Talked down from the original "entire basement = fallout shelter"; being subterranean already provides most of the shielding, so the upgrade is **life support (air/water/sanitation/power), not more concrete**. **Not** for wildfire (evacuate, don't shelter underground).
- **[CONFIRMED] Garage:** **detached** structure.
- **[CONFIRMED] Bedrooms:** **4 total** — one primary suite + three additional bedrooms.

**Defaults I set so the model is buildable — please confirm or override:**
- ▶ **ASSUMED (confirm)** Conditioned GFA target ≈ **4,500 SF**, within the 4,000–5,000 envelope, **excluding** the detached garage and open-to-below volumes. Reconcile to Palo Alto FAR/lot-coverage limits.
- ▶ **ASSUMED (confirm)** Stories: **2 above grade (Main + Upper) + 1 basement.** This fits Palo Alto R-1's typical 2-story / ~30 ft height limit; the basement is excluded from FAR if it qualifies.
- ▶ **ASSUMED (confirm)** **Primary suite on the Upper level** with the other three bedrooms; Main-level Office #1 is designed to **convert to a main-floor bedroom** for aging-in-place.
- ▶ **ASSUMED (confirm)** **The Wick (flip-down TV lift) → Primary bedroom** (single unit). Media room uses a fixed projector/screen or wall display instead.
- ▶ **ASSUMED (confirm)** Whole-house **heating/cooling = all-electric variable-speed heat pumps**, zoned; **heat-pump water heater(s)** also feed the bathroom hydronic radiant loops.
- ▶ **ASSUMED (confirm)** **Water source = municipal** (SFPUC). Soft, high-quality supply → **no water softener** specified. (If any portion is well-fed, revisit pre-treatment.)
- ▶ **ASSUMED (confirm)** **Range = induction** (consistent with all-electric); large vented hood + makeup air retained.
- ▶ **ASSUMED (confirm)** Outdoor fireplace built as masonry but **gas or electric**, not wood-burning (BAAQMD/Palo Alto prohibit new wood-burning fireplaces; verify gas vs. electric against Palo Alto's all-electric reach code).
- ▶ **ASSUMED (confirm)** **Breakfast nook = bay-window banquette** (interior), *not* a separate conditioned sunroom (simpler envelope/HVAC).
- ▶ **ASSUMED (confirm)** **One** vaulted covered outdoor **loggia** (not two structures), anchored by the outdoor fireplace.
- ▶ **ASSUMED (confirm)** Cedar shingle siding is **stained semi-transparent to hold a warm honey tone** (matching the north star) rather than left to weather gray; subject to wildfire-material rules (§3).
- ▶ **ASSUMED (confirm)** Exterior porch/loggia/pergola beams **painted white**; interior vaulted beams left **honey-toned white oak** (per north star, not painted).
- ▶ **ASSUMED (confirm)** A small **residential elevator** serves all three levels (with a code stair as primary egress); if value-engineered out, a **framed elevator shaft / stacked closets** remains as provision.

### 1C. Glossary / canonical names
- **Primary suite** = the owners' main bedroom suite (formerly "master").
- **Media room** = home theater = television room (one room).
- **Loggia** = the vaulted covered outdoor living room.
- **The Wick** = the single retractable/flip-down ceiling TV lift.
- **Basement / Lower level** = the subterranean level.
- **Safe room** = the hardened security room within the basement.
- **Mechanical room** = isolated MEP/water-treatment room.

---

## 2. Massing, Levels & Area Strategy

| Level | Role | Floor-to-floor (target) | Clear ceiling (target) | Conditioned area (target) | Daylight strategy |
|---|---|---|---|---|---|
| Basement | Finished living floor + MEP + safe room | 9'-6" | 9'-0" | ~1,450 SF | Walkout and/or oversized light wells on the garden/downhill side |
| Main | Public/entertaining + Office #1 | 11'-0" (entry open to ~20') | 10'-0" | ~1,750 SF | Large divided-light windows + French doors to loggia; two-story foyer |
| Upper | Sleeping + Office #2 + laundry | 10'-0" | 9'-0" | ~1,500 SF | Two exposures per bedroom; vaulted moments |
| **Total** | | | | **~4,700 SF** | |

- **Building height & form (M):** pitched roof (traditional, shingle-style). Verify total height against Palo Alto R-1 (~30 ft) and the **daylight-plane** envelope. Orient main south/west-facing roof planes for the conventional solar array (§11).
- **SF accounting (M):** the 4,000–5,000 target = conditioned floor area, **excluding** the detached garage and any open-to-below/vaulted volume. Reconcile above-grade area (Main + Upper ≈ 3,250 SF) to Palo Alto **FAR + lot coverage**; basement excluded from FAR where it qualifies.
- **Orientation (S):** ▶ ASSUMED — primary living spaces, great room, and loggia face the **backyard/garden** for sun, vegetable-garden access, and indoor-outdoor flow.

---

## 3. Site, Location & Regulatory (Palo Alto, CA)

**Site criteria (from original brief) (M/S):**
- Lot with mature trees; spacious backyard; backyard with sun for a vegetable garden; walkable neighborhood; coffee shops within ~1 mile.

**California / Palo Alto specifics the model must respect (M):**
- **Codes:** current CRC/CBC, **Title 24 Part 6** (energy), **CALGreen**, Palo Alto Municipal Code + **all-electric reach code**. State the adopted code year in the model metadata.
- **Seismic (high):** high Seismic Design Category. Requires a licensed structural engineer; engineered foundation; **anchored** stone/brick veneer; seismic bracing of the masonry fireplace/chimney, water heaters, Powerwall, and heavy MEP; flexible connectors at utilities. Heavy stone/cast-iron elements must be detailed for seismic loads.
- **Geotechnical (M):** Bay Area expansive clay soils are common — require a geotech report. **Basement waterproofing, perimeter drainage, and a high-water-table check are critical** (dovetails with the mold-resistant detailing in §9).
- **Zoning R-1 (verify, M):** height/stories, **FAR**, lot coverage, **daylight plane**, and setbacks. The basement + 2-above-grade scheme is chosen to fit these.
- **Solar mandate (M):** Title 24 already requires PV on new homes — satisfied by §11.
- **Fire sprinklers (M):** **CRC R313 requires an automatic residential fire sprinkler system (NFPA 13D).** This is a **separate, non-potable** system; PEX/CPVC sprinkler piping is permitted and does **not** violate the potable-pipe exclusions in §14 — state this explicitly in contractor docs (parallels the hydronic-radiant clarification).
- **Wildfire / WUI (verify, M):** if the parcel falls in a WUI / Fire Hazard Severity Zone (foothill sites do), **CBC Chapter 7A ignition-resistant construction** applies — which affects the cedar-shingle siding (use fire-retardant-treated cedar or fiber-cement shingle), ember-resistant vents, Class A roof, multi-pane/tempered glazing, and noncombustible eaves/decking. **Flag and confirm the site's FHSZ status.**
- **Fireplaces (M):** BAAQMD + Palo Alto prohibit **new wood-burning** fireplaces → indoor and outdoor fireplaces are **gas or electric** (verify gas vs. electric under the all-electric reach code). Build the look in masonry/brick; change the fuel.
- **Water & landscape (S):** stormwater/C.3 management; **MWELO** landscape water budget; drought-tolerant planting; consider **rainwater capture / greywater** to irrigate the vegetable garden.
- **Radon (S):** Santa Clara County radon is generally low, but install a **passive sub-slab depressurization system (fan-ready)** under the basement slab as cheap insurance; target < 2.0 pCi/L.

---

## 4. Room & Space Program

Canonical names per §1C. Areas/ceilings are design-intent targets. **DL** = daylight requirement.

### Basement (Lower level) — fully finished living floor
| Room | Qty | Target SF | Clear ht | DL | Adjacency / notes |
|---|---|---|---|---|---|
| Media room / home theater | 1 | 350 | 9'-0" | Low (dark) | Acoustically isolated (STC ≥ 60); fixed projector + screen or wall display; tiered seating optional (C) |
| Gym / workout | 1 | 320 | 9'-0" | **High (M)** | Place on the **walkout/light-well face** to satisfy "copious natural light"; rubber-over-hydronic floor; mirror wall |
| Safe room / shelter suite | 1 | 180 | 9'-0" | None | **Week-capable hardened shelter** for 3 + 2 cats: reinforced-concrete box (interior/most-buried corner), forced-entry/ballistic door, NBC air filtration + overpressure, bunks (3–4 berths), small **plumbed WC alcove**, stored water + supplies, cat area/litter. Dual-use as wine/storage/den in normal times. Full spec §16 |
| Mechanical room | 1 | 280 | 9'-6" | None | Isolated + acoustically treated; houses water-treatment train, HRV/ERV, HPWH(s) + buffer tank, radiant manifolds, electrical subpanel, network rack (§§9–14) |
| Full bath | 1 | 70 | 9'-0" | Opt | Serves gym/media/guests; curbless shower |
| Storage + circulation/stairs/elevator | — | ~250 | — | — | Wine storage (C) folded into the shelter suite's dual-use day-to-day function |

### Main level — public & entertaining
| Room | Qty | Target SF | Clear ht | DL | Adjacency / notes |
|---|---|---|---|---|---|
| Foyer / two-story entry | 1 | 120 | open ~20' | High | Spiral feature stair + adjacent code stair; sightline to great room |
| Great room / living | 1 | 420 | vaulted | High | French doors to **loggia**; honey-toned vaulted beams; fireplace (gas/electric) |
| Kitchen | 1 | 260 | 10'-0" | High | Open to dining + breakfast nook; island; see §12 |
| Walk-in pantry | 1 | 70 | 10'-0" | Opt | Off kitchen; formaldehyde-free cabinetry; counter + storage |
| Dining area | 1 | 200 | 10'-0" | High | Open to kitchen/great room (semi-formal); seats 8–10 |
| Breakfast nook | 1 | 90 | 10'-0" | High | **Garden-facing bay-window banquette** |
| Office #1 | 1 | 150 | 10'-0" | High | Quiet/acoustic separation; **convertible to main-floor bedroom** (aging-in-place); near powder room |
| Powder room | 1 | 25 | 10'-0" | Opt | Guest half-bath |
| Mudroom / drop zone | 1 | 90 | 10'-0" | Opt | **Healthy-home buffer** at the breezeway/garage approach; shoe storage, bench, cubbies |
| Circulation / stairs / elevator | — | ~325 | — | — | |

### Upper level — private & work
| Room | Qty | Target SF | Clear ht | DL | Adjacency / notes |
|---|---|---|---|---|---|
| Primary bedroom | 1 | 300 | 9'-0"+ | **High, 2 exposures** | **The Wick** flip-down TV; quiet zone away from mechanical |
| Primary ensuite | 1 | 140 | 9'-0" | High | Double vanity, soaking tub, curbless rain shower, heated stone floor |
| Primary walk-in closet | 1 | 120 | 9'-0" | Opt | |
| Bedroom 2 | 1 | 180 | 9'-0" | High | Ensuite full bath (60 SF) |
| Bedroom 3 | 1 | 170 | 9'-0" | High | Shares jack-and-jill bath with Bedroom 4 |
| Bedroom 4 / flex | 1 | 160 | 9'-0" | High | Shares jack-and-jill bath with Bedroom 3 |
| Jack-and-jill bath | 1 | 90 | 9'-0" | Opt | Serves bedrooms 3 & 4; double vanity |
| Office #2 | 1 | 130 | 9'-0" | High | Near bedrooms; can be a loft/study |
| Laundry room | 1 | 80 | 9'-0" | Opt | Near bedrooms (where laundry is generated); sink + folding counter |
| Linen / circulation / stairs / elevator | — | ~250 | — | — | |

**Bathroom tally:** 4 full (primary ensuite, bedroom-2 ensuite, upper jack-and-jill, basement) + 1 half (main powder) = **4.5 baths**. Counts adjustable.

---

## 5. Circulation, Stairs & Egress

- **Primary stair (M):** a **code-compliant straight/U stair** connects all three levels and serves as the required means of egress (the spiral stair cannot legally be the sole egress stair across whole floors).
- **Spiral staircase (S):** retained as a **feature/accent** (e.g., foyer or to a loft), not the primary egress. Specify diameter and confirm code compliance for its served area.
- **Elevator (S):** small residential elevator serving all 3 levels (▶ ASSUMED). Minimum fallback: **framed shaft / stacked closets** as future provision (M).
- **Egress (M):** every sleeping room and the finished basement require code-compliant egress. Basement gym/media/safe-room layout must preserve a compliant egress path; provide egress windows/wells or walkout as needed.

---

## 6. Architecture & Exterior (Style + Cladding)

- **Style (M):** traditional, shingle-and-brick, garden-estate — *not* modern.
- **Cladding (M):** **cedar shingle / shingle-style siding**, semi-transparent warm stain (▶ ASSUMED), with **reclaimed / old-look brick** accents — avoid overly perfect new brick. Subject to WUI material rules (§3): use fire-retardant-treated cedar or fiber-cement shingle if in a FHSZ.
- **Trim & details (M):** **white-painted** exterior beams, columns, pergolas, and trim; **divided-light windows and French doors** (tall); **lantern-style exterior lighting**.
- **Roof (M):** pitched, Class A; south/west planes sized and unshaded for the PV array (§11).
- **Outdoor living (M/S):** one **vaulted covered loggia** off the great room via French doors; **masonry outdoor fireplace (gas/electric)** as its anchor; **bluestone/limestone** patio paving; layered indoor-outdoor entertaining zones; pergola moments.

---

## 7. Interior Architecture & Millwork

- **Millwork (M):** warm **custom millwork and picture-frame wall paneling**; **honey-toned white oak** — not gray-washed or modern.
- **Trim (M):** thick baseboards, substantial casings, layered trim; **crown molding**; picture-frame **wainscoting**.
- **Interior moments (S):** garden-facing breakfast nook (bay-window banquette); built-in banquette/bench seating; honey-toned vaulted ceiling beams in the great room/entry.
- **Hardware (S):** **brass, bronze, or blackened-bronze**; lantern sconces + pendant lighting.

---

## 8. Windows, Doors & Treatments

- **Windows/doors (M):** tall **divided-light** windows and **French doors**; performance per §17 (low-E, laminated for security/acoustics/UV, Title 24 U-factor/SHGC).
- **Bedrooms (M):** recessed **motorized three-layer Lutron** system — sheer + light-filtering + **blackout** (https://www.lutron.com/us/en).
- **Other living spaces (S):** **linen or woven Roman shades**.
- **Security glazing (M):** break-in-resistant (laminated) glass at accessible openings.
- A full **window & door schedule** (size, type, glazing, operation, hardware, fire/egress flags) is to be generated as a BIM deliverable; see §18.

---

## 9. Healthy-Home & Building Biology Systems

Overall approach: **Building Biology–informed design.**

**Air quality & ventilation (M)**
- Whole-house filtration **MERV-13+**.
- Dedicated fresh-air **ERV or HRV** (continuous; sized per §17). A tight envelope makes mechanical ventilation mandatory.
- **Humidity control** to prevent mold (target 40–55% RH).
- **All-electric, sealed-combustion-free** appliances (no indoor combustion).
- **Detached garage** removes the exhaust/VOC migration path entirely; the garage still gets its own filtration/exhaust (§13).

**Moisture & soil gas (M)**
- Mold-resistant detailing: waterproofing, perimeter drainage, flashing — especially the basement (§3 geotech).
- **Radon:** passive sub-slab depressurization, fan-ready (§3).

**EMF & electrical (M/S)**
- Thoughtful electrical layout for **EMF reduction** beyond hardwiring; consider demand/kill switches on bedroom circuits.
- **Hardwired** internet and systems (structured cabling — §16).
- Grounding / earthing considerations.
- **Mechanical room isolation** keeps equipment noise + EMF away from sleeping areas (acoustic targets in §17). Keep electrical panels/subpanels and the network rack out of bedroom walls.

---

## 10. HVAC, Heating & Mechanical (NEW — was unspecified)

- **Primary system (M):** ▶ ASSUMED variable-speed, all-electric **heat pumps**, **zoned** (min. one zone per level; primary suite on its own zone). Right-size with Manual J/Title 24; avoid oversizing (humidity + comfort).
- **Ventilation (M):** ERV/HRV integrated with MERV-13+ filtration (§9). Keep the kitchen makeup-air system (§12) coordinated so the hood never depressurizes the house.
- **Bathroom radiant heat (M):** **hydronic radiant only** (closed-loop, non-potable); **no electric radiant mats** (EMF). Closed-loop PEX/PE-RT within the sealed heating loop is permitted and does **not** violate §14 potable exclusions — state explicitly in contractor docs.
- **Heat source for radiant + DHW (M):** ▶ ASSUMED **heat-pump water heater(s) + buffer/indirect tank** feed both domestic hot water and the bathroom radiant loops. Locate in the mechanical room; seismic-strapped.
- **Hot-water recirculation (M):** **demand-activated** recirc pump (button/sensor), not a continuous timer loop; size for the long stainless runs in a 4,500 SF layout; recirc piping in the same Viega ProPress 316 stainless (§14).
- **Mechanical room (M):** ~280 SF, isolated and acoustically treated (§17), housing the water-treatment train, HRV/ERV, HPWH(s) + tank, radiant manifolds, recirc pump, electrical subpanel, and low-voltage rack. Provide service clearances and a floor drain.
- **Ductwork (S):** sealed, low-VOC duct materials; mastic-sealed joints; keep runs short and accessible.

---

## 11. Electrical, Solar & Energy

- **Service (M):** ▶ ASSUMED **400A** service (all-electric house + heat pumps + EV + PV + storage). Confirm with load calc. Main panel location coordinated away from bedrooms (EMF).
- **Solar (M):** conventional roof-mounted **PV panels** (chosen over Solar Roof, *June 2026*); size to Title 24 + household electrification + EV; south/west unshaded roof planes (§6).
- **Battery storage (M):** **Tesla Powerwalls sited AWAY from the house** in a separate area/structure, isolated from living/sleeping spaces. Confirm: ground-mount on a concrete pad vs. small dedicated enclosure; distance from house; outdoor-rated but de-rates in temperature extremes (provide shade/weather protection); feeder buried in conduit routed away from bedrooms; clearances/separation per **NFPA 855** + local fire code; **Backup Gateway at the main service panel**. Seismic-mounted.
- **Critical-load panel (M):** define a critical-load subpanel fed by the Powerwalls covering the **safe-room shelter** (air blower, lighting, comms, charging, small fridge — §16), refrigeration, networking, and the primary suite. Size battery reserve for a multi-day grid-down event; solar recharges by day. Route the shelter feed in protected conduit.
- **EV charging (M):** Level-2 charger(s) in the detached garage (Tesla Wall Connector), with conduit for a second; coordinate with the storage/solar.
- **Lighting (M):** **flicker-free** throughout with dimming — distinct daytime vs. evening scenes (tunable white / warm-dim). Flicker-free performance must hold across the **full** dimming range (**IEEE 1789 low-risk**); specify **dimmers + LED drivers as matched pairs**, not lamp-by-lamp. CRI ≥ 90.

---

## 12. Kitchen (NEW — layout, counters, appliances)

- **Layout (M):** ▶ ASSUMED **L-shape + large island**, open to dining and the bay-window breakfast nook; clear adjacency to the walk-in pantry and (via mudroom) the garage approach. Maintain ≥ 42" working aisles and ≥ 42–48" island clearances.
- **Island (S):** ~9–10 ft; seating for 3–4; **prep sink** + outlets; storage on both faces.
- **Countertops (M):** ▶ ASSUMED durable **natural quartzite or granite** (sealed) and/or stainless on work zones — selected to fit the **non-toxic** theme (avoid resins/finishes that off-gas); specify total linear footage at schematic.
- **Cabinetry (M):** **formaldehyde-free** cabinetry and wood products (no added urea-formaldehyde); honey-toned to match millwork; full pantry + island storage. Provide a cabinet run/elevation as a BIM deliverable.
- **Sink (M):** large **single-basin** main sink (no divider) + island prep sink.
- **Appliances (M):** ▶ ASSUMED **induction** range/cooktop, wall oven(s), panel-ready dishwasher, large refrigerator + ice maker (RO-fed, §14), microwave/speed oven. All electric (no gas).
- **Ventilation (M):** deep **canopy exterior-vented range hood**, min **24" depth, 36–48" width**, larger than the cooking surface; **dedicated makeup-air system interlocked** with the hood (code-required above 400 CFM), coordinated with the ERV/HRV so the hood doesn't depressurize the house.
- **Water (M):** dedicated **RO drinking faucet** + cooking line + ice maker (§14).
- **Pantry (M):** ~70 SF walk-in, counter + storage, off the kitchen.

---

## 13. Bathrooms

- **Counts/mapping (M):** primary ensuite (full), bedroom-2 ensuite (full), upper jack-and-jill (full, serves bedrooms 3 & 4), main powder (half), basement full = **4.5 baths** (§4).
- **Floors (M):** **heated stone** floors — **hydronic radiant only** (closed-loop, non-potable); no electric mats (EMF).
- **Showers (M):** **curbless walk-in** with **rain shower head**; no visible shower filters — all shower/bath water is filtered **invisibly upstream** by the mechanical-room whole-house system (§14).
- **Primary ensuite (S):** double vanity, **soaking tub** + curbless shower.
- **Vanities (M):** separate sinks where space allows (double vanity in primary + jack-and-jill).
- **Ventilation (M):** quiet exhaust fans coordinated with the whole-house air strategy (§9).
- **Garage/detached air (M):** not a bathroom, but noted — garage kept under slight negative pressure with dedicated exhaust + filtration; never tied to house HVAC (§9).

---

## 14. Clean Water + Piping Specification

**Water source: municipal (SFPUC) — soft, high quality. No softener specified (▶ confirm).**

### System flow — whole house
Municipal service → Type K copper service line → whole-house **leak-detection auto-shutoff valve** → Pentair Big Blue sediment pre-filter → Culligan Aquasential Whole Home PFAS Water Filter → Viega ProPress **316 stainless** potable piping → showers / baths / sinks / laundry.

### System flow — drinking / cooking / ice
Filtered whole-house water → Culligan Aquasential **Reverse Osmosis** Drinking Water System (Total Defense cartridge) → dedicated kitchen drinking faucet / cooking line / ice maker.

### Components, in order
1. **Incoming service:** Type K copper service line.
2. **First stage (mechanical room):** Pentair Pentek 20" Big Blue sediment pre-filter.
3. **Whole-house filtration** (all showers, baths, sinks, laundry): Culligan Aquasential Whole Home PFAS Water Filter.
4. **Interior potable hot/cold piping:** **Viega ProPress 316 stainless** for all potable lines feeding showers, tubs, bathroom sinks, kitchen sink, laundry, utility sinks, refrigerator/ice-maker line.
5. **Potable fittings/joints:** Viega ProPress 316 stainless. **Do not mix** brass, PVC, CPVC, or PEX unless specifically required by code and approved in writing.
6. **Drinking/cooking/ice:** Culligan Aquasential RO (Total Defense) → dedicated kitchen faucet, cooking water, refrigerator/ice maker.
7. **DWV piping:** Charlotte Pipe **cast iron no-hub** DWV; cast iron over PVC wherever feasible — especially near bedrooms, offices, media room, and the basement (acoustics).
8. **Shower appearance:** no visible shower filters; all filtered invisibly upstream.
9. **Leak detection + auto-shutoff:** monitored smart valve (Moen Flo / Phyn class) on the main in the mechanical room, **upstream of the filter housings**, so a cracked housing or any downstream leak triggers shutoff + phone alert. Wetted parts NSF 61 / lead-free.
10. **Hot-water recirculation:** demand-activated pump (§10); loop piping in Viega ProPress 316 stainless.
11. **Fire sprinklers (NEW, M):** **NFPA 13D** system per CRC R313 — a **separate, non-potable** system. PEX/CPVC sprinkler piping is permitted and does **not** violate the exclusions below. Coordinate heads with finished ceilings and the vaulted/beamed areas.
12. **Safe-room shelter water (NEW, M):** a filtered-water tap + **~60–80 gal stored potable** reserve in the shelter suite, plus a **plumbed WC** (gravity-drained to the sewer) with a composting/wag-bag backup for sewer-down scenarios (§16). Stored-water rotation/loop to keep it fresh.

### Hard exclusions — potable supply lines
PVC · CPVC · PEX · random plastic tubing · generic brass fittings · unverified imported fittings · whole-house RO feeding the entire plumbing system.

### Certification
All wetted components **NSF/ANSI/CAN 61** certified and lead-free where applicable.

---

## 15. Materials, Finishes & Palette

**Healthy-material rules (M):**
- Non-toxic finishing materials throughout; **VOC-free paint**; **formaldehyde-free** cabinetry/wood products; **non-toxic insulation** (mineral wool or cellulose); **PFAS-free, non-toxic wool** carpeting; **solid white oak** hardwood flooring; crown molding; **picture-frame wainscoting**.

**Aesthetic palette (S):**
- Cedar shingle / shingle-style siding; painted white exterior trim; reclaimed-brick fireplace/accents; natural stone / limestone flooring; bluestone patio; **honey-toned white oak** millwork; **linen Roman shades**; **brass/bronze/blackened-bronze** hardware; lantern sconces + pendant lighting.

**Room-by-room flooring assignment (▶ ASSUMED — confirm):**
| Area | Floor |
|---|---|
| Bathrooms | Heated stone (hydronic) |
| Entry / foyer / mudroom | Natural stone or limestone |
| Kitchen / pantry / dining / great room / breakfast nook | Solid white oak |
| Bedrooms / offices | White oak, with PFAS-free wool area rugs (or wool carpet in bedrooms) |
| Gym (basement) | Rubber/cork over hydronic |
| Media room | Wool carpet (acoustic) |

---

## 16. Technology, Security & Resilience

- **The Wick (M):** single flip-down ceiling TV lift → ▶ **Primary bedroom**. Provide BIM data: ceiling-pocket depth, structural backing/blocking, mounting height, power + hardwired AV feed.
- **Surround sound (M):** **hardwired** (no wireless speakers); pre-wire all speaker runs during framing — media room at minimum; additional zones (great room, loggia, primary) TBD.
- **Structured cabling / networking (M):** hardwired internet; **Cat6A to every room** + AV/WAPs; central rack in the mechanical room or a dedicated low-voltage closet; conduit pathways for future pulls.
- **Safe room / week-capable shelter (M):** scope = hardened shelter-in-place for **3 people + 2 cats, ~7 days** (not a panic room, not a CBRN/blast bunker). ~180 SF, sited in the **most-buried interior corner** of the basement (max earth shielding, away from the gym's walkout glazing), adjacent to the mechanical room for short MEP runs. Coordinate the reinforced-concrete box with the **seismic foundation** design (shared concrete scope). Components:
  - **Structure/door:** reinforced-concrete (or grout-filled reinforced CMU) walls + ceiling; **forced-entry / ballistic-rated door** (UL 752 / vault-class), gasketed, **always operable from inside** (anti-entrapment); no blast door at this tier.
  - **Air (defining system):** dedicated **NBC-rated air filtration unit** (Andair / Safe-Cell class) with **electric + hand-crank blower** and **overpressure / blast valves**, holding the room at slight positive pressure so contaminants/smoke can't infiltrate. Protected exterior intake at a low-contamination location (penetration + valve location is an open item, §19). **Independent of the house HVAC** (§10).
  - **Power:** dedicated **critical-load circuit off the Powerwalls** (§11) — air blower, LED lighting, comms, device charging, small fridge; hand-crank air is the battery-and-grid-dead fallback.
  - **Water:** stored potable **~60–80 gal** (3 people × ~2–3 gal/day × 7 days + cats + hygiene margin) plus a tap off the filtered supply while utilities hold (§14).
  - **Sanitation:** small **plumbed WC alcove** (gravity sewer usually survives grid-down), with a **composting / wag-bag backup**; cat litter area + ventilation.
  - **Comms:** hardwired internet + cellular + **two-way/HAM + NOAA weather radio** with external antenna feed; backup analog where possible.
  - **Fit-out:** bunks (3–4 berths), seating, shelving for ~1 week shelf-stable food + cat food/carriers, first-aid, fire extinguisher, CO/CO₂ + smoke monitor. Underground Palo Alto stays ~60–68 °F, so passive thermal is adequate for a week.
  - **Dual-use (S):** designed to serve as wine storage / a quiet den / storage in normal times so the square footage isn't dead space.
  - **Not for wildfire:** do not shelter underground during a fire — evacuate (§3).
- **Security (M):** break-in-resistant (laminated) glazing at accessible openings; monitored alarm + cameras (hardwired); exterior lantern lighting on photocell/scene control.
- **Resilience (S):** solar + Powerwall provide backup; confirm critical-load panel (well/sump if any, refrigeration, networking, primary suite, safe room).

---

## 17. Performance Targets (turn goals into numbers)

| Goal | Target / metric |
|---|---|
| Airtightness | ▶ ≤ 2.0 ACH50 (tight; ERV mandatory) |
| Insulation | Walls R-23+ (2×6 + mineral wool), roof R-49, basement walls/slab per Title 24 CZ4 |
| Windows | U-factor ≤ 0.30, SHGC ~0.25 (Title 24), low-E, laminated; divided-light |
| Indoor humidity | 40–55% RH year-round |
| Ventilation | ERV continuous per ASHRAE 62.2 / Title 24 (size to bedrooms + floor area) |
| Radon | Design < 2.0 pCi/L (passive sub-slab, fan-ready) |
| EMF (bedrooms) | ▶ Target low single-digit mG; demand/kill switch on bedroom circuits; panels/rack out of sleeping walls |
| Acoustics | Bedroom walls STC ≥ 50; media room ≥ 60; mechanical room ≥ 55; cast-iron DWV for quiet drains |
| Lighting | IEEE 1789 low-risk across full dimming range; CRI ≥ 90; tunable 2200–4000K |
| Energy | Title 24 compliant + net-zero-ready (PV + storage); target HERS index (confirm) |
| Water | All wetted parts NSF 61, lead-free |

---

## 18. BIM Deliverables / Schedules to Generate

- Floor plans (3 levels) + roof plan with PV layout; site plan with detached garage, Powerwall structure, loggia, garden, setbacks/daylight plane.
- **Room schedule** (from §4) with areas, ceiling heights, finishes.
- **Door & window schedule** (size, type, glazing, operation, hardware, fire/egress flags, U/SHGC).
- **Plumbing fixture schedule** + DWV stack diagram (cast iron) + the §14 water-treatment riser.
- **Electrical/lighting plan** (circuits, panel, EV, PV, Powerwall, low-voltage) with flicker-free fixture/driver pairs.
- **HVAC zoning + ERV/duct layout**; mechanical-room equipment layout with clearances.
- Wall-type assemblies (R-values, acoustic ratings) and a finish schedule (§15).
- Clash detection across structural (seismic) / MEP / radiant / sprinkler.

---

## 19. Remaining Open Questions

Decisions in §1B are defaults pending owner confirmation. Genuinely still open:
- **Site-specific:** exact lot, slope (drives basement walkout vs. light wells), FHSZ/wildfire status, FAR/lot-coverage numbers, and orientation — all pending lot selection. Provide a geotech + survey.
- **Powerwall siting:** pad vs. enclosure, distance, conduit routing (§11).
- **Safe-room air intake:** exterior penetration location (low-contamination, protected), blast-valve placement, and routing — coordinate with massing/grading once the lot is chosen (§16).
- **Surround-sound zones** beyond the media room (§16).
- **Fireplace fuel:** gas vs. electric for indoor + outdoor units under Palo Alto's all-electric reach code (§3/§6).
- **Dining formality:** open-to-kitchen (assumed) vs. a separate formal dining room.
- **Elevator:** include now vs. shaft provision only (§5).
- **Wine room, tiered theater seating, sunroom upgrade** — (C) items to confirm.

---

## 20. Revision History

| Version | Date | Notes |
|---|---|---|
| Build spec v2 | June 2026 | Systems/materials/water draft (source) |
| Design elements | June 2026 | Aesthetic companion (source) |
| **Master v3** | **June 2026** | Merged both; added spatial program, floor allocation, ceiling heights, HVAC/structure/electrical systems, kitchen & bath detail, Palo Alto/CA regulatory layer, performance targets, BIM deliverables, glossary, and assumptions register. Resolved garage (detached), bedrooms (4 + primary), basement (finished + safe room), location (Palo Alto). |
| **Master v3.1** | **June 2026** | Upgraded the safe room to a **week-capable hardened shelter** for 3 people + 2 cats (NBC-filtered air + overpressure, critical-load power, stored water, plumbed WC, comms, ~180 SF, dual-use). Bounded scope (not a CBRN/blast bunker); ripples into §4 basement program, §11 critical-load panel, §14 shelter water, §16, §19. |
