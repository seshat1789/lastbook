# Detailed maps for Vietnam: a proposal

**28 December 2026 · Proposal for discussion.** This answers the questions in [MAPS.md](MAPS.md) and
[REGIONS.md](REGIONS.md) for Việt Nam. The recommendation is **one national map, `VN`, with Huế as the first
local test**. The [companion JSON](regions-vn-proposed.json) also gives 34 possible regional cuts. No decision
has been made. No code reads the JSON. Nothing here ships or changes the app or builders.

## How things were checked

An AI assistant read the repository at `7abe0b4`, opened public sources and tested downloads without an account or
API key. The source checks began on 28 December UTC and the last checks and local measurements continued on
29 December. The JSON identifies sources, licences and input hashes. There has been no human review.

- **opened** means the cited page, file, API response or specified part was read, sometimes through a web reader
  where direct HTTP failed. A TIFF header check proves access to those bytes only.
- **search only** means a search result was visible but the source itself was unreadable.
- **not checked** identifies missing evidence, including content behind a failed request or an access condition.
  Counts below are measurements of the pinned files or local probes, never an estimate of completeness.

Four findings determine the proposal.

- **34 units, now 25 provinces and nine cities.** The split changed again after the 2025 consolidation.
- **Rectangles repeat the busiest places.** Storing all points in all 34 padded boxes would turn 24,603 help
  points into 73,810 rows. Seven named island or islet rows would still fall outside every regional box.
- **The boundary archive needs a filter.** Its first-level file contains two additional records with a different
  parent and level. Including them would move the east edge more than six degrees.
- **Old addresses still matter.** The same OpenStreetMap extract contains 2,381 five-digit postcode values and
  2,323 six-digit ones. The current postal format uses five. A search rule must keep those inputs distinct.

## What a region is

