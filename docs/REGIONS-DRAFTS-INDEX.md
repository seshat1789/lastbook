# Unsubmitted regional drafts archive (28–29 December 2026)

**Reference archive only — not an upstream PR and not reviewed by maintainers.** These are the 23 finished
local country drafts referenced as `local_plans_outside_main` in
[REGIONS-GLOBAL-BASE.md](REGIONS-GLOBAL-BASE.md) / [regions-global-overrides-proposed.json](regions-global-overrides-proposed.json)
(merged in [#725](https://github.com/Immortal-Protocols/lastbook/pull/725)), parked here on one branch of
`seshat1789/lastbook` so contributors can read and reuse the research without flooding upstream with 23
separate doc PRs.

- **Provisional research only:** Every file reflects source checks from 28–29 December 2026. Re-verify
  licences, terms, and exact dated snapshots before any local build or upstream proposal.
- **4 empty placeholders:** Of the 27 codes listed in `#725`'s `local_plans_outside_main`, four (`BG`, `LT`,
  `LV`, `UY`) were empty planning worktrees with no written draft and are **not** included here.

## 1. Distinct national open registers / topography / shelter datasets (13)

These countries have verified national or regional open datasets (addresses, high-resolution DEMs,
national topography, or civil-defence shelters) that genuinely differ from the shared global OSM +
Copernicus + WorldCover stack.

| Code | Country | Proposal | JSON | Notable verified local datasets |
|---|---|---|---|---|
| `BE` | Belgium | [REGIONS-BE.md](REGIONS-BE.md) | [JSON](regions-be-proposed.json) | BeST national addresses (`CC BY 4.0`), NGI Top10Vector (`CC BY 4.0`), UrbIS Brussels (`CC0`), Flanders DHM II |
| `EE` | Estonia | [REGIONS-EE.md](REGIONS-EE.md) | [JSON](regions-ee-proposed.json) | Maa-amet ADS addresses & gazetteer (`CC0`), ETAK topography/DEM/buildings/water (`MaRu-2025`) |
| `FI` | Finland | [REGIONS-FI.md](REGIONS-FI.md) | [JSON](regions-fi-proposed.json) | Syke/Ryhti national addresses (`CC BY 4.0`), NLS/MML 2 m & 10 m DEM + Topographic DB (`CC BY 4.0`), Syke Ranta10/Corine |
| `HR` | Croatia | [REGIONS-HR.md](REGIONS-HR.md) | [JSON](regions-hr-proposed.json) | DGU INSPIRE addresses, elevation, hydrography, buildings, transport (`Open Data`) |
| `HU` | Hungary | [REGIONS-HU.md](REGIONS-HU.md) | [JSON](regions-hu-proposed.json) | Lechner 25 m DEM (DDM25), NGMHu hydrography, Geographical Names (`CC BY 4.0`); OSM addresses (EHA terms unresolved) |
| `IS` | Iceland | [REGIONS-IS.md](REGIONS-IS.md) | [JSON](regions-is-proposed.json) | LMÍ IS 50V DEM/topography/water/buildings/names (`CC BY 4.0`), HMS Staðfangaskrá addresses (`HMS-reuse`) |
| `JP` | Japan | [REGIONS-JP.md](REGIONS-JP.md) | [JSON](regions-jp-proposed.json) | Digital Agency Address Base Registry (`ABR-PDL-1.0`), GSI shelters & DEM tiles (`GSI-PDL-1.0`), KSJ (`CC BY 4.0`), PLATEAU |
| `KR` | South Korea | [REGIONS-KR.md](REGIONS-KR.md) | [JSON](regions-kr-proposed.json) | NGII Digital Map V2.0 (`KOGL-1`), `data.go.kr` civil-defence shelters; OSM addresses + Hangul search checks |
| `SE` | Sweden | [REGIONS-SE.md](REGIONS-SE.md) | [JSON](regions-se-proposed.json) | Lantmäteriet national addresses (`CC BY 4.0`), 50 m DEM & Topografi 1M (`CC0`), SMHI Dammregistret/SVAR (`CC BY 4.0`) |
| `SG` | Singapore | [REGIONS-SG.md](REGIONS-SG.md) | [JSON](regions-sg-proposed.json) | `SODL 1.0` Civil Defence public shelters, ABC Waters, Flood Prone Areas, HDB/SLA property data, Master Plan 2025 boundaries |
| `SI` | Slovenia | [REGIONS-SI.md](REGIONS-SI.md) | [JSON](regions-si-proposed.json) | GURS Register naslovov addresses, building cadastre, LiDAR DEM, spatial units, topography (`CC BY 4.0`) |
| `SK` | Slovakia | [REGIONS-SK.md](REGIONS-SK.md) | [JSON](regions-sk-proposed.json) | Register adries (`CC BY 4.0`) & entrances (`CC0`), DMR 3.5 (25 m) & DMR 5.0 (1 m), hydrography, buildings (`CC BY 4.0`) |
| `TW` | Taiwan | [REGIONS-TW.md](REGIONS-TW.md) | [JSON](regions-tw-proposed.json) | `OGDL-TW-1.0` 20 m island-wide DTM, emergency shelters, reservoirs/rivers, highways, Taipei addresses (+ Overture TW `CC BY 4.0`) |

## 2. Global-base primary with local supplements / regional cuts (10)

These rely primarily on the shared global base (Geofabrik OSM + Copernicus GLO-30 + ESA WorldCover +
COD-AB/geoBoundaries) because most national portals had unresolved/non-open terms, while documenting
regional cut tradeoffs, script/address checks, and specific usable local supplements where found.

| Code | Country | Proposal | JSON | Notes & targeted local supplements |
|---|---|---|---|---|
| `BD` | Bangladesh | [REGIONS-BD.md](REGIONS-BD.md) | [JSON](regions-bd-proposed.json) | OSM + Copernicus + WorldCover + COD-AB; 8-division cut comparison, Bengali script checks |
| `CO` | Colombia | [REGIONS-CO.md](REGIONS-CO.md) | [JSON](regions-co-proposed.json) | IGAC `CC BY 4.0` basic vectors/DEM/names + Bogotá municipal addresses & buildings (`CC BY 4.0`); OSM elsewhere, San Andrés pilot |
| `GR` | Greece | [REGIONS-GR.md](REGIONS-GR.md) | [JSON](regions-gr-proposed.json) | Mostly OSM + Copernicus + WorldCover (Cadastre/INSPIRE terms unresolved); ELSTAT settlements, Greek monotonic checks, Crete pilot |
| `ID` | Indonesia | [REGIONS-ID.md](REGIONS-ID.md) | [JSON](regions-id-proposed.json) | OSM + Copernicus + WorldCover + COD-AB (Demnas/Ina-Geoportal terms unspecified); 7-region island split + Maluku pilot |
| `KE` | Kenya | [REGIONS-KE.md](REGIONS-KE.md) | [JSON](regions-ke-proposed.json) | OSM + Copernicus + WorldCover + COD-AB; 47 county boxes + Mombasa pilot |
| `PE` | Peru | [REGIONS-PE.md](REGIONS-PE.md) | [JSON](regions-pe-proposed.json) | Mostly OSM + Copernicus + WorldCover; `ODC-By 1.0` departmental boundaries & MTC postcodes, Tumbes pilot |
| `PH` | Philippines | [REGIONS-PH.md](REGIONS-PH.md) | [JSON](regions-ph-proposed.json) | OSM + Copernicus + WorldCover + COD-AB; NOAH flood data (`ODbL`), regional island cuts + Metro Manila pilot |
| `RO` | Romania | [REGIONS-RO.md](REGIONS-RO.md) | [JSON](regions-ro-proposed.json) | Mostly OSM + Copernicus + WorldCover (RENNS/E-terra sample-only); ANCPI hydrography & UAT admin boundaries (`CC BY 4.0`) |
| `UA` | Ukraine | [REGIONS-UA.md](REGIONS-UA.md) | [JSON](regions-ua-proposed.json) | OSM + Copernicus + WorldCover + COD-AB (ЄДРА terms unspecified); 27 regional cuts, Cyrillic checks + Kyiv pilot |
| `VN` | Vietnam | [REGIONS-VN.md](REGIONS-VN.md) | [JSON](regions-vn-proposed.json) | OSM + Copernicus + WorldCover + COD-AB; `CC BY 4.0` reservoirs, 34 regional cuts + Huế pilot |
