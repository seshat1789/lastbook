# Detailed maps for Romania: a proposal

This proposal is for discussion. It addresses the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
The [companion JSON](regions-ro-proposed.json) gives the full coordinates, download URLs, hashes and licence records.
No decision has been made. No code reads that file and nothing here ships.

## How things were checked

On **28 December 2026** an AI assistant read publisher records and made anonymous requests, then ran the
repository’s place and help-point builder in a separate data folder. There has been no human review or full map build.

- **opened** means the named page, licence, API response or file was read. A sample or header proves only that much.
- **search only** means a result was visible but the source itself was blocked or unreadable.
- **not checked** identifies the missing test or evidence. Counts below describe the pinned files on this date.

Four findings drive the proposal.

- **Keep one national map.** Even the eight larger statistical boxes would store 65,562 rows for
  34,472 help points. Bucharest fits wholly inside three different county-level boxes.
- **The official boundaries are downloadable.** The INSPIRE archive has 42 county-level polygons. Its
  metadata expressly permits reuse under CC BY 4.0.
- **The RENNS and TOPRO5 feeds checked here offer only samples.** The address sample opens without a key. The feed
  supplies no licence for redistributing the national register.
- **Water has a national source.** Apele Române publishes separate dam points, dike lines and reservoir polygons.
  They can be kept distinct all the way to the map.

## What a region is

