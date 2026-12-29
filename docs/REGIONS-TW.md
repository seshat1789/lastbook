# Detailed maps for Taiwan (臺灣) — a proposal

This proposal for discussion follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). The recommendation is
**one `TW` download**, starting with place search and help points. It leaves the decision to the maintainers.
The [companion JSON](regions-tw-proposed.json) also gives the 22 county and city cuts. No code reads it.
Nothing here ships or changes the app, engine or build.

## How things were checked

On **28 December 2026** an AI assistant read the linked sources, made anonymous requests and ran the existing
place builder in a scratch directory at `a6f85ba`. **opened** means the named page, response, file or licence was
read. **search only** means a search result was visible but the underlying statement could not be read on the page.
**not checked** identifies the missing test or content, including blocked downloads. A catalogue can be open while
its data file is unreachable. The JSON gives source URLs, versions, access tests and licence details.

- **A split would multiply records.** Putting every trial row in every padded box that contains it takes 3.90
  times as many place and POI rows as keeping the extract once.
- **The outline and the download differ.** The official county file has 695 polygon parts. Geofabrik's published
  outline omits 120 of them. Even a very large bounding box cannot recover missing data.
- **Place search loses useful names.** In this extract 14,760 objects with a `place` tag have a Chinese
  `name:zh` equal to `name` and a different English name. The regional builder can skip that English alias.
- **Two emergency files are readable.** The portal supplied 5,973 shelter rows and 11,075 AED identifiers.
  Neither file establishes that someone can reach or use a facility now.

## What a region is

