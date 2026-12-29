# Detailed maps for South Korea: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) for the Republic of Korea. It follows
[REGIONS.md](REGIONS.md), [REGIONS-AE.md](REGIONS-AE.md) and [REGIONS-NL.md](REGIONS-NL.md). It makes no decision.
No code reads [regions-kr-proposed.json](regions-kr-proposed.json). Nothing here ships or changes a build.

**How things were checked.** On 28 December 2026 an AI assistant read public pages, tried downloads and APIs without
an account or key, inspected this checkout at `a6f85ba` and ran its regional place builder in a scratch directory.
Dates here are the build machine's dates. Some Korean servers already showed 29 December local time.

- **opened** means the named page, response or file was read. A header probe establishes access to those bytes only.
- **search only** means a result was visible but the underlying page could not be read.
- **not checked** identifies the missing test or evidence, including inaccessible endpoints without usable text.

Four findings shape the proposal.

- **One national download is enough for a first experiment.** A 283 MiB OpenStreetMap extract produced a 12.4 MiB
  place finder and help-point database. Across 17 padded rectangles the same 73,730 help rows give 203,765 hits.
- **The boundary file has 17 divisions. The current register has 16.** Jeonnam and Gwangju merged in July.
  Even unchanged names can hide changed boundaries.
- **A download and a right to republish are separate checks.** Korea's survey export rules matter even for a
  national map marked for commercial reuse. The global sources below have their own licences.
- **Hangul works in the place index.** The current builder drops useful English aliases. Both address normalizers
  discard Hangul, and the public road-address text and entrance coordinates have different access rules.

## What a region is

Propose **one `KR` map**, using the South Korea extract as the first input. Keep the boxes below for comparison and
tests. Splitting a future street or building layer could help smaller devices. Measure that layer first. A provincial
split would require current outlines, rules for ownership of border features and checks for missing islands.