Use **one `RO` region**, mapped to the existing `eu-ro` packaging key. The
[Romanian metadata at Eurostat](https://ec.europa.eu/eurostat/cache/metadata/en/reg_eco10_esms_ro.htm) (opened) identifies 41 counties (*județe*) and the municipality of
Bucharest (*Municipiul București*) at NUTS 3. The eight development regions at NUTS 2 are statistical groupings.
[Correspondence tables](https://ec.europa.eu/eurostat/web/nuts/correspondence-tables) and the [2024 NUTS edition, pp. 129–130](https://ec.europa.eu/eurostat/documents/3859598/20625712/KS-GQ-23-010-EN-N.pdf/d3a2b361-4e86-93c6-044f-dacbe2e4643a?t=1734081446125&version=1.0) (opened) give
their status and membership. Keep the 42 units for search and filtering. If later terrain and building measurements
make one pack too large, test the eight groups first. They keep București and Ilfov together.

### What gets stored twice

The [Geofabrik Romania extract](https://download.geofabrik.de/europe/romania.html) (opened) is a **336,717,967-byte PBF**.
The unmodified `tools/build_places_region.py` at `a6f85ba` read the whole extract with `--region România`
and no `--bbox`. After insertion, `places.sqlite` held 20,702 rows in 3,510,272 bytes and the
POI-only `national.sqlite` held 35,086 rows in 3,575,808 bytes. Both passed SQLite integrity checks.

For a like-for-like comparison, take each stored point intersecting any official county-level polygon once.
Count it once for every padded box containing it, edges included. Treat ETRS89 and OSM longitude/latitude as
coincident at this scale. The table excludes 373 place rows and 614
help rows outside the polygons. The test establishes geometric inclusion only.

| Cut | Pairs of boxes overlapping in area | Place rows summed over boxes | Help rows summed over boxes |
|---|---:|---:|---:|
| National | 0 | 20,329 | 34,472 |
| Eight development regions | 14 of 28 | 35,486 | 65,562 |
| Counties and capital | 179 of 861 | 55,383 | 94,697 |

For example, the Bucharest box holds 5,489 help rows, of which only 4,287 fall in the municipality.
Each county-level box touches **3 to 11 other units**. The padded boxes of both Ilfov and Giurgiu cover all
Bucharest, and Cluj’s covers Sălaj. The capital’s own padded box reaches six counties. These point counts
measure duplication under a rectangular cut. They cannot predict the compressed size of roads or imagery.
For separate packs, assign by administrative code or polygon first and reserve the margin for context.

### Codes

The [UK PCGN Romania factfile, pp. 4–6](https://assets.publishing.service.gov.uk/media/694548d92f0261139350894f/Romania_Toponymic_Factfile.pdf) (opened) lists the ISO 3166-2:RO codes below.
[ISO’s own table](https://www.iso.org/obp/ui/#iso:code:3166:RO) was **search only** (403 challenge).
Keep the prefix, including the single-letter `RO-B`.

Checked every code and suffix against all 52 entries in each of
[`STATE_CODES`](../engine/address_search.py) and [`NAMES`](../packaging/state_maps.py).
Both give exactly the same four collisions.

| Bare code | Romania | US |
|---|---|---|
| `AR` | Arad | Arkansas |
| `CT` | Constanța | Connecticut |
| `IL` | Ialomița | Illinois |
| `MS` | Mureș | Mississippi |

`RO`, `B`, `NT` (Neamț) and all 42 prefixed IDs are absent from both lists. This check covers the repository’s
US tables only. [Setup](../engine/setup/manifest.py) allows hyphens in map IDs. Address-index IDs and
[files carried over on install](../engine/setup/install.py) still require two uppercase letters. `RO.sqlite`
fits that rule. `RO-B.sqlite` and `RO-AR.sqlite` fail it, and `AR.sqlite` already means Arkansas.

### Boxes

The boxes use ANCPI’s [Unități Administrativ Teritoriale](https://data.gov.ro/dataset/unitati-administrativ-teritoriale-api) high-value dataset (opened).
The [INSPIRE feed](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/AU/AU_Download_MapServer/AU_Dataset.xml) dated 20 May 2026 links a [46,401,132-byte File Geodatabase ZIP](https://geoportal.ancpi.ro/download_files/inspire/au/au.zip)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SHA-256 `abc5e2dd…92c81ee1`, in full under `bbox_source` in the JSON.

1. In `INSPIRE_AU_ETRS.gdb/auAdmUnitS` filter `nationalLevel = '2ndOrder'`. The 3,229 features comprise
   one country, 42 second-order units and 3,186 third-order units. Join `IFCID` to `auAdmUnitS_name.RID`.
   Match names to PCGN with accents folded, including `SATU-MARE` → Satu Mare. Retain the source spellings
   and `nationalCode` separately. The source uses legacy cedillas, including `BUCUREŞTI`.
2. Take extrema of **692,099 coordinate pairs** in EPSG:4258, longitude first. The 42 valid MultiPolygons each
   contain one polygon. Merge raw extents for groups. The JSON preserves full precision. The tables display
   five decimals before padding.
3. Subtract 0.15° west and south, add 0.15° east and north, then round outward to 0.01°.
   [`map_sets.state`](../derived/packs/pack-spec.json) supplies the margin. The extra outward rounding follows
   the proposal convention. [`build_packs.py`](../packaging/build_packs.py) itself adds the margin without rounding.

| Code | Romanian name | West, south, east, north | With 0.15° margin |
|---|---|---|---|
| `RO` | România | 20.26199, 43.61902, 29.71530, 48.26539 | 20.11, 43.46, 29.87, 48.42 |
| `RO-AB` | Alba | 22.66380, 45.45544, 24.25164, 46.57628 | 22.51, 45.30, 24.41, 46.73 |
| `RO-AG` | Argeș | 24.42151, 44.37685, 25.32589, 45.61120 | 24.27, 44.22, 25.48, 45.77 |
| `RO-AR` | Arad | 20.70531, 45.90191, 22.74872, 46.68088 | 20.55, 45.75, 22.90, 46.84 |
| `RO-B` | București | 25.96668, 44.33425, 26.22558, 44.54141 | 25.81, 44.18, 26.38, 44.70 |
| `RO-BC` | Bacău | 25.97271, 46.01683, 27.51015, 46.82877 | 25.82, 45.86, 27.67, 46.98 |
| `RO-BH` | Bihor | 21.42766, 46.38504, 22.81958, 47.60009 | 21.27, 46.23, 22.97, 47.76 |
| `RO-BN` | Bistrița-Năsăud | 23.91861, 46.74632, 25.09506, 47.60836 | 23.76, 46.59, 25.25, 47.76 |
| `RO-BR` | Brăila | 27.06630, 44.74968, 28.19770, 45.49167 | 26.91, 44.59, 28.35, 45.65 |
| `RO-BT` | Botoșani | 26.09838, 47.43826, 27.39139, 48.26539 | 25.94, 47.28, 27.55, 48.42 |
| `RO-BV` | Brașov | 24.63925, 45.38109, 26.10467, 46.19046 | 24.48, 45.23, 26.26, 46.35 |
| `RO-BZ` | Buzău | 26.07272, 44.73523, 27.44174, 45.80240 | 25.92, 44.58, 27.60, 45.96 |
| `RO-CJ` | Cluj | 22.63729, 46.39670, 24.22746, 47.38021 | 22.48, 46.24, 24.38, 47.54 |
| `RO-CL` | Călărași | 26.25252, 44.03310, 28.01741, 44.59554 | 26.10, 43.88, 28.17, 44.75 |
| `RO-CS` | Caraș-Severin | 21.35296, 44.58531, 22.71285, 45.66889 | 21.20, 44.43, 22.87, 45.82 |
| `RO-CT` | Constanța | 27.27138, 43.73372, 28.99513, 44.80389 | 27.12, 43.58, 29.15, 44.96 |
| `RO-CV` | Covasna | 25.45053, 45.51631, 26.44566, 46.27704 | 25.30, 45.36, 26.60, 46.43 |
| `RO-DB` | Dâmbovița | 25.12470, 44.40335, 25.99201, 45.44137 | 24.97, 44.25, 26.15, 45.60 |
| `RO-DJ` | Dolj | 22.83828, 43.69956, 24.26388, 44.72967 | 22.68, 43.54, 24.42, 44.88 |
| `RO-GJ` | Gorj | 22.55880, 44.56825, 23.85555, 45.35378 | 22.40, 44.41, 24.01, 45.51 |
| `RO-GL` | Galați | 27.22705, 45.39052, 28.21080, 46.16311 | 27.07, 45.24, 28.37, 46.32 |
| `RO-GR` | Giurgiu | 25.42554, 43.69003, 26.42886, 44.55354 | 25.27, 43.54, 26.58, 44.71 |
| `RO-HD` | Hunedoara | 22.33601, 45.23835, 23.60168, 46.35267 | 22.18, 45.08, 23.76, 46.51 |
| `RO-HR` | Harghita | 24.85368, 46.10410, 26.29305, 47.18385 | 24.70, 45.95, 26.45, 47.34 |
| `RO-IF` | Ilfov | 25.82442, 44.23449, 26.45847, 44.76893 | 25.67, 44.08, 26.61, 44.92 |
| `RO-IL` | Ialomița | 26.30184, 44.33414, 28.11049, 44.85700 | 26.15, 44.18, 28.27, 45.01 |
| `RO-IS` | Iași | 26.49298, 46.80583, 28.12659, 47.58949 | 26.34, 46.65, 28.28, 47.74 |
| `RO-MH` | Mehedinți | 22.01614, 44.09853, 23.45504, 45.11077 | 21.86, 43.94, 23.61, 45.27 |
| `RO-MM` | Maramureș | 22.96144, 47.32062, 25.05643, 48.01982 | 22.81, 47.17, 25.21, 48.17 |
| `RO-MS` | Mureș | 23.95904, 46.07635, 25.31847, 47.13655 | 23.80, 45.92, 25.47, 47.29 |
| `RO-NT` | Neamț | 25.65952, 46.64171, 27.24365, 47.34032 | 25.50, 46.49, 27.40, 47.50 |
| `RO-OT` | Olt | 23.88205, 43.68230, 24.88656, 44.90149 | 23.73, 43.53, 25.04, 45.06 |
| `RO-PH` | Prahova | 25.45256, 44.69484, 26.60999, 45.52257 | 25.30, 44.54, 26.76, 45.68 |
| `RO-SB` | Sibiu | 23.58869, 45.49332, 24.96546, 46.28413 | 23.43, 45.34, 25.12, 46.44 |
| `RO-SJ` | Sălaj | 22.49331, 46.85336, 23.84217, 47.45905 | 22.34, 46.70, 24.00, 47.61 |
| `RO-SM` | Satu Mare | 22.18082, 47.33320, 23.63985, 48.12004 | 22.03, 47.18, 23.79, 48.28 |
| `RO-SV` | Suceava | 24.94711, 47.07733, 26.70476, 47.98802 | 24.79, 46.92, 26.86, 48.14 |
| `RO-TL` | Tulcea | 27.99484, 44.61588, 29.71530, 45.46744 | 27.84, 44.46, 29.87, 45.62 |
| `RO-TM` | Timiș | 20.26199, 45.19304, 22.55145, 46.18998 | 20.11, 45.04, 22.71, 46.34 |
| `RO-TR` | Teleorman | 24.59372, 43.61902, 25.71382, 44.51815 | 24.44, 43.46, 25.87, 44.67 |
| `RO-VL` | Vâlcea | 23.57612, 44.49024, 24.54053, 45.59086 | 23.42, 44.34, 24.70, 45.75 |
| `RO-VN` | Vrancea | 26.37101, 45.37120, 27.55855, 46.20618 | 26.22, 45.22, 27.71, 46.36 |
| `RO-VS` | Vaslui | 27.18834, 46.00289, 28.26100, 46.99168 | 27.03, 45.85, 28.42, 47.15 |

#### Eight possible cuts

The group codes below are NUTS identifiers. Members use the suffixes of the ISO codes above.

| NUTS 2 | Name | Members | West, south, east, north | With 0.15° margin |
|---|---|---|---|---|
| `RO11` | Nord-Vest | BH, BN, CJ, MM, SJ, SM | 21.42766, 46.38504, 25.09506, 48.12004 | 21.27, 46.23, 25.25, 48.28 |
| `RO12` | Centru | AB, BV, CV, HR, MS, SB | 22.66380, 45.38109, 26.44566, 47.18385 | 22.51, 45.23, 26.60, 47.34 |
| `RO21` | Nord-Est | BC, BT, IS, NT, SV, VS | 24.94711, 46.00289, 28.26100, 48.26539 | 24.79, 45.85, 28.42, 48.42 |
| `RO22` | Sud-Est | BR, BZ, CT, GL, TL, VN | 26.07272, 43.73372, 29.71530, 46.20618 | 25.92, 43.58, 29.87, 46.36 |
| `RO31` | Sud-Muntenia | AG, CL, DB, GR, IL, PH, TR | 24.42151, 43.61902, 28.11049, 45.61120 | 24.27, 43.46, 28.27, 45.77 |
| `RO32` | București-Ilfov | B, IF | 25.82442, 44.23449, 26.45847, 44.76893 | 25.67, 44.08, 26.61, 44.92 |
| `RO41` | Sud-Vest Oltenia | DJ, GJ, MH, OT, VL | 22.01614, 43.68230, 24.88656, 45.59086 | 21.86, 43.53, 25.04, 45.75 |
| `RO42` | Vest | AR, CS, HD, TM | 20.26199, 44.58531, 23.60168, 46.68088 | 20.11, 44.43, 23.76, 46.84 |

#### Checks on the edges

- **Bucharest** is an administrative enclave. It occupies the single hole in Ilfov. Their rings coincide. An envelope cannot preserve that
  distinction. There are no detached components or overseas units at this level in the archive. At the Danube,
  the delta and the Black Sea use the source geometry for membership. A box can also hold water and parts of
  neighbouring countries. No legal boundary or island status is inferred.
- **Other boundaries (opened).** The [2024 ANCPI county archive](https://data.gov.ro/dataset/unitati-administrativ-teritoriale-07-03-2024/resource/d94e8e1a-297a-4061-ba09-85eff048a35f) gives approximately
  20.26196, 43.61900, 29.71523, 48.26534 after transforming its supplied Stereo projection.
  [geoBoundaries gbOpen ROU ADM1](https://www.geoboundaries.org/api/current/gbOpen/ROU/ADM1/) represents 2017. Its national extent differs by less than
  0.00006° per edge, yet **10 padded county-level boxes differ**. It has 44 polygons, three in Tulcea, and no
  populated `shapeISO`. The [Natural Earth 1:10m outline](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) gives 20.242826, 43.650050, 29.699555,
  48.274832. These are independent calculations, with no assumption that the sources have independent origins.
- **Build envelope (opened).** Geofabrik’s [GeoJSON](https://download.geofabrik.de/europe/romania/romania.geojson) and [.poly](https://download.geofabrik.de/europe/romania.poly)
  agree at 20.24181, 43.61247, 30.27896, 48.26948. [`europe-countries.json`](../packaging/europe-countries.json)
  records 20.2418, 43.6125, 30.2790, 48.2695 for `eu-ro`. This extract extends farther east than the administrative
  boundary. Keep the existing packaging convention separate from the comparison boxes above.

## Sources, layer by layer

All proposed downloads below answered without an account or API key. The JSON names each endpoint and records
how much was read. A working endpoint establishes access only. The licence comes from the specific publisher record.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), ESA / Airbus via Sinergise | WorldDEM-30 | opened S3 index and one TIFF header |
| Water (`water.sqlite`) | USGS NHD | [Hidrografie](https://data.gov.ro/dataset/hidrografie), Apele Române (ANAR). OSM for gaps | CC BY 4.0, ODbL for OSM | opened three full ANAR ZIPs and OSM PBF |
| Dams and flood defences (`water.sqlite`) | USACE NID | [Baraje](https://data.gov.ro/dataset/hidrografie/resource/aed09dfb-181d-40c1-b47e-dda8b45a2e3b) and [Diguri](https://data.gov.ro/dataset/hidrografie/resource/485a8d15-e4ce-47e6-98db-18da10cd782d), ANAR | CC BY 4.0 | opened both full ZIPs |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), WorldCover consortium, land cover only | CC BY 4.0 | opened S3 listing, manual and one TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OpenStreetMap contributors via Geofabrik, polygons and explicit heights | ODbL 1.0 | opened PBF, geometry quality not checked |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM settlements via Geofabrik, ANCPI administrative context | ODbL 1.0, CC BY 4.0 for AU | opened both, trial used OSM only |
| Roads and base map | OSM | OSM contributors via [Geofabrik](https://download.geofabrik.de/europe/romania.html) | ODbL 1.0 | opened PBF, road rendering not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM `addr:*` via Geofabrik, partial candidate | ODbL 1.0 | opened PBF, no address index built |
| Help points (`national.sqlite`, `poi`) | OSM | OSM amenities and emergency tags via Geofabrik | ODbL 1.0 | opened PBF and queried trial rows |

### Water and land

[Hidrografie - Seturi de date - data.gov.ro](https://data.gov.ro/dataset/hidrografie) and its [CKAN record](https://data.gov.ro/api/3/action/package_show?id=hidrografie)
(opened) identify ANAR’s high-value dataset v1.0. The September 2026 catalogue update does not date the
observations. The five Shapefile resources are dated February 2025. Counts of geometry records agree with
undeleted DBF rows. Several records can describe one asset.

| Opened resource | Geometry | Records |
|---|---|---:|
| [Diguri](https://data.gov.ro/dataset/99886f1e-a89e-4d65-9a6c-2fd64a2d1713/resource/485a8d15-e4ce-47e6-98db-18da10cd782d/download/diguri.zip) | Line with Z | 3,063 |
| [Lacuri naturale](https://data.gov.ro/dataset/99886f1e-a89e-4d65-9a6c-2fd64a2d1713/resource/a3e316f7-2392-41e4-9b85-1bf679835a11/download/lacurinaturale.zip) | Polygon | 387 |
| [Lacuri de acumulare](https://data.gov.ro/dataset/99886f1e-a89e-4d65-9a6c-2fd64a2d1713/resource/9e0a1517-2889-41f1-95b4-485ee234768d/download/lacuriacumulare.zip) | Polygon | 1,933 |
| [Cursuri de apa rauri](https://data.gov.ro/dataset/99886f1e-a89e-4d65-9a6c-2fd64a2d1713/resource/098b75e5-d68b-496b-be9d-a934606eb9fc/download/cursuriaparauri.zip) | Line | 4,917 |
| [Baraje](https://data.gov.ro/dataset/99886f1e-a89e-4d65-9a6c-2fd64a2d1713/resource/aed09dfb-181d-40c1-b47e-dda8b45a2e3b/download/baraje.zip) | Point | 2,203 |

Check a Stereo 70 transformation against known points before using the coordinates. Keep reservoir outlines
separate from dam points. A dike crest is a line and needs its own representation. Dam locations include
older mapping revised with 2018 imagery. The river network has selection thresholds and the natural lake
layer generally starts at 25 ha, 50 ha in the delta, with exceptions. Small waters can be missing. Neither
these records nor the 644 `waterway=dam` tags establish present condition, flood safety or potability.

- **Elevation.** The [GLO-30 list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) (opened) includes 59 of 60 one-degree cells in the
  padded rectangle. Missing `N43E029` intersects no county envelope. A surface model includes roofs and canopy.
- **Land cover.** The [WorldCover list](https://esa-worldcover.s3.eu-central-1.amazonaws.com/?list-type=2&prefix=v200/2021/map/ESA_WorldCover_10m_2021_v200_N4) (opened) yields 12 relevant 3° map
  tiles, 930,036,604 bytes before clipping. [Product User Manual, table 3](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf)
  (opened) assigns annual crops to class 40 and woody perennials to tree or shrub cover. It cannot supply
  `build_crops.py`’s orchard, vineyard and berry classes. Leave those absent.
- **Sampling limit.** S3 returned HTTP 206 and valid first 4,096 bytes for the [N44E026 DEM](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N44_00_E026_00_DEM/Copernicus_DSM_COG_10_N44_00_E026_00_DEM.tif)
  and [N42E024 WorldCover](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N42E024_Map.tif) TIFFs. The other headers, complete rasters and
  pixel values were **not checked**. The access finding applies to those public S3 routes.

### What the national portals actually provide

The [ANCPI front page](https://geoportal.ancpi.ro/) (opened) reported reconstruction. Its INSPIRE services still worked.
Besides the full AU file, the [AU Unități administrative service](https://www.arcgis.com/sharing/rest/content/items/34caa6c03a5442908871e35a977d643d?f=json) (opened, CC BY 4.0)
answered a count request with 3,186 and returned a GeoJSON example. That layer alone is the wrong level for
county boxes. [geo-spatial.org’s county processing guide](https://www.geo-spatial.org/ghiduri/procesari-etl/administrative-boundaries/ro-admin-county-polygon/) and
[Limite administrative - județe, România (poligon)](https://services.geo-spatial.org/geonetwork/srv/api/records/0cf21019-7f4c-41ce-b1cb-3cac94a62d2e/formatters/xml) (opened) identify a community
repackaging of ANCPI data. Its own metadata names CC BY 4.0. Only the beginning of the public
[GeoJSON](https://services.geo-spatial.org/data/administrative_boundaries/county/ro_admin_county_polygon.geojson) was read. No site-wide licence was assumed.

The six **opened** feeds below, dated 20 May 2026, label their anonymous File Geodatabase ZIPs
*eșantion zonă demonstrativă*. All six archives passed ZIP checks. **All six are not usable as found.**
The sample records supply no verified open redistribution licence. The full sets were **not checked** as files.

| Feed and download | ZIP bytes | What the feed says about the full dataset |
|---|---:|---|
| [Adrese RENNS - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/AD/AD_Download_MapServer/AD_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/ad/ad.zip)) | 233,640 | RENNS viewer, no open bulk grant. |
| [Construcţii E-terra - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/BU/BU_Download_MapServer/BU_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/bu/bu.zip)) | 182,356 | Local OCPI request, limited internal handling for the specified work. |
| [Parcele cadastrale e-Terra - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/CP/CP_Download_MapServer/CP_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/cp/cp.zip)) | 1,310,746 | Purpose-limited internal use. Parcels are distinct from buildings. |
| [Denumiri geografice TOPRO5 - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/GN/GN_Download_MapServer/GN_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/gn/gn.zip)) | 107,188 | Public authorities under protocol. |
| [Hidrografie TOPRO5 - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/HY/HY_Download_MapServer/HY_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/hy/hy.zip)) | 106,666 | Public authorities under protocol. |
| [Rețele de transport TOPRO5 - eșantion zonă demonstrativă](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/TN/TN_Download_MapServer/TN_Dataset.xml) ([ZIP](https://geoportal.ancpi.ro/download_files/inspire/tn/tn.zip)) | 186,539 | Public authorities under protocol. |

The [Adrese RENNS metadata](https://geoportal.gov.ro/metadata_manager_v2/csw?service=CSW&request=GetRecordById&version=2.0.2&id=%7BAA3A39D5-B7D6-4297-8CB9-6BE9E470A1BE%7D&outputSchema=http://www.isotc211.org/2005/gmd&elementSetName=full) (opened) describes urban address points. The *Registrul Electronic
Național al Nomenclaturilor Stradale* is a promising reference for street names and administrative numbers.
The viewer failed DNS resolution here. Even the sample needs checking, since GDAL reported conflicting row
counts for `adAddress_position`. Do not extrapolate it to national coverage. [Acoperirea terenului TOPRO5](https://geoportal.gov.ro/metadata_manager_v2/csw?service=CSW&request=GetRecordById&version=2.0.2&id=%7B649BD1A7-A090-4ACE-B794-469EBE69E2B6%7D&outputSchema=http://www.isotc211.org/2005/gmd&elementSetName=full)
(opened metadata, viewer 404) also has no verified open grant and is **not usable as found**.

[Overture’s attribution page](https://docs.overturemaps.org/attribution/) (opened) lists no Romanian address source. Parquet rows
were **not checked**, so this does not establish zero coverage. Without a verified Romanian source and licence
it is **not usable as found**. The Geofabrik PBF, by contrast, has 1,100,074 objects with `addr:housenumber`,
970,517 also with `addr:street` and 232,966 with all three of number, street and postcode. Of the latter,
72,526 postcodes begin with zero. These are key-presence counts across nodes, ways and relations in the full
extract. They include border spill and possible duplicate representations. No number of unique homes is implied.

### Emergency and help points

The [European Commission’s Romania page](https://civil-protection-humanitarian-aid.ec.europa.eu/what/civil-protection/national-disaster-management-system/romania_en) (opened) gives **112** for ambulance, police and fire.
The trial contains 951 hospital rows, 4,136 pharmacies, 301 fire stations, 1,783 police and 84 ambulance stations.
The builder filters shelters and keeps non-drinking water points separate. It produced 598 shelter rows,
including huts, from a broader set of inputs. Do not present every `amenity=shelter` as emergency accommodation.

The raw PBF has **25 `emergency=defibrillator` objects**. The regional builder has no AED class and
`web/map.js` has no corresponding switch. None was imported as an AED. A national AED register, public
access hours, equipment readiness and real-world completeness were **not checked**. In the same file,
2,863,664 objects carry `building` and 1,201,076 carry `highway`. Those key counts include non-polygons
or non-road objects and say nothing about usable heights or road connectivity.

## How addresses are written

[Poșta Română’s 2026 domestic conditions, p. 26 §§2.9.2–3](https://www.posta-romana.ro/cnpr-data/_editor/files/A_0_2026%2005%2001_%20Condi%C8%9Bii%20generale%20privind%20furnizarea%20serviciilor%20postale.pdf) (opened) put the addressee first,
then street and number with building details, then the postcode and uppercase locality, then county or
Bucharest sector where applicable. Add the parent commune or town for a village. The county may be omitted for
a same-named county seat. The postcode is recommended for domestic mail. Keep **six digits as text**.
The [UPU Romania sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/rouEn.pdf) (opened, October 2007) shows `060274` before the locality, a range
`Calea Giulesti 6-8`, and a Bucharest sector before the postcode. Allow both orders and number-first input.
The UPU diagram splits the code into postal region, district (sector in Bucharest) and delivery area.

- Parse `Str. Victoriei nr. 12, bl. A, sc. 1, et. 2, ap. 4` as a search example. Number 12 is the house,
  followed by block, staircase, floor and apartment. Preserve a [letter suffix](https://legislatie.juridice.ro/act/d0f099971992) (opened,
  art. 20) such as `12A`. Keep `6-8` distinct. A match for the house alone cannot locate a specific flat.
- Prefer full forms on mail. Accept [common abbreviations](https://goingstellar.ro/ro/cercetare/greseli-adrese-livrare-romania/) (opened, commercial guidance)
  `Str.` / `Strada`, `Bd.` / `Bulevardul`, `Șos.` / `Șoseaua`, plus `Calea` and `Piața`. Preserve the type.
  [Roman’s street register](https://primariaroman.ro/wp-content/uploads/ConsLoc/HCL/2017/146_ANX_2017-07_aprobare_nomenclator_stradal.pdf) (opened, examples only) lists both Piața Roman Vodă and Strada
  Roman Vodă, as well as Strada 1 Mai. Keep that embedded digit in the name.
- Preserve the original spelling. For matching, normalize to NFC, case-fold and map legacy `ş/ţ`
  (U+015F/U+0163) to comma-below `ș/ț` (U+0219/U+021B) explicitly. Add ASCII aliases `ă â î ș ț → a a i s t`.
  [Unicode chapter 7](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-7/) (opened) explains the distinction. Do this at build and query time.
- Keep sourced street and town aliases, including Hungarian and German. The [Country Compendium](https://knowledge-centre-translation-interpretation.ec.europa.eu/sites/default/files/ckeditor5-files/styleguide_english_dgt_country_compendium_en_2.pdf)
  (opened, p. 125) and extract support Cluj-Napoca / Kolozsvár and Sibiu / Hermannstadt. The PBF has 4,962
  city, town or village objects with `name:hu` and 883 with `name:de`. `local_name()` in
  [the regional builder](../tools/build_places_region.py) takes one alternative and omits `name:ro`,
  `name:hu` and `name:de`. Trial FTS found București with `Bucuresti`, but neither `Kolozsvár` nor `Hermannstadt`
  returned a row.

Direct calls to [`engine/address_search.py`](../engine/address_search.py) at `a6f85ba` gave these results.

| Input | Current reading |
|---|---|
| `Str. Victoriei nr. 12, bl. A, sc. 1, ap. 4` | `is_address_query` is false. `_parts_de` takes apartment `4` for the house. |
| `Bd. Unirii nr. 12A, 010011 București` | `_parts_de` takes `010011` for the house, leaves `12a` in the street and finds no postcode. |
| `010011 București` | US number-first path, house `010011` and words `bucure ti`. |
| `12 Calea Victoriei AR` | `_parts` assigns US state `AR`. |
| `Șoseaua Țării, Târgu Mureș, Iaşi` | Both normalizers return `oseaua rii t rgu mure ia i`. |

Both postcode parsers expect five digits. `find_addresses` searches only `us` and `de-1` indexes, with
an absent norm treated as US. [`tools/build_addresses.py`](../tools/build_addresses.py) still filters
`country = 'US'` even with a box and selects `left(postcode, 5)`. A later Romanian rule needs its own
index scheme, exact house matching and locality / county disambiguation. Leave bare postcode and locality
searches available to the place finder.

## Licences and attribution

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (opened, share-alike).** Use **© OpenStreetMap contributors** and make
  the licence clear on the browsable map. The [copyright page](https://www.openstreetmap.org/copyright) and
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) (opened) accept that wording. Include notices and the licence text
  or URI with the database and documentation. For a publicly used derivative database, offer it or the
  qualifying changes in machine-readable form under §§4.4–4.6. Keep independently licensed layers separate.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) (opened, no share-alike).** Keep supplied credits, copyright, licence and
  disclaimer notices, link the source and licence and state changes. The national and community records
  give no fixed sentence. Suggested credits with links for the indicated transformations follow.
  - [ANCPI](https://geoportal.ancpi.ro/inspiredownload/rest/directories/arcgisforinspire/AU/AU_Download_MapServer/AU_Dataset.xml) — Agenția Națională de Cadastru și Publicitate Imobiliară, Unitați Administrative (INSPIRE AU, 2026-05-20), CC BY 4.0. Envelopes and margins calculated by Lastbook.
  - [ANAR](https://data.gov.ro/dataset/hidrografie) — Administraţia Naţională Apele Române, Hidrografie v1.0, CC BY 4.0. Reprojected and clipped by Lastbook.
  - [Community alternative](https://services.geo-spatial.org/geonetwork/srv/api/records/0cf21019-7f4c-41ce-b1cb-3cac94a62d2e/formatters/xml) — ANCPI, processed by geo-spatial.org / Vasile Crăciunescu, Limite administrative - județe, România (poligon), CC BY 4.0. State any edits made.
  - [WorldCover](https://esa-worldcover.org/en/data-access) (opened) supplies the map credit “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf) (opened, pp. 22–24, no share-alike).**
  For modified terrain, carry both notices below. Pass these duties on under article 6. Avoid implying endorsement.

  > produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

  > The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

- **Cross-checks only.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) (opened) is public domain.
  [geoBoundaries](https://www.geoboundaries.org/) (opened) asks for credit and a link. Its Romanian record
  says CC BY 4.0. [World Bank dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) (opened) specify
  “The World Bank: Dataset name: Data source (if known).” Pass through the acknowledgement requirement
  via the terms URL. The originating ArcGIS item returned a JS shell and its API reported 403 inside
  HTTP 200. Its item-specific exceptions remain **not checked**. No World Bank geometry is proposed for shipment.
- **[OGL-ROU-1.0](https://data.gov.ro/base/images/logoinst/OGL-ROU-1.0.pdf) (opened, no share-alike).** The [portal policy](https://data.gov.ro/pages/licence) (opened)
  does not assign that licence to every government file. Its fallback in C1 is “Conține informații publice în baza Licenței pentru Guvernare Deschisa v1.0”.
  No proposed layer depends on it. RENNS, TOPRO5, the E-terra samples and any unverified address feed
  remain **not usable as found**.

## Suggested first pilot build

Start with **the nationwide `RO` place finder and help points**. The first builder PR can be a small,
reproducible recipe and checks around the existing regional builder. Use an isolated output directory.
No app network access is needed.

1. Pin [`romania-261227.osm.pbf`](https://download.geofabrik.de/europe/romania/romania-261227.osm.pbf) (OSM through `2026-12-27T21:21:36Z`).
   The [published MD5](https://download.geofabrik.de/europe/romania/romania-261227.osm.pbf.md5) matched. Record SHA-256 `e70b70cd5a0373df740aa8f8464fb70d0621a75721107ff323f936fc912de7b0`.
   Pin the AU ZIP above for boundary checks, with its own credit. If a dated download rotates away,
   use a retained copy or explicitly review and remeasure the replacement.
2. Run the existing tool with `--region România`, an explicit `--out` and no box. Budget **about
   6.76 MiB** for the two SQLite files (7,086,080 bytes in this trial) plus the source downloads
   and working space. Verify integrity, row counts after insertion, both spellings of București and a
   sample of points near the border. Report out-of-polygon rows separately. Decide how to label or filter them before release.
3. Keep the two outputs local. A POI-only `national.sqlite` lacks the detailed road base. A full pack’s
   installed and download sizes are **not checked**. Leave road rendering, buildings, terrain, water,
   crops, addresses, additional name indexing, AED display, setup and publication for later work.
   [Country publication](../packaging/country-publication.json) is opt-in. The trial does not satisfy
   [`state_maps.py`](../packaging/state_maps.py)’s detailed coverage checks.