The [Office of the President's local government list](https://www.president.gov.tw/page/106) (**opened**) gives six special municipalities
(直轄市), three cities (市, often called provincial cities) and thirteen counties (縣) at the first level of local
self-government. Provinces no longer serve as a level of local self-government. Taipei, New Taipei, Taoyuan,
Taichung, Tainan and Kaohsiung are the special municipalities. Keelung, Hsinchu City and Chiayi City are the
three cities. Keep Hsinchu and Chiayi cities separate from the counties of the same name.

For a reader travelling between Taipei and New Taipei, one map keeps both sides of the street available. The
[Geofabrik Taiwan download](https://download.geofabrik.de/asia/taiwan.html) (**opened**) is a single 340,658,292-byte input. The first two output
tables and their indexes take 7.30 MiB in SQLite. Roads, elevation, buildings and addresses will cost more.
Revisit the split after measuring those layers. If smaller installs are needed, filter by the source's county code
or point in polygon and keep any deliberate overlap separate.

### Codes

Use `TW` for the map and the full ISO 3166-2:TW codes below for subdivisions. The [g3n-data listing](https://g3n-data.com/subdivisions/taiwan/)
and [second transcription](https://en.wikipedia.org/wiki/ISO_3166-2:TW) were **opened**. All 22 identifiers also occur in the
geoBoundaries `shapeISO` field. [ISO itself](https://www.iso.org/obp/ui/#iso:code:3166:TW) returned HTTP 403, so the primary table was **not checked**.

Compared with all 52 entries in each of `STATE_CODES` in [address_search.py](../engine/address_search.py) and
`NAMES` in [state_maps.py](../packaging/state_maps.py), `TW`, all full IDs and all bare three-letter suffixes,
including `TXG`, `TPE` and `KHH`, have **zero exact collisions**. Cutting suffixes to two letters would collide
with Illinois (`ILA` → `IL`), Michigan (`MIA` → `MI`), Tennessee (`TNN` → `TN`) and Texas (`TXG` → `TX`).
Cutting a full code would turn every subdivision into `TW`.

`Lastbook-Map-TW.zip` and `addresses/TW.sqlite` would therefore have distinct names. Map IDs can contain hyphens.
Address-index IDs in `engine/setup/manifest.py` and files carried over in `engine/setup/install.py` still require
two uppercase letters. `TW` fits that rule, `TW-TPE` does not. This proposal registers neither in Setup.

### Boxes

The National Land Surveying and Mapping Center (NLSC) lists
[直轄市、縣市界線(TWD97經緯度)](https://data.gov.tw/dataset/7442) on data.gov.tw. Both TGOS files marked `1140318` returned HTTP 403
(**not checked**). The measured file came from the [NLSC download table](https://maps.nlsc.gov.tw/pro/download.jsp) and its
[EPSG:3824 shapefile](<https://maps.nlsc.gov.tw/download/%E7%B8%A3%E5%B8%82%E7%95%8C%E7%B7%9A(TWD97%E7%B6%93%E7%B7%AF%E5%BA%A6).zip>) (**opened**, no account or key).
The table says version 2020/8 with an update stamp of 20261126. The ZIP contains `COUNTY_MOI_1090820.shp`,
revision 2020-08-20 in its XML. ZIP SHA-256 `0c6fca34…f913d49d`, SHP `f534543b…4ef396f7`.
Both digests are in full in `bbox_source`.

Take the extrema of all vertices per `COUNTYCODE`, then across all 22 records, in TWD97 geographic degrees,
longitude first. Pieces count exterior polygons, including small rocks, separately from the two interior rings.
The XML summary bounds miss southern components. Use the actual geometry. The raw boxes below display five decimals.
The JSON keeps the source precision. As in `map_sets.state` and `packaging/build_packs.py`, subtract 0.15° on the
west and south and add it on the east and north. Following [REGIONS-AE.md](REGIONS-AE.md), round the expanded
edges out to hundredths. The packer itself adds the margin without that rounding.

| Code | Name | Traditional Chinese | COUNTYCODE | Pieces | Raw (west, south, east, north) | With 0.15° margin |
|---|---|---|---|---:|---|---|
| `TW` | Taiwan | 臺灣 | — | 695 | 114.35928, 10.37135, 124.56115, 26.38528 | 114.20, 10.22, 124.72, 26.54 |
| `TW-CHA` | Changhua County | 彰化縣 | 10007 | 1 | 120.22036, 23.78561, 120.68395, 24.20719 | 120.07, 23.63, 120.84, 24.36 |
| `TW-CYI` | Chiayi City | 嘉義市 | 10020 | 1 | 120.38915, 23.43956, 120.50937, 23.51843 | 120.23, 23.28, 120.66, 23.67 |
| `TW-CYQ` | Chiayi County | 嘉義縣 | 10010 | 9 | 120.11805, 23.21478, 120.95751, 23.63591 | 119.96, 23.06, 121.11, 23.79 |
| `TW-HSQ` | Hsinchu County | 新竹縣 | 10004 | 1 | 120.92522, 24.42738, 121.41232, 24.94639 | 120.77, 24.27, 121.57, 25.10 |
| `TW-HSZ` | Hsinchu City | 新竹市 | 10018 | 1 | 120.87453, 24.71260, 121.03354, 24.85481 | 120.72, 24.56, 121.19, 25.01 |
| `TW-HUA` | Hualien County | 花蓮縣 | 10015 | 1 | 120.98656, 23.09778, 121.77406, 24.37055 | 120.83, 22.94, 121.93, 24.53 |
| `TW-ILA` | Yilan County | 宜蘭縣 | 10002 | 102 | 121.31766, 24.30943, 124.56115, 25.92914 | 121.16, 24.15, 124.72, 26.08 |
| `TW-KEE` | Keelung City | 基隆市 | 10017 | 7 | 121.62679, 25.05247, 122.10915, 25.63338 | 121.47, 24.90, 122.26, 25.79 |
| `TW-KHH` | Kaohsiung City | 高雄市 | 64000 | 17 | 114.35928, 10.37135, 121.04903, 23.47171 | 114.20, 10.22, 121.20, 23.63 |
| `TW-KIN` | Kinmen County | 金門縣 | 09020 | 43 | 118.13797, 24.16026, 119.47921, 24.99962 | 117.98, 24.01, 119.63, 25.15 |
| `TW-LIE` | Lienchiang County | 連江縣 | 09007 | 183 | 119.90890, 25.94100, 120.51174, 26.38528 | 119.75, 25.79, 120.67, 26.54 |
| `TW-MIA` | Miaoli County | 苗栗縣 | 10005 | 1 | 120.62185, 24.28852, 121.26263, 24.74109 | 120.47, 24.13, 121.42, 24.90 |
| `TW-NAN` | Nantou County | 南投縣 | 10008 | 1 | 120.61549, 23.43541, 121.34970, 24.24587 | 120.46, 23.28, 121.50, 24.40 |
| `TW-NWT` | New Taipei City | 新北市 | 65000 | 1 | 121.28268, 24.67319, 122.00749, 25.30031 | 121.13, 24.52, 122.16, 25.46 |
| `TW-PEN` | Penghu County | 澎湖縣 | 10016 | 296 | 119.31429, 23.18656, 119.72698, 23.81069 | 119.16, 23.03, 119.88, 23.97 |
| `TW-PIF` | Pingtung County | 屏東縣 | 10013 | 10 | 120.35314, 21.75614, 120.90418, 22.88518 | 120.20, 21.60, 121.06, 23.04 |
| `TW-TAO` | Taoyuan City | 桃園市 | 68000 | 1 | 120.98203, 24.58646, 121.47999, 25.12362 | 120.83, 24.43, 121.63, 25.28 |
| `TW-TNN` | Tainan City | 臺南市 | 67000 | 1 | 120.02691, 22.88751, 120.65627, 23.41374 | 119.87, 22.73, 120.81, 23.57 |
| `TW-TPE` | Taipei City | 臺北市 | 63000 | 1 | 121.45714, 24.96050, 121.66593, 25.21018 | 121.30, 24.81, 121.82, 25.37 |
| `TW-TTT` | Taitung County | 臺東縣 | 10014 | 10 | 120.73905, 21.94251, 121.61640, 23.44381 | 120.58, 21.79, 121.77, 23.60 |
| `TW-TXG` | Taichung City | 臺中市 | 66000 | 1 | 120.45655, 23.99856, 121.45201, 24.44149 | 120.30, 23.84, 121.61, 24.60 |
| `TW-YUN` | Yunlin County | 雲林縣 | 10009 | 6 | 119.99690, 23.43571, 120.73616, 23.86622 | 119.84, 23.28, 120.89, 24.02 |

### Where the boxes go wrong

- **Enclaves and overlap.** The holes in New Taipei and Chiayi County match Taipei and Chiayi City respectively.
  Of 231 pairs of padded boxes, 83 overlap in area and one further pair only touches. The Yilan box includes all
  of Taipei, New Taipei and Keelung. The Kaohsiung box includes Tainan, Pingtung and Chiayi City.
- **Offshore counties.** Keep [Penghu, Kinmen and Lienchiang (Matsu)](https://ezgo.ardswc.gov.tw/en/county/38/) in `TW`.
  The [township layer](https://data.gov.tw/dataset/7441) places Wuqiu (`烏坵鄉`) far east of the main Kinmen group. Taitung includes
  Ludao and Lanyu. A main-island cut would drop them (**opened**).
- **Distant components.** The southern and western extremes occur in the Kaohsiung feature. The
  [Qijin district page](https://cijin.kcg.gov.tw/Content_List.aspx?n=085DC755337146CA) groups Dongsha (東沙島) and Taiping (太平島) there. The eastern extreme is in
  Yilan. [Toucheng](https://toucheng.e-land.gov.tw/cp.aspx?n=6860&s=2397) lists the 釣魚臺列嶼, also called the
  [Diaoyu or Senkaku Islands](https://www.eia.gov/international/content/analysis/regions_of_interest/East_China_Sea/) (**opened**). These are source groupings only. The boxes express
  no position on sovereignty, jurisdiction or the names a map should show.
- **Cross-check.** The independently distributed [geoBoundaries gbOpen TWN ADM1](https://www.geoboundaries.org/api/current/gbOpen/TWN/ADM1/)
  [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/TWN/ADM1/geoBoundaries-TWN-ADM1.geojson) (**opened**, OSM/Wambacher, ODbL, representing 2017) gives
  `116.7109295, 20.6972222, 122.0064049, 26.3839366`. Its Kaohsiung feature stops near Dongsha and Yilan ends
  at 121.96588° E. The NLSC township and [village](https://data.gov.tw/dataset/7438) layers agree with the county envelope
  within 0.00001° on every side. They share a publisher, so they check consistency only.
- **Build coverage.** The [Geofabrik polygon](https://download.geofabrik.de/asia/taiwan/taiwan.geojson) (**opened**) spans
  `118.10360, 20.72799, 122.93120, 26.60305`. A direct longitude/latitude comparison puts 575 NLSC parts
  wholly inside it and 100 from Yilan, 16 from Kaohsiung and four from Lienchiang wholly outside.
  The four in Lienchiang are near 120.08° E, 26.38° N. This is a geometric screen without a datum transformation.
  Geofabrik [keeps crossing ways complete](https://download.geofabrik.de/technical.html) (**opened**).
  The outline is for local checks only. Redistribution terms specific to it were **not checked**. Publish coverage by layer and check the islands separately.
  The full padded envelope spans 10.52° by 16.32° and takes in sea and neighbouring land. For global rasters
  select tiles around the included parts. Never fill that entire rectangle just because it is the official extent.

### What the trial measured

These are stored rows from `tools/build_places_region.py` on the entire Taiwan extract, with no box filter.
Each row then contributed once to every padded box containing its point or computed centre. The last column
counts those memberships, including repeats. The trial covered only place search and help points.

| File | Table | Bytes on disk | Rows once | Summed over 22 padded cuts |
|---|---|---:|---:|---:|
| `places.sqlite` | `place` | 2,859,008 | 17,859 | 65,015 |
| `national.sqlite` | `poi` | 4,792,320 | 45,061 | 180,157 |

For example, 6,216 POI rows fall in the Taipei City polygon and
14,701 in its padded box. The JSON gives both counts for every unit.
49 place rows and 54 POI rows fall outside all 22 raw polygons.
Inspect these before clipping, especially at coasts. Row counts do not measure unique real-world facilities.

The tool printed 45,255 candidate POIs. Its unique index on class, name, longitude and latitude left 45,061 after
`INSERT OR IGNORE`. One stored POI at 121.8549011° E, 26.1824307° N falls outside **every** padded local box.
Flag it for review. A country rectangle alone would accept it.

## Sources, layer by layer

OSM means OpenStreetMap contributors via the public Geofabrik download. OGDL means Taiwan's Open Government Data
License, version 1.0. All successful file probes below worked without an account or API key. A timeout or HTTP 403
leaves any authentication requirement **not checked**. The table distinguishes files from catalogues and indexes.

| Layer | US source today | Taiwan proposal and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | MOI Department of Land Administration [20 m DTM, 2026](https://data.gov.tw/dataset/178729), [earlier DEM](https://data.gov.tw/dataset/35430) or ESA / Airbus [GLO-30](https://registry.opendata.aws/copernicus-dem/) | OGDL or WorldDEM-30 | **opened** both index CSVs and one AWS TIFF header. MOI grids **not checked**, TGOS 403 |
| Water (`water.sqlite`) | USGS NHD | OSM streams and water bodies, Water Resources Agency (WRA) [河川河道](https://data.gov.tw/dataset/25781) | ODbL 1.0, OGDL | **opened** PBF and WRA pointer CSV. SHP **not checked**, timeout |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams and reservoirs, WRA [水庫堰壩位置圖](https://data.gov.tw/dataset/25776) and [堤防或護岸位置圖](https://data.gov.tw/dataset/129462) | ODbL 1.0, OGDL | **opened** PBF and both CSVs. SHPs **not checked**, timeouts |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | ESA WorldCover consortium [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), 10 m | CC BY 4.0 | **opened** page, manual and one AWS TIFF header. Land cover only |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM footprints, retaining observed heights | ODbL 1.0 | **opened** PBF. 607,911 closed building ways, only 10,546 with `height` |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM names, NLSC units, MOI [臺灣地區地名資料_聚落類](https://data.gov.tw/dataset/53677) | ODbL 1.0, OGDL | **opened** PBF, NLSC SHPs and settlement catalogue. Settlement CSV **not checked**, timeout |
| Roads and base map | OSM | OSM streets and paths, NLSC [國道及省道(含快速公路以上等級)道路中線](https://data.gov.tw/dataset/73232) for major routes | ODbL 1.0, OGDL | **opened** PBF and catalogue. Road file **not checked**, timeout |
| Addresses (`addresses/TW.sqlite`) | Overture addresses | [Overture TW](https://docs.overturemaps.org/guides/addresses/) via OpenAddresses and local governments, Chunghwa Post aliases, OSM as a separate fallback | Provider terms below, OGDL, ODbL 1.0 | **opened** public Parquet header, 18 provider pages, nine direct samples, postal files and PBF. TW Parquet rows **not checked** |
| POIs (`national.sqlite`, `poi`) | OSM | OSM help points, National Fire Agency [避難收容處所點位檔](https://data.gov.tw/dataset/73242) and Ministry of Health and Welfare [AED位置資訊](https://data.gov.tw/dataset/12063) | ODbL 1.0, OGDL | **opened** PBF and both portal CSVs. Upstream feeds timed out |

### What the files support

- **Relief.** The 2026 MOI portal copy has 21 county/city links, a schema and a mosaic. It lists Kinmen and
  Penghu but no separate Lienchiang file. Sheet years vary and the Penghu URL says 2025. The title says DTM and
  the resource caption says DSM. Resolve that discrepancy and check heights, datum and island coverage before use.
  The older index has 20 local links and a combined archive. Seven archive probes across both versions failed.
  The public AWS GLO-30 release from 2021 returned a 3,600 × 3,600 float32 header at N25E121. It is a surface
  model, so trees and buildings affect relief. Copernicus Data Space requires registration on its own route.
- **Land cover.** The N24E120 WorldCover TIFF header gives 36,000 × 36,000 cells. Both raster checks read the
  first 65,536 bytes only. Pixel values and complete tile coverage were **not checked**. The
  [product manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) (**opened**, p. 15) groups woody perennial crops with
  trees or shrubs. Class 40 is annual cropland. Leave the US orchard, vineyard and berry kinds empty.
- **Water and roads.** The PBF contains 834,718 ways with `highway`, 59,071 objects tagged `natural=water`,
  4,433 `waterway=river`, 174 `waterway=dam` and 494 `water=reservoir`. These are objects, potentially several
  per feature. None establishes drinking-water safety. Each WRA CSV points to a single shapefile. The river
  index gives statistical year 2000, the reservoir/weir file a creation date of 12 May 2020 and the defence file
  an update of 28 August 2020. Check the actual geometry and vintage before importing. Keep embankments and
  revetments distinct from dams and avoid US inventory labels on local records.
- **NLSC.** The `TOWN_MOI_1120317` file has 368 codes and 357 distinct Chinese names. For example, 中正區
  occurs in Taipei and Keelung. The `VILLAGE_NLSC_1151126` main file has 7,986 codes including 206 unnamed
  records. Both counts exclude separate Sanhe layers. Join by code and reconcile those extras before merging.
  The [WFS description](https://maps.nlsc.gov.tw/S09SOA/pro/Wfs_ajax_main.jsp) (**opened**) requires approved government access for e-Map roads,
  buildings, hydrography and doorplates. Those layers are **not usable as found**. A public village query
  returned GML without a key. This gives no permission to reuse the other vectors.

### Help points

The OSM trial stored 452 hospitals, 2,422 clinics, 2,301 pharmacies, 586 fire stations, 1,982 police points and
2,951 drinking-water points. These are map labels. They say nothing about current staffing or water quality.

- **Shelters.** Of 6,202 raw `amenity=shelter` objects, 131 explicitly say `shelter_type=public_transport`.
  The builder filters shelter types and also accepts some huts. Its 1,538 `shelter` rows are unsuitable as
  a designated evacuation register. The [National Fire Agency CSV](https://quality.data.gov.tw/dq_download_csv.php?nid=73242&md5_url=556b8cc30493a4188544b831d2e2d845) (**opened**) has
  5,973 records, 5,668 distinct raw coordinate pairs, three zero longitudes, 564 outdoor-only sites and 184
  missing hazard categories. Preserve applicable hazard, indoor/outdoor status, capacity and accessibility.
- **AEDs.** The [Department of Medical Affairs CSV](https://quality.data.gov.tw/dq_download_csv.php?nid=12063&md5_url=617c184075996958fc7b84f4bdd5a1a0) (**opened**) has 11,075 device
  IDs for 8,529 facility IDs. One coordinate pair is in the wrong hemisphere and 1,543 records lack all six
  opening and closing fields. The PBF has 11,376 `emergency=defibrillator` objects. The regional builder has
  no AED class. The difference in counts says nothing about overlap. Check device, floor and access hours
  before deduplicating. Two machines can share a coordinate.
- Both portal copies have labels for all 22 units. Their freshness against the upstream systems was **not checked**.
  Keep these layers separate, drop contact details, quarantine bad coordinates and show the source date.
  Never imply that a listed facility is open now.

## How addresses are written

[Chunghwa Post's domestic guide](https://www.post.gov.tw/post/internet/Postal/index.jsp?ID=21002),
[entry instructions](https://www.post.gov.tw/post/internet/Postal/sz_a_e_ta.jsp) and [English abbreviations](https://subservices.post.gov.tw/post/internet/Postal/sz_a_e_ta1.jsp) were **opened**.

- In Chinese put the postcode before the address. Read from large to small,
  `縣/市 → 鄉/鎮/市/區 → 村/里、鄰 → 路/街 → 段 → 巷 → 弄 → 號 → 樓 → 室`. The last six are section, lane, alley, house number, floor and room.
  Allow omitted components, named lanes and village addresses without a street, including in Lienchiang.
  Keep `13之4號`, a letter suffix if present, `號之` additions, floor additions and room identifiers distinct.
- Latin addresses generally reverse the order. The [translation page](https://subservices.post.gov.tw/post/internet/Postal/index.jsp?ID=207)
  (**opened**) uses Hanyu Pinyin as a baseline. Its interactive form requires a CAPTCHA. Preserve established
  names such as 臺北市 / Taipei and 高雄市 / Kaohsiung. The [district XML](https://data.gov.tw/dataset/5949) (**opened**, 371
  records dated 12 June 2020) includes Da’an Dist. and Xinxing Dist. The [street ODS](https://data.gov.tw/dataset/152276)
  (**opened**) pairs 金山南路二段 with `Sec. 2, Jinshan S. Rd.`. Keep the original display text and index aliases
  for 台/臺, apostrophe variants and Latin spellings with and without tone marks.
- [Postal history, entry 109-21](https://www.post.gov.tw/post/FileCenter/post_ww2/Bulletin_File/files/1400578703219/0687B228-ECBE-4670-94E0-1F7B88282093.pdf#page=105) (**opened**) dates the move
  from five digits (3+2) to six (3+3) to 3 March 2020. The first three identify an area, the last three a
  delivery segment. Keep historic five-digit values and three-digit area prefixes as strings. Never invent
  the extra digit. Postal areas can cross administrative lines. The [3+3 file](https://data.gov.tw/dataset/150689) (**opened**)
  contains four links. Its service returned HTTP 403 and bulk lookup rights were **not checked**.

### Where address points could come from

Overture's [guide](https://docs.overturemaps.org/guides/addresses/) reports **10,196,806** Taiwan addresses and explicitly describes partial
coverage. Its [Taiwan credits](https://docs.overturemaps.org/attribution/#taiwan) list 18 sources via OpenAddresses. Chiayi City,
Lienchiang, Nantou and Yilan are absent from that list. Check the actual rows before concluding any area is
empty. The anonymous [16 December release listing](https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/?list-type=2&prefix=release/2026-12-16.0/theme=addresses/type=address/) had 64 global files. The first partition
returned HTTP 206 and a Parquet header. No Taiwan rows were counted from Parquet.

All 18 provider pages were **opened**. I sampled one resource from each. Nine responded and nine timed out.
Seven headers showed a number and X/Y coordinates. [Taipei's CSV](https://data.gov.tw/dataset/155472) includes lane and alley
but no postcode column. Coordinate systems and completeness are **not checked**. The
[national request](https://data.gov.tw/suggests/136942) (**opened**, agency reply **search only**) supplies no national file.

OSM provides a second possibility. The PBF contains 10,142,352 objects with `addr:housenumber`, including
9,458,080 with `addr:street` and 6,204,992 with `addr:postcode`. These overlapping counts include no check
for unique homes or valid postcodes. Do not add them to Overture's figure.

### What today's search returns

At `a6f85ba`, calling [the address parser](../engine/address_search.py) and querying the trial's `place_fts`
with the prefix syntax from `server.py` gave these results. The app itself was **not checked**.

| Input | Observation |
|---|---|
| `臺北市中正區延平南路143號` | `normalize()` leaves `143`. The US number-first test fails and `_parts_de()` returns `None`. |
| `100057 臺北市中正區延平南路143號` | `_parts()` takes `100057` as the house number and `143` as the street, leaving the postcode empty. |
| `No. 143, Yanping S. Rd., Taipei City 100057` | `_parts_de()` takes the six-digit postal code as the house number. |
| `Tāiběi` | `normalize()` returns `t ib i`. |
| `臺北`, `台北`, `北市` | The first finds 臺北市. The second matches 台北站前 but misses the city. The last finds nothing. |
| `高雄`, `Kaohsiung`, `Taipei` | The Chinese prefix finds 高雄市. Both English prefixes return zero rows. |

`find_addresses()` selects US and `de-1` indexes only. The US parser recognizes a trailing five-digit ZIP and
ZIP+4. Both normalizers strip Han text. [build_addresses.py](../tools/build_addresses.py) filters to US rows,
requires number and street, takes five postcode characters and cuts the state to two. A Taiwan index needs its own
parser and normalization rule for both orders, full-width digits, compounds and optional levels. A six-digit
postcode before a place must also reach place search.

[build_places_region.py](../tools/build_places_region.py) indexes `name` and `detail` with FTS5 `unicode61`.
It tries `name:zh`, `name:zh-Hans`, `name:zh-Hant`, then `name:en` before other languages. It selects only
the first available alternative and suppresses it if it equals `name`. `server.py` requests token prefixes and
can drop one word on fallback. A contiguous Han name is a single token here. Index distinct aliases and explicit
district, street and section tokens while preserving display names. Test exact, prefix and interior searches
separately. A street fragment alone must never produce a guessed house.

## Licences and attribution

- **[Open Government Data License, version 1.0](https://data.gov.tw/license)** ([English](https://data.gov.tw/en/license), both **opened**).
  Sections 2–4 allow use for any purpose, copying, adaptation, redistribution and sublicensing, worldwide and
  royalty-free. No share-alike. Respect third-party moral rights. Patents and trademarks are excluded.
  Attribution applies to derivatives too. Omission voids the grant from the start. Section 4.2 expressly treats
  subsequent use in compliance with [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) as compliant.
  This does not confer rights to every service on a government site. [MOI Q280](https://www.moi.gov.tw/News_toggle3.aspx?PageSize=30&_CSN=1641&n=8369&page=10&sms=9015) (**opened**)
  confirms free, application-free administrative and village downloads under OGDL. Use the exhibit below for
  the county file. Replace the first line for each other dataset with its provider, year, full title and version.

```text
內政部國土測繪中心 2020 直轄市、縣市界線(TWD97經緯度) COUNTY_MOI_1090820
此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。
政府資料開放授權條款： https://data.gov.tw/license
```

- **[CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)** (**opened**). Retain
  supplied credit and notices, link the material and licence, and identify changes. No share-alike.
  Overture labels its Taiwan source links CC BY 4.0 and points to OGDL. Seventeen provider catalogues specify
  OGDL, and [Keelung's terms](https://www.klcg.gov.tw/tw/klcg1/3259-110276.html) (**opened**) specify OGDL
  for covered material. Keep individual provider credits with each release. WorldCover's map credit is
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[OpenStreetMap](https://www.openstreetmap.org/copyright) and [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** (**opened**).
  Display “© OpenStreetMap contributors” and state that the data are available under ODbL 1.0. Include the
  licence URI or text and preserve notices in the files and documentation. Share-alike applies to publicly used
  derivative databases. Offer the machine-readable derivative or the qualifying alterations under §4.6.
  Keep OGDL datasets separate pending a decision on merging. The fixed US `MAP_CREDIT` alone is insufficient.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf)** (**opened**, article 6, pp. 22–24). No share-alike.
  For modified tiles use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For originals start at “© DLR”. Also carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  Pass these duties on and imply no endorsement.
- **No verified open licence.** NLSC's restricted e-Map vectors and the postal lookup service are **not usable
  as found**. Their separately licensed downloads are assessed individually above.

## Suggested first pilot build

Start with **`TW` places and help points only**. Make the first builder PR a reproducible build recipe and
coverage test around the existing regional tool. The experiment already ran with `--region Taiwan`, an isolated
`--out` and no `--bbox`. Expect about **7.30 MiB** for the two SQLite files from a **324.9 MiB** input.
This estimate excludes a base map and compression.

1. Pin [`taiwan-261227.osm.pbf`](https://download.geofabrik.de/asia/taiwan/taiwan-261227.osm.pbf) (data through 2026-12-27 21:21:36 UTC,
   SHA-256 `1b493035…4ef0c329`), its cut polygon and the NLSC county ZIP by their full digests
   in the JSON. Store version, date, hash and licence in a build receipt. Use NLSC separately for coverage checks.
2. Check both databases after insertion, compare totals and classes, and test the two naming failures above.
   Verify island hits by coordinates as well as name. The trial found 馬公市, 烏坵鄉, 東引鄉, 綠島 and 蘭嶼鄉.
   Record the 120 excluded parts and flag outliers before making any coverage claim.
3. Leave the address parser, non-OSM emergency lists, detailed roads, buildings, water, crops, terrain, Setup,
   publishing and UI work for later. The scratch `national.sqlite` has POIs only. A complete map also needs
   `feat` and `feat_idx`, and `server.py` still limits `map.sqlite` POI selection to Southern California.
   Do not install the trial files over a live library.
