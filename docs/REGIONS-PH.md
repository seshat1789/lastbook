# Detailed maps for the Philippines: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md) for the
Philippines (*Pilipinas*). It leaves the decision to the maintainers. No code reads
[regions-ph-proposed.json](regions-ph-proposed.json). Nothing here changes the app, the engine or a build, and
nothing ships.

**How things were checked.** On **28 December 2026** (UTC), AI assistants read public pages, tried downloads without
accounts or API keys and ran local checks against `7abe0b4`. **opened** means the named page, response, file or
licence was read. A header or sample is identified as such. **search only** means only a search result was available.
**not checked** identifies missing evidence, including blocked requests. Measurements below are from the named
snapshots. Only the place finder and help-point tables were built in scratch storage.

- **One national map looks practical for places.** The place and help-point files together took 18.8 MiB.
  Cutting the same rows by 18 padded rectangles would more than double the number of help-point rows.
- **The boundary files lag the official register.** The Philippine Statistics Authority (PSA) lists 18 regions.
  Both boundary products still have 17 Philippine regions. The difference matters for Negros, Siquijor and Sulu.
- **Offshore coverage needs a separate check.** The national box below misses the Kalayaan and Pag-asa points in the
  extract. The JSON records a second window for testing them.
- **A shelter tag is ambiguous.** About a third of the 3,329 OpenStreetMap shelters in the extract are tagged for public
  transport. Project NOAH has openly licensed flood scenarios. A verified list of open evacuation centres remains a gap.

## What a region is

**Use one `PH` map for the country**, with the three island groups as a fallback if a full build proves too large.
Start the builder on Metro Manila. With a national map, travellers taking ferries or moving between neighbouring
cities could keep the same download throughout their trip. A region here is a unit of offline coverage. Its box
alone cannot assign administrative membership.

