# Detailed maps for Slovakia: a proposal

This proposal for discussion would start with **one map of Slovakia (`SK`) covering all eight kraje**.
The [proposed definitions](regions-sk-proposed.json) also give eight smaller cuts if the full map proves too
large. The choice remains open. This follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
No code reads this JSON, nothing here ships and the proposal changes no build or runtime behaviour.

## How things were checked

On **28 December 2026** (UTC) an AI assistant read publisher records and licence texts, tested anonymous downloads,
and checked the repository at `7abe0b4`. **opened** means the named page, record, file or indicated portion was
read. **search only** means a search result was visible but the source content could not be read.
**not checked** marks a specific missing test. HTTP 206 below is a byte range. The JSON gives direct URLs,
checksums of the main inputs and the scope of each check. No human review is implied.

- **One extract covers the country.** The two test databases total 20.4 MiB. Cutting the same
  place and help rows by eight padded rectangles would more than double both row totals.
- **The official boundaries are practical build inputs.** A 47.6 MB ZIP supplies the country, regions,
  districts and municipalities under CC BY 4.0. The archive itself names the author.
- **The Ministry supplies current address points.** The daily GeoJSON and the historical entrance exports
  carry different terms. A live point in Hraň separates the building number `313` from entrance `2`.
- **A search for Komárom should find Komárno.** Both names occur on the same OpenStreetMap object.
  The official names file supplies only the Slovak form for this town. Removing accents alone cannot connect them.
- **The LiDAR download is about 493 times the size of the 25 m grid.** The contour-based grid is
  about 401 MB. The 1 m LiDAR ground model needs about 198 GB in the same height system.

## What a region is