[Resolution 202/2025/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/202qh.signed.pdf) combined 52 first-level units into 23 and left 11 unchanged.
It took effect on 12 June 2025. The new administrations began work on 1 July. That took the count from 63 to
34, initially 28 provinces and six centrally governed cities. [Huế](https://xaydungchinhsach.chinhphu.vn/thanh-lap-thanh-pho-hue-truc-thuoc-trung-uong-tu-1-1-2025-119241130091551714.htm) had already become a city on
1 January 2025. Three more conversions covered entire provinces in 2026, leaving the total unchanged.

| City | Effective | National Assembly resolution |
|---|---|---|
| Đồng Nai | 30 April 2026 | [30/2026/QH16](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/4/nq30_nqthanhlaptpdongnai.pdf) |
| Quảng Ninh | 1 September 2026 | [36/2026/QH16](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-quyet-so-36-2026-qh16-thanh-lap-thanh-pho-quang-ninh-tu-1-9-2026-119260903082603583.htm) |
| Bắc Ninh | 20 September 2026 | [39/2026/QH16](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-quyet-so-39-2026-qh16-thanh-lap-thanh-pho-bac-ninh-tu-20-9-2026-11926090308214813.htm) |

The [government directory](https://vanban.chinhphu.vn/thong-tin-tinh-thanh) and the [National Statistics Office register](https://danhmuchanhchinh.nso.gov.vn/TongHop.aspx) agree on the
current split (opened, NSO via the web reader). Under [Law 72/2025/QH15](https://xaydungchinhsach.chinhphu.vn/toan-van-luat-so-72-2025-qh15-to-chuc-chinh-quyen-dia-phuong-119250618161434371.htm), articles 1 and 51,
a province (*tỉnh*) or centrally governed city (*thành phố trực thuộc trung ương*) sits directly above communes
(*xã*), wards (*phường*) and special zones (*đặc khu*). District authorities ceased operating on 1 July 2025.
The HDX second-level file contains 3,317 rows under `VNM`. That is a file count. A current, exhaustive reconciliation
of lower-level units was **not checked**. Government sources above were **opened** (www.chinhphu.vn and NSO).

### Why one map

The [Geofabrik Vietnam extract](https://download.geofabrik.de/asia/vietnam.html) is one 336,189,633-byte input. A local test wrote just the place finder
and help points for the national box in 7,282,688 bytes. A second pass tested which of the 34 padded rectangles
contained each stored point. It counted a point once per containing box, including points exactly on an edge.

| Rows in the scratch databases | National box | Sum over 34 boxes | In multiple boxes | In no regional box |
|---|---:|---:|---:|---:|
| Named places | 24,022 | 66,060 | 21,089 | 7 |
| Help points | 24,603 | 73,810 | 22,199 | 0 |

Some rows land in seven boxes. For example, Hưng Yên has the smallest padded rectangle, yet only 530 of its
4,989 help points fall inside its single polygon. In Hà Nội the corresponding figures are 3,664 of 5,283.
The seven missed places include Hòn Chuối and Hòn Hải. These are point labels from the extract. Their presence
alone says nothing about administrative membership.

One shared index avoids duplication and keeps former district and province aliases searchable across boundaries.
Terrain and land cover may change that choice. The padded national rectangle spans 7.63° by 15.30°, including sea and
parts of neighbouring countries. Only fetch intersecting tiles and check coastal gaps. If a detailed national
pack proves too large, keep the index shared and cut heavy layers by polygon, retaining a margin for street
continuity. **Not checked** — final download size with streets, relief, land cover and buildings.

### Codes

The [PCGN Vietnam Toponymic Factfile](https://assets.publishing.service.gov.uk/media/6a3a740deaee00074150f25f/Vietnam_Toponymic_Factfile.pdf) confirms `VN` / `VNM` (opened). There are three different
subdivision identifiers here.

1. The two-digit **national code** comes from [Decision 19/2025/QĐ-TTg and its table](https://xaydungchinhsach.chinhphu.vn/bang-danh-muc-va-ma-so-cua-34-tinh-thanh-moi-cac-don-vi-hanh-chinh-cap-xa-moi-11925070418263625.htm) and the NSO
   register (opened). Preserve the leading zero. The commune-level five-digit code is a separate identifier.
2. **HDX** uses P-codes such as `VNM.003` for Hà Nội. In 33 rows the source ID is `VN` plus the national code.
   Khánh Hòa has `adm1_srcid = 4221`, P-code `VNM.023`, national code `56`. Check names as well as IDs.
3. **ISO 3166-2:VN** — [the secondary crosswalk](https://www.geonames.de/couvn.html) (opened) explicitly uses the
   [pre-merger list](https://en.wikipedia.org/wiki/ISO_3166-2:VN) (opened via web reader). These are related sources. For each new unit the table
   uses its namesake's older code, including `VN-26` for former Thừa Thiên Huế. The JSON groups all 63
   predecessors. **These codes are provisional map labels.** The [ISO register](https://www.iso.org/obp/ui/#iso:code:3166:VN) gave HTTP 403 directly
   and required agreement to its terms even for anonymous browsing. Current ISO assignments were **not checked**.
   Do not generate ISO codes from national numbers. National `01` means Hà Nội, historical `VN-01` means Lai Châu.

**Collision check.** `STATE_CODES` in [engine/address_search.py](../engine/address_search.py) and `NAMES` in
[packaging/state_maps.py](../packaging/state_maps.py) contain the same 52 keys. Neither contains `VN` or any full
code below. Of all 63 suffixes, only `CT` (Cần Thơ) collides, with **Connecticut**. `DN`, `HN`, `HP` and `SG`
do not. `DN` denotes Đà Nẵng in this list. Keep the prefix. `Lastbook-Map-VN.zip` and `addresses/VN.sqlite`
would have unambiguous names. Map IDs can include hyphens, but the address-index check in
`engine/setup/manifest.py` and carry-over in `engine/setup/install.py` require two capital letters. The publisher
does not list Vietnam.

### Boxes

The [HDX dataset](https://data.humdata.org/dataset/cod-ab-vnm) and [CKAN record](https://data.humdata.org/api/3/action/package_show?id=cod-ab-vnm) (opened) both identify COD-AB version 01,
valid from 18 February 2026. Its source is Vietnam's surveying and mapping department under the Ministry of
Agriculture and Environment. FAO published the data with the outer edge matched to GAUL. OCHA's Field Information
Services Section distributes it on HDX. The feature update field reads 18 December 2026.

The [GeoJSON ZIP](https://data.humdata.org/dataset/3cb544a9-9d04-4f54-94e2-93230efd8ceb/resource/52e5c458-419a-4955-9c5e-5dbd8812d8b3/download/vnm_admin_boundaries.geojson.zip) (opened, 77,350,905 bytes, SHA-256 `c89c3c9b…b5e8c40b`)
contains `vnm_admin1.geojson` (19,955,778 bytes, SHA-256 `3e120e9f…1e68599a`). Select
`adm0_pcode = 'VNM'` and `level = 1`. That yields 34 of 36 features, 2,089 polygon members, zero holes and
758,180 coordinate pairs including ring closures. `adm1_type` is null, so the city labels use the register.

Take each feature's minima and maxima over **all** rings in CRS84 longitude and latitude. Combine those extrema
for the country. Subtract 0.15° on the west and south and add it on the east and north, as for `map_sets.state`
in `packaging/build_packs.py`. Then round outward to hundredths as in [REGIONS-AE.md](REGIONS-AE.md).
Each raw box is shown to six decimals here. The JSON preserves the source decimals used before padding.
Of 561 possible pairs of rectangles, 71 overlap before padding and 102 after, counting positive area only.

| ISO reference | National | Unit | Pieces | West, south, east, north | With 0.15° margin |
|---|---|---|---:|---|---|
| `VN` | — | **Việt Nam** | 2,089 | 102.141422, 8.408631, 109.469249, 23.392764 | 101.99, 8.25, 109.62, 23.55 |
| `VN-HN` | `01` | Thành phố Hà Nội | 1 | 105.285352, 20.564283, 106.020128, 21.385421 | 105.13, 20.41, 106.18, 21.54 |
| `VN-04` | `04` | Tỉnh Cao Bằng | 1 | 105.265716, 22.356642, 106.831798, 23.119845 | 105.11, 22.20, 106.99, 23.27 |
| `VN-07` | `08` | Tỉnh Tuyên Quang | 1 | 104.334230, 21.497579, 105.599155, 23.392764 | 104.18, 21.34, 105.75, 23.55 |
| `VN-71` | `11` | Tỉnh Điện Biên | 1 | 102.141422, 20.858889, 103.598477, 22.548580 | 101.99, 20.70, 103.75, 22.70 |
| `VN-01` | `12` | Tỉnh Lai Châu | 1 | 102.320670, 21.685743, 103.985094, 22.814369 | 102.17, 21.53, 104.14, 22.97 |
| `VN-05` | `14` | Tỉnh Sơn La | 1 | 103.181950, 20.573602, 105.032913, 22.030504 | 103.03, 20.42, 105.19, 22.19 |
| `VN-02` | `15` | Tỉnh Lào Cai | 1 | 103.530792, 21.325940, 105.100413, 22.839641 | 103.38, 21.17, 105.26, 22.99 |
| `VN-69` | `19` | Tỉnh Thái Nguyên | 1 | 105.430832, 21.325724, 106.247189, 22.741266 | 105.28, 21.17, 106.40, 22.90 |
| `VN-09` | `20` | Tỉnh Lạng Sơn | 1 | 106.095314, 21.325233, 107.363961, 22.461645 | 105.94, 21.17, 107.52, 22.62 |
| `VN-13` | `22` | Thành phố Quảng Ninh | 1,550 | 106.438835, 20.687465, 108.086940, 21.663828 | 106.28, 20.53, 108.24, 21.82 |
| `VN-56` | `24` | Thành phố Bắc Ninh | 1 | 105.881138, 20.969346, 107.033520, 21.626484 | 105.73, 20.81, 107.19, 21.78 |
| `VN-68` | `25` | Tỉnh Phú Thọ | 1 | 104.813866, 20.305121, 105.858077, 21.719531 | 104.66, 20.15, 106.01, 21.87 |
| `VN-HP` | `31` | Thành phố Hải Phòng | 233 | 106.124276, 20.123082, 107.743095, 21.237375 | 105.97, 19.97, 107.90, 21.39 |
| `VN-66` | `33` | Tỉnh Hưng Yên | 1 | 105.893511, 20.242371, 106.657246, 21.007030 | 105.74, 20.09, 106.81, 21.16 |
| `VN-18` | `37` | Tỉnh Ninh Bình | 1 | 105.542773, 19.888460, 106.590980, 20.703681 | 105.39, 19.73, 106.75, 20.86 |
| `VN-21` | `38` | Tỉnh Thanh Hóa | 14 | 104.440391, 19.286651, 106.075950, 20.670085 | 104.29, 19.13, 106.23, 20.83 |
| `VN-22` | `40` | Tỉnh Nghệ An | 3 | 103.874630, 18.552120, 105.965979, 20.000376 | 103.72, 18.40, 106.12, 20.16 |
| `VN-23` | `42` | Tỉnh Hà Tĩnh | 10 | 105.100515, 17.913805, 106.510618, 18.763190 | 104.95, 17.76, 106.67, 18.92 |
| `VN-25` | `44` | Tỉnh Quảng Trị | 6 | 105.609695, 16.299420, 107.388634, 18.090157 | 105.45, 16.14, 107.54, 18.25 |
| `VN-26` | `46` | Thành phố Huế | 1 | 107.034486, 15.994675, 108.194697, 16.742230 | 106.88, 15.84, 108.35, 16.90 |
| `VN-DN` | `48` | Thành phố Đà Nẵng | 15 | 107.214501, 14.951316, 108.739456, 16.225760 | 107.06, 14.80, 108.89, 16.38 |
| `VN-29` | `51` | Tỉnh Quảng Ngãi | 5 | 107.336405, 13.925040, 109.147416, 15.433271 | 107.18, 13.77, 109.30, 15.59 |
| `VN-30` | `52` | Tỉnh Gia Lai | 21 | 107.448566, 12.996020, 109.370951, 14.703128 | 107.29, 12.84, 109.53, 14.86 |
| `VN-34` | `56` | Tỉnh Khánh Hòa | 66 | 108.551542, 11.306938, 109.469249, 12.869069 | 108.40, 11.15, 109.62, 13.02 |
| `VN-33` | `66` | Tỉnh Đắk Lắk | 10 | 107.484896, 12.160547, 109.459014, 13.695296 | 107.33, 12.01, 109.61, 13.85 |
| `VN-35` | `68` | Tỉnh Lâm Đồng | 11 | 107.205378, 10.483130, 108.969445, 12.812495 | 107.05, 10.33, 109.12, 12.97 |
| `VN-39` | `75` | Thành phố Đồng Nai | 1 | 106.413240, 10.579113, 107.577774, 12.298404 | 106.26, 10.42, 107.73, 12.45 |
| `VN-SG` | `79` | Thành phố Hồ Chí Minh | 14 | 106.326357, 8.628084, 107.571928, 11.501040 | 106.17, 8.47, 107.73, 11.66 |
| `VN-37` | `80` | Tỉnh Tây Ninh | 2 | 105.500205, 10.394556, 106.748357, 11.779626 | 105.35, 10.24, 106.90, 11.93 |
| `VN-45` | `82` | Tỉnh Đồng Tháp | 1 | 105.187493, 10.134823, 106.808166, 10.973252 | 105.03, 9.98, 106.96, 11.13 |
| `VN-49` | `86` | Tỉnh Vĩnh Long | 1 | 105.681642, 9.529570, 106.791909, 10.340140 | 105.53, 9.37, 106.95, 10.50 |
| `VN-44` | `91` | Tỉnh An Giang | 106 | 103.186578, 9.254901, 105.575720, 10.961566 | 103.03, 9.10, 105.73, 11.12 |
| `VN-CT` | `92` | Thành phố Cần Thơ | 1 | 105.225759, 9.243690, 106.325640, 10.324991 | 105.07, 9.09, 106.48, 10.48 |
| `VN-59` | `96` | Tỉnh Cà Mau | 5 | 104.705411, 8.408631, 105.860463, 9.637433 | 104.55, 8.25, 106.02, 9.79 |

- **Cross-check (opened).** [Natural Earth 1:10m Admin 0](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/), v5.1.1, [SHP](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip), record
  `ADM0_A3 = VNM`, gives 102.118655, 8.565579, 109.472423, 23.366275. Three edges agree within 0.027°.
  The southern edge is about 0.157° farther north. COD-AB includes small pieces south of the largest Cà Mau
  polygon, whose own south edge is 8.562764°. Keep them.
- **Detached pieces.** Quảng Ninh accounts for 1,550 polygons and Hải Phòng for 233. An Giang reaches
  103.186578° E, over a degree west of its largest piece. Hồ Chí Minh City's southernmost piece reaches
  8.628084° N, compared with 10.320194° N for its largest piece. Counts describe geometry, not inhabited
  islands. Legal enclave or exclave status was **not checked**.
- **South China Sea.** Two records in the same file have `level = 0` and their own parent codes. HDX labels
  them Paracel Islands (`XPI`, six pieces) and Spratly Islands (`XSI`, twelve). Both remain separate and
  unassigned here. Taking all 36 rows would extend the east edge to 115.864107° E. The
  [Geofabrik cutline](https://download.geofabrik.de/asia/vietnam.poly) also differs, reaching 114.6423° E and 7.382239° N. Treat each as a source
  footprint. No island assignment, maritime line or sovereignty conclusion follows from an extract, a box or an
  omitted feature. Leave any display policy to the shared [boundary discussion](REGIONS.md) (PCGN p. 7, opened).
- **Rejected alternative.** [geoBoundaries gbOpen VNM ADM1](https://www.geoboundaries.org/api/current/gbOpen/VNM/ADM1/) (metadata opened) describes 64 units
  representing 2008 despite a November 2026 build date. Geometry and the linked historical licence were
  **not checked**. It is **not usable as found** for the current cuts.

## Sources, layer by layer

OSM below means **OpenStreetMap contributors via Geofabrik**. All OSM rows use the same public
[27 December PBF](https://download.geofabrik.de/asia/vietnam/vietnam-261227.osm.pbf) (opened, data to 21:21:36 UTC). The complete file matched the
[published MD5](https://download.geofabrik.de/asia/vietnam/vietnam-261227.osm.pbf.md5). Its SHA-256 is `7eb1020e…dcf88edd`. The [latest URL](https://download.geofabrik.de/asia/vietnam-latest.osm.pbf) served a byte range
after redirect. [Taginfo](https://taginfo.geofabrik.de/asia:vietnam) returned HTTP 429, so its counts are **not checked**.

| Layer | US source today | Proposed source and publisher | Licence | Anonymous access and checks |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), ESA / Airbus via Sinergise | WorldDEM-30 | **opened** · AWS index and TIFF headers without keys |
| Water (`water.sqlite`) | USGS NHD | OSM rivers, canals, tidal waterways and water polygons | ODbL 1.0 | **opened** · public PBF, 39,632 `natural=water` |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, weirs, reservoirs and dykes | ODbL 1.0 | **opened** · public PBF, 1,284 dams, 215 weirs, 3,351 reservoirs, 45 dykes |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), WorldCover consortium | CC BY 4.0 | **opened** · unsigned AWS grid and map headers |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM outlines and heights where supplied | ODbL 1.0 | **opened** · public PBF, 1,285,210 objects with `building`, heights **not checked** |
| Places (`places.sqlite`) | GNIS, Census gazetteers and OSM | OSM names, HDX COD-AB via OCHA for region geometry | ODbL 1.0 / CC BY 3.0 IGO | **opened** · public PBF and ZIP, separate inputs |
| Roads (base map) | OSM | OSM road network | ODbL 1.0 | **opened** · public PBF, 3,255,750 objects with `highway`, including nodes |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps | Partial OSM `addr:*` only, defer the index | ODbL 1.0 | **opened** · public PBF, 76,298 objects with both non-empty house number and street |
| POIs (`national.sqlite`, `poi`) | OSM | OSM amenities, emergency services, shops and refuges | ODbL 1.0 | **opened** · public PBF, local SQLite probe below |

**What was counted.** Tag counts use all nodes, ways and relations in the uncut extract, including any spillover.
They count objects with a key or exact tag, before deduplication. A site may have several objects. A building
key does not guarantee a usable polygon. The database counts above and below instead use the national box,
place and help-point rules and unique indexes. Neither set measures the share of real facilities covered.

**Terrain and crops.** The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) describes registered access. The
[AWS documentation](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) describes a public surface model, including canopy and buildings. Ocean cells
can be absent. All 63 one-degree cells containing a selected ADM1 vertex occur in the
[GLO-30 index](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt). For [WorldCover on AWS](https://registry.opendata.aws/esa-worldcover-vito/), all 14 corresponding three-degree cells occur in
the [grid](https://esa-worldcover.s3.eu-central-1.amazonaws.com/esa_worldcover_grid.geojson). For each product three anonymous requests returned HTTP 206 with a TIFF signature in
bytes 0–4095, including [N16 E107](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N16_00_E107_00_DEM/Copernicus_DSM_COG_10_N16_00_E107_00_DEM.tif) and [N15 E105](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N15E105_Map.tif) near Huế (opened). Interior-only cells,
full raster downloads, voids and accuracy are **not checked**. A surface model is a poor basis for inferring
flood safety. WorldCover's 10 m cropland class cannot distinguish rice, orchards or berries. Keep it as land
cover if the maintainers want that layer. Leave the existing US crop kinds empty.

### National sources and gaps

- [data.gov.vn](https://data.gov.vn/) failed DNS resolution and [the former MONRE site](https://monre.gov.vn/) failed certificate
  verification. Terms and anonymous data access there are **not checked**. MONRE and the Ministry of Agriculture
  and Rural Development
  [merged in 2025](https://xaydungchinhsach.chinhphu.vn/trien-khai-de-an-thanh-lap-bo-nong-nghiep-va-moi-truong-119250220121252904.htm). [Decree 355/2026/NĐ-CP](https://xaydungchinhsach.chinhphu.vn/nghi-dinh-so-355-2026-nd-cp-quy-dinh-chuc-nang-nhiem-vu-quyen-han-co-cau-to-chuc-cua-bo-nong-nghiep-va-moi-truong-119260913133014233.htm) and the
  [department's own page](https://dosmvn.mae.gov.vn/en/Pages/lien-he.aspx) identify the surveying and mapping department (DOSM) under the
  Ministry of Agriculture and Environment (MAE), all **opened**.
- [DOSM's administrative map](https://dosmvn.mae.gov.vn/Pages/chi-tiet-tin-tuc.aspx?ItemID=2110) describes a 1:1,000,000 online map and PDF. Its
  [fees article](https://dosmvn.mae.gov.vn/luat-do-dac-va-ban-do/quy-dinh-moi-ve-thu-phi-su-dung-thong-tin-du-lieu-do-dac-va-ban-do-2070.htm) covers some mapping products (both **opened**). The
  [geospatial portal](https://vnsdi.mae.gov.vn/home) returned a JavaScript shell. Vector downloads, access conditions and
  redistribution rights there are **not checked**. **Not usable as found.** The HDX release has its own licence.
- [Article 43 of the consolidated Law on Electronic Transactions](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/185-vbhn-vpqh.signed.pdf) (p. 21, **opened**) allows
  free access without identification and attributed reuse, including commercial reuse, of data an agency has
  released as open, subject to other law. [Decision 4135/QĐ-BNNMT](https://dinre.mae.gov.vn/van-ban-446.htm) and its
  [dataset lists](https://snn.quangngai.gov.vn/upload/2006768/20261106/2_DT_QD_ban_hanh_Danh_muc_du_lieu_mo_va_Dich_vu_du_lieu_mo_BNNMT_v3_3__6d21f.pdf) (**opened**) describe publication with metadata and a licence. Listings such as
  dyke lengths and dam safety reports cannot locate individual structures. The most promising entry is
  *Bản đồ phân bố công trình thủy lợi* (Annex I, V.9, p. 12), which lists GeoJSON among the formats.
  The actual layer and its licence are **not checked**, so it is **not usable as found**. Credit for the listing
  goes to [the ministry’s digital transformation department](https://dinre.mae.gov.vn/van-ban-446.htm) (http://dinre.mae.gov.vn/).
- The [MAE catalogue](https://dulieu.mae.gov.vn/data?kind=Open) and [terms preview](https://dulieu.mae.gov.vn/terms) (**opened**, marked DEMO) distinguish
  account-free open downloads with licence acceptance from [API access](https://dulieu.mae.gov.vn/apis) requiring an account,
  an approved application and credentials. The footer's licence link led to a [fee schedule](https://dulieu.mae.gov.vn/pricing).
  The [reservoir ZIP listing](https://dulieu.mae.gov.vn/downloads/01a1b05b-ba0a-78b9-857c-33c9a8ed7e74), `SYNC-TNN-005`, labels the data CC BY 4.0 but explicitly calls it
  a simulated sample. **Not usable as found** for real reservoirs. The ZIP itself was **not checked**.
- [Overture's attribution list](https://docs.overturemaps.org/attribution/) (**opened**) had no Vietnam entry in Addresses. Release rows were
  **not checked**. There is no verified national house-point source in this proposal. A postcode directory
  or a building outline alone cannot establish a street address.

### Help points

| OSM tag | Full PBF | Matching class in national box |
|---|---:|---:|
| `amenity=hospital` | 1,886 | 1,884 |
| `amenity=clinic` | 761 | 761 |
| `amenity=pharmacy` | 2,911 | 2,910 |
| `amenity=police` | 1,175 | 1,174 |
| `amenity=fire_station` | 114 | 114 |
| `amenity=drinking_water` | 119 | 119 |
| `amenity=shelter` | 998 | 141 |
| `emergency=ambulance_station` | 7 | 6 |
| `emergency=defibrillator` | 2 | no class in the regional extractor |

These columns have different inclusion rules. [The regional tool](../tools/build_places_region.py) takes nodes
and assembled areas, gives a named place priority over a POI on the same object and applies a shelter filter.
Sixteen shelters explicitly say `shelter_type=public_transport`. The stored shelter class can include huts.
Do not present it as a list of evacuation centres. Keep water tanks, non-potable points and drinking water
separate. A dam tag does not establish a safe crossing, and a hospital pin does not confirm emergency care.

Only **two** objects in the whole file carried the AED tag. A national AED register, public access, working
condition and hours are **not checked**. Preserve access and location details in any later AED work. Separately,
[government guidance](https://xaydungchinhsach.chinhphu.vn/nhung-dieu-can-biet-ve-tong-dai-112-so-dien-thoai-tiep-nhan-thong-tin-va-noi-dung-thong-tin-ve-su-co-tham-hoa-119250714134442873.htm) (**opened**, www.chinhphu.vn) describes 112 as the round-the-clock national
emergency line, with relevant calls transferred to 113, 114 or 115. Changing emergency content is outside this proposal.

## How addresses are written

### Reading current and older addresses

Start with the recipient. Read a room or flat and block if present, then the house number and street,
the ward or commune and the province or centrally governed city. Add the postcode to the right of that last
name, separated by at least one space. For international post put `VIET NAM` on a final line.

| Form | Order or example |
|---|---|
| Two-tier | `Số nhà + Đường/Phố, Phường/Xã/Đặc khu, Tỉnh/Thành phố 12345` |
| Older | `Số nhà + Đường/Phố, Phường/Xã, Quận/Huyện, Tỉnh/Thành phố 12345` |
| Nested lane | `Số 1, ngách 15, ngõ 333, phố Bạch Mai` (illustrative rendering of the older UPU example) |
| Rural or multi-unit | Preserve a hamlet or village such as `xóm`, `thôn` or `ấp` when supplied instead of a street. Keep room, floor and block separate from house number. |

The first two rows use placeholder postcodes. [Vietnam Post](https://vnpost.vn/en/hoat-dong-nganh/buu-dien-viet-nam-khong-gian-doan-khong-phat-sinh-chi-phi-cho-nguoi-dan-khi-thay-doi-dia-gioi-hanh-chinh) accepted both administrative formats during
the changeover. Keep former district names as optional qualifiers. The [UPU sheet, Viet Nam](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/vnmEn.pdf)
(**opened**, May 2021) is useful for lanes, villages and sub-units but predates the reform. Follow the
[ministry's two-tier update](https://mst.gov.vn/sua-doi-ma-buu-chinh-quoc-gia-theo-he-thong-don-vi-hanh-chinh-2-cap-19725101515084996.htm) of 24 August 2025, Decision 2334/QĐ-BKHCN, for the change in postal units
(both Vietnamese sources **opened**, ministry credit https://mst.gov.vn).

- **House numbers.** The [government text of Circular 08/2024/TT-BXD](https://xaydungchinhsach.chinhphu.vn/toan-van-du-thao-thong-tu-quy-dinh-danh-so-va-gan-bien-so-nha-119240513214012937.htm) and the
  [2026 consolidation](https://moc.gov.vn/Images/FileVanBan/BXD_05-VBHN-BXD_13022026.pdf) (opened, the latter via indexed text after a TLS failure) distinguish a
  lane off a street, *ngõ* or *kiệt*, from a branch off that lane, *ngách* or *hẻm*. Unnamed branches may take
  a number from the parent road. Keep labels and nesting order. Infill numbers include `20A` and `20-1`.
  Preserve the distinction between those, a block such as `A10` and a floor–flat pair such as `21 – 05`.
  [Đắk Lắk's postal guidance](https://daklak.gov.vn/documents/10181/1236505/952.pdf) (opened) includes `294/15 Hùng Vương`. In the PBF, 7,528 of
  86,042 objects with `addr:housenumber` use a slash. Preserve each segment without guessing its meaning.
- **Postcodes.** [National structure](https://mabuuchinh.vn/default.aspx?newsid=9&page=newsdetail) and [writing instructions](https://mabuuchinh.vn/default.aspx?newsid=10049&page=newsdetail) (opened) specify five digits.
  Keep them as a string, including a leading zero. The [former six-character system](https://mst.gov.vn/viet-nam-nhat-ban-trao-doi-kinh-nghiem-ve-ma-buu-chinh-197136691.htm) was
  [replaced on 1 January 2018](https://vnpost.vn/vi/hoat-dong-nganh/danh-sach-ma-buu-chinh-cac-tinh-thanh-moi-ra-nam-2018) (opened). Retain six-digit values as legacy search input only. Never take
  the first five digits as a conversion. Vietnam Post's 2018 explanation assigned the first digit to a zone,
  the first two to a province or city, the first three or four to a district and the full five to a destination.
  Do not reconstruct today's administrative path from those historical prefixes. Of 5,122 `addr:postcode`
  tags, 418 fit neither digit pattern.
  [Consolidated text 34/VBHN-BKHCN](https://mic.mediacdn.vn/document/2026/12/16/vbhn-thong-tu-07-2017-tt-bttttsigned-17973833131261604841378.pdf) (opened, articles 3 and 6) allows several predecessor
  codes after a merger. Postal service points can also have codes. Recheck the rules before implementation,
  as the note on article 5 gives a repeal date of 20 January 2027. The [postal directory](https://mabuuchinh.vn/Images/danhbamabuuchinhquocgia.pdf)
  answered an anonymous range request. Bulk reuse rights were **not checked**, so it is **not usable as found**.

### Spelling and search

Preserve the supplied Vietnamese in NFC for display and rank exact spelling first. A second search key should
case-fold, map `đ` to `d` explicitly, decompose with NFD and remove the Vietnamese combining marks. NFD on
its own does not change `đ`. Fold `ă â đ ê ô ơ ư` to `a a d e o o u`, including capitals. The five tone
marks are grave (*huyền*, à), acute (*sắc*, á), hook above (*hỏi*, ả), tilde (*ngã*, ã) and dot below
(*nặng*, ạ). The level tone is unmarked. Handle stacked marks such as `ắ`, `ễ` and `ợ` in both precomposed
and decomposed input (PCGN p. 3, opened). Thus `Đường Nguyễn Huệ` becomes `duong nguyen hue` and
`Đắk Lắk` becomes `dak lak`. Distinct names can fold together. Never use the folded key as an identity.

Keep `name`, `name:vi`, `name:en`, local-language names and attested aliases searchable without forcing other
scripts through ASCII. For example, the scratch place rows showed `Huế` with `順化` and `Hương Thuỷ` with
`Huong Thuy`. The current regional tool picks one additional name, preferring Chinese, and has no explicit
`name:vi` fallback. A Vietnamese index could try contextual variants of `Đ.`, `P.` and `TP.` while retaining
the original. `P.` alone is ambiguous between *phố* and *phường*.

These are calls to [engine/address_search.py](../engine/address_search.py) at `7abe0b4`, with synthetic inputs.

| Input | Current result |
|---|---|
| `Đường Lê Lợi`, `Hà Nội`, `Đắk Lắk` | `normalize()` yields `ng l l i`, `h n i`, `k l k`. The ASCII filter breaks words. |
| `12A Đường Nguyễn Huệ, TP Hồ Chí Minh 70000` | `_parts()` keeps `12A` and `70000`, but the remaining words become `ng nguy n hu tp h ch minh`. |
| `12/3/5 Nguyễn Trãi` | `is_address_query()` rejects the slashes and `_parts_de()` returns no parse. |
| `Số 12 ngõ 5` | The number-first check fails. The German parser takes `5` as the house number. |
| `12 Nguyen Hue CT 70000` | `_parts()` treats `CT` as Connecticut and `70000` as a ZIP. With `700000` the six digits stay in the words. |

`find_addresses()` dispatches to `us` or `de-1` indexes. A missing norm defaults to US rules. A new scheme
would need matching builder and reader support. [tools/build_addresses.py](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, truncates postcodes to five characters and region strings to two,
and requires a street and number. None of those rules should silently supply a Vietnamese index.

## Licences and attribution

The following pages and licence texts were **opened**. Keep the notices with the offline data as well as a
visible map credit. Keeping the inputs separate also makes it possible to review the terms of a combined
database before distribution.

- **OpenStreetMap, share-alike for derivative databases.** Use “© OpenStreetMap contributors” and identify
  the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Preserve notices, include the licence or URI, and offer recipients
  the machine-readable derivative database or the complete changes needed to recreate it under the licence
  (§§4.2–4.6). See [Copyright and License](https://www.openstreetmap.org/copyright/en) and the [OSMF attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
- **HDX, [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode), no share-alike.** The licence comes from the specific dataset record.
  Retain notices and link both source and licence. Proposed credit, since no fixed sentence was found —
  “Viet Nam - Subnational Administrative Boundaries (18 February 2026). Vietnam Department of Surveying, Mapping and Geographic Information - Ministry of Agriculture and Environment, via FAO and OCHA Field Information Services Section (FISS) on HDX. Adapted into region boxes. CC BY 3.0 IGO.”
- **Copernicus, [GLO-30-F licence](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), pp. 22–24, no share-alike.** Article 6 requires the
  applicable source notice and a liability statement. Avoid endorsement and pass the obligations on to
  subsequent distributors.

  Unmodified data — “© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.”

  Modified terrain — “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”

  In either case — “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”

- **WorldCover, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Use the [2021 map credit](https://esa-worldcover.org/en/data-access) —
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Include the [dataset citation](https://doi.org/10.5281/zenodo.7254221), retain supplied notices, link the licence and state changes.
- **Natural Earth, [public domain](https://www.naturalearthdata.com/about/terms-of-use/), no share-alike.** Optional credit “Made with Natural Earth.”
  The comparison file is unnecessary for the pilot.

## Suggested first pilot build

Start with **Huế**, domestic code `46`, HDX `VNM.011`. The historical `VN-26` is a reference only.
Huế has one polygon, no holes and only two overlapping padded neighbours. It tests stacked accents, alias
handling and spillover without a first-level merger in 2025. Use a local output directory and pin two inputs.

1. Check both the HDX archive hash and the extracted ADM1 hash in `bbox_source`. Select the Huế feature by
   parent, level and P-code. Verify the name and source ID `VN46`. Keep the padded box
   `106.88,15.84,108.35,16.90` as the initial filter.
2. Check the full digest of `vietnam-261227.osm.pbf` in `osm_extract`. Retain that snapshot with the build
   receipt since dated links can expire. Use the existing place and POI rules. Test each point or stored area
   centroid against the polygon before assigning the city label. Keep the box counts for comparison.

| Huế test | Places | Help points | `places.sqlite` | `national.sqlite` with POIs only |
|---|---:|---:|---:|---:|
| Padded box | 623 | 1,449 | 155,648 bytes | 167,936 bytes |
| Inside polygon | 310 | 362 | 94,208 bytes | 57,344 bytes |

Expect about **148 KiB** for the two polygon-filtered databases on this snapshot. These are local measurements
using pyosmium 4.4.0, the repository's `Extract` node and area handlers and `open_dbs` schemas, a prefilter
on candidate tag keys, and horizontal ray crossing for point membership. The SQL counts follow unique-key
insertion. SQLite quick checks passed. Running the unchanged regional builder for the Huế box independently gave the
same stored rows and sizes. Its console reports 1,452 POI candidates before duplicate removal, a difference
of three. The pilot should test a known point on each side, boundary ties, retained accents and
duplicate-free reruns. A centroid can fall outside a complex area, so inspect border features before
expanding the method.

Leave streets, raster layers, buildings, address indexes, new emergency classes, Setup, publication and
boundary policy outside the first builder PR. These two files alone cannot serve as a complete street map.
