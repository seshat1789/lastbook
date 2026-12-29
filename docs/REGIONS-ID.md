# Detailed maps for Indonesia: a proposal

This proposal is for discussion. It answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
The [JSON companion](regions-id-proposed.json) describes seven possible downloads and the 38 first-level
divisions inside them. No code reads it. Nothing here changes the app or ships in a build.

**How things were checked.** On 28 December 2026 (UTC), an AI assistant read the linked records, tried public
downloads without credentials, measured three ADM1 files and ran the existing regional place builder in a
scratch directory. **opened** means the named page, response, file or licence was fetched and read.
**search only** means only a search result was readable. **not checked** marks an unresolved question.
A byte range checks access to that object. It cannot establish complete coverage. Counts below distinguish
source objects, polygon components and stored SQLite rows.

- **Reserve `ID` for Idaho.** Both US code lists already use it. Keep the full code, for example
  `ID-ML` for the Maluku group and `ID-MA` for Maluku province.
- **Start with seven island groups.** The country spans 46° of longitude. Java has the largest OpenStreetMap
  extract, about half the national file size. Keep a province option for crowded areas.
- **The two openly licensed boundary files still have 34 features.** Indonesia's geospatial agency
  (Badan Informasi Geospasial, BIG) serves 38. Its service gives no verified open redistribution terms.
  The four new Papua provinces all fit within one group.
- **An extract name can be misleading.** Bangka Belitung belongs to the Sumatra group. It falls inside
  Geofabrik's Kalimantan cut. A builder that trusts the file name would miss islands.
- **Test Maluku first.** A repeatable place and help-point build fits in 748 KiB. Coverage checks turned up
  both a neighbouring village and islands in the adjacent Papua extract.

## What a region is