Slovakia (*Slovensko*, officially *Slovenská republika*) covers 49,035 km²
([Facts - Slovakia.travel](https://slovakia.travel/en/about-slovakia/facts), opened). Its eight regions (*kraje*, singular *kraj*) are the
first subdivision below the country. The official `AdministrativeUnit` table has one `štát`, eight `kraj`,
79 `okres` and 2,927 `obec` rows. Those are file counts. A district or municipality would be much smaller
than the unit [REGIONS.md](REGIONS.md) proposes for downloads.

### Codes

The ÚGKK SR [Slovakia sheet](https://www.skgeodesy.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/slovensko.pdf) (opened) supplies the eight ISO 3166-2:SK codes and spellings below.
All agree with `shapeISO` in geoBoundaries. The ISO browser returned HTTP 403, so direct ISO verification
is **not checked**. The first number column is the national `kraj` code within that level. The second is
the NUTS 3 key in the Ministry's address catalogue. Neither is the ISO suffix.

- I compared `STATE_CODES` in [engine/address_search.py](../engine/address_search.py) and `NAMES` in
  [packaging/state_maps.py](../packaging/state_maps.py). Both contain the same 52 US keys. Neither contains
  **SK, BL, TA, TC, NI, ZI, BC, PV or KI**. Internationally, Saskatchewan is `CA-SK` and British Columbia is
  `CA-BC` ([Canada sheet](https://www.skgeodesy.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/kanada.pdf), opened). Keep the prefixes. `SK` means Slovakia and `SK-BC` means
  Banská Bystrica.
- [europe-countries.json](../packaging/europe-countries.json) already maps `eu-sk` to Slovakia, ISO `SK`
  and extract `slovakia`. Retain that packaging key. [country-publication.json](../packaging/country-publication.json)
  has no opt-ins. The map name pattern permits hyphens, but `engine/setup/manifest.py` requires two uppercase
  letters for an address index ID and `engine/setup/install.py` carries over only matching `.sqlite` and
  `.json` files. `SK.sqlite` fits. `SK-BL.sqlite` and `eu-sk.sqlite` do not.

### Boxes

I downloaded [Administratívne jednotky](https://opendata.skgeodesy.sk/static/INSPIRE/Administrative_units/inspire_au_gpkg.zip) from GKÚ Bratislava's
[Údaje na stiahnutie - ÚGKK SR](https://www.skgeodesy.sk/geoportal/inspire/udaje-stiahnutie/) (both **opened**). The ZIP contains
`INSPIRE_AU.gpkg` (74,170,368 bytes, SHA-256 `7334e994…af396ed0`) and `_license_terms.pdf`.
The units have `versionId` `20261012T06:10:46`. Both archive and file digests are in the JSON.

I read all polygon vertices in `AdministrativeUnit`, using GeoPackage X and Y in ETRS89 (EPSG:4258).
Every extent matched its stored envelope. The combined eight-region extent matched the separate country polygon
exactly. Boxes run **west, south, east, north** in degrees. The table shows six decimal places, with full
source precision in the JSON. I extended each edge by 0.15° as in `map_sets.state` and then rounded **outward**
to 0.01° for this proposal. `build_packs.country_box` itself adds the margin without this extra rounding.

| ISO | Kraj no. | NUTS 3 | Slovak name | Polygons | Raw box | With 0.15° margin |
|---|---|---|---|---:|---|---|
| `SK` | — | — | Slovensko | 1 | 16.833185, 47.731181, 22.565706, 49.613799 | 16.68, 47.58, 22.72, 49.77 |
| `SK-BL` | 1 | SK010 | Bratislavský kraj | 1 | 16.833185, 48.006657, 17.529199, 48.654031 | 16.68, 47.85, 17.68, 48.81 |
| `SK-TA` | 2 | SK021 | Trnavský kraj | 1 | 16.933593, 47.758985, 17.985476, 48.878149 | 16.78, 47.60, 18.14, 49.03 |
| `SK-TC` | 3 | SK022 | Trenčiansky kraj | 1 | 17.353032, 48.485683, 18.826867, 49.319706 | 17.20, 48.33, 18.98, 49.47 |
| `SK-NI` | 4 | SK023 | Nitriansky kraj | 1 | 17.705419, 47.731181, 19.072129, 48.714431 | 17.55, 47.58, 19.23, 48.87 |
| `SK-ZI` | 5 | SK031 | Žilinský kraj | 1 | 18.322606, 48.741154, 20.060438, 49.613799 | 18.17, 48.59, 20.22, 49.77 |
| `SK-BC` | 6 | SK032 | Banskobystrický kraj | 1 | 18.478673, 48.053635, 20.470070, 48.947247 | 18.32, 47.90, 20.63, 49.10 |
| `SK-PV` | 7 | SK041 | Prešovský kraj | 1 | 19.883928, 48.762560, 22.565706, 49.460939 | 19.73, 48.61, 22.72, 49.62 |
| `SK-KI` | 8 | SK042 | Košický kraj | 1 | 20.181223, 48.332582, 22.387648, 49.019884 | 20.03, 48.18, 22.54, 49.17 |

**Cross-checks (opened).** The [geoBoundaries gbOpen SVK ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/SVK/ADM1/) points to a
[file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/SVK/ADM1/geoBoundaries-SVK-ADM1.geojson) representing 2017, built 2 November 2026. Its envelope is
`16.8331891, 47.7314286, 22.5657100, 49.6138162`. The largest country-edge difference is under 0.00025°.
The east edge of `SK-BC` just crosses a rounding threshold, giving 20.62° there and 20.63° in the official file.
[Natural Earth 1:10m](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson) gives `16.844480, 47.750006, 22.539637, 49.601780`.
The [Geofabrik cut](https://download.geofabrik.de/europe/slovakia/slovakia.geojson) is wider at `16.83071, 47.72646, 22.57051, 49.61860`,
consistent with the four-place box already in packaging. Keep that extract envelope distinct from the unit boundary.

**What the boxes include.** Each regional polygon and the country polygon have zero interior rings.
The geometries show no enclaves, exclaves or remote territories to package separately. A rectangular cut
can reach into Austria, Czechia, Hungary, Poland and Ukraine. It cannot supply detail beyond the source extract.
Use a polygon or a record's own administrative key to assign it to a region. This is a coverage calculation
and makes no judgement about the legal boundary.

**Why one map.** Of 28 pairs of regional rectangles, 13 overlap in area before padding and 16 afterwards.
Summing the padded rectangles gives about 145,216 km². Their union is about 84,273 km², of which 44,887 km²
falls in two or more boxes. The single country rectangle covers about 107,991 km². These figures use a sphere
of radius 6,371.0088 km and a grid cut at every box edge. They include foreign land and empty corners.
The row counts below give a better estimate of duplication for a Slovak extract.

### A trial of places and help points

I ran the unchanged [regional place builder](../tools/build_places_region.py) with pyosmium 4.4.0,
`--region Slovakia`, `--bbox=16.68,47.58,22.72,49.77` and an empty output directory outside the repository.
Both SQLite files passed `PRAGMA quick_check`. The stored counts exclude one duplicate insertion in each
file. I applied each official padded rectangle to the stored coordinates, including representative points
of areas. A row inside three boxes counts three times in the sum.

| Cut or file | Places | Help points |
|---|---:|---:|
| One country | 105,425 | 19,376 |
| Sum of eight padded cuts | 221,035 | 41,838 |
| Distinct rows falling in at least two cuts | 80,341 | 16,392 |
| Bratislava cut alone | 8,621 | 3,888 |

The JSON gives all eight counts. A regional map still has a clear size advantage for someone who wants
only Bratislava. For someone crossing Slovakia, the national files avoid both repeated rows and a choice
of neighbouring downloads. Revisit the split once terrain, buildings and addresses have measured sizes.
If smaller downloads are needed, assign each record once and reserve margins for context.

## Sources, layer by layer

**GKÚ** is Geodetický a kartografický ústav Bratislava. **ÚGKK SR** is the Geodesy, Cartography and
Cadastre Authority of the Slovak Republic. Use the individual INSPIRE downloads below. The
[Údaje ZBGIS - ÚGKK SR](https://www.skgeodesy.sk/geoportal/zbgis/zbgis/udaje-zbgis/) description (**opened**) establishes what the base holds.
A blanket grant for all ZBGIS classes is **not checked**. Treat unlisted classes as **not usable as found**.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | GKÚ [DMR 3.5, 25 m](https://opendata.skgeodesy.sk/static/DMR3_5/dmr3_5-25.zip) first, ÚGKK SR [DMR 5.0, 1 m](https://opendata.skgeodesy.sk/static/LLS/DMR5/DMR5_0_sjtsk03_bpv.zip) for finer work | CC BY 4.0, different authors | **opened** both ZIP headers, HTTP 206 |
| Water (`water.sqlite`) | USGS NHD | GKÚ [Hydrografia](https://opendata.skgeodesy.sk/static/INSPIRE/Hydrography/inspire_hy_gpkg.zip), or OSM water polygons and waterways | CC BY 4.0 / ODbL | **opened** ZIP ranges and full OSM extract |
| Dams and flood defences (`water.sqlite`) | USACE NID | GKÚ `DamOrWeir` and `Embankment`, or OSM dams, weirs and dykes | CC BY 4.0 / ODbL | **opened** same files. Individual defence functions **not checked** |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM contributors' orchard and vineyard areas, partial coverage | ODbL | **opened** PBF. Berry coverage **not checked** |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | GKÚ [Budovy](https://opendata.skgeodesy.sk/static/INSPIRE/Buildings/inspire_bu_gpkg.zip), also listed as [INSPIRE HVD - Buildings](https://data.europa.eu/api/hub/search/datasets/https-data-gov-sk-set-data-gmd-4d6b8451-7fb1-4783-98d7-da2eecf97244) | CC BY 4.0 | **opened** ZIP ranges and EU API. Usable heights **not checked** |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM names plus a separate GKÚ [Geografické názvoslovie](https://opendata.skgeodesy.sk/static/INSPIRE/Geographical_names/inspire_gn_gpkg.zip) index and administrative units | ODbL / CC BY 4.0 | **opened** all three full files |
| Roads (base map) | OSM | OSM contributors via Geofabrik, or GKÚ [Dopravné siete](https://opendata.skgeodesy.sk/static/INSPIRE/Transport_networks/inspire_tn_gpkg.zip) | ODbL / CC BY 4.0 | **opened** full PBF and ZIP ranges. Routing **not checked** |
| Addresses (`addresses/SK.sqlite`) | Overture addresses | Ministry of Interior, [Register adries](https://rageo.minv.sk/opendata/katalog.json) daily GeoJSON | CC BY 4.0 | **opened** eight records, regional samples and one complete municipality. Country coverage **not checked** |
| Help points (`poi` in `national.sqlite`) | OSM | OSM contributors via [Geofabrik Slovakia](https://download.geofabrik.de/europe/slovakia.html) | ODbL | **opened** anonymous HTTP 200, complete PBF. Current availability **not checked** |

### What the downloads establish

- **Terrain (opened).** [Na stiahnutie - ÚGKK SR](https://www.skgeodesy.sk/geoportal/zbgis/na-stiahnutie/) lists DMR 3.5. It combines digitised
  contours with photogrammetric updates. The 25 m S-JTSK / Bpv ZIP is 400,988,047 bytes.
  [Poskytovanie produktov LLS - ÚGKK SR](https://www.skgeodesy.sk/geoportal/zbgis/lls/poskytovanie/) supplies the first-cycle (2017–2023) LiDAR-derived
  DMR 5.0. Its S-JTSK [JTSK03] / Bpv ZIP is 197,707,257,567 bytes. For both files, I read bytes 0–4095 and
  took the total size from the HTTP Content-Range header. Check the horizontal transformation and height datum
  before tiling. The alternative ETRS89-TM34 product carries ellipsoidal heights. Full raster integrity and the MAPKA clip workflow are
  **not checked**.
- **Vectors (opened).** The INSPIRE catalogue and bundled `License terms` PDFs agree for all five themes.
  Administrative units and names were downloaded in full. For hydrography (144,269,257 bytes), roads and
  other transport (551,353,703) and buildings (637,191,871), the checks covered the first 131,072 and last 262,144
  bytes per archive. `gpkg_ogr_contents` reports 95,583 `Watercourse`, 5,688 `StandingWater`,
  961 `DamOrWeir`, 1,326 `Embankment`, 828,191 `RoadLink` and 3,637,041 `Building` rows.
  These are file metadata counts. Individual rows, network continuity and flood performance are
  **not checked**. A weir must not silently become a dam or an embankment a certified flood defence.
- **Land use (opened).** The [paying agency's LPIS overview](https://www.apa.sk/o-nas/zverejnovane-udaje/prehlad-podpora-podla-dielov-podnych-blokov-lpis) describes agricultural blocks.
  The EU record [Diely pôdnych blokov registra LPIS 2025](https://data.europa.eu/api/hub/search/datasets/https-data-gov-sk-set-data-gmd-6266ba19-b5aa-4f09-b736-89883012e10f) marks all four distributions
  CC BY-ND 4.0. [One WFS feature](https://gis.geocloud.gov.sk/geoserver/ppa/wfs?SERVICE=WFS&REQUEST=GetFeature&VERSION=2.0.0&TYPENAMES=ppa%3Alpis_2025_dpb&COUNT=1) returned anonymously. Exclude it from the proposed
  reclassified crop layer. [LPIS diely pôdnych blokov 2026 gml](https://data.slovensko.sk/datasety/a9d0ab8a-cd0f-4481-b811-fd15976c74ae) was **search only**,
  with a JavaScript shell on direct access. Do not infer the 2026 terms from 2025.
- **Names (opened).** The 12,837,043-byte GeoPackage ZIP yielded 128,008 `NamedPlace` rows, all tagged
  `SLK`. Filter by type, since only 5,523 are `populatedPlace`. Exact text matches found `Komárno`
  and `Dunajská Streda` as `obec`, but neither Hungarian counterpart. OSM place nodes `26037382` and
  `26037592` respectively supply `Komárom` and `Dunaszerdahely` in `name:hu`. Both names also occur
  on relations. Test for double representation before reporting distinct towns.

### Help points and other OSM checks

The [Geofabrik listing](https://download.geofabrik.de/europe/slovakia.html) (**opened**) led to the [27 December PBF](https://download.geofabrik.de/europe/slovakia/slovakia-261227.osm.pbf),
350,791,071 bytes, data through 21:21:36 UTC. These are raw tagged **objects** across the whole extract
before clipping or merging nodes, ways and relations. They include border spill. They cannot establish
the number of unique facilities or completeness.

| Tags counted | Objects | How to use the result |
|---|---:|---|
| `emergency=defibrillator` | 675 nodes | 506 carry an `access` tag. A value can restrict access. |
| `amenity=shelter` | 7,955 | 2,306 also say `shelter_type=public_transport`. Keep the existing shelter filter. |
| `waterway=dam` / `waterway=weir` / `man_made=dyke` | 544 / 1,263 / 286 | Retain separate classes. |
| `landuse=orchard` / `landuse=vineyard` | 1,535 / 3,634 | Require valid areas. There is one orchard node. |

`tools/build_places_region.py` already distinguishes hospitals, clinics, pharmacies, ambulance stations,
police and fire stations. `drinking_water=no` moves a tap to `water_point`. Its `poi_class` does not handle
`emergency=defibrillator`. The Slovak emergency medical service's
[Podmienky registrácie automatických externých defibrilátorov](https://155.sk/wp-content/uploads/2026/02/Podmienky-registracie-AED.pdf) (§6, **opened**)
limits public display to devices with owner consent. No open licence for bulk reuse was verified.
Treat this register as **not usable as found**. Leave AED import for a review of permissions, access,
opening hours and staleness. A saved pin cannot confirm a device is available.

## How addresses are written

[Slovenská pošta](https://www.posta.sk/podpora/ako-spravne-napisat-adresu) and the UPU's [Slovakia](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/svkEn.pdf) sheet (**opened**) put the recipient
first, then street and number, then the five-digit *poštové smerovacie číslo* (PSČ) and delivery office.
For print, leave one space inside the PSČ and two before the office, as in `058 06  POPRAD`. Accept `05806`
for lookup and keep leading zeroes. A locality without streets can use locality plus building number.
The delivery office can differ, as in the UPU example `Laštek 187` served by `962 12  DETVA`.

- **Numbers.** [Decree 31/2003, §§3–5](https://static.slov-lex.sk/static/SK/ZZ/2003/31/20220701.print.html) (**opened**) distinguishes a building's
  *súpisné číslo* from the street or main entrance's *orientačné číslo*. A dual number puts the building
  first, as in [Obchodná 528/48, 811 06 Bratislava](https://www.visitbratislava.com/eat-drink/schondorf-bio-cafe/) (**opened**). The second number
  identifies the entrance. Slovenská pošta accepts either number alone. A flat (*byt*) or floor
  (*poschodie*) is optional and separate. Preserve letter suffixes. The [Dojč municipality](https://www.dojc.sk/zivot-v-obci/ulicny-system/) (**opened**) gives `Dolinská ulica 125/19`
  and the shorter `Dolinská ulica 19`. Keep both numbers and qualify single-number matches by street and
  locality. Do not invent a flat coordinate.
- **Names.** Keep the original display text. For search, case-fold and decompose Unicode, then remove
  combining marks. `á ä č ď é í ĺ ľ ň ó ô ŕ š ť ú ý ž` becomes `a a c d e i l l n o o r s t u y z`.
  Index actual aliases separately. The [minority-language list](https://static.slov-lex.sk/pdf/prilohy/SK/ZZ/2023/35/20230301_5510248-2.pdf) and
  [Komárno's street list](https://komarno.sk/hu/varos/a-varosrol/) (**opened**) illustrate town pairs and
  `Dunajské nábrežie` / `Duna rakpart`. `Hlavná ul.` / `Fő u.` recurs in different parts of Komárno.
  Keep the locality part. Use these pages for spelling checks only, with licensed data for the index.

### What the register actually supplied

The Ministry's [Register adries | Ministerstvo vnútra Slovenskej republiky](https://pes.minv.sk/wps/wcm/connect/sk/site/top/uvod/06-register-adries) (**opened**) describes
a separate eID order service. The [open catalogue](https://rageo.minv.sk/opendata/katalog.json) (**opened** without login) has eight
regional sets, 79 district sets and 2,927 municipal sets. All eight regional JSON-LD records mark the data
daily, modified 28 December 2026, `noLimitations` and CC BY 4.0 for author, original database and special
database rights. See [Adresy v kraji Bratislavský](https://rageo.minv.sk/opendata/dataset/metadata/address_by_nuts3_SK010.json) and its
[GeoJSON](https://rageo.minv.sk/opendata/dataset/address_by_nuts3_SK010.geojson). All eight initial file probes timed out. Bratislava also returned 504. Anonymous retries
returned readable prefixes for `SK010` and `SK022` (Trenčín). The other six files and the completeness
of any regional file are **not checked**.

The complete [Adresy v obci Hraň](https://rageo.minv.sk/opendata/dataset/metadata/address_by_lau2_SK042B528366.json) [file](https://rageo.minv.sk/opendata/dataset/address_by_lau2_SK042B528366.geojson) (**opened**,
349,159 bytes) was available anonymously. All 454 CRS84 points have distinct identifiers. Twelve lack both `streetname` and
`orientationnumber`. Record `30500074` gives `Letná ulica,313/2,Hraň,07603` with separate
`propertyregistrationnumber` and `orientationnumber` fields. `Ulica 1.mája,124/47A` tests a number
inside the street and a letter on the entrance. Store `identifier` as text. Use `nuts3_id` for assignment.
One municipality cannot establish national coverage or missing-field rates.

The older [Vchody - inicializačné a zmenové dáta](https://data.gov.sk/set/fe50b4f5726c9124061aa40af9022874) landing page returned only a JavaScript shell (**not checked**).
The national catalogue's SPARQL metadata and both anonymous HTTP 200 responses were **opened**.
The first 8 KiB of the [CSV through February 2024](https://data.slovensko.sk/download?id=4afa9dd4-cbe6-4898-a1d0-196168833b1d) show version and validity fields,
street and registration references, postcode and sometimes missing coordinates. The [21 May 2024 file](https://data.slovensko.sk/download?id=11c502e2-5158-46c5-aa16-839ada16ea0e)
is labelled CSV but begins with a ZIP containing `DI_BBP_08_Vchod_20240521.xml`. The sample includes
expired versions. Both distributions carry CC0. Use them for schema tests only. A complete historical
reconstruction and joins to streets and buildings are **not checked**.

### What the code does today

I called [address_search.py](../engine/address_search.py) at `7abe0b4` with these inputs.

| Input | Result |
|---|---|
| `Obchodná 528/48, 811 06 Bratislava` | `_parts_de` makes `06` the house number and `obchodn 528 48 811` the street. The postcode is empty. |
| `Obchodná 528/48` | The same parser keeps `48` as the number but moves `528` into the street. |
| `811 06 Bratislava` | `is_address_query` is true. `_parts` reads house `811` with no postcode. |
| `Komárno` and `Dunajská Streda` | `normalize` produces `kom rno` and `dunajsk streda`. |

`find_addresses` dispatches only `us` and `de-1` indexes. The first assumes number-first order and
the second gives `ä` a German `ae` expansion. [build_addresses.py](../tools/build_addresses.py)
defaults to US rows, requires a street, takes the first five postcode characters (`811 0`) and cuts
the region to two letters. The place builder's `local_name` also skips `name:hu` and `name:sk`.

A later `sk-1` scheme should parse the PSČ, slash, letter and unit before normalising text. Keep numbers
inside street names. Index a verified short form alongside the full number, preserve streetless records
and rank exact locality matches first. Test accented, folded and Hungarian queries separately, including
the two sides of the border where a place name may be ambiguous.

## Licences and attribution summary

The following sources and terms were **opened**. Keep the notices offline, with source URLs from the JSON.
The short author names below are as supplied. The longer credit sentences are proposed pack wording.
Use only credits for material actually included and describe the changes actually made.

- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Keep supplied copyright, licence and disclaimer notices,
  identify the author, link the material and licence, and mark modifications and prior changes.
  The [Slovak deed](https://creativecommons.org/licenses/by/4.0/deed.sk) is the one linked by the INSPIRE table. Each of the five ZIPs has the
  same `_license_terms.pdf`, which names `GKÚ Bratislava` and `CC-BY 4.0`. The 25 m terrain table also
  names `GKÚ Bratislava`. The [LiDAR terms](https://www.skgeodesy.sk/files/geoportal/zbgis/licencie/licencne_podmienky_produkty_lls.pdf) instead specify `ÚGKK SR`.
  The Ministry's regional records give no fixed longer sentence. Pair each credit with
  [the licence](https://creativecommons.org/licenses/by/4.0/) and its dataset link.
  - “GKÚ Bratislava, INSPIRE – Administratívne jednotky. CC BY 4.0. Extents calculated and padded by Lastbook.”
  - “GKÚ Bratislava, DMR 3.5. CC BY 4.0. Reprojected and resampled by Lastbook.”
  - “ÚGKK SR, DMR 5.0. CC BY 4.0. Reprojected and resampled by Lastbook.”
  - “Ministerstvo vnútra Slovenskej republiky, Register adries. CC BY 4.0. Filtered and indexed by Lastbook.”
- **[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), no share-alike or mandatory attribution.** This applies to the two historical
  entrance files. Keep the date and Ministry name for provenance.
- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derivative databases.** Use “© OpenStreetMap contributors.
  Data available under the Open Database License 1.0 (https://opendatacommons.org/licenses/odbl/1-0/).”
  Follow the [OSM credit guidance](https://www.openstreetmap.org/copyright/en) and [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Keep the
  notices and licence URI in the database and documentation. Offer recipients a machine-readable derivative
  database or the changes needed to reconstruct it. Keep independent CC BY layers separate for review.
  The [geoBoundaries comparison](https://www.geoboundaries.org/api/current/gbOpen/SVK/ADM1/) also uses ODbL. If reused, additionally credit
  [geoBoundaries](https://www.geoboundaries.org/) in the product. [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/)
  is public domain. Neither comparison file is a pilot input.
- **Excluded.** [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/legalcode.en) has no share-alike clause but does not permit sharing
  adapted material. Treat LPIS 2025 as **not usable as found** for reclassification. The 2026 LPIS listing
  and the national AED register are **not usable as found** because no applicable open grant was verified.

## Suggested first pilot build

Start with **nationwide `SK` places and help points**, built locally. The first builder PR could pin the
Geofabrik snapshot (`9b408f65…9febb623`), the administrative ZIP (`5af228ff…080241c6`) and the extracted
GeoPackage in a receipt with full SHA-256 values from the JSON. Archive a verified input at build time or
fail clearly if a dated URL disappears or the bytes change. Use the existing regional builder with the
country box above and add indexing of `name:sk` and `name:hu` aliases alongside the primary name.

The two downloads total about 398 MB. For the unmodified run, `places.sqlite` used 19,390,464 bytes and
the POI-only `national.sqlite` used 1,986,560 bytes. Budget roughly **20–25 MiB** for this subset with alias
indexing, then measure it. The complete map size is **not checked**.

As acceptance tests, verify stable stored counts on rerun and inspect the actual town behind each FTS hit.
In the baseline, `Komárom` matched `Pod Komárom`, a locality, and `Dunaszerdahely` returned nothing.
Require the intended Slovak towns under both spellings. Check the baseline classes too, including
125 hospital rows, 1,705 pharmacies and 34 ambulance stations. None establishes current service availability.

Leave addresses and parser changes, roads, terrain, water resources, buildings, crops, AEDs, app changes
and publication out of that PR. The scratch `national.sqlite` lacks the road features of a detailed map.
The country coverage checks in `packaging/state_maps.py` also require real terrain, water, building and crop
detail. Keep `eu-sk` out of the publication list until those checks and offline credits are in place.