The Philippine Statistics Authority's [Philippine Standard Geographic Code](https://psa.gov.ph/classification/psgc) (PSGC, opened, 12 October
release for 30 September 2026) counts 18 regions, 82 provinces, 149 cities, 1,493 municipalities and 42,010
barangays. A barangay sits below a city or municipality. The hierarchy is uneven. The National Capital Region
(NCR) has districts and no province, and highly urbanized and independent component cities need their own
assignments. The [region](https://psa.gov.ph/classification/psgc/regions) and [province](https://psa.gov.ph/classification/psgc/provinces) tables opened via the web reader.
Direct GETs including the workbook returned 403. The [PSGC API](https://psa.gov.ph/classifications-api/psgc)
requires a token (opened, anonymous request returned 400).

- [Republic Act No. 12000](https://www.lawphil.net/statutes/repacts/ra2024/ra_12000_2024.html), §3, 11 June 2024, re-established the [Negros Island Region](https://psa.gov.ph/classification/psgc/provinces/1800000000)
  (NIR) with Negros Occidental including Bacolod, Negros Oriental and Siquijor (both opened).
- [Executive Order No. 91](https://lawphil.net/executive/execord/eo2025/eo_91_2025.html), §3, 30 July 2025, places Sulu in [Region IX](https://psa.gov.ph/classification/psgc/provinces/0900000000).
  The [Bangsamoro Autonomous Region in Muslim Mindanao](https://psa.gov.ph/classification/psgc/provinces/1900000000) (BARMM) lists Basilan,
  Lanao del Sur, Maguindanao del Norte, Maguindanao del Sur and Tawi-Tawi. The [City of Isabela](https://psa.gov.ph/classification/psgc/cities/0900000000)
  on Basilan belongs to IX. Keep BARMM's [eight Special Geographic Area municipalities](https://psa.gov.ph/content/eight-new-municipalities-bangsamoro-autonomous-region-muslim-mindanao)
  with BARMM even where surrounded by another region (all opened).

### Codes

Use `PH` for the country. For comparison, the table below uses ISO 3166-2:PH where the names match. The
[ISO browser](https://www.iso.org/obp/ui/#iso:code:3166:PH) returned a JavaScript shell (table **not checked**). Two secondary tables,
[ISO 3166-2:PH](https://en.wikipedia.org/wiki/ISO_3166-2:PH) and [Ipregistry's subdivisions.csv](https://raw.githubusercontent.com/ipregistry/iso3166/main/subdivisions.csv) (both **opened**), agreed on 17 regional and
82 provincial codes. They still show `PH-14` for the former ARMM and have no NIR entry. Do not assign that
legacy code to BARMM. `PH-PSGC18` and `PH-PSGC19` are local placeholders only. Their ISO fields are null.
Use PSA for membership. For example, the code for Sulu is `PH-SLU`, but the old parent is wrong. The JSON
groups all 82 province suffixes with their `PH-` prefix, including `PH-MGN` and `PH-MGS` for the two Maguindanaos.

Keep the PSGC as a ten-digit string. Its first two digits are shown below. NCR has PSGC prefix `13` and ISO
`PH-00`, while `PH-13` is Caraga (PSGC `16`). The JSON's Tagalog forms are search aliases from the region
listing and the [NIR](https://en.wikipedia.org/wiki/Negros_Island_Region) and [Bangsamoro](https://en.wikipedia.org/wiki/Bangsamoro)
entries (opened, secondary). NIR also has Cebuano and Hiligaynon forms.

**US collisions.** [STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py) have
the same 52 keys. Checked against both, `PH`, the complete codes and the 99 intact suffixes have no collisions.
Cutting province suffixes to two letters would collide with `AK AL CA CO IL LA MA MD MO MS NC NE PA RI SC`.
For example `CAV` would become California. `PH` fits the two-letter address-index check in
[manifest.py](../engine/setup/manifest.py) and the carry-over rule in [install.py](../engine/setup/install.py).
`PH-00` does not. Map IDs and address indexes have different rules. Passing a filename check gives no Philippine
search support.

### Boxes

[Philippines - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-phl) (OCHA HDX COD-AB, NAMRIA and PSA, CC BY 3.0 IGO)
and its [catalogue API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-phl) and [GeoJSON ZIP](https://data.humdata.org/dataset/caf116df-f984-4deb-85ca-41b349d3f313/resource/c1d7bcc8-4f94-4313-ae80-9c0b25d1674d/download/phl_admin_boundaries.geojson.zip) all **opened** anonymously. The 116,419,739-byte
archive was updated on 18 December 2026. Its catalogue gives a 1 April 2024 review. The rows say `valid_from`
13 February 2025. None of those dates resolves the membership mismatch.

Use `adm0_pcode = PHL`. Of 19 ADM1 features, 17 match (905 polygon parts). Of 90 ADM2 features, 88 match
(82 provinces plus four Manila districts, City of Isabela and the Special Geographic Area). The uncompressed
`phl_admin1.geojson` is 18,600,230 bytes, SHA-256 `602d58cd…dfb52149`. For the five rows marked † below use
`phl_admin2.geojson`, 22,831,016 bytes, SHA-256 `03adfca6…1b6d384d`. Full hashes, unrounded coordinates,
original extents and exact selectors are in the JSON.

For these five comparison boxes, take `adm2_srcid` values `PH06045`, `PH07046` and `PH07061` out of VI and
VII and group them as NIR. Move `PH19066` from BARMM to IX. Retain the remaining children in their original
groups, including `PH09097` in IX and `PH19099` in BARMM. These are estimates from older shapes. The other
13 rows use ADM1 directly. The country uses the 17 original Philippine ADM1 records.

Compute the extent over every vertex in longitude, latitude order (CRS84). Subtract 0.15° on the west and
south, add 0.15° on the east and north, then round outward to 0.01°. This keeps the [state margin](../derived/packs/pack-spec.json)
and the rounding in [REGIONS-AE.md](REGIONS-AE.md). Raw values here are displayed to five decimals. Parts
count polygons before merging, including small offshore pieces. They cannot be counted as islands or added
across resolutions.

| Code | PSGC | Region | Parts | West, south, east, north | With 0.15° margin |
|---|---|---|---:|---|---|
| `PH` | — | Philippines | 905 | 116.92733, 4.61456, 126.60577, 21.12129 | 116.77, 4.46, 126.76, 21.28 |
| `PH-00` | 13 | National Capital Region (NCR) | 1 | 120.90594, 14.35173, 121.13504, 14.78529 | 120.75, 14.20, 121.29, 14.94 |
| `PH-15` | 14 | Cordillera Administrative Region (CAR) | 1 | 120.44461, 16.18026, 121.64723, 18.54409 | 120.29, 16.03, 121.80, 18.70 |
| `PH-01` | 01 | Ilocos Region | 8 | 119.75007, 15.61777, 120.97645, 18.65096 | 119.60, 15.46, 121.13, 18.81 |
| `PH-02` | 02 | Cagayan Valley | 16 | 120.76897, 15.75442, 122.52844, 21.12129 | 120.61, 15.60, 122.68, 21.28 |
| `PH-03` | 03 | Central Luzon | 8 | 119.78585, 14.40735, 122.24195, 16.50925 | 119.63, 14.25, 122.40, 16.66 |
| `PH-40` | 04 | CALABARZON | 18 | 120.56257, 13.16271, 122.79252, 15.21396 | 120.41, 13.01, 122.95, 15.37 |
| `PH-41` | 17 | MIMAROPA | 181 | 116.92733, 7.50656, 122.69826, 13.89889 | 116.77, 7.35, 122.85, 14.05 |
| `PH-05` | 05 | Bicol Region | 62 | 122.29865, 11.72051, 124.42184, 14.49458 | 122.14, 11.57, 124.58, 14.65 |
| `PH-06` | 06 | Western Visayas † | 49 | 121.34421, 10.38630, 123.35972, 12.20881 | 121.19, 10.23, 123.51, 12.36 |
| `PH-PSGC18` | 18 | Negros Island Region (NIR) † | 7 | 122.37773, 9.03873, 123.70179, 11.00305 | 122.22, 8.88, 123.86, 11.16 |
| `PH-07` | 07 | Central Visayas † | 86 | 123.29637, 9.41280, 124.64537, 11.52321 | 123.14, 9.26, 124.80, 11.68 |
| `PH-08` | 08 | Eastern Visayas | 94 | 124.00312, 9.89477, 125.96914, 12.69572 | 123.85, 9.74, 126.12, 12.85 |
| `PH-09` | 09 | Zamboanga Peninsula † | 147 | 119.91951, 5.44207, 123.66628, 8.86021 | 119.76, 5.29, 123.82, 9.02 |
| `PH-10` | 10 | Northern Mindanao | 4 | 123.55383, 7.40087, 125.44348, 9.25822 | 123.40, 7.25, 125.60, 9.41 |
| `PH-11` | 11 | Davao Region | 6 | 125.04679, 5.36573, 126.60577, 8.00325 | 124.89, 5.21, 126.76, 8.16 |
| `PH-12` | 12 | SOCCSKSARGEN | 3 | 124.01475, 5.56858, 125.53857, 7.63829 | 123.86, 5.41, 125.69, 7.79 |
| `PH-13` | 16 | Caraga | 53 | 125.16979, 7.91884, 126.45997, 10.47133 | 125.01, 7.76, 126.61, 10.63 |
| `PH-PSGC19` | 19 | BARMM † | 178 | 118.06432, 4.61456, 125.00774, 8.16349 | 117.91, 4.46, 125.16, 8.32 |

The three island groups below each contain whole regions. Luzon includes NCR, CAR, I–III, CALABARZON, MIMAROPA
(including Palawan) and Bicol. Visayas includes VI, VII, VIII and NIR. Mindanao includes IX–XIII and BARMM.
The groupings have no proposed ISO codes.

| Group | West, south, east, north | With 0.15° margin |
|---|---|---|
| Luzon | 116.92733, 7.50656, 124.42184, 21.12129 | 116.77, 7.35, 124.58, 21.28 |
| Visayas | 121.34421, 9.03873, 125.96914, 12.69572 | 121.19, 8.88, 126.12, 12.85 |
| Mindanao | 118.06432, 4.61456, 126.60577, 10.47133 | 117.91, 4.46, 126.76, 10.63 |

### How many rows the boxes duplicate

On the dated extract below, a scratch script used `Extract` and `open_dbs` in
[build_places_region.py](../tools/build_places_region.py) with pyosmium 4.4.0, prefiltering for any of
`place`, `amenity`, `emergency`, `shop` or `tourism`. It used the tool's node and area rules, unique indexes
and FTS rebuild, then tested the stored points against each padded rectangle, edges included. Each row counts
once per matching box. No administrative membership was inferred.

| Cut | Place rows | Help-point rows | GLO-30 tiles | WorldCover tiles | Raster input |
|---|---:|---:|---:|---:|---:|
| One `PH` box | 65,677 | 75,706 | 109 | 26 | 1.94 GB |
| Three island-group boxes | 90,447 | 96,722 | 158 | 39 | 2.83 GB |
| Eighteen region boxes | 132,462 | 170,446 | 229 | 66 | 5.42 GB |

All three island-group boxes intersect one another. Of 153 pairs of regional rectangles, 33 overlap before
padding and 41 after. Both Central Luzon and CALABARZON then enclose the entire raw NCR box. Four national
places (three islets and a locality) fall in no regional box, while 14 help points fall in five each.
If the country must be split, cache source tiles once and assign rows by geometry or verified parent codes.
Deduplicate shared rows on merge.

Raster sizes sum listed bytes for every published 1° DEM and 3° WorldCover Map tile touching the interior
of each padded box, without sharing files between boxes. Water and pieces of neighbouring countries can be
inside a tile. These figures measure inputs. The size of an installed road and terrain map is **not checked**.

### Islands and maritime coverage

- **opened** — the archive's `PHL` ADM0 envelope agrees exactly with the selected ADM1 records. The independent [Natural Earth 1:10m Admin 0
  – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) v5.1.1 ZIP (`ADM0_A3 = PHL`) gives 116.95493, 4.65571, 126.61769, 21.12238, within 0.042°
  on all four sides. The [terms](https://www.naturalearthdata.com/about/terms-of-use/) put it in the public domain.
- **opened** — [geoBoundaries gbOpen PHL ADM1](https://www.geoboundaries.org/api/current/gbOpen/PHL/ADM1/) (`PHL-ADM1-36201628`, 2020, built 2 November 2026,
  SHA-256 `e4574f75…adb9c8b0`) also has 17 parents, including ARMM. Its 3,834 polygon parts extend from
  114.27789, 4.58729 to 126.60497, 21.12189. The western extreme is in MIMAROPA. It shares the NAMRIA,
  PSA and OCHA lineage and shows how the publishers represent the same area differently.
- HDX codes the Spratly Islands (`XSI`, 12 parts) and Scarborough Reef (`XSR`, six) separately. Including
  every record would push the west edge to 114.02787°. The `PHL` box still covers `XSR` geographically.
  [EIA's South China Sea analysis](https://www.eia.gov/international/analysis/regions-of-interest/South_China_Sea/) describes overlapping claims (opened). These are retrieval limits.
  Nothing here allocates disputed features, draws maritime lines or settles sovereignty.
- The [Geofabrik cut](https://download.geofabrik.de/asia/philippines/philippines.geojson) (opened) goes farther west. The PBF has Kalayaan (node 302106036) and Pag-asa
  (1399423042) near 114.285° E, 11.053° N, outside `PH`. For national coverage, test a separate offshore
  window using the `XSI` padded extent in the JSON. Preserve source labels without assigning sovereignty by
  rectangle. Check coordinates, since the same names occur elsewhere. The scratch finder returned Itbayat,
  Sibutu, Turtle Islands, Bacolod and Siquijor. Coverage of every inhabited island is **not checked**.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). **OSM** means data from OpenStreetMap contributors via Geofabrik’s
[Download OpenStreetMap for Philippines | Geofabrik Download Server](https://download.geofabrik.de/asia/philippines.html) (opened). The latest listing
showed 589 MB, data through 27 December at 21:21:36 UTC. Its header opened anonymously. For repeatability,
the measurements use the whole [1 December PBF](https://download.geofabrik.de/asia/philippines/philippines-261201.osm.pbf) (615,786,857 bytes, header timestamp
`2026-12-01T20:58:13Z`, publisher checksum matched, SHA-256 `ba568cc8…cbb250cd`). Keep the dated file and hash
together. Do not silently substitute a later file if the archive changes.

| Layer | US source today | Proposed source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | EU / ESA, DLR and Airbus [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), 2021 | WorldDEM-30 | opened — unsigned AWS listing and two Manila TIFF headers |
| Water (`water.sqlite`) | USGS NHD | OSM rivers, other waterways and water polygons | ODbL 1.0 | opened — public PBF, 47,340 `waterway=river` objects |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, reservoirs and dykes | ODbL 1.0 | opened — public PBF, 664 `waterway=dam`, 860 `water=reservoir`, 2,844 `man_made=dyke` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | ESA consortium [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), 10 m | CC BY 4.0 | opened — unsigned AWS inventory and Manila TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Microsoft Global ML Building Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints) or [Overture Buildings](https://stac.overturemaps.org/2026-12-16.0/buildings/building/collection.json), OSM heights where present | CDLA Permissive 2.0 direct, ODbL 1.0 for Overture and OSM | opened — public index, gzip and PMTiles ranges |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM names and islands, PSA PSGC for parents, OCHA COD-AB for bounds | ODbL 1.0, CC BY 4.0, CC BY 3.0 IGO respectively | opened — PBF, PSA web tables, HDX ZIP. PSA bulk access limited as above |
| Roads and base map | OSM | OSM roads, coast, piers, ferry terminals and ferry routes | ODbL 1.0 | opened — public PBF, 1,214 `amenity=ferry_terminal` objects. Route continuity not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM `addr:*` as partial evidence only | ODbL 1.0 | opened — public PBF and Overture source list. No PH address file verified |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, shops and emergency tags | ODbL 1.0 | opened — public PBF, coverage and class limits below |

**Terrain and crops.** GLO-30 measures the surface, including canopy and buildings. Do not derive flood depths
from it. [N14E120](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/Copernicus_DSM_COG_10_N14_00_E120_00_DEM/Copernicus_DSM_COG_10_N14_00_E120_00_DEM.tif) and [N14E121](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/Copernicus_DSM_COG_10_N14_00_E121_00_DEM/Copernicus_DSM_COG_10_N14_00_E121_00_DEM.tif) together are 54,786,532 bytes. [WorldCover N12E120](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N12E120_Map.tif)
is 30,807,251 bytes. Unsigned GETs returned 206 and the first 16,384 bytes of each (opened). Full pixels
and coverage of every island are **not checked**. The [WorldCover manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf), table 3 (opened),
puts annual cropland in class 40 and woody perennials among trees or shrubs. It cannot supply the US orchard,
vineyard or berry classes.

**Buildings.** Microsoft's [12 November index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) has 144 distinct Philippines quadkeys, roughly
1.2 GB by rounded sizes. One [44,093-byte file](https://bfppub.z5.web.core.windows.net/2026-11-12/global-buildings.geojsonl/RegionName=Philippines/quadkey=132301122/part-00002-4b4e6876-7466-49a9-940f-834dab87ccde.c000.csv.gz) contained 636 polygon features. The first had null
height and confidence. Overture's [16 December PMTiles](https://tiles.overturemaps.org/2026-12-16.0/buildings.pmtiles) yielded 12,233 building features and 789
parts in Manila display tile `14/13697/7520`. Of the buildings, 9,956 cited OSM, 2,161 Google and 116 Microsoft
(all opened without a key). These sources overlap. Do not add the Microsoft file to that total. The tile is a
sample. National completeness, GeoParquet access and heights are **not checked**.

### Emergency and resource points

Raw counts below and in the layer table are tags on nodes, ways and relations in the entire dated extract (opened),
before any clipping or deduplication. Several objects can represent one facility. The scratch database counts
use a different filter and geographic extent.

| Tag | Objects | Tag | Objects |
|---|---:|---|---:|
| `amenity=hospital` | 2,090 | `amenity=clinic` | 2,949 |
| `amenity=pharmacy` | 7,237 | `amenity=police` | 2,553 |
| `amenity=fire_station` | 1,239 | `amenity=drinking_water` | 220 |
| `emergency=defibrillator` | 14 | `emergency=assembly_point` | 150 |
| `amenity=shelter` | 3,329 | `social_facility=shelter` | 491 |

Of the 3,329 shelters, 1,107 specify `public_transport`, 438 `gazebo` and 1,335 have no type. The regional
builder keeps weather shelters, basic huts and named untyped shelters, and can also classify mountain huts
as shelters. It has no AED, assembly-point or ferry-terminal class. Keep transport shelters out, treat generic
shelters as shelter from weather at most, and never label a school, open space or assembly point as an active
evacuation centre from these tags. Official AED registration data is **not checked**. Waterways say nothing about
drinking safety. Dam conditions, ferry schedules and facilities' operating status are **not checked**.

### Philippine sources and access limits

- **opened** — [NOAH - Nationwide Operational Assessment of Hazards](https://noah.up.edu.ph/) links to
  [NOAH Downloads](https://drive.google.com/drive/folders/1ALE4-E9c-4AGjm1fqiPprWHrLUskeY9o). The [Project NOAH Open Data License](https://drive.usercontent.google.com/download?id=1z6MH_QI6gU_e2gNnhIMsKkENugHscNl9&export=download) covers downloadable products
  under ODbL 1.0. The Flood folder separates 5-, 25- and 100-year scenarios. The anonymous [Aklan ZIP](https://drive.usercontent.google.com/download?id=1L4HYZadgkBpHiRplOKcsOkO2H7Lni2bX&export=download)
  (14,254,384 bytes) contains `PH060400000_FH_5yr` shapefile components. The
  [methodology](https://drive.usercontent.google.com/download?id=1Z6gT7FDUCMps-qHT5Jiy7nwCdaH0rhwR&export=download)
  describes the **100-year** scenario. Keep vintages and return periods separate. Consider a dated flood
  overlay later. This source supplies neither current warnings nor a register of safe buildings.
- **opened** — NAMRIA's [GP](https://www.geoportal.gov.ph/) and [Geoportal Philippines Data Inventory as of November 2026](https://www.geoportal.gov.ph/resources/pdf/GP_DataInventory.pdf),
  pp. 17 and 24, list *Map of Safe Open Spaces of Metro Manila* as Open and *Flood hazard 1:10,000* as No
  restriction. The [download guide](https://www.geoportal.gov.ph/resources/pdf/How%20to%20Download%20data%20from%20Geoportal%20Philippines.pdf) calls for contact details, purpose, terms acceptance and an
  emailed link. No request was sent. The files and Memorandum Order No. 008 are **not checked**.
  Redistribution permission remains unverified. Both layers are **not usable as found**.
- **opened** — [Open Data Philippines](https://data.gov.ph/) and its [terms](https://data.gov.ph/index/terms-of-use) served JavaScript shells.
  The [linked script](https://data.gov.ph/main.28614807276661d4.js) gives a default of reuse with agency
  attribution, subject to each record's terms. This does not cover other portals. The [DILG response](https://www.foi.gov.ph/agencies/dilg/updated-master-list-of-evacuation-center-in-the-philippines-dilg-902947380736/)
  of 12 February 2026 reports no consolidated file with coordinates in the requested format. No specific
  geocoded shelter file with verified terms was found here. These records are **not usable as found**.
- **opened** — DOST's [Hazard Maps | PHIVOLCS](https://www.phivolcs.dost.gov.ph/hazard-maps-2/) gives KMZ instructions. The
  [Earthquake- & Volcano-Related Maps](https://gisweb.phivolcs.dost.gov.ph/gisweb/earthquake-volcano-related-hazard-gis-information) selector opened through the web reader after direct timeout
  and displays an all-rights-reserved footer. [PHIVOLCS Maps Portal](https://maps.phivolcs.dost.gov.ph/)
  was **search only** (timeout). File access and terms for redistribution are **not checked**.
  These records are **not usable as found**.

## How addresses are written

- **Mail and forms differ.** The UPU [Philippines](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/phlEn.pdf) sheet (opened, September 2004, p. 1) puts a
  **four-digit** ZIP before the destination, as in `1008 MANILA` or `2000 PAMPANGA`, then the country on its
  own line for international mail. Use it for format only. The DILG [HRIS form](https://region5.dilg.gov.ph/wp-content/uploads/2019/07/HRIS-Manual.pdf) (p. 14) and SEC
  [HARBOR guide](https://www.sec.gov.ph/wp-content/uploads/2026/02/2026_HARBOR-User-Guide.pdf) (p. 24) show the practical fields (opened). Keep unit, floor and building, house
  number with a possible letter or block and lot, street, subdivision or village and phase, barangay, city or
  municipality, province where applicable, then ZIP. Do not require a province for NCR.
- **Keep the barangay and its parent.** [Zip Code Locator | PHLPost](https://phlpost.gov.ph/zip-code-locator/) gives Sto. Niño in Samar as
  `6711` and in South Cotabato as `9509` (opened). The locator offers no point coordinates. Its generic
  public-domain footer and copyright notice leave bulk reuse of that table unresolved. The table is **not usable as found**
  for an index. The Overture [Addresses guide](https://docs.overturemaps.org/guides/addresses/) (opened, 16 December) lists 41 countries and
  territories without a PH entry. Parquet rows **not checked**.
- **Coverage.** The PBF has 90,266 objects with `addr:housenumber` and 37,044 with `addr:barangay`.
  Only 54,962 have a nonempty house number and street together. Of those, 34,603 also have a nonempty postcode.
  No check here validates the postcode or proves a unique address. Offer place search before guessing a house.
- **Names.** [Quezon City](https://quezoncity.gov.ph/quezon-city-government-directory/) uses both `Brgy.` and `Barangay`. [Manila](https://www.manila.gov.ph/wp-content/uploads/2020/05/7b-PLM-ARTA2020.pdf) is also `Lungsod ng Maynila`. In [Cebuano](https://eia.emb.gov.ph/wp-content/uploads/2023/04/Mandaue-115-_ESP-in-Cebuano-1.pdf), distinguish `Dakbayan sa Sugbo` from `lalawigan sa Sugbo` (opened). PBF
  city nodes include `Quezon City` / `Lungsod Quezon`, `Manila` / `Maynila` and `Cebu City` / `Sugbo`. Retain
  English, Tagalog, Filipino and regional aliases side by side. The extract has 14,697 `name:tl`, 11,728
  `name:fil` and 238 `name:ceb` tags. `local_name()` currently selects just one of Chinese, English, Russian,
  Spanish, French and Arabic. Preserve the display spelling and add an accent-folded search key, including
  `Ñ` and `ñ` → `n`.

These are parser checks against [address_search.py](../engine/address_search.py), with synthetic premises.

| Query | Current behaviour |
|---|---|
| `1008 MANILA` | `is_address_query` accepts it. The US reading takes 1008 as the house. |
| `12A Rizal St, Brgy. San Isidro, Quezon City 1100` | `_parts` keeps 12A and leaves 1100 among the words. It only extracts a five-digit ZIP. |
| `Blk 4 Lot 8 Rizal St, Brgy. San Isidro, Quezon City 1100` | Fails the number-first test. `_parts_de` takes 1100 as the house. |
| `12-B Rizal St` and `12, Rizal St` | The hyphenated number passes the first test. The comma immediately after 12 fails it. |
| `Niño Parañaque Las Piñas` | Both normalizers return `ni o para aque las pi as`. |

`find_addresses` dispatches only to US and `de-1` indexes. [build_addresses.py](../tools/build_addresses.py)
keeps `country = 'US'` even for a custom box, requires street and number and truncates region to two letters.
Taking five postcode characters would retain four digits. The parser still needs a Philippine rule to recognize
them in either position, preserve sub-units and match `Brgy.` to `Barangay` with city context.

## Licences and attribution

The following licence texts and named publisher statements were **opened**. Keep the credits and licence links
available offline. [MAP_CREDIT](../packaging/build_packs.py) is a fixed US list today. A builder would need its
own notices. Keep sources with different conditions in separate tables or files pending review of any joins.

- **[Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for publicly used derivative databases.**
  Display “© OpenStreetMap contributors” and identify the ODbL. Link [Copyright and License](https://www.openstreetmap.org/copyright/en) on the
  map, follow the [OSMF attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and include the licence or URI with data and
  documentation. Preserve notices. Offer the derivative database or machine-readable changes sufficient to
  reconstruct it, free online. [Attribution and Licensing | Overture Documentation](https://docs.overturemaps.org/attribution/) gives the example
  “© OpenStreetMap contributors, Overture Maps Foundation”. Retain applicable upstream credits.
  The NOAH download licence requires credit to “Project NOAH and its contributors”. Include the applicable
  product citations. No single fixed sentence was found.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/), no share-alike.** Microsoft's direct README names this licence. The
  [LICENSE stub](https://raw.githubusercontent.com/microsoft/GlobalMLBuildingFootprints/main/LICENSE) spells it
  “CLDA”. Include the full agreement with shared data, modified or unchanged (§2.1). No fixed credit.
  Overture lists its Microsoft source under ODbL. Follow the distribution actually used.
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode.en), no share-alike.** For HDX, retain notices, link the record and licence, and
  identify the adaptation. Suggested wording, since no fixed sentence was found, is “Adapted from Philippines - Subnational Administrative Boundaries, NAMRIA and Philippine Statistics Authority, prepared by OCHA Philippines, via HDX. Regional assignments updated and bounding boxes computed by Lastbook.”
  If using the comparison file, add “geoBoundaries (https://www.geoboundaries.org/)” in credits or help
  under its [attribution guidance](https://www.geoboundaries.org/), alongside the original source and changes.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Link source and licence, keep supplied notices and identify edits.
  For PSA, link the [Terms of Use](https://psa.gov.ph/terms-of-use), name the source agency, retain necessary technical notes and
  avoid implying endorsement. Suggested credit is “Philippine Statistics Authority, Philippine Standard Geographic Code, 30 September 2026. Region and province codes regrouped for Lastbook.”
  For WorldCover use “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Cite Zanaga et al. (2022), *ESA WorldCover 10 m 2021 v200*, [as listed by ESA](https://esa-worldcover.org/en/data-access).
- **[Copernicus WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), no share-alike.** Articles 4–6 require passing on the obligations.
  For adapted terrain use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For an unchanged copy start at “© DLR e.V.”.
  In both cases carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.

No grant was verified for copying the PHLPost table, the named Geoportal or PHIVOLCS layers or an official
evacuation-centre list. These are **not usable as found**. A public web viewer alone does not establish
redistribution rights.

## Suggested first pilot build

Start with **`PH-00` (Metro Manila), places and help points only**. This compact box comes directly from
one ADM1 record (`PH13`) and needs neither a reconstructed boundary nor a new address rule. It exercises
dense urban names and hospitals, including sites just beyond NCR. Call it coverage around Metro Manila.

1. Pin the [HDX archive](https://data.humdata.org/dataset/caf116df-f984-4deb-85ca-41b349d3f313/resource/c1d7bcc8-4f94-4313-ae80-9c0b25d1674d/download/phl_admin_boundaries.geojson.zip) and [dated Geofabrik extract](https://download.geofabrik.de/asia/philippines/philippines-261201.osm.pbf) by the full SHA-256 values in
   `bbox_source` and `osm_extract`. Verify before building. Use `120.75,14.20,121.29,14.94` as west, south,
   east, north. Record the box and its provenance in the build receipt.
2. Run the existing regional place tool into an isolated folder. For a first check expect **about 3.1 MiB**
   for the two SQLite files. The trial selected Metro Manila rows from the national extraction described
   above, then indexed them separately. `national.sqlite` has the POI table only, without road geometry.

| Padded box | Places | `places.sqlite` bytes | Help points | `national.sqlite` bytes |
|---|---:|---:|---:|---:|
| Metro Manila | 5,241 | 1,069,056 | 20,523 | 2,154,496 |
| Philippines | 65,677 | 11,706,368 | 75,706 | 8,015,872 |

**Checks.** All four SQLite integrity checks returned `ok` and both FTS indexes found `Quezon City`. Check a fresh run
against these counts and inspect representative named and unnamed pins. The Metro Manila sample includes
478 hospital rows and 56 generic shelter rows. Do not promise operational status. Check that bus shelters
are excluded and that `drinking_water=no` never appears as drinking water. Bundle OSM and boundary credits.

**Outside the pilot.** Leave the road and ferry build, raster layers, building footprints, hazard scenarios, official shelter
and AED imports, address indexes, new classes, Setup and runtime changes for later decisions. No installed
map, pack size or end-to-end search was tested. Before extending the pilot to `PH`, resolve offshore coverage
and compare a full map size with the three-group option.
