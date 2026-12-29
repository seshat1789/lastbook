# Detailed maps for Kenya: a proposal

This is a proposal for discussion, not a decision. It follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
The [companion JSON](regions-ke-proposed.json) gives the country and all 47 counties. No code reads it.
Nothing here changes the app or the build, and nothing here ships.

**How things were checked.** On **28 December 2026** (UTC), an AI assistant read the linked records, licences and
public endpoints without an account or API key. The local measurements on 29 December UTC used those downloads and
repository revision `7abe0b4`. No reviewer has independently reproduced them.

- **opened** means the named page, record, file or specified sample was fetched and read. A header proves access
  to that object only.
- **search only** means a search result supplied the information and the page failed to load.
- **not checked** identifies the missing test or evidence. The JSON gives source links and verification notes by layer.

Four findings shape the proposal.

- **Use one national map, `KE`.** The 11,180 place rows would become 37,166 rows across 47 padded county boxes.
  Keep the county cuts available if the larger layers make a national download impractical.
- **The administrative file has an extra feature.** There are 47 counties and a separate Ilemi Triangle record.
  Matching county numbers to ISO suffixes would misidentify Mombasa as Baringo.
- **Postal routing and street location need separate searches.** The national extract has only 1,231 objects with
  both a house number and a street. A five-digit postal code can identify a delivery office.
- **The smallest pilot can test a real search gap.** Mombasa's Old Town has a Swahili name in the source.
  Searching for *Mji wa Kale* missed it in the current place index.

## What a region is

