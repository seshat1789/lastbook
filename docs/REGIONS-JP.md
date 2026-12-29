# Detailed maps for Japan (proposal)

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) for Japan, following
[REGIONS.md](REGIONS.md). The maintainers still have to decide how regions work. No code reads
[regions-jp-proposed.json](regions-jp-proposed.json). Nothing here changes the app or a build, and nothing ships.

## How things were checked

On **28 December 2026** an AI assistant read the linked pages, requested public files without credentials,
and tested the repository at `a6f85ba`. Dates of checks use UTC. In Japan it was already 29 December for some
checks. There has been no human review. The JSON gives dataset titles, download URLs, licence keys and file hashes.

- **opened** means the named page, response, byte range or file was read. A listing verifies only the listing.
- **search only** means a listing or search result was available but the target page could not be read.
- **not checked** identifies missing evidence, including inaccessible file contents. A successful download alone
  says nothing about permission to redistribute.

Four findings shape the proposal.

- **Offer maps by prefecture.** Use eight larger OpenStreetMap extracts to build them. Japan's PBF alone was
  2.60 GB. The smallest input, Shikoku, was 93.6 MB.
- **A rectangle is a poor guide to membership.** Tokyo's reaches south of Okinawa and east of Hokkaido.
  Even Kagawa's padded box took in 4,841 help points from the Shikoku sample. Its polygons covered 2,723.
- **Keep two kinds of evacuation record.** The national files include 116,013 emergency-place rows with hazard
  flags and 83,493 temporary-shelter rows. The same school can have separate IDs and roles.
- **Start with names.** Japan Post's postcode lists were downloadable. The Digital Agency's Address Base Registry
  (アドレス・ベース・レジストリ, ABR) returned HTTP 403 for all three tested ZIPs here. Only the text
  through town or locality level is official.

## What a region is

