# Detailed maps for Hungary (Magyarország)

This proposal for discussion recommends **one offline map for Hungary**. It follows [REGIONS.md](REGIONS.md)
and [REGIONS-AE.md](REGIONS-AE.md) in answering the questions in [MAPS.md](MAPS.md). The choice is still open.
No code reads [regions-hu-proposed.json](regions-hu-proposed.json). Nothing here ships or changes a build.

## How things were checked

On **28 December 2026** AI assistants read the publishers’ pages and made anonymous requests without API keys.
**opened** means the named page, response or file was read. A range check covers only the indicated bytes.
**search only** means the result was visible but the page could not be read. **not checked** identifies a
missing test or inaccessible source. The JSON gives source titles, links, licences and the full hashes.
Counts come from downloads and a local run of the existing place finder. No app or full pack was tested.
For the GISCO comparison, © EuroGeographics for the administrative boundaries.

- **One map avoids repeating the capital.** Pest surrounds Budapest. Even eight statistical maps would
  put the entire padded Budapest box in the Pest download a second time.
- **The country already has a packaging ID.** `HU` identifies Hungary here. The packager calls it `eu-hu`.
  Five Hungarian subdivision suffixes already mean US states.
- **Lechner offers useful national files.** Its INSPIRE releases cover boundaries, names, water and 25 m terrain.
  The open building sample covers just one municipality.
- **The postcode can come first or last.** The current reader can mistake either position for a house number.
  A lower bound of `1011` would exclude streets that Magyar Posta lists under `1007`.

## What a region is