Kenya's [Constitution](https://www.mod.go.ke/the-constitution-of-kenya-2010-online/) (articles 6 and 7 and the First
Schedule, **opened**) lists 47 counties. These are the first administrative level. The
[PCGN Kenya factfile](https://assets.publishing.service.gov.uk/media/6981e0e9015e2ba11991bb6a/Kenya_Toponymic_Factfile.pdf) (January 2026, pp. 2–5, **opened**) distinguishes sub-counties, constituencies and
wards below that level. Use the county as the subdivision for a cut, and the country as the default download.

### Codes

Use `KE-01` to `KE-47` from ISO 3166-2:KE. All 47 assignments agree between PCGN's table, the
[secondary ISO listing](https://en.wikipedia.org/wiki/ISO_3166-2:KE) and geoBoundaries' `shapeISO` (**opened**).
[ISO's own table](https://www.iso.org/obp/ui/#iso:code:3166:KE) was **not checked** directly. It returned HTTP 403 to the client and a JavaScript
shell to the web reader. The English display names below follow the secondary listing. For example,
Elgeyo/Marakwet also appears as Elgeyo-Marakwet. The JSON's `name_sw` records usage in a
[Swahili county list](https://blog.afro.co.ke/sw/orodha-ya-kaunti/) (**opened**), including Nairobi, Taita-Taveta and Trans-Nzoia.
These are examples of local usage, without a claim to certified translations.

- HDX uses the First Schedule order. Mombasa is first, `KEN.001` (source `KE001`), but its ISO code is **`KE-28`**.
  Baringo is `KEN.030` / `KE-01`, and Nairobi City is `KEN.047` / `KE-30`. Match by verified county name and
  preserve all three identifiers. The join accounts for HDX's Nairobi and Taita Taveta and geoBoundaries' Tharaka.
- Checked [`STATE_CODES`](../engine/address_search.py) and [`NAMES`](../packaging/state_maps.py) directly.
  Both have the same 52 US keys. Neither contains `KE` or any full county code. `Lastbook-Map-KE.zip` and
  `addresses/KE.sqlite` therefore avoid US collisions. This alone does not register Kenya with the packer.
- Map IDs allow hyphens. [Manifest validation](../engine/setup/manifest.py) still requires `[A-Z]{2}` for an
  address index and [installation](../engine/setup/install.py) carries over only matching two-letter stems.
  `KE-28` would fail those address rules.

### Boxes

Use [Kenya - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-ken) (OCHA HDX COD-AB v01, **opened**).
The [API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-ken) lists **IEBC** as source and CC BY-IGO as the licence. It gives no KNBS co-credit.
OCHA ROSEA contributed the data and OCHA FISS publishes it on HDX. HDX describes topology repairs and a dissolve
of the second level into counties. It explicitly calls this an operational layer without official national status.
The source date is 3 July 2018, the humanitarian validity date 31 October 2019, and the review date 28 January 2025.
The 18 December 2026 update stamp does not establish a fresh survey.

The anonymous [GeoJSON ZIP](https://data.humdata.org/dataset/2c0b7571-4bef-4347-9b81-b2174c13f9ef/resource/ca8be64b-a1cc-435e-827e-61f329ed66d8/download/ken_admin_boundaries.geojson.zip) (**opened**, 6,063,088 bytes, SHA-256 `d5c801f6…ef824286`) contains
`ken_admin1.geojson` (3,876,063 bytes, SHA-256 `9849e745…1edabe24`). Take the **47** level-1 records with
`adm0_pcode = KEN`. They contain **85 polygons**. Keep every ring and part. For each county take the minimum
longitude and latitude and the maximum longitude and latitude in CRS84. Use the same 0.15° margin as
`map_sets.state` and [`state_box`](../packaging/build_packs.py), which starts from US ZIP centres. Here we also
round minima down and maxima up to 0.01° **after** padding, using decimal coordinates before display rounding.

Both columns run **west, south, east, north**. Raw values here are rounded to five decimals for reading.
Use the JSON for exact source precision, full SHA-256 digests and the corresponding geoBoundaries calculations.
Pieces count polygon members. The country row counts all county pieces before dissolving them.

| ISO | County | HDX | Pieces | Raw box | With 0.15° margin |
|---|---|---|---:|---|---|
| `KE` | Kenya (47 counties) | KEN | 85 | 33.91018, -4.68031, 41.91012, 4.62023 | 33.76, -4.84, 42.07, 4.78 |
| `KE-01` | Baringo | KEN.030 | 1 | 35.52292, -0.20311, 36.48966, 1.65654 | 35.37, -0.36, 36.64, 1.81 |
| `KE-02` | Bomet | KEN.036 | 1 | 35.01186, -1.03496, 35.58728, -0.39920 | 34.86, -1.19, 35.74, -0.24 |
| `KE-03` | Bungoma | KEN.039 | 1 | 34.35799, 0.42128, 35.06757, 1.13362 | 34.20, 0.27, 35.22, 1.29 |
| `KE-04` | Busia | KEN.040 | 1 | 33.91018, -0.02771, 34.43463, 0.78490 | 33.76, -0.18, 34.59, 0.94 |
| `KE-05` | Elgeyo/Marakwet | KEN.028 | 1 | 35.15162, 0.17015, 35.72268, 1.31919 | 35.00, 0.02, 35.88, 1.47 |
| `KE-06` | Embu | KEN.014 | 1 | 37.26693, -0.91602, 37.93617, -0.14957 | 37.11, -1.07, 38.09, 0.01 |
| `KE-07` | Garissa | KEN.007 | 1 | 38.65876, -2.03565, 41.56449, 0.99589 | 38.50, -2.19, 41.72, 1.15 |
| `KE-08` | Homa Bay | KEN.043 | 1 | 33.92548, -0.86625, 35.02124, -0.25676 | 33.77, -1.02, 35.18, -0.10 |
| `KE-09` | Isiolo | KEN.011 | 1 | 36.86377, -0.08649, 39.46192, 2.09946 | 36.71, -0.24, 39.62, 2.25 |
| `KE-10` | Kajiado | KEN.034 | 1 | 35.99995, -3.18710, 37.93736, -1.03725 | 35.84, -3.34, 38.09, -0.88 |
| `KE-11` | Kakamega | KEN.037 | 1 | 34.34341, 0.09126, 35.15538, 0.90339 | 34.19, -0.06, 35.31, 1.06 |
| `KE-12` | Kericho | KEN.035 | 1 | 35.00449, -0.66155, 35.67504, 0.02789 | 34.85, -0.82, 35.83, 0.18 |
| `KE-13` | Kiambu | KEN.022 | 1 | 36.49081, -1.31217, 37.36260, -0.75663 | 36.34, -1.47, 37.52, -0.60 |
| `KE-14` | Kilifi | KEN.003 | 1 | 39.08720, -3.99493, 40.24001, -2.30911 | 38.93, -4.15, 40.40, -2.15 |
| `KE-15` | Kirinyaga | KEN.020 | 1 | 37.14384, -0.78528, 37.49604, -0.14957 | 36.99, -0.94, 37.65, 0.01 |
| `KE-16` | Kisii | KEN.045 | 1 | 34.61047, -0.97110, 35.01283, -0.50160 | 34.46, -1.13, 35.17, -0.35 |
| `KE-17` | Kisumu | KEN.042 | 1 | 34.41507, -0.41427, 35.34311, 0.02565 | 34.26, -0.57, 35.50, 0.18 |
| `KE-18` | Kitui | KEN.015 | 1 | 37.59571, -3.06845, 39.07565, -0.05321 | 37.44, -3.22, 39.23, 0.10 |
| `KE-19` | Kwale | KEN.002 | 18 | 38.44493, -4.68031, 39.64268, -3.56423 | 38.29, -4.84, 39.80, -3.41 |
| `KE-20` | Laikipia | KEN.031 | 1 | 36.22603, -0.29313, 37.39556, 0.87133 | 36.07, -0.45, 37.55, 1.03 |
| `KE-21` | Lamu | KEN.005 | 19 | 40.21218, -2.46664, 41.54622, -1.66059 | 40.06, -2.62, 41.70, -1.51 |
| `KE-22` | Machakos | KEN.016 | 1 | 36.87830, -1.77777, 37.86804, -0.77446 | 36.72, -1.93, 38.02, -0.62 |
| `KE-23` | Makueni | KEN.017 | 1 | 37.14129, -2.99185, 38.51954, -1.51518 | 36.99, -3.15, 38.67, -1.36 |
| `KE-24` | Mandera | KEN.009 | 1 | 39.78432, 2.17618, 41.91012, 4.28517 | 39.63, 2.02, 42.07, 4.44 |
| `KE-25` | Marsabit | KEN.010 | 1 | 36.04949, 1.26343, 39.34587, 4.45916 | 35.89, 1.11, 39.50, 4.61 |
| `KE-26` | Meru | KEN.012 | 1 | 37.08808, -0.21334, 38.41987, 0.67124 | 36.93, -0.37, 38.57, 0.83 |
| `KE-27` | Migori | KEN.044 | 1 | 33.93154, -1.38797, 34.73054, -0.64931 | 33.78, -1.54, 34.89, -0.49 |
| `KE-28` | Mombasa | KEN.001 | 4 | 39.56422, -4.15244, 39.76225, -3.91944 | 39.41, -4.31, 39.92, -3.76 |
| `KE-29` | Murang'a | KEN.021 | 1 | 36.70577, -1.09349, 37.42088, -0.56438 | 36.55, -1.25, 37.58, -0.41 |
| `KE-30` | Nairobi City | KEN.047 | 1 | 36.66348, -1.44215, 37.10367, -1.15798 | 36.51, -1.60, 37.26, -1.00 |
| `KE-31` | Nakuru | KEN.032 | 1 | 35.41389, -1.15258, 36.59999, 0.23575 | 35.26, -1.31, 36.75, 0.39 |
| `KE-32` | Nandi | KEN.029 | 1 | 34.73965, -0.10831, 35.43810, 0.56308 | 34.58, -0.26, 35.59, 0.72 |
| `KE-33` | Narok | KEN.033 | 1 | 34.59007, -2.10487, 36.34778, -0.45425 | 34.44, -2.26, 36.50, -0.30 |
| `KE-34` | Nyamira | KEN.046 | 1 | 34.77862, -0.88792, 35.09129, -0.40965 | 34.62, -1.04, 35.25, -0.25 |
| `KE-35` | Nyandarua | KEN.018 | 1 | 36.20078, -0.91858, 36.73668, 0.14024 | 36.05, -1.07, 36.89, 0.30 |
| `KE-36` | Nyeri | KEN.019 | 1 | 36.60404, -0.64468, 37.30781, 0.01544 | 36.45, -0.80, 37.46, 0.17 |
| `KE-37` | Samburu | KEN.025 | 1 | 36.28878, 0.56683, 38.08049, 2.51585 | 36.13, 0.41, 38.24, 2.67 |
| `KE-38` | Siaya | KEN.041 | 1 | 33.95008, -0.42840, 34.55990, 0.31348 | 33.80, -0.58, 34.71, 0.47 |
| `KE-39` | Taita/Taveta | KEN.006 | 1 | 37.58369, -4.13924, 39.21975, -2.67959 | 37.43, -4.29, 39.37, -2.52 |
| `KE-40` | Tana River | KEN.004 | 1 | 38.41955, -3.06926, 40.73631, -0.00154 | 38.26, -3.22, 40.89, 0.15 |
| `KE-41` | Tharaka-Nithi | KEN.013 | 1 | 37.30781, -0.45154, 38.30936, 0.06858 | 37.15, -0.61, 38.46, 0.22 |
| `KE-42` | Trans Nzoia | KEN.026 | 1 | 34.59239, 0.80750, 35.36257, 1.28382 | 34.44, 0.65, 35.52, 1.44 |
| `KE-43` | Turkana | KEN.023 | 1 | 33.99449, 0.91239, 36.72467, 4.62023 | 33.84, 0.76, 36.88, 4.78 |
| `KE-44` | Uasin Gishu | KEN.027 | 1 | 34.85214, 0.00891, 35.59058, 0.94605 | 34.70, -0.15, 35.75, 1.10 |
| `KE-45` | Vihiga | KEN.038 | 1 | 34.53303, -0.03985, 34.92585, 0.20851 | 34.38, -0.19, 35.08, 0.36 |
| `KE-46` | Wajir | KEN.008 | 1 | 38.88760, 0.18355, 40.99565, 3.69569 | 38.73, 0.03, 41.15, 3.85 |
| `KE-47` | West Pokot | KEN.024 | 1 | 34.76976, 1.11995, 35.79040, 2.65266 | 34.61, 0.96, 35.95, 2.81 |

### Where the outlines differ

- **North.** The 48th record is `XIT`, Ilemi Triangle, marked level 0 in the ADM1 file. It has one polygon and
  its own ADM0 code. The Kenya record in `ken_admin0.geojson` agrees exactly with the 47-county envelope.
  Including XIT in a file-wide calculation would move the north edge from 4.62023° to 5.02305°.
  PCGN describes differing Kenya and South Sudan boundary lines. Keep XIT separate, with no county assignment
  and no position on sovereignty. A padded rectangle can still include points beyond the line.
- **Other sources, all opened.** [geoBoundaries gbOpen KEN ADM1](https://www.geoboundaries.org/api/current/gbOpen/KEN/ADM1/) for 2020, built 2 November 2026,
  has 47 features and 165 polygons in its [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/KEN/ADM1/geoBoundaries-KEN-ADM1.geojson) (SHA-256 `5daff5ae…a4bc6112`).
  Its extent is `33.91182, -4.70227, 41.90626, 5.43065`. Turkana reaches further north in this file.
  [Natural Earth 1:10m Admin 0](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/), [version 5.1.1](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip), gives
  `33.89047, -4.67750, 41.88502, 5.03038`. Both agree with HDX's KEN record to within 0.03° on the other
  three edges. Geofabrik's [extract footprint](https://download.geofabrik.de/africa/kenya/kenya.geojson) stops at 4.629931° N. Padding a query cannot
  supply missing source coverage.
- **Coast and islands.** Lamu has 19 pieces, Kwale 18 and Mombasa four. The other counties have one each in
  this file, including those on Lake Victoria. No interior rings were found in the county polygons. Separate
  pieces alone do not establish exclaves. No separate overseas region is proposed. Legal enclave status and
  coverage of every offshore and lake island were **not checked**. The box includes sea and can cross frontiers.

### How much would be repeated

Of 1,081 pairs of padded boxes, **244 overlap with positive area**. Both Kiambu and Kajiado's padded boxes contain
the entire raw Nairobi City box. Kwale's contains Mombasa's. The rectangles sum to 136.9249 square degrees
against 79.9422 for the padded country rectangle. These are angular areas, so the row counts are more useful.

| Local measurement | One KE box | Sum over 47 padded boxes | Rows in at least two boxes |
|---|---:|---:|---:|
| Named places | 11,180 | 37,166 | 10,298 |
| Help points | 36,947 | 89,265 | 18,504 |

The scratch run used [`tools/build_places_region.py`](../tools/build_places_region.py) with Python 3.13 and
pyosmium 4.4.0. After area assembly it passed nodes and areas carrying any of the five keys the builder uses
(`place`, `amenity`, `emergency`, `shop`, `tourism`) to its existing extraction and SQLite routines. It counted
stored rows after uniqueness checks, then tested each point or area centroid against each inclusive box.
The 47 cuts are queries over the national output. A row is a database record, so duplicate real-world features
can remain. The national place and help databases together used **5,144,576 bytes**. Roads, buildings and
raster layers could be much larger. The size of a complete map remains **not checked**.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM below means OpenStreetMap contributors via
[Geofabrik Kenya](https://download.geofabrik.de/africa/kenya/index.html). The full [28 December PBF](https://download.geofabrik.de/africa/kenya/kenya-261228.osm.pbf) (**opened**) covers data through
21:21:02 UTC, was 353,430,445 bytes and matched Geofabrik's [MD5](https://download.geofabrik.de/africa/kenya/kenya-261228.osm.pbf.md5).
All OSM counts below refer to that snapshot. No live lookup belongs in the app.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), EU/ESA, DLR and Airbus | WorldDEM-30 | **opened** AWS index and two tile headers, no key |
| Water (`water.sqlite`) | USGS NHD | OSM streams, rivers, lakes and reservoirs | ODbL 1.0 | **opened** full public PBF |
| Dams and flood defences | USACE NID | OSM dams, weirs and dykes, separate from reservoir areas | ODbL 1.0 | **opened** same PBF, official inventory **not checked** |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover consortium, 2021 v200](https://esa-worldcover.org/en/data-access), land cover only | CC BY 4.0 | **opened** AWS listings and two tile headers, no key |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | [Overture Maps Foundation buildings](https://docs.overturemaps.org/guides/buildings/) or [Microsoft direct](https://github.com/microsoft/GlobalMLBuildingFootprints), OSM heights where present | ODbL for Overture and OSM, CDLA Permissive 2.0 for Microsoft direct | **opened** public catalogues, Parquet header, vector tiles and gzip samples |
| Places (`places.sqlite`) | GNIS, Census and OSM | OSM named places, IEBC via OCHA HDX for county boxes | ODbL and CC BY 3.0 IGO | **opened** PBF, API and complete ZIP, no key |
| Roads and base map | OSM | OSM roads, tracks and ferries | ODbL 1.0 | **opened** public PBF, rendering **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | Defer. Check [Overture addresses](https://docs.overturemaps.org/guides/addresses/) and OSM `addr:*` | Source-specific for Overture, ODbL for OSM | **opened** anonymous catalogue, tile directory and PBF. No verified Kenya feed |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, services, water and emergency tags | ODbL 1.0 | **opened** full PBF and trial tables |

### What the files support

- **Terrain and land cover.** The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) is a surface model. Trees and roofs can
  affect relief. For the unpadded geoBoundaries polygons, all 71 intersecting 1° cells appeared in the
  [public DEM list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt). The 11 intersecting 3° WorldCover Map tiles total 1,040,343,163 bytes
  in S3 listings. Anonymous ranges returned GeoTIFF headers near Nairobi and Mombasa for each product
  (**opened**, HTTP 206). Pixel quality was **not checked**. Data Space and WorldCover viewer downloads require
  registration. The [WorldCover manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) (table 3, **opened**) assigns annual cropland to class 40.
  Woody perennial crops can fall under trees or shrubs. None of the 11 classes identifies the US builder's
  orchards, vineyards and berries separately.
- **Water and structures.** The PBF has 36,104 `waterway=stream`, 6,818 `waterway=river`, 276 `waterway=dam`,
  103 `waterway=weir`, 3,173 `water=reservoir` and 24 `man_made=dyke` objects. These counts include segments.
  Preserve intermittent and seasonal tags. A water shape gives no evidence of potability, and a dyke line
  gives no protection standard or flood extent.
- **Buildings.** Overture's [2026-12-16.0 collection](https://stac.overturemaps.org/2026-12-16.0/buildings/building/collection.json) and public tile archive were **opened**.
  Decoded zoom-14 tiles 9867/8250 around Nairobi and 9996/8376 around Mombasa held 4,387 and 5,685
  `building` features respectively. These are two urban samples and may include clipped features.
  Microsoft's [12 November index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) (**opened**) has 129 distinct Kenya quadkeys.
  Gzip samples included polygons in tiles 300110102 and 300111202. Use one supply path to avoid double counting.
- **Addresses.** Overture's guide lists 41 countries and territories without Kenya. None of the 64 partition
  envelopes in the [address collection](https://stac.overturemaps.org/2026-12-16.0/addresses/address/collection.json) intersects `33, -5.5, 42.5, 6` after excluding its global
  envelope. Both sampled city keys were absent from the address archive (**opened**). This checks that release
  only. Of 2,201 PBF objects with `addr:housenumber`, 1,231 also carry `addr:street`. Of those, 602 numbers
  contain an ASCII letter, 289 have a postcode and only 241 have exactly five digits in that field.

### Help points

Raw tags count nodes, ways and relations in the whole extract before any box, shelter or uniqueness filter.
The KE column counts stored rows in the national trial. Neither column verifies staffing, public access,
emergency capability or current operation.

| OSM tag | Raw objects | KE help rows |
|---|---:|---:|
| `amenity=hospital` | 1,121 | 1,116 |
| `amenity=clinic` | 709 | 708 |
| `amenity=pharmacy` | 765 | 765 |
| `amenity=police` | 526 | 525 |
| `amenity=fire_station` | 16 | 16 |
| `amenity=fuel` | 1,828 | 1,828 |
| `amenity=drinking_water` | 3,427 | 3,421 |
| `amenity=water_point` | 5,762 | 5,748 |
| `amenity=shelter` | 1,350 | 517 |
| `emergency=defibrillator` | 0 | No class in this builder |

Of the shelters, 52 explicitly say `public_transport`. The builder excludes these and other unsuitable entries,
and can also classify huts as shelters. It separates firefighting tanks and water points from drinking water.
No `emergency=ambulance_station` tags were found either. **No AED coverage can be promised.** A separate national
AED register and opening hours were **not checked**. Empty tags say nothing about whether a device exists nearby.

### National and regional alternatives

These candidates are **not usable as found** for redistribution. A public download alone gives no licence.
Failed reads leave account requirements unresolved.

| Publisher and candidate | Checked | What limits use |
|---|---|---|
| KNBS [2019 Population and Housing Census](https://www.knbs.or.ke/reports/kenya-census-2019/) | **opened** report and [urban centre XLSX](https://www.knbs.or.ke/wp-content/uploads/2023/09/2019-Kenya-population-and-Housing-Census-Population-in-urban-centers-by-sex-and-urban-center.xlsx), HTTP 200 | 307 entries with counties and populations, no coordinates or verified reuse grant. Thika spans Murang'a/Kiambu in this table. |
| [Kenya Open Data](https://www.opendata.go.ke/) | **opened** ArcGIS Hub shell. Catalogue **not checked** | Bare host timed out. [Search API](https://www.opendata.go.ke/api/search/v1/collections/dataset/items?limit=1) gave 401, subscription cancelled. No item terms verified. |
| Water Resources Authority [Service Charter](https://wra.go.ke/service-charter/) | **opened** charter and [monitoring page](https://wra.go.ke/surface-water-assesment-monitoring/). [Dams portal](http://kenyadams.wra.go.ke:96/) **not checked**, timeout | Charter items 14, 18 and 33 specify written requests and fees for thematic maps, water-body register copies and dam searches. Redistribution rights unresolved. |
| RCMRD [Kenya_Sentinel2_LULC2016](https://geoportal.rcmrd.org/api/v2/datasets/568) | **opened** metadata. Raster **not checked** after HTTP 500, download limit | `license.identifier` is `not_specified`. |
| RCMRD [Murang'a Dams](https://geoportal.rcmrd.org/api/v2/datasets/289) and [Africa Dams](https://geoportal.rcmrd.org/api/v2/datasets/121) | **opened** anonymous records and Shapefile ZIPs | Two Murang'a points, also in [item 288](https://geoportal.rcmrd.org/api/v2/datasets/288). Africa file has 14 Kenya rows of 1,138. Licences unspecified. A generic public-domain note links to a broken FAQ. |
| Survey of Kenya via State Department for Lands, [Sale of Various Maps & Atlases](https://www.lands.go.ke/sale-various-maps-atlases) | **search only**, HTTP 502 | Printed map sales mentioned. Digital downloads and open terms unverified. |

## How addresses are written

**Mail.** The [UPU Kenya sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/kenEn.pdf) (September 2004, **opened**) gives the line order below.
[Posta's Mail Services](https://posta.co.ke/services/services/) and [Contact](https://posta.co.ke/contact/)
(**opened**) confirm private boxes and bags and show the compact form `P.O. Box 34567 – 00100 GPO`.
The corresponding physical location is Posta House, Kenyatta Avenue, Nairobi.

```text
Addressee
P O Box number – delivery office
Five-digit postcode
Town
KENYA
```

Store the five digits as text. The first is the postal region, the second the distribution centre and the last
three the delivery office. Keep both leading zeros in `00100` (Nairobi GPO). Never place a home at the box
or at the post office on the strength of the postal line.

**Finding a building.** Keep estate or neighbourhood, road, plot or building, entrance, floor, unit and landmark
as separate search clues when supplied. Examples below are **opened** references for how people give directions.

- In Nairobi the [national policy draft](https://www.ca.go.ke/sites/default/files/CA/NASK/Draft%20National%20Addressing%20Policy.pdf) (§2.1, April 2023) discusses estates such as Buru Buru.
  [Stanbic's locator](https://www.stanbicbank.co.ke/kenya/personal/contact-us/branch-and-atms) places the KNLS Building on Mumias South Road at Buru Buru Shopping Centre,
  also written Buruburu. Its Mombasa listings use Links Road off Malindi Road for Nyali Centre Mall and a
  nearby supermarket as a landmark for Nyali Bazaar.
- In Mombasa the [National Land Commission](https://landcommission.go.ke/county-coordinators/) gives room 14 on floor 7 of the Uhuru Na Kazi building
  and separately P.O. Box 16821 – 80100. [Kenya Industrial Estates](https://kenyaindustrialestates.go.ke/contact-us/) gives New Canon Towers,
  second floor, Moi Avenue. Neither lookup needs a leading house number.
- [Nairobi's 2021 policy](https://nairobiassembly.go.ke/ncca/wp-content/uploads/paperlaid/2021/THE-SESSIONAL-PAPER-NO.-2-OF-2021-ON-THE-NAIROBI-CITY-COUNTY-PROPERTY-ADDRESSING-AND-STREET-NAMING-POLICY..pdf) (§§3.1.1–3.1.3) describes sequential numbers, letters for subdivisions
  and alphanumeric floor or room identifiers before a parcel number. Preserve suffixes and sub-units. The
  [Communications Authority's June 2026 report](https://www.ca.go.ke/kenya-moves-towards-national-addressing-system-stakeholders-support-bill) discusses a national bill. Nationwide implementation
  and any resulting geocoded register were **not checked**.

**Names.** Both Kiswahili and English are official. Retain source spellings, punctuation and diacritics for
display and offer tolerant matching alongside them. The extract contains 153 `name:sw` objects. For example,
way 7726755 pairs *Simba Street* and *Mtaa wa Simba*. Node 10243346427 in Mombasa pairs *Old Town* with
*Mji wa Kale*. The regional builder's `local_name()` checks `name:en` but skips `name:sw` and returns only
one alternative. The trial stored Old Town as a quarter and found zero hits for the Swahili phrase in `place_fts`.

### What the current search does

These are parser probes against [`engine/address_search.py`](../engine/address_search.py), including synthetic
queries. They test interpretation, not matches against an installed Kenyan address index.

| Query | Observed behaviour |
|---|---|
| `00100` and `00100 Nairobi` | The code alone stays a place query. With Nairobi after it, `_parts()` treats `00100` as a house number. |
| `P.O. Box 34567 - 00100 GPO` | Fails the US number-first test. `_parts_de()` takes `34567` as a house on `p o box`, with postcode `00100`. |
| `12A Ngong Road, Nairobi 00100` | US parsing preserves `12A` and the trailing code, shortens Road to `rd` and finds no state. |
| `Ngong Road 12A` and `Flat B2, Ngong Road` | The former routes to German-order parsing. Neither address parser accepts the latter. |
| `Murang’a` and the test spelling `Gĩthũrai` | ASCII-only `normalize()` yields `murang a` and `g th rai`. |

`find_addresses()` dispatches to `us` (also the default for old indexes) and `de-1` only. A dedicated Kenyan
normalization rule would also need a reader. [`tools/build_addresses.py`](../tools/build_addresses.py) always
filters to US rows, requires number and street, keeps the first five postcode characters and truncates the
region to two characters. Every `KE-xx` would collapse to `KE`. Start with place and landmark search.

## Licences and attribution

Keep credits and source records with the offline outputs. The pilot needs OSM and HDX credits.
Keep the boundary provenance separate from the OSM database. The following texts or guidance were **opened**.
The JSON distinguishes required notices from suggested credits.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derivative databases.** Show “© OpenStreetMap contributors” with the
  [copyright page](https://www.openstreetmap.org/copyright) and the licence. The [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) accept this form.
  Retain notices and include the licence or URI with the database and documentation. For public use offer
  the derivative database or machine-readable changes sufficient to reconstruct it (§§4.2–4.6).
  [Overture](https://docs.overturemaps.org/attribution/) gives “© OpenStreetMap contributors, Overture Maps Foundation” as an example.
  Check the chosen release's additional source notices.
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode), no share-alike.** [HDX guidance](https://docs.humdata.org/about/data-licenses) and the record give no fixed
  sentence. Use the source and licence links with this suggested credit.
  “Kenya - Subnational Administrative Boundaries (COD-AB v01). Source IEBC, via OCHA ROSEA and OCHA FISS / HDX. Adapted by Lastbook to county envelopes with ISO codes and margins.”
  Preserve supplied notices and disclaimers, mark changes, avoid endorsement and add no restrictions.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), no share-alike.** For modified tiles, article 6 requires
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. For original data use “Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.”
  Also carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”. Pass the notice duties on to recipients and avoid implying endorsement.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** For a WorldCover
  map use “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”. Cite [Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221),
  retain notices, link the licence and identify changes.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/), no share-alike.** Microsoft's direct release
  links this agreement. Supply its text with shared data, including modifications (§2.1). No fixed credit.
  Overture lists Microsoft under ODbL in its own buildings distribution. Keep the two releases separate.
- **Cross-checks.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) is public domain with optional credit “Made with Natural Earth.”
  The geoBoundaries API marks the source Public Domain and the [project](https://www.geoboundaries.org/#usage)
  asks for “geoBoundaries” and its URL in credits or help. The [underlying record](https://rcmrd.africageoportal.com/datasets/africageoportal::kenya-county-boundaries/about) returned a
  JavaScript shell and the Hub API gave 403. Upstream terms and share-alike are unresolved. Keep that file
  for comparison only, **not usable as found** for the pack.
- **KNBS.** The [separate statistical repository](https://repository.knbs.or.ke/) defaults to
  [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en) unless overridden.
  That requires attribution and noncommercial use without share-alike. Do not extend it to the census workbook.

## Suggested first pilot build

Start with **Mombasa, `KE-28`**, the smallest padded rectangle (0.51° × 0.55°). It tests island and mainland
places, a real Swahili alias and the effect of the margin. Pin the [HDX ZIP](https://data.humdata.org/dataset/2c0b7571-4bef-4347-9b81-b2174c13f9ef/resource/ca8be64b-a1cc-435e-827e-61f329ed66d8/download/ken_admin_boundaries.geojson.zip) and the dated
[Geofabrik PBF](https://download.geofabrik.de/africa/kenya/kenya-261228.osm.pbf) by the full hashes in the JSON. Reject a changed input and record the source
credits. Use an isolated output directory and the existing regional builder with these arguments.

```text
kenya-261228.osm.pbf --region Mombasa --bbox=39.41,-4.31,39.92,-3.76 --out <new-pilot-directory>
```

| Baseline | Raw rectangle | Padded rectangle | Bytes on disk with padding |
|---|---:|---:|---:|
| `places.sqlite` | 156 | 252 | 86,016 |
| `national.sqlite` (help points only) | 338 | 442 | 69,632 |

Allow about **0.2 MiB** for the two SQLite files after adding aliases. The measured baseline is 152 KiB.
The unmodified command-line builder reproduced the same rows and file sizes.
Both databases passed SQLite integrity checks. Testing the stored points against all four Mombasa polygons
put 112 of the 252 places and 154 of the 442 help points outside the county. Describe them as nearby results. Use the actual polygons for any
county-only count.

The first builder change should retain distinct `name:sw` and `name:en` forms in indexed detail. Test both
names for Old Town at the same point, Mombasa city, Nyali and Likoni, then rerun to check for duplicate rows.
Keep the US inputs untouched. Defer roads and base geometry, water and dams, buildings, terrain, land cover,
house indexes, AED integration, Setup and publication. These two files alone cannot draw a complete map.