Use the 47 first-level prefectures (都道府県). Tokyo has the suffix 都, Hokkaido 道, Kyoto and Osaka 府,
and 43 others 県 ([UK Permanent Committee on Geographical Names, *Toponymic Factfile — Japan*, pp. 5–7](https://assets.publishing.service.gov.uk/media/698dca9e7149b335a315b342/Japan_factfile.pdf),
**opened**). Keep municipalities and wards below that level. Reserve `JP` for a possible national collection.

### Codes

Use ISO 3166-2:JP **`JP-01` through `JP-47`**, keeping the leading zeros. The factfile and the MLIT prefecture
names and two-digit JIS X 0401 prefixes agree. The [pycountry list](https://raw.githubusercontent.com/pycountry/pycountry/main/src/pycountry/databases/iso3166-2.json)
also has the 47 codes (**opened**). [ISO's own table](https://www.iso.org/obp/ui/#iso:code:3166:JP) was **not checked** beyond a JavaScript shell
and a 403 response. The English names below are display names. Preserve Japanese labels and romanisations with
macrons as aliases.

Compared `JP`, all 47 full codes and all 47 numeric suffixes with both `STATE_CODES` in
`engine/address_search.py` and `NAMES` in `packaging/state_maps.py`. The two sets have the same 52 entries.
**No collisions.** A suffix alone still loses the country. A map ID such as `JP-37` fits the general manifest
name rule. Address index IDs in `engine/setup/manifest.py` and filenames carried over by `engine/setup/install.py`
still require two capital letters. They cannot carry `addresses/JP-37.sqlite` today.

### OpenStreetMap extracts

Geofabrik lists **eight** sub-extracts. Its Kyūshū outline includes Okinawa. There is no separate ninth Okinawa download.
These are build inputs with their own outlines. They have no proposed ISO IDs. The suffix ranges below come from testing a
point on the largest polygon of each prefecture by planar area. For example, Mie
falls in Kansai. All nine listings and outlines were **opened**. The public PBF links redirected to dated
`*-261227.osm.pbf` files. All advertised data through **2026-12-27 21:21:36 UTC**. Sizes are totals reported by
HTTP Content-Range on 4,096-byte reads, with the OSM header present in each. Only Shikoku was read in full.

| Extract | JP suffixes | PBF bytes | Modified 28 Dec UTC |
|---|---|---:|---|
| [Japan](https://download.geofabrik.de/asia/japan.html) | All | 2,603,185,534 | 00:14:50Z |
| [Hokkaidō](https://download.geofabrik.de/asia/japan/hokkaido/index.html) | 01 | 190,603,693 | 00:13:51Z |
| [Tōhoku](https://download.geofabrik.de/asia/japan/tohoku/index.html) | 02–07 | 315,229,435 | 00:13:18Z |
| [Kantō](https://download.geofabrik.de/asia/japan/kanto/index.html) | 08–14 | 534,088,097 | 00:14:22Z |
| [Chūbu](https://download.geofabrik.de/asia/japan/chubu/index.html) | 15–23 | 526,524,406 | 00:13:59Z |
| [Kansai](https://download.geofabrik.de/asia/japan/kansai/index.html) | 24–30 | 358,962,739 | 00:14:55Z |
| [Chūgoku](https://download.geofabrik.de/asia/japan/chugoku/index.html) | 31–35 | 240,209,678 | 00:13:35Z |
| [Shikoku](https://download.geofabrik.de/asia/japan/shikoku/index.html) | 36–39 | 93,630,968 | 00:14:31Z |
| [Kyūshū](https://download.geofabrik.de/asia/japan/kyushu/index.html) | 40–47 | 321,015,138 | 00:14:26Z |

The eight files add up to 2,580,264,154 bytes. Compression, cuts and shared objects can differ. These figures
cannot predict an installed map size. Fetch a macro-region once and reuse it across its prefectures. A national
input avoids extract seams but requires the whole input for a small update. Shikoku is about 3.6% of that download.
Use source IDs or an outline for ownership, the padded rectangle for candidate retrieval and a separately
defined strip of context across edges. Review unmatched harbours and islands before dropping any records.

### Boxes

[国土数値情報 | 行政区域データ](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html) from Japan's Ministry of Land, Infrastructure, Transport and Tourism
(MLIT), **opened**, describes the boundaries as of **1 January 2026**. The [national ZIP](https://nlftp.mlit.go.jp/ksj/gml/data/N03/N03-2026/N03-20260101_GML.zip) was
803,201,348 bytes (SHA-256 `1f714fca…93a78477`). The member used here was
`N03-20260101_prefecture.geojson`, 520,253,662 bytes (SHA-256 `ec0ce93b…69c5e93a`, full digests in the JSON).
Its 123,025 MultiPolygon features each contained one polygon. Count outer polygons including islets, excluding
interior rings. These counts include tiny components. They do not measure the number of islands.

Group by `N03_001` and the first two digits of `N03_007`. Take the extrema of all vertices in the supplied
longitude, latitude order (JGD2011, EPSG:6668). The companion shapefile matched all 47 envelopes to 10⁻¹⁰°.
The first box is shown to five decimal places here. The JSON preserves the source decimals. From those unrounded
numbers subtract 0.15° on the west and south and add 0.15° on the east and north, as in `map_sets.state` and
`packaging/build_packs.py`'s `state_box`. Then round the lower edges down and upper edges up to 0.01° for this
proposal. Both boxes are **west, south, east, north**.

| Code | Name | Japanese | Polygons | Source box | With 0.15° margin |
|---|---|---|---:|---|---|
| `JP` | Japan | 日本 | 123,025 | 122.93261, 20.42275, 153.98668, 45.55724 | 122.78, 20.27, 154.14, 45.71 |
| `JP-01` | Hokkaido | 北海道 | 9,362 | 139.33396, 41.35165, 148.89440, 45.55724 | 139.18, 41.20, 149.05, 45.71 |
| `JP-02` | Aomori | 青森県 | 2,259 | 139.49742, 40.21771, 141.68287, 41.55617 | 139.34, 40.06, 141.84, 41.71 |
| `JP-03` | Iwate | 岩手県 | 8,190 | 140.65312, 38.74765, 142.07248, 40.45026 | 140.50, 38.59, 142.23, 40.61 |
| `JP-04` | Miyagi | 宮城県 | 8,297 | 140.27489, 37.77325, 141.67728, 39.00276 | 140.12, 37.62, 141.83, 39.16 |
| `JP-05` | Akita | 秋田県 | 2,434 | 139.69170, 38.87301, 140.99543, 40.51112 | 139.54, 38.72, 141.15, 40.67 |
| `JP-06` | Yamagata | 山形県 | 645 | 139.52002, 37.73383, 140.64650, 39.21551 | 139.37, 37.58, 140.80, 39.37 |
| `JP-07` | Fukushima | 福島県 | 163 | 139.16475, 36.79132, 141.04611, 37.97664 | 139.01, 36.64, 141.20, 38.13 |
| `JP-08` | Ibaraki | 茨城県 | 168 | 139.68770, 35.73914, 140.85197, 36.94530 | 139.53, 35.58, 141.01, 37.10 |
| `JP-09` | Tochigi | 栃木県 | 1 | 139.32657, 36.19968, 140.29226, 37.15506 | 139.17, 36.04, 140.45, 37.31 |
| `JP-10` | Gunma | 群馬県 | 1 | 138.39703, 35.98533, 139.66995, 37.05863 | 138.24, 35.83, 139.82, 37.21 |
| `JP-11` | Saitama | 埼玉県 | 2 | 138.71136, 35.75338, 139.90034, 36.28341 | 138.56, 35.60, 140.06, 36.44 |
| `JP-12` | Chiba | 千葉県 | 2,216 | 139.73953, 34.89797, 140.88162, 36.10410 | 139.58, 34.74, 141.04, 36.26 |
| `JP-13` | Tokyo | 東京都 | 6,842 | 136.06952, 20.42275, 153.98668, 35.89842 | 135.91, 20.27, 154.14, 36.05 |
| `JP-14` | Kanagawa | 神奈川県 | 1,182 | 138.91577, 35.12849, 139.83584, 35.67290 | 138.76, 34.97, 139.99, 35.83 |
| `JP-15` | Niigata | 新潟県 | 2,659 | 137.63498, 36.73653, 139.89990, 38.55358 | 137.48, 36.58, 140.05, 38.71 |
| `JP-16` | Toyama | 富山県 | 41 | 136.76836, 36.27436, 137.76339, 36.98262 | 136.61, 36.12, 137.92, 37.14 |
| `JP-17` | Ishikawa | 石川県 | 2,695 | 136.24200, 36.06723, 137.36340, 37.85791 | 136.09, 35.91, 137.52, 38.01 |
| `JP-18` | Fukui | 福井県 | 2,999 | 135.44934, 35.34368, 136.83236, 36.29684 | 135.29, 35.19, 136.99, 36.45 |
| `JP-19` | Yamanashi | 山梨県 | 1 | 138.18009, 35.16838, 139.13441, 35.97171 | 138.03, 35.01, 139.29, 36.13 |
| `JP-20` | Nagano | 長野県 | 1 | 137.32455, 35.19837, 138.73925, 37.03042 | 137.17, 35.04, 138.89, 37.19 |
| `JP-21` | Gifu | 岐阜県 | 1 | 136.27622, 35.13373, 137.65306, 36.46506 | 136.12, 34.98, 137.81, 36.62 |
| `JP-22` | Shizuoka | 静岡県 | 1,781 | 137.47411, 34.57214, 139.17656, 35.64596 | 137.32, 34.42, 139.33, 35.80 |
| `JP-23` | Aichi | 愛知県 | 965 | 136.67103, 34.57354, 137.83812, 35.42479 | 136.52, 34.42, 137.99, 35.58 |
| `JP-24` | Mie | 三重県 | 7,491 | 135.85318, 33.72286, 136.99008, 35.25765 | 135.70, 33.57, 137.15, 35.41 |
| `JP-25` | Shiga | 滋賀県 | 1 | 135.76373, 34.79057, 136.45504, 35.70374 | 135.61, 34.64, 136.61, 35.86 |
| `JP-26` | Kyoto | 京都府 | 955 | 134.85373, 34.70575, 136.05548, 35.77926 | 134.70, 34.55, 136.21, 35.93 |
| `JP-27` | Osaka | 大阪府 | 66 | 135.09130, 34.27182, 135.74660, 35.05129 | 134.94, 34.12, 135.90, 35.21 |
| `JP-28` | Hyogo | 兵庫県 | 2,114 | 134.25274, 34.15516, 135.46859, 35.67482 | 134.10, 34.00, 135.62, 35.83 |
| `JP-29` | Nara | 奈良県 | 1 | 135.53968, 33.85896, 136.22986, 34.78136 | 135.38, 33.70, 136.38, 34.94 |
| `JP-30` | Wakayama | 和歌山県 | 4,071 | 134.99854, 33.43260, 136.01347, 34.38448 | 134.84, 33.28, 136.17, 34.54 |
| `JP-31` | Tottori | 鳥取県 | 706 | 133.13588, 35.05768, 134.51541, 35.61458 | 132.98, 34.90, 134.67, 35.77 |
| `JP-32` | Shimane | 島根県 | 3,649 | 131.66791, 34.30244, 133.39066, 37.24777 | 131.51, 34.15, 133.55, 37.40 |
| `JP-33` | Okayama | 岡山県 | 377 | 133.26679, 34.29840, 134.41316, 35.35290 | 133.11, 34.14, 134.57, 35.51 |
| `JP-34` | Hiroshima | 広島県 | 662 | 132.03645, 34.02765, 133.47064, 35.10569 | 131.88, 33.87, 133.63, 35.26 |
| `JP-35` | Yamaguchi | 山口県 | 2,950 | 130.77478, 33.71267, 132.49219, 34.79940 | 130.62, 33.56, 132.65, 34.95 |
| `JP-36` | Tokushima | 徳島県 | 3,480 | 133.66075, 33.53858, 134.82232, 34.25202 | 133.51, 33.38, 134.98, 34.41 |
| `JP-37` | Kagawa | 香川県 | 721 | 133.44654, 34.01229, 134.44749, 34.56485 | 133.29, 33.86, 134.60, 34.72 |
| `JP-38` | Ehime | 愛媛県 | 4,759 | 132.01231, 32.88498, 133.69280, 34.30165 | 131.86, 32.73, 133.85, 34.46 |
| `JP-39` | Kochi | 高知県 | 4,399 | 132.47969, 32.70250, 134.31479, 33.88336 | 132.32, 32.55, 134.47, 34.04 |
| `JP-40` | Fukuoka | 福岡県 | 2,291 | 129.98145, 33.00002, 131.19062, 34.25024 | 129.83, 32.85, 131.35, 34.41 |
| `JP-41` | Saga | 佐賀県 | 296 | 129.73681, 32.95048, 130.54213, 33.61899 | 129.58, 32.80, 130.70, 33.77 |
| `JP-42` | Nagasaki | 長崎県 | 9,193 | 128.10449, 31.96711, 130.39035, 34.72860 | 127.95, 31.81, 130.55, 34.88 |
| `JP-43` | Kumamoto | 熊本県 | 1,995 | 129.93876, 32.09492, 131.32950, 33.19518 | 129.78, 31.94, 131.48, 33.35 |
| `JP-44` | Oita | 大分県 | 2,346 | 130.82475, 32.71444, 132.17743, 33.74028 | 130.67, 32.56, 132.33, 33.90 |
| `JP-45` | Miyazaki | 宮崎県 | 2,793 | 130.70338, 31.35582, 131.88571, 32.83898 | 130.55, 31.20, 132.04, 32.99 |
| `JP-46` | Kagoshima | 鹿児島県 | 8,975 | 128.39537, 27.01868, 131.20545, 32.31060 | 128.24, 26.86, 131.36, 32.47 |
| `JP-47` | Okinawa | 沖縄県 | 5,829 | 122.93261, 24.04562, 131.33212, 27.88596 | 122.78, 23.89, 131.49, 28.04 |

### Overlap, islands and source differences

- A typical unpadded box intersects polygons of four other prefectures (median). After padding the median is
  six, the range one to sixteen. This counts distinct other prefectures, including boundary touches. Tokyo rises
  from 13 to 16. The JSON lists the intersecting codes. Keep detached land such as [Kitayama](https://www.vill.kitayama.wakayama.jp/about/)
  in Wakayama between Nara and Mie (**opened** on the web, local GET timed out).
- **Tokyo** includes the Ogasawara municipality, which reaches Minamitorishima in the east
  and Okinotorishima in the south. **Okinawa** extends west to Yonaguni. Check remote components individually.
  [GSI's four extremities](https://www.gsi.go.jp/KOKUJYOHO/center.htm) (**opened**) give 122°55′57″ E, 20°25′31″ N, 153°59′12″ E, 45°33′26″ N.
  West, east and north agree within 0.4″. N03 reaches about **9.11″ farther south** near Okinotorishima.
  GSI quotes roughly 1″ uncertainty. The reason for the difference is **not checked**. Retain the full N03 extent.
- N03 itself cites GSI. As an independent comparison, [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)
  v5.1.1 (**opened**, public domain) gives 122.93816, 24.21210, 153.98561, 45.52041 for `ADM0_A3=JPN`.
  That southern limit would lose the southernmost Tokyo components. Neither comparison replaces N03.
  MLIT also warns of provisional municipal lines and notes corrections in Tokyo.
- For an extract check, tested one point on the surface of **every** N03 polygon against its group's outline.
  GEOS reported nested shells for Kantō, so this test used the union of its three polygon members. Of 123,025
  samples, 1,490 fell outside the assigned outline. Of these, 1,435 in Hokkaido and 54 in Shimane also fell
  outside the Japan outline. One in Okayama fell inside Kansai instead of Chūgoku. No Tokyo or Okinawa sample
  missed its group. Point tests cannot establish complete PBF coverage.
- Follow [REGIONS.md](REGIONS.md), item 6. The [factfile, p. 8](https://assets.publishing.service.gov.uk/media/698dca9e7149b335a315b342/Japan_factfile.pdf) (**opened**) describes the disputes
  involving the southern Kurils / Northern Territories, Liancourt Rocks (Dokdo / Takeshima) and Senkaku /
  Diaoyu / Diaoyutai. The first two areas illustrate differences between the N03 and Geofabrik cuts.
  Samples near the third fall in the Kyūshū outline. These are observations about files. Leave border drawing
  and names to the maintainers and preserve the source of each geometry.

## Sources, layer by layer

OSM means OpenStreetMap contributors via the public Geofabrik extracts above. KSJ is MLIT's
[National Land Numerical Information catalogue](https://nlftp.mlit.go.jp/ksj/). GSI is the Geospatial Information Authority of Japan.
The US column follows [MAPS.md](MAPS.md). All downloads discussed here are build inputs. The reader stays offline.

| Layer | US source today | Japan and publisher | Licence and anonymous access | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | GSI [DEM10B elevation tiles](https://maps.gsi.go.jp/development/#dem) | PDL 1.0, section 2 tiles with credit. Public XYZ. [Raw FGD](https://service.gsi.go.jp/kiban/app/help/) requires login. Survey approval may apply. | **opened** tile pair and help. Raw file **not checked** |
| Water (`water.sqlite`) | USGS NHD | OSM river lines and water areas. KSJ [W05](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-W05.html) rivers and [W09](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-W09-2005.html) lakes reviewed. | ODbL 1.0. W05 restricted, W09 commercial with conditions. Public PBF and ZIPs. | **opened** Shikoku, Kagawa W05 and national W09 |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, weirs and dykes. KSJ [W01](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-W01.html) dams and [P23](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-P23.html) coastal protection excluded. | ODbL 1.0. KSJ copies restricted despite open HTTP access. | **opened** Shikoku, national W01 and Kagawa P23 |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | KSJ [L03-b FY2021](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-L03-b-2021.html), 100 m land use | CC BY 4.0, public ZIP | **opened** tile 5134 and [class list](https://nlftp.mlit.go.jp/ksj/gml/codelist/LandUseCd-09.html) |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM outlines and heights. [Project PLATEAU](https://www.mlit.go.jp/plateau/open-data/), city by city via MLIT. | ODbL 1.0. Takamatsu 2022 offers CC BY 4.0, public API and ZIP ranges. | **opened** one mesh and ZIP metadata. National completeness **not checked** |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM settlements and islands. [KSJ N03](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html) for names and clipping. | ODbL 1.0 and CC BY 4.0 respectively, public files | **opened** both, Shikoku trial |
| Roads and base map | OSM | OSM highway, path and ferry geometry | ODbL 1.0, public PBF | **opened** Shikoku PBF. Road completeness **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [Digital Agency ABR](https://www.digital.go.jp/policies/base_registry_address), [Japan Post](https://www.post.japanpost.jp/service/search/zipcode/download/utf-readme.html) aliases and [Geolonia](https://github.com/geolonia/japanese-addresses-v2) samples | PDL 1.0 and item-specific CC BY 4.0, postal data freely redistributable, Geolonia data CC BY 4.0. ABR ZIPs blocked here. | **opened** metadata, postal files and samples. ABR ZIP contents **not checked** |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities plus separate [municipal evacuation lists](https://www.gsi.go.jp/bousaichiri/hinanbasho.html) via GSI, Cabinet Office and Fire and Disaster Management Agency | ODbL 1.0 and PDL 1.0 with mandatory cautions, public PBF and CSVs | **opened** both CSVs and Shikoku PBF |

### What the downloads contain

- **Terrain.** [GSI's specification](https://maps.gsi.go.jp/development/demtile.html) describes 256 × 256 elevation tiles. The smoothed DEM10B series
  covers zooms 1–14. Read text metres (`e` for missing) or signed RGB centimetres (128,0,0 for missing).
  Pin one encoding and snapshot. The Tokyo pair at `12/3638/1612` had different Last-Modified dates and differed
  at 13,322 of 65,536 cells by up to 0.20 m. Bulk limits and all-island availability are **not checked**.
  The raw survey download selector returned 403. [GSI's procedure](https://www.gsi.go.jp/LAW/2930-index.html)
  (**opened**) describes possible approval under Survey Act §§29–30.
- **Water and defences.** The Shikoku PBF has 1,547 objects tagged `waterway=dam` and seven ways tagged
  `man_made=dyke`. Objects may represent parts of one structure. No claim of inventory completeness or potable
  water follows. W01 has 2,749 DBF records dated 2014. W05 covers FY2006–09. P23 dates to 2012. W09 allows
  redistribution with conditions, but its 556 lake and reservoir records date to 2005.
  [A31a FY2025](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-A31a-2025.html) (**opened**, Kagawa ZIP) models inundation scenarios. Keep it out pending review
  of local conditions. It cannot establish a defence alignment or a safe route.
- **Land use.** Of 520,000 records in the sampled tile, 39,242 have class `0100` (paddies, including lotus)
  and 13,418 have `0200` (other agricultural land). The latter mixes fruit, grapes, vegetables and other uses.
  Do not map it to the orchard, vineyard or berry classes in `tools/build_crops.py`. [A12](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-A12.html)
  (**opened**, Kagawa ZIP) describes agricultural zones. The FY2015 licence singles out Okayama as restricted.
- **Buildings.** The [Takamatsu catalogue](https://api.plateauview.mlit.go.jp/datacatalog/citygml/37201) lists 408 building meshes for 2022. In [mesh 51332769](https://assets.cms.plateau.reearth.io/assets/f8/919edd-4961-4b84-a02d-61254c9d2d53/37201_takamatsu-shi_city_2022_citygml_4_op/udx/bldg/51332769_bldg_6697_op.gml)
  all 13 buildings had `lod0RoofEdge`, `lod1Solid` and `measuredHeight` (4.5–15.1 m). None had `lod0FootPrint`.
  A roof can overhang the ground outline. Preserve height provenance and treat the floor-count sentinel 9999
  as unknown. The [annual ZIP](https://api.plateauview.mlit.go.jp/datacatalog/citygml/37201-2022/citygml.zip) reported 821,695,076 bytes. Its README, metadata
  and this mesh were **opened** by range. The full ZIP and other cities' terms were **not checked**.
  The [CKAN listing](https://www.geospatial.jp/ckan/dataset/plateau-37201-takamatsu-shi-2022) was **search only**
  during year-end maintenance. The MLIT distribution service worked.

### Help points and evacuation

[The GSI download table](https://www1.gsi.go.jp/geowww/saigai/hinanmap/hinanjocp/hinanbasho/koukaidate.html) (**opened**) temporarily offered national files during maintenance
scheduled for 28 December–5 January. The [regular site](https://hinanmap.gsi.go.jp/index.html) timed out
(**search only**). Anonymous whole transfers stalled. Byte ranges recovered each complete CSV and usage notice.
The CSVs passed ZIP CRC checks. Both ZIPs had Last-Modified 25 December 2026. That is a file date, not a local
designation date. The GeoJSON members were **not checked**.

| Municipal designation | National rows | Kagawa rows | What to keep |
|---|---:|---:|---|
| 指定緊急避難場所 (`mergeFromCity_2.csv`) | 116,013 | 962 | Emergency place ID, coordinates, eight hazard flags and notes |
| 指定避難所 (`mergeFromCity_1.csv`) | 83,493 | 694 | Temporary shelter ID, coordinates, eligibility, municipal conditions and notes |

The first file distinguishes flood, landslide or debris flow, storm surge, earthquake, tsunami, large fire,
inland flooding and volcanic phenomena. A `1` marks the designation. A blank confers none. Only 40,743 rows
carry the tsunami flag. In the second file 9,367 rows carry eligibility text. Both files include all 47
prefectures, limited to records municipalities registered and agreed to publish.

Do not add the two totals as distinct facilities. In the first file 62,060 rows mark the same address as a
shelter. Sapporo's もみじ台中学校 has a different ID in each file. Its emergency row marks earthquake and
leaves tsunami blank. A single generic shelter pin loses both the distinction and the restrictions.

**Carry the [GSI cautions](https://www.gsi.go.jp/bousaichiri/hinanbasho-menseki.html) to readers.** Municipal data may be incomplete or stale. Confirm
current details with the municipality. Distinguish places for immediate evacuation by designated hazard from
shelters for a temporary stay. The data change at any time and offline copies age. Preserve the supplied
`ご利用上の注意.txt` alongside translations. Do not infer that a site is open or safe for another hazard.

In Shikoku, 83 of 820 OSM `amenity=shelter` objects were tagged `shelter_type=public_transport`.
`tools/build_places_region.py` filters by type and name and also accepts some huts. Its 138 stored shelter
rows do not establish disaster designation. The PBF also had **19** `emergency=defibrillator` nodes.
That tag has no class in this builder. Access hours, working status and any separate national AED register
were **not checked**. The KSJ [P20](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-P20.html) Kagawa file (**opened**) contains 1,022 historic FY2012 records
under restrictive terms. Use neither that file nor OSM shelters as a substitute for the two current lists.

## How addresses are written

The [Digital Agency](https://www.digital.go.jp/policies/base_registry_address) (**opened**) shows two systems. In domestic order, write prefecture,
municipality or Tokyo special ward, administrative ward where applicable, then town or locality (町字,
*chōaza*, including 丁目 *chōme* where present). Keep the building and unit when given.

- **Residential display (住居表示).** In 東京都千代田区霞が関二丁目1番6号, 二丁目 belongs to the locality,
  1番 is a block and 6号 a residence number. A short form might end in `2-1-6`.
- **Parcel addressing (地番).** In 石川県加賀市大聖寺南町二41番地 the last part identifies a lot (*banchi*).
  Keep branch numbers. Do not force every numeric sequence into one chōme–banchi–gō pattern.
  [Shibuya's example](https://www.city.shibuya.tokyo.jp/kankyo/kenchiku/kenchiku-tetsuzuki/jukyohyouji.html) includes a room suffix in `2番3ー101号`. Keep lettered building names and
  room suffixes intact. [The agency's account](https://digital-agency-news.digital.go.jp/articles/2025-10-31-0) also describes Kyoto street aliases, omitted
  components and variant characters (**opened**).
- **Postcodes.** Keep seven digits as text including leading zeros. Accept `〒100-0001` and `1000001`.
  [Japan Post's UTF-8 data](https://www.post.japanpost.jp/service/search/zipcode/download/utf-readme.html) use field 3, not the historic field 2. Both that file (124,576 rows,
  28 December) and the [romanised file](https://www.post.japanpost.jp/service/search/zipcode/download/readme_ro.html) (124,840 rows, 9 November) give 1000001 for
  東京都千代田区千代田. The row counts differ. Match by postcode and locality with ambiguity preserved.
  Neither file locates a particular door. Business-specific codes were **not checked**.

### What can be fetched

The [official town master](https://dataset.address-br.digital.go.jp/documents/b80e77a0e2d24e5692be4af885eb3de7) (**opened** via public ArcGIS metadata) and the two Tokyo residence
records list CC BY 4.0. All three linked downloads returned country-based 403 responses here. This does
not establish a key requirement or successful anonymous bulk access elsewhere. The former `catalog.registries.digital.go.jp` hostname
failed DNS. `data.go.jp` led to the general e-Gov portal (**opened**), with no equivalent ZIP verified. The agency describes text through 町字 as official, with positions and lower-level data still
experimental. The [announced migration](https://www.digital.go.jp/policies/base_registry_address/csv-format-change) (**opened**) plans a revised, gzip-compressed town file,
representative points and a Kyoto street field for 27 January 2027. Pin release and schema before testing.

[Geolonia V2](https://github.com/geolonia/japanese-addresses-v2) (**opened**) served a 47-prefecture index, 94 Shibuya ward town entries and a residence
sample with block, residence numbers and coordinates. Both JSON timestamps resolved to 25 December 2024 UTC.
Use these as test cases only. A representative point cannot confirm a building entrance or a unit.

### What search does here

Called the functions in `engine/address_search.py` and ran SQLite 3.50.4 FTS5 prefix queries locally.

| Input | Observed behaviour |
|---|---|
| `東京都千代田区霞が関二丁目1番6号` | Both normalisers leave `1 6`. The US test is false and the German parser returns no address. |
| `100-0001 東京都千代田区千代田` | The number-first test is true. `_parts` makes `100-0001` the house number and finds no street or ZIP. The normal place fallback is bypassed. |
| `Shibuya 1-2-3` | `_parts_de` takes `3` as the house number and `shibuya 1 2` as street words. |
| `1-2-3 Shibuya` | The US reading makes `1-2-3` the number and `shibuya` the street. |
| `東京`, `とうきょう`, `トウキョウ`, `Tōkyō` | The first three disappear in both address normalisers. The last becomes `t ky`. |
| `東京都渋谷区` indexed alone | `unicode61` makes one token. The prefix `東京` matches. `渋谷`, `渋谷区`, `しぶや`, `Shibuya` and `Tokyo` miss. |

`find_addresses` dispatches only to `us` and `de-1` indexes. A missing scheme defaults to US rules.
The US parser looks for a trailing five-digit ZIP and strips the four-digit extension in ZIP+4.
`tools/build_addresses.py` filters to US rows with number and street, takes five postcode characters and two
region characters. A Japan index needs a separate matching rule and structured address components.

Place search is separate. `server.py` splits with `\w+` and builds FTS prefix expressions.
`tools/build_places_region.py` indexes name and detail with `unicode61`. Its alternate-name selection tries
Chinese before English, keeps only the first available alternative and never asks for Japanese readings.
Index prefecture, ward and locality as separate terms. Keep the display spelling and add attested kanji, kana
and rōmaji aliases such as 東京 / とうきょう / Tōkyō / Tokyo, 大阪 / オオサカ / Ōsaka / Osaka and
渋谷区 / シブヤク / Shibuya-ku / Shibuya. Fold macrons, character width, kana script and numeric separators
for lookup while preserving the original. Never turn a postcode or locality match into an exact house.

## Licences and attribution

The following terms were **opened** unless a gap is named. The JSON gives exact proposed credit strings for
the editions used. Where publishers give examples, substitute the actual dataset, URL, changes and editor.
Keep the notices available offline.

- **OSM, share-alike.** Show [“© OpenStreetMap contributors”](https://www.openstreetmap.org/copyright) and state the data are under
  [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Include its text or URL and intact notices with the database and documentation.
  Follow the [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Offer the derivative database or machine-readable changes
  under the licence. Keep other sources separate pending review of any combined database.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.ja), no share-alike.** Retain supplied credits, copyright, licence and disclaimer notices,
  source links and prior changes. Identify edits and link the licence. MLIT's current KSJ site default and
  individual releases differ. N03 and L03-b link the [Government Standard Terms-based version](https://nlftp.mlit.go.jp/ksj/other/agreement_01.html)
  and explicitly offer CC BY 4.0. Credit for the boxes in this proposal follows.

  > 出典：「国土数値情報（行政区域データ）」（国土交通省）（https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-N03-2026.html）（2026年12月28日取得）。「国土数値情報（行政区域データ）」をもとにLastbookが都道府県別の外接矩形を算出。CC BY 4.0（https://creativecommons.org/licenses/by/4.0/legalcode.ja）

- **[Public Data License 1.0](https://www.digital.go.jp/resources/open_data/public_data_license_v1.0), no share-alike.** Covered material permits redistribution and
  adaptation with source and change notices. Section 1.7 permits CC BY 4.0 use. Follow [GSI's conditions](https://www.gsi.go.jp/kikakuchousei/kikakuchousei40182.html)
  and the additional facility cautions above. GSI's tile example is
  “地理院タイル （標高タイル（基盤地図情報数値標高モデル））を加工して作成”. Name Lastbook as processor and link
  the catalogue. The [ABR terms](https://www.digital.go.jp/policies/base_registry_address_tos) likewise require source, URL and disclosure of edits and editor.
- **PLATEAU.** Takamatsu's own README offers CC BY 4.0 and the metadata says “Licensed under CC BY 4.0”.
  Credit 高松市 and 国土交通省 Project PLATEAU for the named edition. No share-alike under that choice.
  Check survey restrictions for the intended use under [MLIT §3](https://www.mlit.go.jp/plateau/site-policy/) before redistribution.
- **Japan Post and Geolonia.** Japan Post permits free redistribution of postal data without mandatory credit
  or share-alike. Suggested credit is “日本郵便株式会社 郵便番号データ”. Geolonia specifies CC BY 4.0 for data
  and MIT for scripts. Preserve underlying credits as well.
- **Not usable as found.** MLIT's [legacy terms](https://nlftp.mlit.go.jp/ksj/other/agreement_02.html) exclude redistribution of copies marked 非商用
  (W01, W05, P23, P20 and Okayama A12). The allowance for non-database GIS results does not clear a SQLite
  pack. W09 is marked 商用可 and requires passing on terms, limitations and rights. Defer A31a until local
  conditions are verified. Also exclude raw FGD pending survey review and ABR parcel data including
  derivatives. ABR §1.3 adds Ministry of Justice terms for those products. The linked page redirected to
  [maintenance](https://aigid.jp/2026/12/3563/) and its terms were **not checked**.

## Suggested first pilot build

Start with **Kagawa (`JP-37`)**. It uses the smallest regional input and exercises both a city and inhabited
islands. Build only the place finder and ordinary help points into a separate directory. Pin the N03 member
above and [`shikoku-261227.osm.pbf`](https://download.geofabrik.de/asia/japan/shikoku/shikoku-261227.osm.pbf) (93,630,968 bytes, SHA-256 `77e17daa7cfae679b4039a9a380349264bcf10ec799fa480ac9d4dc95eb90cf1`).
Retain a local copy with the digest because dated mirrors can rotate. The national boundary archive can be
shared by later builds.

The unmodified `tools/build_places_region.py` ran on the whole Shikoku file with `--region Shikoku`. A separate
scratch check selected stored point coordinates covered by any of the 721 Kagawa polygons, copied those rows in
ID order into the same empty schemas and rebuilt `place_fts`. Counts below are stored rows after deduplication.

| Selection | Places | Help points | `places.sqlite` bytes | `national.sqlite` bytes, POIs only |
|---|---:|---:|---:|---:|
| Full Shikoku input | 8,491 | 10,341 | 1,732,608 | 1,290,240 |
| Kagawa padded rectangle | 3,022 | 4,841 | — | — |
| Kagawa polygon test | 1,344 | 2,723 | 311,296 | 339,968 |

Allow roughly **636 KiB** for the pair at this scope. Both passed SQLite integrity checks. The scratch copy
retains Shikoku detail labels. No complete map pack was built. In the subset, `高松` found `高松市` but
`Takamatsu`, `たかまつ` and `タカマツ` missed. Both `小豆島` and `Shodoshima` found the island.

For the first builder change, test reruns, IDs, latitude/longitude order, city and island searches and neighbouring
prefecture exclusions. Log unmatched points for review. Across Shikoku, 183 place rows and 64 help points
fell outside all four prefecture outlines, including harbour labels. A point or area centroid can fall offshore.
Keep source provenance and credits. Defer roads and full packaging, address ingestion and search changes,
terrain, crops, buildings, water, official evacuation data and new AED classes. The evacuation layer needs a way
to retain the hazard flags, eligibility and warnings before a reader can use it.