Statistics Indonesia (BPS) lists 38 provinces in [*Variabel: Provinsi*](https://sirusa.web.bps.go.id/metadata/variabel/fefa8471-d2d2-3c76-132d-cd40fe774e78)
(**opened**, Badan Pangan Nasional metadata updated 30 July 2026). Queries to BIG and the disaster management
agency (BNPB) also returned 38 names. ISO's classification distinguishes 36 provinces, the Jakarta capital district
and the special region of Yogyakarta at this level. Below it are regencies or cities, districts and villages.

The Cabinet Secretariat records the inauguration of Papua Selatan, Papua Tengah and Papua Pegunungan on
[11 November 2022](https://setkab.go.id/mendagri-resmikan-tiga-provinsi-baru-di-papua/) and Papua Barat Daya on
[9 December 2022](https://setkab.go.id/provinsi-papua-barat-daya-diresmikan-indonesia-sekarang-miliki-38-provinsi/)
(both opened through the web reader, direct requests returned 500). Add Papua and Papua Barat for six in
`ID-PP`. A 2026 file date alone cannot establish that the internal lines reflect those changes.

### Codes

**`ID` already means Idaho** in [`STATE_CODES` and `STATES`](../engine/address_search.py) and
[`NAMES`](../packaging/state_maps.py) at `7abe0b4`. The two sets of 52 keys agree. Comparing all 45 suffixes
also finds `KS` Kansas, `LA` Louisiana, `MA` Massachusetts, `PA` Pennsylvania and `RI` Rhode Island.
Keep `ID` as country metadata only. Never write an Indonesian `Lastbook-Map-ID.zip` or `addresses/ID.sqlite`.
Keep the hyphen in `ID-JW`, `ID-JK` and every other map ID. The existing `eu-…` list is for Europe.

[ISO's browser](https://www.iso.org/obp/ui/#iso:code:3166:ID) returned 403 directly and a JavaScript shell
through the web reader (live table **not checked**). [Debian's iso-codes data](https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/iso_3166-2.json)
and [*ISO 3166-2:ID*](https://en.wikipedia.org/wiki/ISO_3166-2:ID) (both **opened**) agree on the codes
and parent groups. Use the spelling *Papua Pegunungan* from the Indonesian records. Debian has *Pengunungan*.
Jakarta Raya and Yogyakarta in the code list correspond to BIG's DKI Jakarta and Daerah Istimewa Yogyakarta.

[`manifest.py`](../engine/setup/manifest.py) accepts hyphens in map IDs. Address index IDs must still
match `[A-Z]{2}`, and [`install.py`](../engine/setup/install.py) carries over only two-capital
`.sqlite` and `.json` address filenames. A valid map ID alone neither publishes a region nor installs its index.

### Boxes

Use **one download per ISO geographical unit**. Compute the extent of all vertices in every ring of the
member features, with longitude first. Count the polygon components before combining the envelopes. A hole
does not add a component and a component need not be an island. [`state_box()`](../packaging/build_packs.py)
adds 0.15° on each side of the ZCTA centroid extent for `map_sets.state`. Here the source is ADM1. After that
margin, round west and south down and east and north up to 0.01° as in [REGIONS-AE.md](REGIONS-AE.md).
Raw boxes below are displayed to five decimal places. JSON retains the exact source extrema and full SHA-256s.

| ISO | Name | Provinces today | Source parts | West, south, east, north | With margin | PBF bytes |
|---|---|---:|---:|---|---|---:|
| `ID-SM` | [Sumatra / Sumatera](https://download.geofabrik.de/asia/indonesia/sumatra/index.html) | 10 | HDX 2,522 | 95.01079, -6.16856, 109.16397, 6.07693 | 94.86, -6.32, 109.32, 6.23 | 283,597,591 |
| `ID-JW` | [Java / Jawa](https://download.geofabrik.de/asia/indonesia/java/index.html) | 6 | HDX 758 | 105.09985, -8.78036, 116.27019, -5.04886 | 104.94, -8.94, 116.43, -4.89 | 901,236,382 |
| `ID-KA` | [Kalimantan](https://download.geofabrik.de/asia/indonesia/kalimantan/index.html) | 5 | GB 74 | 108.59906, -5.10152, 118.98731, 4.40782 | 108.44, -5.26, 119.14, 4.56 | 147,821,003 |
| `ID-SL` | [Sulawesi](https://download.geofabrik.de/asia/indonesia/sulawesi/index.html) | 6 | HDX 1,338 | 117.03848, -7.75894, 127.16396, 5.56582 | 116.88, -7.91, 127.32, 5.72 | 158,638,179 |
| `ID-NU` | [Nusa Tenggara](https://download.geofabrik.de/asia/indonesia/nusa-tenggara/index.html) | 3 | GB 95 | 114.43153, -11.00783, 125.19262, -7.47933 | 114.28, -11.16, 125.35, -7.32 | 178,028,632 |
| `ID-ML` | [Maluku](https://download.geofabrik.de/asia/indonesia/maluku/index.html) | 2 | HDX 1,401 | 124.28305, -8.34668, 134.90855, 2.64551 | 124.13, -8.50, 135.06, 2.80 | 27,032,380 |
| `ID-PP` | [Papua](https://download.geofabrik.de/asia/indonesia/papua/index.html) | 6 | HDX 619 | 129.30771, -9.12702, 141.01944, 0.93780 | 129.15, -9.28, 141.17, 1.09 | 36,537,001 |

All three boundary sources were **opened** without an account. Each group box uses just one file.

- **HDX** — [*Indonesia - Subnational Administrative Boundaries*](https://data.humdata.org/dataset/cod-ab-idn)
  and its [API record](https://data.humdata.org/api/3/action/package_show?id=cod-ab-idn). BPS via OCHA, COD-AB
  v01, CC BY 3.0 IGO. The [archive](https://data.humdata.org/dataset/84a1d98a-790b-4d66-9d14-bbfa48500802/resource/54b70ea8-1606-45b3-8f71-fbfb22734559/download/idn_admin_boundaries.geojson.zip)
  transfer timed out. Both ADM0 and ADM1 were recovered in full and passed ZIP CRC checks. A second ADM1
  retrieval by byte ranges agreed. `idn_admin1.geojson` has 92,815,652 bytes, SHA-256 `2bb23d0d…3afb950c`,
  34 features and 8,100 parts. The rows say valid from 1 April 2020 and updated 18 December 2026.
  Use `adm1_srcid` within this snapshot only. **Old `ID91` is Papua Barat and `ID94` is Papua.** BIG's
  current `KDPPUM` 91 is Papua and 94 is Papua Tengah. Combining both old features for `ID-PP` avoids a
  false one-to-one join.
- **GB** — [geoBoundaries gbOpen IDN ADM1](https://www.geoboundaries.org/api/current/gbOpen/IDN/ADM1/),
  [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/IDN/ADM1/geoBoundaries-IDN-ADM1.geojson),
  `IDN-ADM1-65028918`, 15,316,231 bytes, SHA-256 `3a23ce2a…48f3d189`. William & Mary geoLab from OSM /
  Wambacher, ODbL 1.0, reference year 2017, built 2 November 2026. Its 34 features have 1,335 parts.
  Use `shapeISO` for Kalimantan and Nusa Tenggara. HDX's padded south edge for Kalimantan is −4.90°,
  short of BIG's −4.9427441°. Its Nusa Tenggara box stops at −7.91° northward, short of −7.7786579°.
  The two GB boxes cover those extremes.
- **BIG** — [*Layer: Batas Administrasi Provinsi (ID: 0)*](https://geoservices.big.go.id/gis/rest/services/STIG/Batas_Provinsi/MapServer/0)
  and [the query used](https://geoservices.big.go.id/gis/rest/services/STIG/Batas_Provinsi/MapServer/0/query?where=1%3D1&outFields=KDPPUM,WADMPR&outSR=4326&maxAllowableOffset=0.0001&geometryPrecision=7&f=geojson).
  34,440,133 bytes, SHA-256 `f110f120…752d24c5`, 38 features and 19,280 parts. These measurements describe
  the generalized response (0.0001° maximum offset, seven decimal places, first two ordinates).
  The [service record](https://geoservices.big.go.id/gis/rest/services/STIG/Batas_Provinsi/MapServer/info/iteminfo)
  has a blank `licenseInfo`. **Not usable as found** for redistribution. Use it only to check measurements.
  [BNPB's *Layer: Batas Provinsi (ID: 1)*](https://gis.bnpb.go.id/server/rest/services/Basemap/batas_administrasi/MapServer/1)
  returned the names but the geometry query failed (500). Its redistribution terms were also unverified.

**Country cross-check.** The combined HDX province (ADM1) envelope matches its country (ADM0) file at
`95.010786399999972, -11.007615091, 141.0194444, 6.076930001`, or `94.86, -11.16, 141.17, 6.23` with margin.
BIG gives `94.971911, -11.0076154, 141.0200418, 6.0767918`. The largest difference is 0.039° at the west.
GB gives `95.0109845, -11.0078261, 141.0194444, 5.9072348`. Even padded, GB alone misses the northern tip
of Aceh in the other two sources. Each of the seven selected padded boxes contains the whole corresponding
BIG extent. Check the contents of each download separately.

### Province alternative

The figures here are comparisons from BIG only. The JSON gives each province's name, parent, source key,
part count and full-precision boxes. For example, the Jakarta box extends north to 5.20° S including
offshore components. Using only mainland Jakarta would cut those off.

| Group | Province | Indonesian name | Parts | West, south, east, north | With margin |
|---|---|---|---:|---|---|
| `ID-SM` | `ID-AC` | Aceh | 403 | 94.97191, 1.97715, 98.28744, 6.07679 | 94.82, 1.82, 98.44, 6.23 |
| `ID-SM` | `ID-SU` | Sumatera Utara | 239 | 97.05751, -0.63878, 100.43446, 4.30255 | 96.90, -0.79, 100.59, 4.46 |
| `ID-SM` | `ID-SB` | Sumatera Barat | 379 | 98.59654, -3.57302, 101.89288, 0.90672 | 98.44, -3.73, 102.05, 1.06 |
| `ID-SM` | `ID-RI` | Riau | 76 | 100.04972, -1.12760, 103.81358, 2.92115 | 99.89, -1.28, 103.97, 3.08 |
| `ID-SM` | `ID-JA` | Jambi | 10 | 101.13056, -2.77006, 104.50073, -0.73048 | 100.98, -2.93, 104.66, -0.58 |
| `ID-SM` | `ID-SS` | Sumatera Selatan | 9 | 102.06389, -4.92416, 106.22068, -1.62693 | 101.91, -5.08, 106.38, -1.47 |
| `ID-SM` | `ID-BE` | Bengkulu | 10 | 101.02239, -5.51444, 103.79049, -2.28865 | 100.87, -5.67, 103.95, -2.13 |
| `ID-SM` | `ID-LA` | Lampung | 457 | 103.59071, -6.16800, 106.28055, -3.72370 | 103.44, -6.32, 106.44, -3.57 |
| `ID-SM` | `ID-BB` | Kepulauan Bangka Belitung | 536 | 105.10851, -3.80156, 108.87183, -1.49340 | 104.95, -3.96, 109.03, -1.34 |
| `ID-SM` | `ID-KR` | Kepulauan Riau | 2,512 | 103.27968, -1.27536, 109.16711, 4.79582 | 103.12, -1.43, 109.32, 4.95 |
| `ID-JW` | `ID-JK` | DKI Jakarta | 123 | 106.39042, -6.37261, 106.97339, -5.20245 | 106.24, -6.53, 107.13, -5.05 |
| `ID-JW` | `ID-JB` | Jawa Barat | 43 | 106.37027, -7.82099, 108.84676, -5.80661 | 106.22, -7.98, 109.00, -5.65 |
| `ID-JW` | `ID-JT` | Jawa Tengah | 63 | 108.55585, -8.21174, 111.69139, -5.72537 | 108.40, -8.37, 111.85, -5.57 |
| `ID-JW` | `ID-YO` | Daerah Istimewa Yogyakarta | 34 | 110.00353, -8.20562, 110.83881, -7.54116 | 109.85, -8.36, 110.99, -7.39 |
| `ID-JW` | `ID-JI` | Jawa Timur | 550 | 110.89529, -8.78020, 116.27015, -5.04297 | 110.74, -8.94, 116.43, -4.89 |
| `ID-JW` | `ID-BT` | Banten | 150 | 105.09987, -7.01620, 106.77986, -5.80760 | 104.94, -7.17, 106.93, -5.65 |
| `ID-NU` | `ID-BA` | Bali | 41 | 114.43163, -8.84926, 115.71244, -8.06162 | 114.28, -9.00, 115.87, -7.91 |
| `ID-NU` | `ID-NB` | Nusa Tenggara Barat | 456 | 115.82099, -9.10966, 119.34616, -8.08005 | 115.67, -9.26, 119.50, -7.93 |
| `ID-NU` | `ID-NT` | Nusa Tenggara Timur | 664 | 118.92708, -11.00762, 125.19333, -7.77866 | 118.77, -11.16, 125.35, -7.62 |
| `ID-KA` | `ID-KB` | Kalimantan Barat | 216 | 108.59846, -3.06792, 114.20552, 2.08146 | 108.44, -3.22, 114.36, 2.24 |
| `ID-KA` | `ID-KT` | Kalimantan Tengah | 28 | 110.73195, -3.54358, 115.84936, 0.79101 | 110.58, -3.70, 116.00, 0.95 |
| `ID-KA` | `ID-KS` | Kalimantan Selatan | 78 | 114.34664, -4.94274, 117.45816, -1.31258 | 114.19, -5.10, 117.61, -1.16 |
| `ID-KA` | `ID-KI` | Kalimantan Timur | 259 | 113.83437, -2.40959, 119.03709, 2.56902 | 113.68, -2.56, 119.19, 2.72 |
| `ID-KA` | `ID-KU` | Kalimantan Utara | 85 | 114.56165, 1.11406, 117.98814, 4.40846 | 114.41, 0.96, 118.14, 4.56 |
| `ID-SL` | `ID-SA` | Sulawesi Utara | 371 | 123.10482, 0.29213, 127.16351, 5.56632 | 122.95, 0.14, 127.32, 5.72 |
| `ID-SL` | `ID-ST` | Sulawesi Tengah | 2,080 | 119.42653, -3.64056, 124.18141, 1.37428 | 119.27, -3.80, 124.34, 1.53 |
| `ID-SL` | `ID-SN` | Sulawesi Selatan | 439 | 117.03829, -7.75893, 122.22255, -1.94729 | 116.88, -7.91, 122.38, -1.79 |
| `ID-SL` | `ID-SG` | Sulawesi Tenggara | 425 | 120.86451, -6.21308, 124.61686, -2.77329 | 120.71, -6.37, 124.77, -2.62 |
| `ID-SL` | `ID-GO` | Gorontalo | 134 | 121.16123, 0.30628, 123.55229, 1.05565 | 121.01, 0.15, 123.71, 1.21 |
| `ID-SL` | `ID-SR` | Sulawesi Barat | 92 | 117.05841, -3.57056, 119.87487, -0.84910 | 116.90, -3.73, 120.03, -0.69 |
| `ID-ML` | `ID-MA` | Maluku | 2,127 | 125.72252, -8.34541, 134.90846, -2.72547 | 125.57, -8.50, 135.06, -2.57 |
| `ID-ML` | `ID-MU` | Maluku Utara | 1,041 | 124.28314, -2.47720, 129.92356, 2.64525 | 124.13, -2.63, 130.08, 2.80 |
| `ID-PP` | `ID-PA` | Papua | 450 | 134.29936, -4.11628, 141.00472, 0.93794 | 134.14, -4.27, 141.16, 1.09 |
| `ID-PP` | `ID-PB` | Papua Barat | 1,455 | 131.57745, -4.33080, 135.33417, -0.71378 | 131.42, -4.49, 135.49, -0.56 |
| `ID-PP` | `ID-PS` | Papua Selatan | 26 | 137.49597, -9.12554, 141.02004, -4.54132 | 137.34, -9.28, 141.18, -4.39 |
| `ID-PP` | `ID-PT` | Papua Tengah | 97 | 134.58526, -5.14605, 138.35427, -2.27454 | 134.43, -5.30, 138.51, -2.12 |
| `ID-PP` | `ID-PE` | Papua Pegunungan | 1 | 137.82699, -5.26481, 141.00247, -3.10696 | 137.67, -5.42, 141.16, -2.95 |
| `ID-PP` | `ID-PD` | Papua Barat Daya | 3,121 | 129.29993, -2.28385, 133.49390, 1.08128 | 129.14, -2.44, 133.65, 1.24 |

### What the downloads cover

[Geofabrik's *Download OpenStreetMap for Indonesia (with East Timor)*](https://download.geofabrik.de/asia/indonesia.html)
(**opened**) lists a national PBF, seven Indonesian sub-extracts and a separate East Timor link. There is no
nationwide free Shapefile or GeoPackage there. All eight Indonesia PBF tests returned 307 to a dated file,
then 206 with a valid `OSMHeader`. Sizes in the table are bytes from `Content-Range`, not installed sizes.
The seven pages reported data to 27 December 2026, 21:21:36 UTC. The JSON pins the dated URLs and the
cut polygons checked. Maluku and Papua were also downloaded in full.

- **One map** would start with a 1,745,524,408-byte PBF spanning both countries. The padded HDX country
  rectangle covers 46.31° × 17.39°, including intervening sea and foreign land. Every reader would get
  detail for the entire archipelago. The size of that finished map is unknown.
- **38 maps** give the most choice. But 72 of 703 pairs of padded BIG rectangles overlap in positive area,
  up from 59 before padding. No open, verified 38-way provincial cut was established here.
- **Seven maps** have nine overlapping pairs out of 21. Their advantage is the smaller number of extracts and
  fewer internal cuts. The overlap rate itself is higher. These are rectangle counts, with no estimate of
  duplicate bytes. Measure Java separately before publishing. A Jakarta or Yogyakarta option could be useful
  if the Java set is too big. Grouping Java with Bali would require another cut and a custom ID. All 28,360
  HDX Bali vertices fell in [Nusa-Tenggara](https://download.geofabrik.de/asia/indonesia/nusa-tenggara/nusa-tenggara.geojson)
  and none in [Java](https://download.geofabrik.de/asia/indonesia/java/java.geojson) (both **opened**).

**Checking the extract boundaries.** The test compared vertices, including ring closures, with Geofabrik's
published cut polygons, counting points on an edge as inside. All the following masks were **opened**.
Vertices outside a mask are reasons to inspect the data. They do not measure missing buildings or people.

- All 41,384 HDX vertices for Kepulauan Bangka Belitung and 312 for Kepulauan Riau fell outside
  [Sumatra](https://download.geofabrik.de/asia/indonesia/sumatra/sumatra.geojson) and inside
  [Kalimantan](https://download.geofabrik.de/asia/indonesia/kalimantan/kalimantan.geojson).
  BIG independently places all 20,357 Bangka Belitung vertices there. For `ID-SM`, recut the national PBF
  or include the relevant islands from the Kalimantan file. Deduplicate on OSM type and ID before conversion.
- 71 HDX Sulawesi Tengah vertices fall in [Maluku](https://download.geofabrik.de/asia/indonesia/maluku/maluku.geojson)
  and 106 Sulawesi Barat vertices in Kalimantan outside the
  [Sulawesi](https://download.geofabrik.de/asia/indonesia/sulawesi/sulawesi.geojson) mask. In the Kalimantan
  border area, 53 HDX vertices even fall outside the [national mask](https://download.geofabrik.de/asia/indonesia/indonesia.geojson).
  Check shared land borders with Malaysia, Papua New Guinea and Timor-Leste independently.
- **Timor-Leste** needs special care even in `ID-NU`. The [Timor-Leste government](https://timor-leste.gov.tl/?lang=en&p=91)
  and [UNDP](https://www.undp.org/timor-leste/news/oe-cusse-hidden-gems-timor-leste) describe the separate
  Oecusse exclave on western Timor (**search only**, timeout and 403). Use country membership for counts.
  Keep cross-border context distinguishable. These envelopes express no position on sovereignty.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM means OpenStreetMap contributors via Geofabrik. All OSM rows
use the public PBF checks above. Other than the explicitly described samples, nationwide completeness is
**not checked**.

| Layer | US source today | Proposed source and publisher | Licence and anonymous access | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), EU / ESA, Airbus via Sinergise | WorldDEM-30, unsigned AWS tiles | **opened** · four 206 TIFF headers, no complete grid check |
| Water (`water.sqlite`) | USGS NHD | OSM rivers, water polygons and coastlines | ODbL 1.0, public | **opened** · distinguish mapped water from drinking-water access |
| Dams and flood defences | USACE NID | OSM dams, weirs and dykes, kept separate | ODbL 1.0, public | **opened** · 6 dams, 29 weirs and 5 dykes tagged in the Maluku PBF, no verified protection levels |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium led by VITO | CC BY 4.0, unsigned AWS tiles | **opened** · two 206 TIFF headers, land cover only |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Overture buildings](https://stac.overturemaps.org/2026-12-16.0/buildings/building/collection.json), Overture Maps Foundation, with OSM heights where matched | ODbL 1.0, public STAC and ranges, keep input credits | **opened** · Jakarta sample below |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | Named OSM settlements and islands, BPS via OCHA and geoBoundaries for boxes only | ODbL 1.0 and CC BY 3.0 IGO, public | **opened** · Maluku place finder tested |
| Roads and base map | OSM | OSM highways, paths, ferry links and coastline | ODbL 1.0, public | **opened** · extracts and masks, road build **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM `addr:*` as a candidate, no national index proposed | ODbL 1.0, public. No verified Indonesian Overture source | **opened** · local samples below |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities and selected emergency features | ODbL 1.0, public | **opened** · measured with the regional reader |

**Terrain and crops.** The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
and [AWS instructions](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) (**opened**) distinguish
a 30 m surface model, including roofs and canopy, from bare-earth elevation. The public AWS release can have
gaps. Check tiles, vertical reference and voids before drawing contours. Do not infer tsunami inundation,
volcano danger or safe routes. [WorldCover's manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf)
(**opened**, table 3) puts annual cropland in class 40, mangroves in 95 and oil palm within tree cover (10).
Calling these orchards, vines or berries would mislead readers. The Copernicus portal and WorldCover viewer
have registration steps. Unsigned AWS requests over Java and Bali returned 3,600 × 3,600 and 36,000 × 36,000
TIFF headers respectively. Pixel values were **not checked**.

**Buildings and addresses.** [Attribution and Licensing | Overture Documentation](https://docs.overturemaps.org/attribution/)
and [release 2026-12-16.0](https://stac.overturemaps.org/2026-12-16.0/catalog.json) were **opened**.
Anonymous ranges returned GeoParquet headers and PMTiles directories. The Jakarta [building tile](https://tiles.overturemaps.org/2026-12-16.0/buildings.pmtiles)
at `14/13053/8473` held 12,436 distinct building IDs, excluding 46 building parts. Its source entries
included OSM (10,921), [Google Open Buildings](https://sites.research.google/gr/open-buildings/) (1,226)
and Microsoft (289). The corresponding [address tile](https://tiles.overturemaps.org/2026-12-16.0/addresses.pmtiles)
was absent. Indonesia was absent from the 41 country or territory headings for addresses. The
[address collection](https://stac.overturemaps.org/2026-12-16.0/addresses/address/collection.json)
says `other` for licensing. Indonesian Overture addresses are **not usable as found**. A national row
count remains **not checked**.

[Microsoft's direct release](https://github.com/microsoft/GlobalMLBuildingFootprints) and
[12 November index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) (**opened**)
list 601 distinct Indonesian quadkeys. An anonymous 65,536-byte gzip sample from `310012111` decoded to a
polygon. Defer that alternative until the licensing discrepancy below is resolved.

### National sources that need more work

- **BIG** — [Ina-Geoportal](https://tanahair.indonesia.go.id/), [Demnas](https://www.big.go.id/en/content/produk/demnas),
  [DEMNAS download](https://tanahair.indonesia.go.id/portal-web/unduh/demnas) and
  [RBI regional download](https://tanahair.indonesia.go.id/portal-web/unduh/rbi-wilayah) **opened**.
  DEMNAS has 0.27 arcsecond spacing and uses EGM2008. The download pages returned JavaScript shells.
  The public scripts require login and tokens for TIFF or topographic ZIP files (**not checked** behind login).
  A [Rupabumi Indonesia](https://geoservices.big.go.id/rbi/rest/services/BASEMAP/Rupabumi_Indonesia/MapServer)
  PNG tile returned 200. No open redistribution licence was verified for those products. **Not usable as found.**
  [Dashboard Indeks Ketersediaan Peta RBI - BIG](https://geoportal.big.go.id/indekspetarbi/) (**opened**)
  has separate terms for the availability index. A public index record cannot confer rights to the map sheets.
- **Satu Data Indonesia** — [Portal Satu Data Indonesia - Homepage](https://data.go.id/) and
  [Bendungan](https://data.go.id/dataset/dataset/bendungan) **opened**. The latter is marked *Terbuka*
  but its metadata has `isopen=false` and no licence title. The ministry's
  [Bendungan | Open Data PU](https://data.pu.go.id/dataset/bendungan) (**opened** via web reader, direct 403)
  says “License Not Specified”. These are provincial totals. The CSVs returned 403 (**not checked**).
  **Not usable as found** for dam locations.
- **BPS** — [WEBAPI | WebAPI](https://webapi.bps.go.id/developer/) **opened**. Registration, token and
  API credit required. The main site's [terms](https://www.bps.go.id/id/term-of-use) were **search only**
  (403). No general licence for redistributing map files was verified. **Not usable as found** for this
  build. HDX has its own explicit record for the older BPS boundaries.

### Help points and emergency tags

A count of the **whole Maluku PBF**, before the box filter and before deduplication, found 181
`amenity=ferry_terminal` objects, 18 `amenity=shelter`, four `emergency=assembly_point` and **zero**
`emergency=defibrillator`. These counts include nodes, ways and relations. Zero mapped AEDs says nothing
about equipment on the ground. An authoritative nationwide AED or evacuation-site file was **not checked**.

There were also 241 objects whose `emergency` value reads `rekomendasi titik pengungsian` after lowercasing.
Keep those recommendations separate from confirmed evacuation sites. A building labelled as a school, a
weather shelter and a ferry terminal all have different uses. An offline snapshot cannot confirm that any
of them is open after an earthquake or that a ferry is running.

[`build_places_region.py`](../tools/build_places_region.py) keeps selected shelters, filters bus shelters by
type, and separates water tanks and non-drinking water points from drinking water. It has no dedicated
classes for ferry terminals, assembly points or AEDs. A new class also needs a [map layer](../web/map.js)
before a reader can switch it on. The pilot stored 117 hospital rows, 66 clinics, 18 pharmacies, 40 police,
six fire stations, seven shelters, eight drinking-water points and eight water tanks among its 511 POIs.
They are tagged records. No staffing, capacity, water quality or emergency readiness was verified.

## How addresses are written

The [Universal Postal Union's *Indonesia* sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/idnEn.pdf)
(01/2013, **opened**) gives an addressee, optional building or complex, street (`Jalan`, `Jl.`), possible
alley (`Gang`, `Gg.`), premise (`No.`) and any sublocalities. Write the five-digit postcode to the right of
the locality and add INDONESIA for international mail. The sheet normally omits *Provinsi* and treats
Jakarta as a special case. Local office listings can include the province.

- **RT/RW** identifies neighbourhood groups. A *Rukun Warga* coordinates several *Rukun Tetangga*
  ([Kelurahan Pejagalan](https://utara.jakarta.go.id/kelurahan/pejagalan/artikel/19377-mengenal-peran-rt-rw-dan-lmk-dalam-pelayanan-masyarakat),
  **opened**). Accept both `RT 01/001` and `RT.2/RW.4`, retaining both numbers and leading zeros.
  Then come *Desa* or *Kelurahan* (village), *Kecamatan* (district), *Kabupaten* or *Kota* (regency or city).
- **Example.** [Kelurahan Gambir](https://pusat.jakarta.go.id/kelurahan/kelurahan-gambir/kontak)
  (**opened**) lists `Jl. Budi Kemuliaan No.12, RT.2/RW.4`, Gambir, Kecamatan Gambir, Kota Jakarta Pusat,
  Daerah Khusus Ibukota Jakarta 10110. [Pos Indonesia's *Kodepos Indonesia*](https://kodepos.posindonesia.co.id/index.php?act=searchadv)
  (**opened**) returned one row for [the form POST](https://kodepos.posindonesia.co.id/CariKodepos) with
  `kodepos=10110`, matching Gambir at both village and district level. No verified bulk redistribution terms.
  **Not usable as found** as a postcode database.
- **Numbers and units.** [Jakarta's *DAFTAR PESERTA E-MONEV*](https://kip.jakarta.go.id/emonev-kidki/peserta)
  (**opened**) includes `28B` and `41-43`. Preserve letters, ranges, lots such as `Kav. X-6`, doors,
  floors and block/unit combinations such as `A-30`. A rural address can consist of a kampung and RT/RW
  without street or number. Keep those searchable as localities without guessing a house.
- **Names.** Keep original Unicode street and town names, diacritics and language-specific aliases.
  [Buleleng's account of street signs](https://dprd.bulelengkab.go.id/informasi/detail/artikel/ketua-dprd-buleleng-hadiri-launching-pencanangan-penggunaan-aksara-bali-pada-papan-nama-instansi-pemerintah-daerah-60)
  (**opened**) describes Balinese script above Latin for road names. The Maluku extract includes
  `Jalan Tambang（丹邦路）`. Build separate folded search aliases. The regional reader's `local_name()`
  tries selected languages but omits `name:id`, `name:jv` and `name:ban`.

Tests against [`engine/address_search.py`](../engine/address_search.py) at `7abe0b4` gave these results.

| Query | Current behaviour |
|---|---|
| Full Gambir office line above | `is_address_query()` is false. `_parts_de()` takes `10110` as the house number and finds no postcode. |
| `Jl. Budi Kemuliaan No.12, RT.2/RW.4` | `_parts_de()` takes `4` for the house. |
| `Jl. Mangga No.28B RT.05/04` | It takes `04`. Without RT/RW it finds `28B` but retains `no` as a street word. |
| `10110 Jakarta` | The US path treats the postcode as a house number. A standalone `10110` remains a place query. |
| `12 Jalan Budi Kemuliaan ID 10110` | The first US reading identifies Idaho. |
| `Jl. Café`, `ᬩᬮᬶ` (synthetic tests) | Both normalizers return `jl caf` and the empty string respectively. `jl` and `jalan` stay different. |

Five digits fit the postcode field, but the parser confuses locality codes with the premise number.
`find_addresses()` selects only `us` (also the default) and `de-1` indexes.
[`tools/build_addresses.py`](../tools/build_addresses.py)
requires US rows, a number and a street, takes five postcode characters and truncates the uppercased region
to two. A future Indonesian rule should separate RT/RW and units before parsing `No.`, normalize abbreviations,
and search by locality and postcode without a US state guess. Of 399 Maluku objects with `addr:housenumber`,
219 also had `addr:street` and just 33 had both plus `addr:postcode`. These tag counts cannot support a claim
of house-level coverage.

## Licences and attribution

These texts and records were **opened**. Keep the licence notices with each database and its documentation,
and show the relevant credits offline. No blanket licence for all Indonesian government data was verified.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** — share-alike for derivative databases.
  Display [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and identify the ODbL.
  Follow [OSMF's attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  Retain notices and include the licence or URI. Offer recipients the machine-readable derivative or all
  changes needed to recreate it. Independent databases in a collection retain their own terms.
  [geoBoundaries](https://www.geoboundaries.org/) requires its own linked credit too. Use the full address
  offline. Overture's example is “© OpenStreetMap contributors, Overture Maps Foundation”. Keep applicable
  input credits including “Google Open Buildings. Available under CC BY 4.0.” and the Microsoft notice
  on [Overture's attribution page](https://docs.overturemaps.org/attribution/).
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode)** — no share-alike.
  Keep notices, identify changes, link the dataset and licence, and imply no endorsement. One possible credit is
  “Indonesia - Subnational Administrative Boundaries, Badan Pusat Statistik (BPS - Statistics Indonesia),
  via OCHA FISS / ROAP on HDX, CC BY 3.0 IGO. Lastbook computed envelopes.”
- **[Copernicus WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf)**
  — no share-alike. Pass on Article 6 obligations and avoid implied endorsement. For modified tiles use
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018
  provided under COPERNICUS by the European Union and ESA; all rights reserved”. For unchanged data the credit
  starts at “© DLR” (full Article 6(a) wording in the JSON). Both require “The organisations in charge of the
  Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** — no share-alike. Retain the
  supplied notices, identify changes and link the licence and source. Cite [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221)
  and display “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by
  ESA WorldCover consortium”.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/)** — no share-alike or fixed credit. Include the
  agreement text when sharing the data. Microsoft's [README](https://raw.githubusercontent.com/microsoft/GlobalMLBuildingFootprints/main/README.md)
  links this licence, its [LICENSE](https://raw.githubusercontent.com/microsoft/GlobalMLBuildingFootprints/main/LICENSE)
  spells it “CLDA”, and Overture lists its Microsoft input under ODbL. Keep the distributions separate.
- **Limited scope.** BIG's availability index asks for “Badan Informasi Geospasial / BIG”, bars direct
  resale of raw data without added value and states no share-alike rule. The BPS API asks for “Layanan ini
  menggunakan API Badan Pusat Statistik (BPS).” Neither supplies the missing permission for map files.
  Keep the unlicensed and registration-gated alternatives out of a build.

## Suggested first pilot build

Start with **`ID-ML` (Maluku and Maluku Utara)**, the smallest of the seven Geofabrik inputs. Pin
[maluku-261227.osm.pbf](https://download.geofabrik.de/asia/indonesia/maluku/maluku-261227.osm.pbf)
(27,032,380 bytes, SHA-256 `1fa60a7b…22c589ec`) and the HDX ADM1 digest above for the box. The JSON
records both full hashes. Check source bytes before building. Replace `PILOT_DIR` with a separate output directory, as in
[MAPS.md](MAPS.md#building-the-place-finder-for-a-region-outside-the-us).

```text
python -B tools/build_places_region.py maluku-261227.osm.pbf --region ID-ML --bbox=124.13,-8.50,135.06,2.80 --out PILOT_DIR
```

With Python 3.13 and osmium 4.4.0 the unchanged builder at `7abe0b4` gave the same stored counts twice.
Both SQLite integrity checks returned `ok`.

| Output | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite` | 3,855 places | 688,128 |
| `national.sqlite` | 511 help points | 77,824 |

The console counts 513 POI candidates. SQLite's unique key on class, name and coordinates leaves 511.
Expect about 0.73 MiB for **these two files only**. The size of a complete map remains **not checked**.
FTS found Ambon, Ternate, Daruba, Dobo and Saumlaki. Test place kind and position too. The file has both
a city and a village called Ternate.

**Coverage test for the first PR.** All 495,949 HDX vertices of the two provinces fall inside the Maluku
cut. But the pilot also contains Sonit, which falls in Sulawesi Tengah in BIG's file, and 143 vertices
of three small Maluku Utara components in BIG lie in [Geofabrik's Papua cut](https://download.geofabrik.de/asia/indonesia/papua/papua.geojson)
outside its Maluku cut. A second scratch run added a small window from
[papua-261227.osm.pbf](https://download.geofabrik.de/asia/indonesia/papua/papua-261227.osm.pbf)
(36,537,001 bytes, SHA-256 `d58349a5…89411755`) with the same timestamp and region key.
Use the same `PILOT_DIR`, without `--fresh`.

```text
python -B tools/build_places_region.py papua-261227.osm.pbf --region ID-ML --bbox=129.84,0.26,129.94,0.36 --out PILOT_DIR
```

This added **Pulau Piyai, Pulau Sain and Pulau Kiyas**. The first two were named OSM ways
(`27384594` and `27384619`). A node-only reader would miss them. The resulting 3,858 places and
511 POIs fit in the same 748 KiB. Running that pass again added no rows. Pin both PBFs for the pilot
(63,569,381 bytes together). Use these islands as regression cases, without making territorial claims.

Keep this an explicitly partial place-finder test. Before claiming full province coverage, inspect missing
islands, record any neighbouring context and reconcile overlapping OSM IDs. Do not copy the BIG geometry.

The first PR could pin inputs and automate those checks around the existing reader. Leave roads, terrain,
crops, buildings, water inventories, house search, new emergency classes, Setup and publication for later.
No trial database or downloaded boundary belongs in the repository.