The Ministry of the Interior and Safety (MOIS) still lists Gwangju and Jeonnam separately in its English
[Cities and Provinces in Korea](https://www.mois.go.kr/eng/sub/a03/citiesProvinces/screen.do) directory. Its [November 2026 resident register](https://jumin.mois.go.kr/statMonth.do) has 16 rows
below the national total. Both **opened**. [Article 7 of the special act](https://jeonnam.go.kr/boardDown.do?boardId=tronix&fileLinkSeq=1&fileLinkTp=F&seq=358) and the
[MOIS change notice](https://www.mois.go.kr/frt/bbs/type010/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000008&nttId=126845) (**opened**) resolve the discrepancy. On 1 July 2026 the former 광주광역시 and
전라남도 became 전남광주통합특별시, [Jeonnam-Gwangju Special Metropolitan City](https://www.jeonnam.go.kr/M6691/boardView.do?boardId=M6691&menuId=jeonnam0101120200&pageIndex=7&seq=591) (**opened**).

That leaves Seoul, the new special metropolitan city, five metropolitan cities, Sejong Special Self-Governing City,
five provinces and three special self-governing provinces. The [December 2026 PCGN factfile](https://assets.publishing.service.gov.uk/media/6b2942d21be320b21c2911d2/South_Korea_Toponymic_Factfile.pdf), pp. 3–5,
confirms the breakdown. [Microdata Integrated Service](https://mdis.mods.go.kr/eng/pageLink.do?link=mdisDataService) uses **Gangwon State**, **Jeonbuk State** and
**Jeju Special Self-Governing Province** (both **opened**). Keep the Hangul names and older search forms, including
강원도 and 전라북도, even when today's register uses 강원특별자치도 and 전북특별자치도.

### Codes

All 17 `shapeISO` fields agree with the [secondary ISO 3166-2:KR list](https://en.wikipedia.org/wiki/ISO_3166-2:KR) (**opened** via the web reader).
PCGN gives codes for the 15 continuing units, including **`KR-50` for Sejong**, and a dash for the merged city.
[ISO's own register](https://www.iso.org/obp/ui/#iso:code:3166:KR) was **not checked** beyond HTTP 403. The JSON preserves the historical identifiers
in `regions` and uses `code: null` for the combined entry in `grouped`. Retire `KR-29` and `KR-46` from any current
picker pending confirmation of the replacement code.

Checked both 52-entry lists in this checkout. `KR`, all 17 full codes and all their two-digit suffixes have **zero
collisions** with `STATE_CODES` in `engine/address_search.py` or `NAMES` in `packaging/state_maps.py`. Keep the prefix.
`engine/setup/manifest.py` accepts hyphens and digits for maps. Address index IDs there and index carry-over in
`engine/setup/install.py` require `[A-Z]{2}`. Only `KR` fits. A free identifier does not register a new country
in the pack tools.

### Boxes

[geoBoundaries gbOpen KOR ADM1](https://www.geoboundaries.org/api/current/gbOpen/KOR/ADM1/) and its [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/KOR/ADM1/geoBoundaries-KOR-ADM1.geojson) **opened** anonymously.
`KOR-ADM1-68945753` represents 2021, built 2 November 2026 from Natural Earth. The file is 208,230 bytes,
SHA-256 `1054a8cb…ae0aff2b` (full digest in the JSON). Each raw box takes the extrema of every vertex of every
ring, longitude first in degrees. Pieces count Polygon parts including islands, excluding holes. Totals count
parts before dissolving. The JSON keeps the source precision. This table displays five decimals.

Apply the same ±0.15° as `map_sets.state` and `state_box()` in `packaging/build_packs.py`, here to boundaries in
place of US ZIP centres. Then round west and south down, east and north up to 0.01° from the unrounded values.
Both boxes read **west, south, east, north**. The last row combines two earlier rows and adds no land.

| Code | Name | Korean | Pieces | Raw box | With 0.15° margin |
|---|---|---|---:|---|---|
| `KR` | South Korea | 대한민국 | 67 | 124.61362, 33.19758, 130.92066, 38.62434 | 124.46, 33.04, 131.08, 38.78 |
| `KR-11` | Seoul | 서울특별시 | 1 | 126.79374, 37.42831, 127.19475, 37.68313 | 126.64, 37.27, 127.35, 37.84 |
| `KR-26` | Busan | 부산광역시 | 1 | 128.95036, 35.04365, 129.19927, 35.27157 | 128.80, 34.89, 129.35, 35.43 |
| `KR-27` | Daegu | 대구광역시 | 1 | 128.47529, 35.76828, 128.76230, 36.00933 | 128.32, 35.61, 128.92, 36.16 |
| `KR-28` | Incheon | 인천광역시 | 2 | 126.35551, 37.36439, 126.79581, 37.55202 | 126.20, 37.21, 126.95, 37.71 |
| `KR-29` (former) | Gwangju | 광주광역시 | 1 | 126.82288, 35.15008, 127.00582, 35.25459 | 126.67, 35.00, 127.16, 35.41 |
| `KR-30` | Daejeon | 대전광역시 | 1 | 127.21899, 36.23321, 127.48228, 36.48062 | 127.06, 36.08, 127.64, 36.64 |
| `KR-31` | Ulsan | 울산광역시 | 1 | 128.98771, 35.31572, 129.46728, 35.68219 | 128.83, 35.16, 129.62, 35.84 |
| `KR-41` | Gyeonggi-do | 경기도 | 10 | 124.61362, 36.87894, 127.83109, 38.21304 | 124.46, 36.72, 127.99, 38.37 |
| `KR-42` | Gangwon State | 강원특별자치도 | 1 | 126.96606, 36.61174, 129.47389, 38.62434 | 126.81, 36.46, 129.63, 38.78 |
| `KR-43` | Chungcheongbuk-do | 충청북도 | 1 | 127.21170, 35.97522, 128.65027, 37.21827 | 127.06, 35.82, 128.81, 37.37 |
| `KR-44` | Chungcheongnam-do | 충청남도 | 2 | 126.12818, 35.98093, 127.61901, 37.05541 | 125.97, 35.83, 127.77, 37.21 |
| `KR-45` | Jeonbuk State | 전북특별자치도 | 2 | 126.25050, 35.27663, 127.91853, 36.13263 | 126.10, 35.12, 128.07, 36.29 |
| `KR-46` (former) | Jeollanam-do | 전라남도 | 31 | 125.08969, 34.00576, 127.81813, 35.46202 | 124.93, 33.85, 127.97, 35.62 |
| `KR-47` | Gyeongsangbuk-do | 경상북도 | 2 | 127.78872, 35.53018, 130.92066, 37.54584 | 127.63, 35.38, 131.08, 37.70 |
| `KR-48` | Gyeongsangnam-do | 경상남도 | 8 | 127.61209, 34.61046, 129.26884, 35.88706 | 127.46, 34.46, 129.42, 36.04 |
| `KR-49` | Jeju Special Self-Governing Province | 제주특별자치도 | 1 | 126.16114, 33.19758, 126.95362, 33.56380 | 126.01, 33.04, 127.11, 33.72 |
| `KR-50` | Sejong | 세종특별자치시 | 1 | 127.05977, 36.44124, 127.36135, 36.69157 | 126.90, 36.29, 127.52, 36.85 |
| — | Jeonnam-Gwangju Special Metropolitan City | 전남광주통합특별시 | 32 | 125.08969, 34.00576, 127.81813, 35.46202 | 124.93, 33.85, 127.97, 35.62 |

**Cross-check.** The [gbOpen ADM0 file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/KOR/ADM0/geoBoundaries-KOR-ADM0.geojson) (**opened**) agrees to five decimals but shares the same
source. [Geofabrik's extract polygon](https://download.geofabrik.de/asia/south-korea/south-korea.geojson) (**opened**) spans 124.3188, 32.36076, 132.3386, 38.64966.
It includes sea. The actual place rows span 124.63462, 33.11798, 131.86541, 38.59849. Even the padded ADM1 envelope
loses two place rows and one help point to the east. Do not silently crop the national OpenStreetMap extract (PBF) to that envelope.

**Overlap.** Of 136 pairs of padded boxes, 47 overlap by positive area. The padded Gyeonggi box contains both
the raw Seoul and Incheon boxes. A rectangular cut also fills holes such as the one for Gwangju
in the South Jeolla geometry. As a second test, take the 17,261 MOIS shelter rows marked in use with coordinates
(see below), assign the first word of the lot address as the source label and test every point against all
17 padded rectangles. There are 48,898 hits. Of the 17,261 rows, 14,862 hit multiple boxes.

| Padded box | Rows with that label inside | Other labels inside | Own label outside |
|---|---:|---:|---:|
| Seoul | 2,899 | 3,495 | 0 |
| Incheon | 676 | 2,476 | 119 |
| Sejong | 178 | 1,028 | 0 |
| Jeju | 452 | 0 | 3 |

This is a test of these records, not an estimate of all addresses. The file still includes 19 in-use, located
rows labelled 전라남도. Four Daegu-labelled rows in Gunwi miss the Daegu box, consistent with the
[1 July 2023 transfer](https://www.law.go.kr/flDownload.do?flSeq=138358149) (**opened**). Date the crosswalk used for any later split.

### Islands and borders

The [National Atlas of Korea on islands](https://nationalatlas.ngii.go.kr/pages/page_4076.php), [its account of the DMZ](https://nationalatlas.ngii.go.kr/pages/page_3860.php), the
[Incheon island portal](https://isum.incheon.go.kr/isleInfo.do?isle=186&key=2407020007) and the PCGN factfile above were **opened**. The coordinates here are coverage
tests. No political or maritime boundary, route, right of passage or access to a restricted area follows from a box.

- Jeju's one source polygon covers the main island. The margin reaches Marado (trial place at 33.118° N) but
  misses Chuja-myeon (33.964° N), including all three omitted Jeju shelter rows.
- Baengnyeongdo (백령도) belongs to Incheon's Ongjin-gun. Its trial point at 124.675° E lies far west of the
  Incheon box. The western polygons in this file are under Gyeonggi.
- The second Gyeongsangbuk-do polygon spans 130.806–130.921° E and includes Ulleungdo. The Liancourt Rocks
  (Dokdo / Takeshima) near 131.87° E are administered by South Korea and claimed by Japan. The extract includes
  features there. The ADM1 file stops short. Retain the discrepancy for explicit review.
- Near the Military Demarcation Line, the DMZ and offshore islands, preserve the provider's extent and provenance.
  A padded box can span the line or reach neighbouring waters. Current maritime limits and an exhaustive inventory
  of exclaves and minor islands were **not checked**.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM means OpenStreetMap contributors via the public
[Geofabrik South Korea download](https://download.geofabrik.de/asia/south-korea.html). Every OSM row below uses the same complete, anonymous
[27 December PBF](https://download.geofabrik.de/asia/south-korea/south-korea-261227.osm.pbf) (**opened**). Raw tag counts cover nodes, ways and relations in that
extract, without deduplication or an administrative cut. A tag can occur on several objects for one facility.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://registry.opendata.aws/copernicus-dem/), ESA / DLR / Airbus | WorldDEM-30 | **opened** · public S3 ranges, 35 TIFF headers |
| Water (`water.sqlite`) | USGS NHD | OSM waterways and water polygons | ODbL 1.0 | **opened** · 29,863 `natural=water` |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, reservoirs and dykes | ODbL 1.0 | **opened** · 653 `waterway=dam`, 42 `man_made=dyke` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), consortium / VITO, 10 m | CC BY 4.0 | **opened** · six public S3 TIFF headers, land cover only |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM outlines and heights | ODbL 1.0 | **opened** · 1,407,697 with `building`, 82,928 also with `height` |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM named places and islands | ODbL 1.0 | **opened** · 23,759 rows built |
| Roads and base map | OSM | OSM, preserve the extract footprint | ODbL 1.0 | **opened** · 2,133,648 with `highway`, including points |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM address tags, [MOIS Juso](https://business.juso.go.kr/jst/jstAddressDownload) for comparison | ODbL for OSM, Juso unresolved | **opened** · 513,374 objects carry both number and street. Text ZIPs public, points by application |
| Help points (`poi` in `national.sqlite`) | OSM | OSM, [MOIS shelters](https://www.data.go.kr/data/15021098/standard.do) and [National Medical Center AEDs](https://www.data.go.kr/data/15000652/openapi.do) separately | ODbL for OSM, portal terms below | **opened** · 73,730 OSM rows built, shelter CSV public via catalogue, AED calls 401 |

**Terrain.** The [AWS listing](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) and [licence](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf) were **opened**. For integer southwest
corners N33–38 × E124–131 inclusive, the listing contains 35 of 48 cells. The 2021 polygons intersect 23 cells
by positive area. All 23 are listed, totalling 611,168,447 bytes by Content-Range. Unsigned GETs for bytes 0–31
returned 206 and a TIFF signature on **all 35**, including [Jeju](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/Copernicus_DSM_COG_10_N33_00_E126_00_DEM/Copernicus_DSM_COG_10_N33_00_E126_00_DEM.tif). Some cells include other countries.
Missing ocean cells do not prove a restriction. The AWS exclusion spreadsheet timed out. Pixel completeness,
voids and coverage outside the tested geometry were **not checked**. This is a surface model. Trees and roofs can
affect elevation.

**Water, crops and buildings.** A water area gives no evidence of drinkability or flood protection. A nationwide
engineering inventory, structural condition and complete footprint coverage were **not checked**. Validate building
polygons and height units before use. The [WorldCover bucket](https://registry.opendata.aws/esa-worldcover-vito/index.html), [example tile](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N33E126_Map.tif) and
[manual, p. 15](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) were **opened**. The six map tiles N33/N36 × E123/E126/E129 total 183,208,191 bytes by
headers. Class 40 describes annual cropland. Woody crops may fall in tree or shrub classes. Do not turn these
classes into rice, orchard, vineyard or berry records. Leave the existing crop layer empty.

### Shelters, AEDs and other help points

- **OSM, opened.** The trial stored 6,628 hospital, 3,118 pharmacy, 3,371 police, 927 fire-station and 747
  drinking-water rows. It kept 387 shelter rows after classification. Of 8,273 raw `amenity=shelter` objects,
  42 explicitly have `shelter_type=public_transport`. Unspecified types say little about civil defence. The
  regional builder accepts certain weather shelters, huts and named shelters. It has no class for the 165
  `emergency=defibrillator` objects. These counts establish neither availability nor emergency capability.
- **MOIS, opened.** From 전국민방위대피시설표준데이터 follow the [file page](https://file.localdata.go.kr/file/civil_defense_shelter_info/info) to
  [민방위대피시설.csv](https://file.localdata.go.kr/file/download/civil_defense_shelter_info/info). Anonymous navigation with referring pages worked (200). A bare landing-page
  request redirected to 403. The 6,463,183-byte CSV decoded as CP949. Of 18,892 records, 17,269 say 사용중,
  1,605 사용중지 and 18 일시중지. Eight in-use rows lack coordinates and one has a future designation date.
  For a later layer check the dates, status and duplicates, use the labelled EPSG:4326 latitude and longitude,
  and preserve the update time. The projected CSV columns say EPSG:5179. The [API](https://www.data.go.kr/data/15155067/openapi.do) describes
  EPSG:5174 and [refused a keyless call](https://apis.data.go.kr/1741000/civil_defense_shelter_info/info?pageNo=1&numOfRows=1) (401).
- **NEMC, opened.** The [national AED standard](https://www.data.go.kr/data/15021103/standard.do) points to the National Medical Center service.
  The FullData form calls the key optional, yet [FullData](https://apis.data.go.kr/B552657/AEDInfoInqireService/getAedFullDown?pageNo=1&numOfRows=1) and [management](https://apis.data.go.kr/B552657/AEDInfoInqireService/getEgytAedManageInfoInqire?pageNo=1&numOfRows=1) both returned
  401 `SERVICE_KEY_IS_NULL`. The application requires a portal login. **Not usable as found** for anonymous
  builds. Authenticated coverage and opening hours were **not checked**. Omit contact names, phone numbers
  and equipment serials. Keep location, access and currency separate from any claim a device works.

## How addresses are written

The [MOIS guide](https://www.juso.go.kr/introduction/RoadAddress?section=section_07), [Seoul government complex address](https://mois.go.kr/frt/sub/a07/map2/screen.do), Korea Post's
[postcode explanation](https://stamp.epost.go.kr/board/board.jsp?cate=&deptcode=&desc=asc&edate=&emonth=&eyear=&id=spsw0401&idx=5817&key=subject&menuID=spsw0401&mode=view&order=&pg=42&sdate=&search=&site=&smonth=&syear=) and [search examples](https://sijang.epost.go.kr/fo/comm/newZipcdPopup.do), and the National Institute of Korean
Language's [The Revised Romanization of Korean](https://www.korean.go.kr/common/download.do?c_file_name=d613c38d-b314-43e7-a501-48a67d99ae0b.pdf&file_path=reportData&o_file_name=The+Revised+Romanization+of+Korean.pdf), p. 17, were **opened**.

- **Road name (도로명주소).** `서울특별시 종로구 세종대로 209`, postcode `03171`. Store the five digits as text.
  Read from large to small, 시·도, applicable 시·군·구 and 읍·면, road, building number. Preserve 대로, 로 and 길
  and numbers inside the road name. From the start of the road, numbering generally uses 20 m intervals, odd
  on the left and even on the right. Keep the main and optional hyphenated sub-number together.
- **Detail.** In `대구광역시 수성구 달구벌대로323번길 56, 705동 1104호`, 323 belongs to the road, 56 identifies
  the building address, 705 the block and 1104 the unit. Also allow a floor (층), any supplied letters in block identifiers
  and parenthetical reference names such as (세종로). Keep any suffix as supplied. A block letter or apartment
  number must not become the main number.
- **Parcel (지번주소).** A legal 동 or 리 and a lot number, e.g. `어진동 307-19`. Preserve the 산 prefix for forest-register
  lots and the main/sub-number distinction ([Decree, Art. 56](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260701&lsiSeq=287259&urlMode=lsInfoR), **opened**). Keep parcel and road keys
  separate and join only through a sourced crosswalk. A lot number cannot be substituted for a building number.
- **Scripts.** In English, `서울특별시 강남구 강남대로10길 109` becomes `109 Gangnam-daero 10-gil, Gangnam-gu, Seoul`.
  Preserve source spellings, including any diacritics. Index NFC Hangul, supplied Latin forms and attested
  variants such as 부산 / Busan / Pusan, with 서울 / Seoul as a second test. Allow optional spaces and hyphens
  in search keys while keeping the display form and number boundaries intact.

### What can actually be downloaded

[Overture's attribution list](https://docs.overturemaps.org/attribution/) (**opened**) has 41 address headings and no Korea entry. Release rows were
**not checked**. The OSM extract has 538,437 objects with `addr:housenumber`, including 513,374 with
`addr:street`. These can include multiple representations of a building and say little about unit coverage.

The MOIS [Juso catalogue](https://business.juso.go.kr/jst/jstAddressDetailsSearch), [monthly downloads](https://business.juso.go.kr/jst/jstAddressDownload), [application](https://business.juso.go.kr/jsm/JsmAddressInfoAplyWrite) and
[updates guide](https://business.juso.go.kr/jst/jstAddressLinkage) were **opened**, including their JavaScript. The anonymous catalogue POST returned
`RLS_YN=Y` for Korean road-address text (1) and the English database (10). Querying the monthly listing for
December returned November 2026 as the latest full month. Both nationwide requests returned 200 and a ZIP
signature without login or key. Content-Length was 92,218,998 bytes for Korean and 101,097,197 for English.
Only the first 64 bytes of each were read. The separate update feed calls for an approval key.

Entrance points (15), building shapes (16), electronic map (26) and coordinate summary (27) had `RLS_YN=N`.
Their application route asks for identity and intended use, with review for restricted products and an overseas
IP warning for electronic maps. Whether a foreign applicant can qualify was **not checked**. No evidence here
establishes a Korean account requirement for the public ZIPs.

[The 2024 English catalogue record](https://www.data.go.kr/data/15050414/fileData.do?recommendDataYn=Y) (**opened**) says 이용허락범위 제한 없음. [Juso terms](https://www.juso.go.kr/Terms)
and their [text module](https://www.juso.go.kr/assets/Terms-93c22505.js) (**opened**, effective 20 August 2026) include downloads in Articles 2 and 6.
Article 15(2) reserves modification, distribution, sublicensing and commercial use of covered material unless
expressly approved. How that interacts with specific data grants requires confirmation. Treat the monthly
archives and spatial products as **not usable as found** for a worldwide offline index.

### What the current search does

Measured by calling `engine/address_search.py` in this checkout. Only US and `de-1` indexes have lookup paths.
`tools/build_addresses.py` always filters to `country = 'US'`, keeps two characters of the region and five of the
postcode. A Korean postcode fits the length. The query order and field meanings still need their own rules.

| Input | Result |
|---|---|
| `서울특별시 종로구 세종대로 209` | `normalize()` and `normalize_de()` leave only `209`. The US test is false and `_parts_de()` returns None. |
| `03171 서울특별시 종로구 세종대로 209` | `_parts()` uses `03171` as the house number and `209` as the only street word. |
| `209, Sejong-daero, Jongno-gu, Seoul 03171` | The comma fails the US number-first test. The German parser takes `03171` as the house number. |
| `Sejong-daero 209-3` | The German parser takes `3` as the house number, putting `209` in the street. |

Address lookup uses normalized columns. The **place finder** separately uses FTS5 `unicode61` and prefix words
in `server.py`. In SQLite 3.50.4, a one-row index of the first example matches `서울*` and `세종*`, but misses
`대로*`, `세종대로209*`, decomposed `서울*` and `Seoul*`. Token prefixes do not supply Korean segmentation,
Unicode normalization or transliteration.

The actual trial also shows an alias problem. `tools/build_places_region.py` takes one alternative, trying Chinese
before English and never explicitly trying `name:ko`. `서울*` returned two city rows, for node and area, but
`Seoul*` returned only 서울 도심, a quarter. `Busan*` and `Sejong*` also missed the cities. Preserve both Korean
and English independently, then test ranking and deduplication before designing a Korean address index.

## Licences and attribution

### Korean sources and export

The [Ministry of Culture's KOGL guide](https://www.mcst.go.kr/site/s_open/kogl/koglType.jsp) and all four ministry certificates were **opened**. Direct
[kogl.or.kr](https://www.kogl.or.kr/info/licenseType1.do) requests disconnected (Types 1–3 **search only**, Type 4 **not checked** there). Use the ministry's
chart and the restrictive conditions where the Type 3 and 4 panels conflict. None of these four adds share-alike.

| Korea Open Government License (공공누리) | Commercial | Changes | Lastbook |
|---|---|---|---|
| [Type 1](https://www.mcst.go.kr/site/s_open/kogl/licenseType.jsp?pTab=1&pType=A) | Yes | Yes | Credit required. Check other rights and export separately |
| [Type 2](https://www.mcst.go.kr/site/s_open/kogl/licenseType.jsp?pTab=1&pType=B) | No | Yes | **Not usable as found** |
| [Type 3](https://www.mcst.go.kr/site/s_open/kogl/licenseType.jsp?pTab=1&pType=C) | Yes | No | **Not usable as found** |
| [Type 4](https://www.mcst.go.kr/site/s_open/kogl/licenseType.jsp?pTab=1&pType=D) | No | No | **Not usable as found** |

The ministry gives this **example** for credit. Fill in the institution, year, type, work, author and source,
link the source online where possible and avoid suggesting endorsement.

> 본 저작물은 'OOO(기관명)'에서 'OO년' 작성하여 공공누리 제O유형으로 개방한 '저작물명(작성자:OOO)'을 이용하였으며, 해당 저작물은 'OOO(기관명), OOO(누리집 주소)'에서 무료로 내려받으실 수 있습니다.

For the MOIS shelter and NMC AED records the actual label is **이용허락범위 제한 없음** (no restriction on scope of
use). [Portal policy](https://www.data.go.kr/ugs/selectPortalPolicyView.do) **opened**. No fixed credit, numbered KOGL type or share-alike requirement was
found on those records. Keep publisher, exact title, link and snapshot date. Check third-party rights, privacy and
export before distribution. Keep any approved official data separate from OSM pending a licence review.

**Survey products.** [Articles 16 and 21](https://www.law.go.kr/LSW/lsLinkProc.do?chrClsCd=010202&datClsCd=010102&gubun=admRul&joNo=001600%2C002100&lsNm=%EA%B3%B5%EA%B0%84%EC%A0%95%EB%B3%B4%EC%9D%98+%EA%B5%AC%EC%B6%95+%EB%B0%8F+%EA%B4%80%EB%A6%AC+%EB%93%B1%EC%97%90+%EA%B4%80%ED%95%9C+%EB%B2%95%EB%A5%A0&mode=10) of 공간정보의 구축 및 관리 등에 관한 법률 (Act on the Establishment
and Management of Spatial Data) and [Article 16 of its Enforcement Decree](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260701&lsiSeq=287259&urlMode=lsInfoR) **opened**, versions
effective 1 July 2026. Maps, specified publications and survey photographs from basic or public surveys generally
require permission from the Minister of Land, Infrastructure and Transport for export unless an exception applies.
Article 14(3) cases have a separate interagency decision route. The smaller-scale-than-1:50,000 exception excludes
digital topographic maps. Specific 1:25,000 and 1:50,000 cases require security review and other conditions.
Scale alone cannot clear a file.

MOLIT's [27 February decision](https://www.molit.go.kr/USR/NEWS/m_71/dtl.jsp?id=95091751) and [13 November follow-up](https://molit.go.kr/USR/NEWS/m_71/dtl.jsp?id=95092596) (**opened**) concern Google's
conditional 1:5,000 approval, including domestic processing, coordinate controls and imagery safeguards. That
decision gives Lastbook no permission. Determine the survey origin and conditions of each proposed export.
No determination for a Lastbook release was obtained.

- **NGII.** [국토교통부 국토지리정보원_수치지도V2.0_20240924](https://www.data.go.kr/data/15059719/fileData.do) **opened**. The NGI file record names KOGL
  Type 1 and requires transfer software. The download portal returned 400. Login, file and permission to export
  were **not checked**. **Not usable as found.**
- **VWorld.** [국토교통부_공간정보오픈플랫폼_(WMS/WFS)](https://www.data.go.kr/data/15058805/openapi.do) and its [metadata](https://www.data.go.kr/catalog/15058805/openapi.json) **opened**. Type 1 plus
  third-party copyright credit. The [training example](https://github.com/V-world/V-world_API_sample/blob/master/%EB%B8%8C%EC%9D%B4%EC%9B%94%EB%93%9C_%EA%B5%90%EC%9C%A1/2026%EB%85%84_%EB%B8%8C%EC%9D%B4%EC%9B%94%EB%93%9C_%EA%B5%90%EC%9C%A1/Readme.md) uses an issued key. The guide and unsigned capabilities
  requests returned 502. Service access, bulk reuse, exact third-party credit and export remain **not checked**.
  **Not usable as found.**

### Global sources

These terms were **opened**. They support distribution subject to the stated conditions. Use the independent
public sources directly and keep their provenance. Do not mix in national survey products on the strength of
these licences.

- **OSM.** Display “© OpenStreetMap contributors” and identify the [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Carry the
  [copyright notice](https://www.openstreetmap.org/copyright/en), [attribution guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and licence information offline. Share-alike
  applies to a publicly used derivative database. Offer it under ODbL in machine-readable form or provide the
  complete changes and method under §4.6, free of charge online. This does not relicense the app.
- **Boundaries.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) says public domain, credit optional (web reader opened, direct 406).
  [geoBoundaries](https://www.geoboundaries.org/index.html) requires its own credit and URL in help or credits. Use
  “geoBoundaries (www.geoboundaries.org) · Made with Natural Earth.” Record the year, source and modification.
  No share-alike indicated for this file.
- **WorldCover.** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike. Link the source and licence and identify any changes.
  The 2021 map credit is “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **GLO-30.** [WorldDEM-30 free licence](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), pp. 22–24. No share-alike. Retain the notices below,
  pass the Article 6 obligations to subsequent distributors and avoid implying endorsement.

| WorldDEM-30 use | Required wording |
|---|---|
| Original | © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. |
| Modified, including resampled relief | produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved |
| Redistribution in either case | The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30 |

## Suggested first pilot build

Start with **`KR`, places and help points only**. Make the first builder PR reproduce the small experiment below
with a pinned input, a Korean and English alias test and a record of what was included. It needs no new data
provider or online runtime. Use the whole extract without `--bbox` and flag edge records for review.

1. Pin `south-korea-261227.osm.pbf`, 296,622,854 bytes, data through 2026-12-27 21:21:36 UTC.
   The [provider checksum](https://download.geofabrik.de/asia/south-korea/south-korea-261227.osm.pbf.md5) matched. SHA-256
   `8bbfba50d2253007975f0515d7e5000dd34b7685c5d010e8e6bb7c912a5d9fcc`. Reject drift if the dated file expires.
   Pin the ADM1 snapshot only for the coverage comparison.
2. Run `tools/build_places_region.py` with that file, `--region "South Korea"` and an empty, isolated `--out`
   directory. With pyosmium 4.4.0 and SQLite 3.50.4, both databases passed `PRAGMA quick_check`. The CLI
   counted 73,733 candidate POIs. Counting stored rows after `INSERT OR IGNORE` gives the figures below.
3. Check 서울 / Seoul, 부산 / Busan and 세종 / Sejong against city rows. Test Jeju, Chuja, Marado, Baengnyeongdo
   and Ulleungdo. Inspect the three records outside the padded country box. Confirm the ODbL notice is available
   offline and compare reruns for duplicate rows.

| Trial output | Stored rows | Bytes | Hits summed across the 17 padded boxes |
|---|---:|---:|---:|
| `places.sqlite` | 23,759 | 4,788,224 | 55,030 |
| `national.sqlite` (POIs only) | 73,730 | 8,220,672 | 203,765 |

Budget about **13 MB** before adding aliases. This measures the two SQLite files only. The trial built no road
geometry or installable map. Leave packaging, Setup, the full basemap, terrain, water, crops, buildings, Korean
house search and official emergency imports for later decisions. Full pack size and installed-app behaviour
were **not checked**.