Hungary has 19 counties and the capital, Budapest (23 districts). The
[KSH county atlas](https://www.ksh.hu/teruletiatlasz_megyek) records two changes of terminology.
On 1 January 2023 *megye* became *vármegye*. On 1 October 2026 *megye* became official again.
Keep both spellings when matching releases. The 2025 boundary file even labels the capital
`Budapest Vármegye`. Use its geometry and display Budapest as the capital.

**Forrás: KSH** ([public tables](https://www.ksh.hu/copyright), opened). At 1 January 2026 KSH counted
[3,155 settlements](https://www.ksh.hu/stadat_files/fol/hu/fol0007.html). The
[territorial classification](https://www.ksh.hu/osztalyozasok_teruleti_szamjel) workbook has 25 cities with
county rights (*megyei jogú város*) in addition to Budapest. Leave each in its county. The
[eight NUTS 2 planning regions](https://www.ksh.hu/teruletiatlasz_regiok) consist of Budapest and Pest
separately since 2018 and six groups of three counties (all opened). Their membership and boxes are in `grouped`.

### Codes

The [ISO newsletter](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-2_2010-06-30.pdf)
(pp. 34–35) and [ISO 3166-2:HU listing](https://en.wikipedia.org/wiki/ISO_3166-2:HU) were **opened** through a web
reader after direct 403 responses. The [pycountry table](https://raw.githubusercontent.com/pycountry/pycountry/main/src/pycountry/databases/iso3166-2.json)
was **opened** directly. The [current ISO entry](https://www.iso.org/obp/ui/#iso:code:3166:HU) was **not checked**
(403 challenge). The lists agree on 43 codes, including 23 city codes. The older newsletter calls `HU-CS`
Csongrád, now Csongrád-Csanád. Baja and Esztergom are in KSH’s 25 but absent from those 23. No codes were
inferred for them. The JSON records all 23, including `HU-VM` for the city of Veszprém and `HU-VE` for its county.

Compared `HU` and all 43 suffixes with both `STATE_CODES` in [address_search.py](../engine/address_search.py)
and `NAMES` in [state_maps.py](../packaging/state_maps.py) at `a6f85ba`. Both have the same 52 keys.
`HU` is free. These are **all five collisions**. Keep the prefix if the map is split.

| Hungarian subdivision | Bare code | Existing use |
|---|---|---|
| `HU-VA` Vas (county) | `VA` | Virginia |
| `HU-DE` Debrecen | `DE` | Delaware |
| `HU-MI` Miskolc | `MI` | Michigan |
| `HU-NY` Nyíregyháza | `NY` | New York |
| `HU-SD` Szeged | `SD` | South Dakota |

[build_packs.py](../packaging/build_packs.py) sends two uppercase letters down the US state path.
Keep [`eu-hu`](../packaging/europe-countries.json) for a future country pack. The
[publication list](../packaging/country-publication.json) is empty. A future `addresses/HU.sqlite` fits
the two-letter checks in `engine/setup/manifest.py` and `engine/setup/install.py`. `addresses/HU-PE.sqlite` would fail them.

### Boxes

**opened** [Administrative Units 2025](https://inspire.lechnerkozpont.hu/inspire/atom/DS_AdministrativeUnits2025.xml)
and the [GeoJSON ZIP](https://inspire.lechnerkozpont.hu/inspire/atom/data/AdministrativeUnits2025.geojson.zip).
The archive measured 8,025,146 bytes (SHA-256 `411a2cab…06f21d82`). Its single file
`AU.AdministrativeUnits.2025.geojson` measured 30,276,644 bytes (SHA-256 `a4ce979c…530c8086`).
Use the measured lengths. The Atom link gives 106,549 bytes even for the ZIP. The catalogue says 15 m in
the abstract and 25 m in the access text. Use this generalised edition for extents only.

Based on geospatial data provided by Lechner Knowledge Center, modified by Lastbook (hello@lastbook.org).
Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The changes were reprojection,
selection, envelope calculation and padding.

- Select `gml_id = HU.AU.CY.County` (20 of 3,581 features), match `namn` to the county or capital
  name and transform **every vertex** from HD72/EOV (EPSG:23700) to WGS 84 (EPSG:4326). Used pyproj 3.8.0,
  PROJ 9.8.1, `always_xy=True`, HD72 to WGS 84 (4). The national feature `HU.AU.BR.1` equals their union.
- Take coordinate minima and maxima. Apply the `map_sets.state` margin of 0.15° on each side, then
  round west and south down, east and north up to 0.01°. This last step is for the proposal. The packager
  adds the margin without rounding. Raw values below display six decimals. The JSON keeps full precision.

| Code | Name | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---:|---|---|
| `HU` | Hungary | 1 | 16.113861, 45.737112, 22.896503, 48.585241 | 15.96, 45.58, 23.05, 48.74 |
| `HU-BA` | Baranya | 1 | 17.624762, 45.737112, 18.868299, 46.417259 | 17.47, 45.58, 19.02, 46.57 |
| `HU-BE` | Békés | 1 | 20.407569, 46.242726, 21.688956, 47.232290 | 20.25, 46.09, 21.84, 47.39 |
| `HU-BK` | Bács-Kiskun | 1 | 18.732790, 45.904782, 20.159957, 47.134127 | 18.58, 45.75, 20.31, 47.29 |
| `HU-BU` | Budapest | 1 | 18.926093, 47.349436, 19.334497, 47.613034 | 18.77, 47.19, 19.49, 47.77 |
| `HU-BZ` | Borsod-Abaúj-Zemplén | 1 | 20.051886, 47.642675, 22.129214, 48.585241 | 19.90, 47.49, 22.28, 48.74 |
| `HU-CS` | Csongrád-Csanád | 1 | 19.638173, 46.115793, 20.775583, 46.812023 | 19.48, 45.96, 20.93, 46.97 |
| `HU-FE` | Fejér | 1 | 18.033714, 46.687216, 18.967480, 47.577066 | 17.88, 46.53, 19.12, 47.73 |
| `HU-GS` | Győr-Moson-Sopron | 1 | 16.421545, 47.272233, 17.936475, 48.022459 | 16.27, 47.12, 18.09, 48.18 |
| `HU-HB` | Hajdú-Bihar | 1 | 20.823204, 46.941229, 22.129720, 47.964868 | 20.67, 46.79, 22.28, 48.12 |
| `HU-HE` | Heves | 1 | 19.570936, 47.420465, 20.771697, 48.153849 | 19.42, 47.27, 20.93, 48.31 |
| `HU-JN` | Jász-Nagykun-Szolnok | 1 | 19.651041, 46.754482, 21.030260, 47.682589 | 19.50, 46.60, 21.19, 47.84 |
| `HU-KE` | Komárom-Esztergom | 1 | 17.870235, 47.332977, 18.941475, 47.822752 | 17.72, 47.18, 19.10, 47.98 |
| `HU-NO` | Nógrád | 1 | 18.927904, 47.687783, 20.093061, 48.250078 | 18.77, 47.53, 20.25, 48.41 |
| `HU-PE` | Pest | 1 | 18.688433, 46.944133, 20.112709, 48.058681 | 18.53, 46.79, 20.27, 48.21 |
| `HU-SO` | Somogy | 1 | 16.875265, 45.848030, 18.212838, 46.997303 | 16.72, 45.69, 18.37, 47.15 |
| `HU-SZ` | Szabolcs-Szatmár-Bereg | 1 | 21.078974, 47.591685, 22.896503, 48.425703 | 20.92, 47.44, 23.05, 48.58 |
| `HU-TO` | Tolna | 1 | 18.001370, 46.108207, 19.006246, 46.860111 | 17.85, 45.95, 19.16, 47.02 |
| `HU-VA` | Vas | 1 | 16.113861, 46.714220, 17.295410, 47.460563 | 15.96, 46.56, 17.45, 47.62 |
| `HU-VE` | Veszprém | 1 | 17.072983, 46.747788, 18.261663, 47.485836 | 16.92, 46.59, 18.42, 47.64 |
| `HU-ZA` | Zala | 1 | 16.361849, 46.291016, 17.419069, 47.048710 | 16.21, 46.14, 17.57, 47.20 |

Pest has the only interior ring. It exactly matches Budapest. The country outline has one polygon without
holes. There is no detached national territory, overseas unit or foreign enclave in this file. The rectangular
cut includes land in neighbouring countries. To assign a point to a county, test the polygon including its holes.

**Cross-checks (opened).** The 20 Hungarian features in [Eurostat GISCO NUTS 2024](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/territorial-units-statistics)
(level 3, 1:1 million) agree to within 0.001° on every national edge. © EuroGeographics for the administrative boundaries.
The [geoBoundaries metadata](https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/HUN/ADM1/geoBoundaries-HUN-ADM1-metaData.json)
says 20 units. Its [full GeoJSON](https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/HUN/ADM1/geoBoundaries-HUN-ADM1.geojson)
(`15c40159…6763b13d`) and the copy in the ZIP both have 19, with no `HU-BU`. Its southern extent lies
0.0262° north of Lechner’s. Neither comparison supplies the proposed boxes.

The [Geofabrik clipping polygon](https://download.geofabrik.de/europe/hungary/hungary.geojson) spans
16.10845, 45.73207, 22.90649, 48.58921, close to the stored `eu-hu` box of 16.1085, 45.7321, 22.9065, 48.5892.
Keep that extract envelope distinct from the administrative one. Padding cannot add the missing streets
across a border if the input stops there.

### How much would the maps repeat?

Of 190 pairs of padded county-level boxes, 68 intersect. Of 28 NUTS 2 pairs, 18 intersect.
`HU-PE` contains the whole padded `HU-BU` rectangle. `HU12` likewise contains `HU11`.

The [regional place finder](../tools/build_places_region.py) produced points for a direct comparison.
For each option, count every stored row once in each padded box containing its coordinates, including edges.
The columns give the sum over all downloads and the number of source rows appearing in at least two.

| Option | Place rows | Places repeated | Help-point rows | Help points repeated |
|---|---:|---:|---:|---:|
| One country | 20,355 | 0 | 43,667 | 0 |
| Eight NUTS 2 regions | 45,169 | 16,028 | 106,022 | 35,528 |
| Capital and 19 counties | 55,233 | 18,920 | 122,896 | 40,142 |

One **HU** download keeps all these rows in about 7.6 MiB. This measures the place finder and help points
only. A split might help someone installing one small area if buildings or terrain make the full pack large.
In that case, assign rows by polygon or a source identifier before adding selected streets at the edge.

The country box holds all the rows, but **734 places and 131 help points fall outside the national polygon**
(point intersection test). This can include border spill, different boundary vintages and representative
points for areas. It does not show that those records are wrong.

## Sources, layer by layer

**OSM** below means © OpenStreetMap contributors via the public [Geofabrik Hungary download](https://download.geofabrik.de/europe/hungary.html).
The [dated PBF](https://download.geofabrik.de/europe/hungary/hungary-261227.osm.pbf) was read in full without
login, with data through `2026-12-27T21:21:36Z`. The MD5 matched the [published checksum](https://download.geofabrik.de/europe/hungary/hungary-261227.osm.pbf.md5).
Tag counts cover nodes, ways and relations in that extract, including any border spill. They count objects.
Multiple objects can describe one site. There was no field check.

| Layer | US source today | Proposed for Hungary and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | Lechner [DEM25](https://inspire.lechnerkozpont.hu/inspire/atom/DS_DEM25.xml), 25 m terrain grid | CC BY 4.0 | opened, first 64 KiB of both public ZIPs |
| Water (`water.sqlite`) | USGS NHD | Lechner [NGMHu Hydrography](https://inspire.lechnerkozpont.hu/inspire/atom/DLS_Hydrog.xml), lakes, watercourse lines and polygons | CC BY 4.0 | opened, all three ZIPs, anonymous |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, weirs and dykes, partial | ODbL 1.0 | opened, public PBF, no comprehensive inventory verified |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM orchards and vineyards, [ESA WorldCover](https://esa-worldcover.org/en/data-access) consortium for land cover | ODbL 1.0 / CC BY 4.0 | opened, PBF and public S3 listing plus one TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM footprints and heights where present | ODbL 1.0 | opened, public PBF, coverage not checked |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM names, Lechner [Geographical Names of Hungary (2026)](https://inspire.lechnerkozpont.hu/inspire/atom/DS_GeographicalNames2026.xml), KSH gazetteer | ODbL 1.0 / CC BY 4.0 | opened, PBF, ZIP and XLSX, anonymous |
| Roads and base map | OSM | OSM roads, paths and land shapes | ODbL 1.0 | opened, public PBF, rendering not checked |
| Addresses (`addresses/HU.sqlite`) | Overture Maps addresses | OSM `addr:*` on nodes and buildings, partial | ODbL 1.0 | opened, public PBF, tags counted only |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities and selected emergency tags | ODbL 1.0 | opened, public PBF and scratch tables |

### Which national downloads work?

- **Terrain.** Lechner’s anonymous ZIPs returned HTTP 206. The first TIFF header gives 960 × 640 samples
  at 25 m. The [GeoTIFF archive](https://inspire.lechnerkozpont.hu/inspire/atom/data/ddm/out_25m.zip)
  reports 372,436,382 bytes. The [XYZ alternative](https://inspire.lechnerkozpont.hu/inspire/atom/data/ddm/out_xyz.zip)
  reports 841,089,313. Full mosaics **not checked**. The commercial 5 m source has separate terms.
  [Copernicus GLO-30 Public](https://registry.opendata.aws/copernicus-dem/) is a fallback surface model
  that includes trees and roofs. Its public index lists all 36 one-degree tiles for the padded box.
  One 4 KiB TIFF header **opened** anonymously.
- **Water.** The three [Lechner](https://lechnerkozpont.hu/node/1979) Shapefile archives passed ZIP integrity
  checks. The DBF headers give 31,992 lake polygons, 185,125 watercourse line records and 12,289 watercourse
  polygon records. Keep all three sets, transform from EPSG:23700 and keep line and area representations
  distinct. OSM has 574 `waterway=dam`, 361 `waterway=weir` and 512 `man_made=dyke` objects.
  A dyke can span many segments. None of these counts establishes flood protection.
- **OVF.** The [VGT3 plan](https://vizeink.hu/vizgyujto-gazdalkodasi-terv-2019-2021/vgt3-elfogadott/)
  yielded anonymous water-body ZIPs (186 standing-water and 921 watercourse records), a hydromorphology
  workbook and [map 3-9](https://vizeink.hu/wp-content/uploads/2022/10/VGT3/terkepmellekletek/orsz_0309.pdf)
  showing dams and defences. A map legend gives no reusable inventory. The [catalogue API](https://opendata.gov.hu/publicdata_api)
  describes flood-risk mapping under `15796019-000005` as available on request. The Hydroinfo API needs
  a personal token. These OVF data are **not usable as found** for open redistribution. See the terms below.
- **Land.** OSM has 5,052 `landuse=orchard` and 5,369 `landuse=vineyard` objects. No berry classification was
  verified. WorldCover 2021 v200 has 11 classes at 10 m. Its generic cropland class cannot supply the
  US crop kinds. VITO’s public S3 listing covers the box with six tiles (516,338,017 bytes). One 4 KiB
  header **opened** without the viewer login. Full files **not checked**.
- **Buildings and addresses.** The [Mesterszállás sample](https://inspire.lechnerkozpont.hu/inspire/atom/DS_Buildings.xml)
  has 921 DBF records under CC BY 4.0. That grant stops at the pilot boundary. The separately priced
  [national footprints](https://data.lechnerkozpont.hu/adatkor/ingatlan-nyilvantartasi-terkepi-adatbazis-epuletek)
  and [EHA address points](https://lechnerkozpont.hu/oldal/eleresi-hely-adatbazis-eha) are **not usable as found**.
  The [central register description](https://lechnerkozpont.hu/oldal/cimregiszter) supplied no verified open
  bulk file and is **not usable as found**. Of 795,042 OSM objects with `addr:housenumber`, 787,532 also have `addr:street` and 786,887 have
  both plus `addr:city` and `addr:postcode`. Presence alone says nothing about validity or national coverage.
- **Names.** Lechner’s [2026 ZIP](https://inspire.lechnerkozpont.hu/inspire/atom/data/GeographicalNames.2026.geojson.zip)
  has 90,463 points, including fields and landforms. Only 22,088 have `type` exactly `Populated Place`.
  Keep this release distinct from the priced FNT1 product. The [KSH workbook](https://www.ksh.hu/docs/helysegnevtar/hnt_letoltes_2026.xlsx)
  has localities, codes and postal notes but no point coordinates. Forrás: KSH.

**Portal checks.** The sources above were **opened**. [INSPIRE Magyarország](https://inspire.gov.hu/) and
Lechner’s individual catalogue records and Atom feeds worked even where directory listings returned 403
(**search only** for those listings). [E-építés](https://www.e-epites.hu/) is an information portal.
[Nemzeti Közadatportál](https://opendata.gov.hu/) and its anonymous [CKAN query](https://opendata.gov.hu/api/3/action/package_search?q=Lechner&rows=8)
returned contracts and name samples for Lechner. A query for `címregiszter` had no matches. Neither search is exhaustive.
Apply terms to individual distributions. [Közadat](https://kozadat.hu/) returned a JavaScript shell.
**Not checked** were its search results, [geoportal.gov.hu](https://geoportal.gov.hu/) (DNS failure) and
[data.gov.hu](https://data.gov.hu/) (timeout).

### Emergency and help points

The [Hungarian police](https://www.police.hu/hu/112) confirm **112** for emergencies (**opened**).
OSM has 346 `amenity=hospital`, 2,305 pharmacies, 640 police, 372 fire stations and 183 ambulance stations.
A hospital pin says nothing about emergency department hours. The regional reader keeps ambulance stations
separate and treats `drinking_water=no` as `water_point`. Of 4,371 shelters, 1,670 explicitly say
`shelter_type=public_transport`. The regional reader excludes those.

Of 345 `emergency=defibrillator` objects, 43 carry `access` and 21 carry `opening_hours`. These groups may
overlap. The reader has no defibrillator class. A later AED layer should retain restrictions, location details
and the observation date, with unknown access left unknown. The ambulance service’s
[ÉletMentő locator](https://www.mentok.hu/mar-elerheto-az-eletmento-alkalmazas-legujabb-verzioja/) was
**search only** (timeouts). No licensed bulk export verified. **Not usable as found**.

## How addresses are written

- **One line.** The [KSH contact page](https://www.ksh.hu/elerhetoseg) (**opened**) gives
  `1024 Budapest, Keleti Károly utca 5–7.` and a second building at `18/b.`. Search should accept
  postcode + locality, street name + type, then number. Keep ranges and slash letters intact.
  The suffixes `utca`, `út`, `tér`, `körút` and `sétány` distinguish streets.
- **On a letter.** [Magyar Posta](https://www.posta.hu/ugyfelszolgalat/helyes_cimzes)
  ([guide](https://www.posta.hu/static/internet/download/HU_Helyes_cimzes_2024_08.pdf), v4.0, May 2026,
  §1.2.2) puts the recipient first, followed by locality and optional district, street and number
  with any building, stair, floor and door, then postcode on its own line. The [UPU sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/hunEn.pdf)
  illustrates `BUDAPEST / VIRÁG TÉR 3. IV. 61 / 1037 / HUNGARY`. Keep floor IV and door 61 separate
  from house 3. A `Pf.` postal box supplies no street point. Both sources **opened**.
- **Postcodes.** Keep four digits as text. The UPU describes region, routing area, routing zone and
  destination. [Partner Extra](https://secure.posta.hu/partnerextra) and the [field guide](https://www.posta.hu/partnerextra_leiras)
  were **opened** along with three anonymous XML files. `StreetNames.xml` has 124,137 rows with 3,072
  distinct postcodes from `1007` (Budapest, Hajós Alfréd sétány) to `9985` (Felsőszölnök, Templom út).
  `1011` is valid too. The broader `ZipCodes.xml` contains `0750` and 341 of its 3,818 entries name
  multiple localities. `9982` covers Apátistvánfalva, Kétvölgy and Orfalu. Do not validate by numeric
  range or infer one town per code. These files are **not usable as found** for redistribution.
- **Names.** Preserve Unicode for display. Index both native spellings and secondary keys with
  `á é í ó ö ő ú ü ű` folded to `a e i o o o u u u`. In particular `Győr` should match `Gyor` and
  `Tűzoltó` should match `Tuzolto`. Treat alternative street and town names as language-tagged aliases.
  Lechner’s names file has 312 rows with a minority-language name, including Deszk / Деска.
  [KSH’s signed names](https://www.ksh.hu/apps/hntr.nemzetisegi?p_lang=HU) (**opened**, Forrás: KSH)
  include Aljmaš and Almasch for Bácsalmás. `local_name` in `tools/build_places_region.py` takes one
  alternative from a fixed list that omits German, Croatian, Slovak, Serbian and Romanian.

Calls to [engine/address_search.py](../engine/address_search.py) at `a6f85ba` gave these results.

| Query | Current reading |
|---|---|
| `1055 Budapest, Kossuth Lajos tér 1-3.` | `is_address_query` is true. US `_parts` takes `1055` as the house, leaves the postcode empty and splits the end into `t r 1 3`. |
| `Kossuth Lajos utca 12.` | German `_parts_de` finds number `12` and three street words. Only a `de-1` index is queried. |
| `Fő utca 12/A` | German parsing gives `12A` on `f utca`. The slash and `ő` disappear. |
| `Budapest, Virág tér 3. IV. 61, 1037` | German parsing takes `1037` for the house. Both postcode recognisers expect five digits. |
| `Győr`, `Tűzoltó utca` | Both normalisers produce `gy r` and `t zolt utca`. German also transliterates `ö` and `ü` to `oe` and `ue`. |

`find_addresses` searches only US (including legacy) and `de-1` indexes. The number-first fallback still
assumes a leading house. `tools/build_addresses.py` filters to US rows, keeps up to five postcode characters
and two state characters. A Hungarian rule needs the same normalisation in writer and reader, a four-digit
locality check before US parsing, and separate parsing of ranges and sub-units. Leave the existing rules intact.

## Licences and attribution

The following terms were **opened**. Keep the credits with the offline map and its data. Preserve separate
provenance for independently licensed layers.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike.** Show
  [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) on the map, name and link the
  licence with the data, retain notices and offer the publicly used derivative database under ODbL with
  machine-readable access to it or the complete changes (§§4.2–4.6). See the
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and
  [Geofabrik terms](https://www.geofabrik.de/en/data/download.html).
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Keep supplied
  notices, source and licence links, describe changes, retain previous change notices and imply no endorsement.
  - Lechner’s [administrative record](https://inspire.lechnerkozpont.hu/geonetwork/srv/eng/csw?service=CSW&request=GetRecordById&version=2.0.2&outputSchema=http://www.isotc211.org/2005/gmd&elementSetName=full&id=au2025_md_0feb6e36-9642-40ba-9c73-33e98d2cb42f) and geographical names record give
    “Data Source: © Lechner Knowledge Center. Licensed under CC BY 4.0.” For derived data use
    “Based on geospatial data provided by Lechner Knowledge Center, modified by [Name your company and contact]. Licensed under CC BY 4.0.”
    The boxes above use the project contact from README. Use the actual modifier for a later build.
    The [hydrography feed](https://inspire.lechnerkozpont.hu/inspire/atom/DS_Hydrog.xml) gives
    “Creative Commons Attribution 4.0 International (CC BY 4.0). Source: Lechner Knowledge Center Nonprofit Ltd.”
  - [KSH](https://www.ksh.hu/copyright) asks for visible “Forrás: KSH” or “www.ksh.hu” alongside public
    data, linked online. Custom extracts fall outside this recommendation.
  - [WorldCover 2021](https://doi.org/10.5281/zenodo.7254221) asks for
    “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), no share-alike.**
  For modified tiles use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  Also carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  Pass Article 6 obligations on, avoid endorsement and review Article 7 liability terms. The JSON includes the original-data notice.
- **Excluded.** [OVF’s terms of 17 December 2026](https://www.ovf.hu/kozerdeku/tajekoztatas-adatok-elerhetosegerol--es-felhasznalhatosagarol)
  restrict commercial onward supply of raw data. For unchanged data the credit is
  “az adatok az Országos Vízügyi Főigazgatóságtól, mint közfeladatot ellátó szervtől származnak”.
  Commercial derivatives require identifying independent processing and disclaiming OVF liability.
  No explicit share-alike found. [GISCO’s terms](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units)
  restrict commercial use and transfer. [geoBoundaries](https://www.geoboundaries.org/) requests credit.
  Its metadata says [CC0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en), but the original
  attribution trail is malformed and the file lacks the capital. Keep both comparisons out of the pack.

## Suggested first pilot build

Start with **Hungary (`HU`), places and help points only**. One small builder change could wrap the existing
[regional reader](../tools/build_places_region.py) with a pinned input, provenance and regression tests.
Use `hungary-261227.osm.pbf` (334,080,399 bytes, SHA-256 `958fc745…f0fcfe5e`) and the Lechner 2025
GeoJSON above for the box check. Keep the dated files and full hashes from the JSON. If the daily link
expires, require a new dated receipt. Use the public PBF as-is for a reproducible baseline.

The unmodified tool ran with pyosmium 4.4.0, `--region Hungary`, a new output directory and no bounding
filter. On this snapshot expect **about 7.6 MiB** of uncompressed SQLite output for these two files.

| File | Rows offered by reader | Rows stored | Bytes |
|---|---:|---:|---:|
| `places.sqlite` | 20,356 | 20,355 | 3,559,424 |
| `national.sqlite` (help points only) | 43,679 | 43,667 | 4,386,816 |

Both passed `PRAGMA integrity_check`. The unique indexes drop duplicates on `INSERT OR IGNORE`.
In `place_fts`, `Gyor` matched Győr and `Szeged` matched Szeged. Two Budapest city rows survive at
different coordinates. Include those searches in the pilot tests. Check that
a second run adds no rows, and review border matches before describing the output as Hungary-only.

Leave streets and rendered tiles, address indexing and search, AED support, other data imports, merging,
Setup and publication out of the first PR. The existing country coverage checks need detailed layers
beyond these two files. No complete pack size has been measured.
