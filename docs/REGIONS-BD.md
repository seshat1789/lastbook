# Detailed maps for Bangladesh (বাংলাদেশ)

This is a proposal for discussion, dated **28 December 2026**. It follows [MAPS.md](MAPS.md) and
[REGIONS.md](REGIONS.md). The recommendation is **one national map, `BD`**, with the eight divisions
available as smaller cuts if the heavier layers warrant them. No decision has been made. No code reads
[regions-bd-proposed.json](regions-bd-proposed.json). Nothing here ships or changes a build.

**How things were checked.** An AI assistant read public pages, licences and files on 28 December 2026
(UTC) without an account or API key. The local checks continued into 29 December at repository revision
`7abe0b4`. **Opened** means the named page, response or file was read. A range check covers only the
bytes stated. **Search only** means a result was visible but the page could not be read. **Not checked**
marks an unresolved question. There was no field survey or review by a Bengali speaker.

- **One download avoids repeated rows.** The national test produced 26,813 places and help points
  in 3.82 MiB. The eight padded boxes would store 44,512 rows between them.
- **The boundaries are usable.** The current HDX record names the Bangladesh Bureau of Statistics
  (BBS) as source and links to CC BY 3.0 IGO. The separate LGED map service has different terms.
- **A water feature says little about safety.** A canal, a dyke, a drinking-water point and a cyclone
  refuge answer different questions. No open, verified national protection or shelter inventory emerged
  from the services checked.
- **Two scripts need two checks.** Place search loses Bengali vowel signs. Address search also
  mishandles four-digit postcodes. A visible Bengali label can still be hard to find.

## What a region is

The national portal's [জেলাসমূহ &#124; বাংলাদেশ জাতীয় তথ্য বাতায়ন](https://bangladesh.gov.bd/views/district-list/) (opened)
groups 64 districts (*zila*, জেলা) into eight divisions (*bibhag*, বিভাগ). Each division shares its
name with a district, so keep the level and parent with the name. The downloaded OCHA file has eight
ADM1, 64 ADM2 and 507 ADM3 features. HDX describes that last set as 495 upazilas and 12 city corporations.
The portal's upazila counter reads 502. These levels and vintages need separate review before using ADM3.

### Codes

Use `BD` for the country, `BD-A` through `BD-H` for divisions and `BD-01` through `BD-64` for
districts. The [Debian iso-codes copy of ISO 3166-2](https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/iso_3166-2.json) (opened)
gives the codes and all 64 district parents. The [ISO browser](https://www.iso.org/obp/ui/#iso:code:3166:BD) returned 403, so the primary
register is **not checked**. The JSON pairs the portal's Bengali names with HDX spellings and keeps the
two differences from the ISO copy, Jhalokati/Jhalakathi and Chapainababganj/Chapai Nawabganj.
The numeric identifiers are easy to mix up. `BD-10` is Chattogram district in ISO, while `BD10`
is the source identifier for Barishal **division** in HDX. Join ADM2 to ADM1 on `adm1_pcode`.

- **Collision check.** Neither `STATE_CODES` in [engine/address_search.py](../engine/address_search.py#L27)
  nor `NAMES` in [packaging/state_maps.py](../packaging/state_maps.py#L38) contains `BD`. Both
  sets have the same 52 keys. `Lastbook-Map-BD.zip` and `addresses/BD.sqlite` would have no US clash.
- Setup accepts both `BD` and `BD-A` as map IDs. Only `BD` fits the two-capital address-index rule in
  [manifest.py](../engine/setup/manifest.py#L97) and the upgrade filename check in
  [install.py](../engine/setup/install.py#L472). The existing country packer uses `eu-<iso>` and a
  European country table. Neither proposed Bangladesh cut is configured.

### Boxes

The source is [Bangladesh - Subnational Administrative Boundaries &#124; Humanitarian Dataset &#124; HDX](https://data.humdata.org/dataset/cod-ab-bgd) (opened),
via its [package record](https://data.humdata.org/api/3/action/package_show?id=cod-ab-bgd) and [GeoJSON ZIP](https://data.humdata.org/dataset/401d3fae-4262-48c9-891f-461fd776d49b/resource/c7c505f3-2090-4bb8-9820-ba512bf63981/download/bgd_admin_boundaries.geojson.zip) (both opened).
HDX calls this COD-AB version 01, reviewed 1 June 2025. The features give `valid_from` 21 May 2023
and `updated` 18 December 2026. The 25,108,816-byte ZIP has SHA-256 `3eb857e4…f326c050`.
The uncompressed `bgd_admin1.geojson` is 3,564,525 bytes, SHA-256 `772e57bf…cf68ac43`.
The JSON gives both hashes in full and the hash of `bgd_admin2.geojson`.

Take the extrema of **every vertex** in CRS84, including small offshore parts. Count polygons, excluding
interior rings. The country row combines all eight features. The first box is shown to seven decimals
here and at file precision in the JSON. Subtract 0.15° on the west and south and add it on the east
and north, as in `map_sets.state`. Round the results **outwards** to 0.01° from the unrounded inputs,
following [REGIONS-AE.md](REGIONS-AE.md) and [REGIONS-NL.md](REGIONS-NL.md). The packer's
[state box](../packaging/build_packs.py#L1290) itself applies the margin without that rounding.

| Code | Division or country | বাংলা | Districts | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---|---:|---:|---|---|
| `BD` | Bangladesh | বাংলাদেশ | 64 | 398 | 88.0085890, 20.5852489, 92.6806645, 26.6342430 | 87.85, 20.43, 92.84, 26.79 |
| `BD-A` | Barishal | বরিশাল | 6 | 135 | 89.8573557, 21.7691861, 90.9995444, 23.0813651 | 89.70, 21.61, 91.15, 23.24 |
| `BD-B` | Chattogram | চট্টগ্রাম | 11 | 146 | 90.5272087, 20.5852489, 92.6806645, 24.2690126 | 90.37, 20.43, 92.84, 24.42 |
| `BD-C` | Dhaka | ঢাকা | 13 | 1 | 89.2964943, 22.8459631, 91.2566797, 24.7870189 | 89.14, 22.69, 91.41, 24.94 |
| `BD-D` | Khulna | খুলনা | 10 | 111 | 88.5560520, 21.6527022, 89.9672046, 24.2194766 | 88.40, 21.50, 90.12, 24.37 |
| `BD-E` | Rajshahi | রাজশাহী | 8 | 1 | 88.0085890, 23.8062729, 89.8262614, 25.2768412 | 87.85, 23.65, 89.98, 25.43 |
| `BD-F` | Rangpur | রংপুর | 8 | 2 | 88.0855130, 25.0360900, 89.8868910, 26.6342430 | 87.93, 24.88, 90.04, 26.79 |
| `BD-G` | Sylhet | সিলেট | 4 | 1 | 90.9290471, 23.9754070, 92.4980445, 25.2063549 | 90.77, 23.82, 92.65, 25.36 |
| `BD-H` | Mymensingh | ময়মনসিংহ | 4 | 1 | 89.6391107, 24.2476516, 91.2434126, 25.4352515 | 89.48, 24.09, 91.40, 25.59 |

**Cross-checks (opened).** The archive's ADM0 has identical extrema.
[Natural Earth 1:10m, ADM0_A3 = BGD](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson) gives
`88.021790, 20.738715, 92.642851, 26.623544`. Its southern limit is 0.153466° north of HDX's.
The largest Chattogram part alone stops at 20.746494° N. The southernmost part spans
92.312859–92.329597° E and reaches 20.585249° N. Retain the full island chain off the Teknaf coast.
The 2015 [geoBoundaries gbOpen ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/BGD/ADM1/) and [file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/BGD/ADM1/geoBoundaries-BGD-ADM1.geojson)
give a third envelope of `88.020780, 20.621472, 92.690857, 26.620988`. Its `shapeISO` agrees on
the codes, but it uses “Barisal”, “Chittagong” and “Rajshani”. Use BBS for this proposal.

**Border cases.** The [2015 exchange of letters](https://www.mea.gov.in/Uploads/PublicationDocs/25354_scan0006.pdf) (opened, pp. 1 and 4)
sets the transfer of the listed India–Bangladesh enclaves for midnight on 31 July 2015.
The [Indian Ministry of External Affairs FAQ](https://www.mea.gov.in/Uploads/PublicationDocs/25214_faq_final.pdf) (opened)
describes the separate Dahagram–Angarpota connection through the Tin Bigha corridor.
Rangpur has a second polygon at `88.918361, 26.274837, 88.984391, 26.335228`.
Keep it in tests. No current crossing rules were checked. Boxes include sea and parts of India and
Myanmar. They make no territorial or access determination. No separate overseas pack is proposed.

### What a rectangular cut costs

Seventeen of the 28 pairs of padded rectangles overlap. Dhaka's box cuts into six other divisions.
Even the Rangpur rectangle intersects Rajshahi and Mymensingh. We can measure the effect directly
on the rows a reader would download.

The input was [Download OpenStreetMap for Bangladesh &#124; Geofabrik Download Server](https://download.geofabrik.de/asia/bangladesh.html) (opened), specifically
[bangladesh-261228.osm.pbf](https://download.geofabrik.de/asia/bangladesh/bangladesh-261228.osm.pbf), 356,462,899 bytes, with data to
`2026-12-28T21:21:02Z`. Its SHA-256 is `d43d6903…8961bfd0` (in full under `osm_extract`).
The [dated checksum](https://download.geofabrik.de/asia/bangladesh/bangladesh-261228.osm.pbf.md5) matched. The first `latest` checksum response still
matched 27 December. Pin the dated bytes.

**Local measurement, 29 December UTC.** The unmodified `tools/build_places_region.py` ran on
the whole PBF as `BD` with pyosmium 4.4.0. Both databases passed `PRAGMA quick_check`. There
were 20,195 candidate help points before the unique key reduced them to 20,177 rows. A second
pass kept the same area assembly and skipped Python callbacks for objects without `place`,
`amenity`, `emergency`, `shop` or `tourism`. Both output files matched byte for byte.

For each stored coordinate, including the builder's representative point for an area, test intersection
with each ADM1 polygon and inclusion in each padded box. The two counts answer different questions.
The first assigns points geographically. The second simulates cutting eight downloads by box.

| Division | Places in polygon | Places in box | Help points in polygon | Help points in box |
|---|---:|---:|---:|---:|
| `BD-A` | 238 | 947 | 1,276 | 1,663 |
| `BD-B` | 2,306 | 3,348 | 5,388 | 11,401 |
| `BD-C` | 1,576 | 4,309 | 8,328 | 10,519 |
| `BD-D` | 485 | 930 | 1,520 | 2,768 |
| `BD-E` | 570 | 937 | 1,233 | 1,904 |
| `BD-F` | 643 | 826 | 1,070 | 1,373 |
| `BD-G` | 234 | 450 | 470 | 737 |
| `BD-H` | 441 | 957 | 681 | 1,443 |
| **Sum** | **6,493** | **12,704** | **19,966** | **31,808** |

All 6,636 places and 20,177 help points fell in at least one box. Of those, 4,446 places and
10,035 help points fell in two to four boxes. **The box cuts would add 17,699 repeated rows (66%).**
The polygon test found 143 places and 211 help points outside every division. No row fell in two
divisions. Check those 354 outliers before excluding them. Extract edges, different vintages and
centroids can all affect this comparison. The detached Rangpur polygon had two places and two help
points. The southernmost Chattogram polygon had two places and one help point.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). “PBF” below is the same public download for every OSM
row. The counts come from a scan of all nodes, ways and relations in that extract. One object can
contribute to several tags, and one river or facility can have many objects. Counts measure tagging.

| Layer | US source today | Bangladesh candidate and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), ESA / Airbus via Sinergise | WorldDEM-30 | opened, unsigned AWS list and one tile header |
| Water (`water.sqlite`) | USGS NHD | OSM contributors, rivers, canals and water areas | ODbL 1.0 | opened, PBF. 6,771 river and 18,971 canal tags |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM contributors, dam and defence features. BWDB polder inventory needs clearance | ODbL for OSM only | opened, PBF. BWDB GIS file and terms not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | ESA WorldCover consortium, 2021 v200 land cover at 10 m | CC BY 4.0 | opened, unsigned AWS listing and one tile header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | Microsoft Global ML Building Footprints or Overture Maps Foundation buildings | CDLA Permissive 2.0 direct, ODbL via Overture | opened, public CSV and one complete gzip, public Parquet header. Provenance caveat below |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM contributors for names. BBS via OCHA for administrative context | ODbL and CC BY 3.0 IGO, respectively | opened, PBF and public ZIP |
| Roads and base map (`national.sqlite`) | OSM | OSM contributors via Geofabrik Bangladesh | ODbL 1.0 | opened, complete PBF. Road and bridge continuity not checked |
| Addresses (`addresses/BD.sqlite`) | Overture addresses | OSM contributors, exploratory `addr:*` only | ODbL for OSM | opened, PBF and Overture source list. No BD register verified |
| Help points (`poi` in `national.sqlite`) | OSM | OSM contributors, clinics, water, fuel and other amenities | ODbL 1.0 | opened, PBF. Operational status not checked |

### Water and shelter in a flood or cyclone

The PBF has 120 `waterway=dam`, 48 `waterway=weir`, 71 `man_made=dyke` and 142
`man_made=embankment` objects. These counts say nothing about crest height, repairs or whether a
particular embankment protects against a surge. A polder outline describes an area. A dam, sluice
or dyke needs its own geometry and meaning. The current US dam display assumes NID storage
information. Do not assign that label to an embankment or imply that a static river line is a safe
crossing, drinking-water source or flood forecast.

- **BWDB (opened in part).** [Bangladesh Water Development Board &#124; Home](https://www.bwdb.gov.bd/) links to the [GIS portal](https://gis.bwdb.gov.bd/arcgis/home/).
  The [Hydroinformatics and Flood Forecasting Circle](https://hydrology.bwdb.gov.bd/),
  [Data Rate Chart](https://hydrology.bwdb.gov.bd/index.php?pagetitle=rate_of_data&subid=131&id=225) and [manual request](https://hydrology.bwdb.gov.bd/index.php?pagetitle=request&sub2=224&SUBID=131&id=318) opened.
  The request is restricted to registered users and observations have fees. No account was created.
  The [Flood Forecasting & Warning Centre, BWDB, Bangladesh](https://ffwc.gov.bd/) returned a JavaScript shell. Its feeds and licence are **not checked**.
- **Polders.** The [World Bank reproducibility record](https://reproducibility.worldbank.org/index.php/catalog/384/study-description) (opened) distinguishes the BWDB base
  shapefile from a restricted, enriched risk dataset. The linked [viewer](https://gis.bwdb.gov.bd/arcgis/apps/webappviewer/index.html?id=38d89295444d46578cbce6d534b0d17f) and
  [service directory](https://gis.bwdb.gov.bd/server/rest/services?f=pjson) timed out. An open redistribution licence and anonymous vector
  download are **not checked**. Both sources are **not usable as found**.
- **Help points.** The extract has 2,210 `amenity=hospital`, 934 clinics, 4,147 pharmacies, 657 police,
  202 fire stations, 978 drinking-water tags, 630 ferry terminals and 237 `emergency=assembly_point`
  objects. No `emergency=defibrillator` (AED) or `emergency=help_point` tag was found. This cannot tell
  a reader that an area has no AED. Neither tag, ferry terminals nor assembly points have a dedicated
  class in [the regional builder](../tools/build_places_region.py#L60).
- **Shelters.** Of 291 `amenity=shelter` objects, 242 lack a type and 13 are tagged for public transport.
  The builder keeps weather shelters, basic huts and named shelters without a type. It also handles
  some huts via tourism tags. None of those tests establishes a designated cyclone refuge. Keep flood
  and cyclone shelters out of any safety claim until a licensed list with coordinates, use and a date
  can be checked. The builder already downgrades `drinking_water=no` to `water_point` on a tagged tap.

### What the national portals permit

| Publisher and page | Checked | Consequence for offline copies |
|---|---|---|
| Survey of Bangladesh, [SOB Data Service - Login](https://data.sob.gov.bd/) and [Terms and conditions](https://data.sob.gov.bd/Terms_Con/TermsConditionsSOB_Data_Service.pdf) | opened | The portal sells GIS sheets and division and district maps after sign-up. The purchase terms prohibit reproduction and modification. **Not usable as found.** |
| Local Government Engineering Department, [Digital Map Download](https://oldweb.lged.gov.bd/ViewMap.aspx) and [Terms Of Use](https://oldweb.lged.gov.bd/TermsOfUse.aspx) | opened | The public selector describes JPEG/PDF exports. The terms permit unchanged printing. No permission verified to adapt and redistribute data. **Not usable as found.** |
| LGED [GIS portal](https://gis.lged.gov.bd/) and [guide](https://gis.lged.gov.bd/Content/UserGuide.pdf) | search only, connection timeouts | No verified anonymous bulk endpoint, key policy or licence. **Not usable as found.** |
| Bangladesh Open Data, [Terms of Use](https://data.gov.bd/terms-of-use), [FAQs](https://www.data.gov.bd/bn/faqs) and [GeoDASH &#124; Bangladesh Open Data](https://data.gov.bd/bn/dataset/geodash) | opened | The FAQ mentions an Open Government Licence generally and asks users to check each dataset. Site terms allow unchanged printing. This record says “License Not Specified”. Its [resource page](https://data.gov.bd/bn/dataset/geodash/resource/808b3ae3-d1f5-4f1e-ae3c-3a360400a9e3) links out to a host that failed DNS. **Not usable as found.** |

The HDX catalogue names BBS, with OCHA Field Information Services Section as contributor and OCHA
ROAP credited in the description. No LGED co-credit was found there. Do not transfer the HDX grant
to other government maps.

### Global alternatives

- **Terrain (opened).** The [AWS record](https://registry.opendata.aws/copernicus-dem/) describes its 2021 release as a surface
  model with some tiles unavailable globally. Its [tile list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) includes all 27
  one-degree cells intersecting the eight division geometries. An unsigned range request on
  [N23 E090](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N23_00_E090_00_DEM/Copernicus_DSM_COG_10_N23_00_E090_00_DEM.tif) returned 4,096 TIFF bytes, HTTP 206. The rest of the pixels
  are **not checked**. Trees and roofs can dominate the relief in the delta.
- **Land cover (opened).** [DATA &#124; WORLDCOVER](https://esa-worldcover.org/en/data-access), [2021 v200 data record](https://doi.org/10.5281/zenodo.7254221)
  and [AWS registry](https://registry.opendata.aws/esa-worldcover-vito/). The public [N21 E090 tile](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N21E090_Map.tif) returned a TIFF
  header (206). Cropland, tree cover and mangroves do not distinguish rice, orchards, vineyards
  or berries. A separate legend is needed. Full coverage is **not checked**.
- **Buildings (opened).** [Microsoft’s README](https://github.com/microsoft/GlobalMLBuildingFootprints) links the
  [12 November 2026 CSV](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv). It has 53 Bangladesh rows.
  [Quadkey 123133101](https://bfppub.z5.web.core.windows.net/2026-11-12/global-buildings.geojsonl/RegionName=Bangladesh/quadkey=123133101/part-00023-4b4e6876-7466-49a9-940f-834dab87ccde.c000.csv.gz) alone yielded 21,588 polygon features. The first
  height was null. No national count or height estimate follows from this sample.
  [Overture’s attribution page](https://docs.overturemaps.org/attribution/) lists Microsoft under ODbL, while the direct release
  links CDLA Permissive 2.0. Keep the two paths separate and resolve source credits before using either.
- **Overture (opened).** The [buildings](https://docs.overturemaps.org/guides/buildings/) and [addresses](https://docs.overturemaps.org/guides/addresses/) guides,
  [release index](https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/?list-type=2&delimiter=/&prefix=release/) and public S3 listings opened. One 4,096-byte Parquet prefix
  per theme returned `PAR1` for `2026-12-16.0`. These are global files. Bangladesh is absent
  from the published 41-country address guide and attribution list. Neither theme was scanned
  for Bangladesh rows. National coverage is **not checked**.

## How addresses are written

The Universal Postal Union's [Bangladesh sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/bgdEn.pdf) (September 2014, opened)
shows the recipient, sub-office/area/street or village, delivery post office, then the locality,
a dash and **four digits**. A *thana* can go on the line before the district and postcode. Add
the country for international mail. The sheet groups the first two digits with the main regional
office and the last two with a thana or secondary office. Its contact line gives `DHAKA – 1000`.
The [postal department’s Dhaka table](https://bdpost.portal.gov.bd/site/page/6aaeabe4-479b-4e5a-a671-e9e5b994bf9a) pairs Dhaka GPO with 1000
(**search only**, DNS failed). A postcode identifies a delivery area, not an entrance.

- **Rural.** The UPU example uses Genda village, Savar post office, Dhaka – 1340. Preserve the village,
  union where given, post office, upazila/thana and district even when there is no street number.
- **Urban.** Accept a flat or floor, house or holding, road, block or sector, area, thana and locality.
  A synthetic test might read `Flat 3B, House 12/A, Road 7, Block C, Sector 4`. Keep `12/A`, `12A`
  and `12` distinct until there is evidence for an alias. The [Smart RJSC manual](https://ebrs.rjsc.gov.bd/public/notices/1/attachment)
  (opened) separates district, upazila/thana, postcode and holding/village/street.
  A [parliamentary form](https://www.parliament.gov.bd/api/upload/84b22db8-bc46-455f-a1cd-bb7ba92eabfe.pdf) lists house, road/block/village and post office
  (**search only**). These are input examples, not mandatory fields on every letter.
- **Scripts.** Keep বাংলা in the original spelling, including vowel signs, virama and other marks.
  Store a Latin spelling alongside it. Match `ঢাকা` with `Dhaka`, `চট্টগ্রাম` with both
  `Chattogram` and the UPU's older `Chittagong`, and `বরিশাল` with `Barishal` and `Barisal`.
  Use NFC, a separate Latin search key for diacritics and explicit aliases. Fold `০১২৩৪৫৬৭৮৯`
  to `0123456789` for numeric lookup. Keep the display form and all four postcode digits.

The PBF has 23,471 objects tagged `addr:housenumber`. Of those, 22,116 also have `addr:street`,
218 have `addr:place` and 9,425 have `addr:postcode`. These groups can overlap. Of 89,484
objects with `addr:postcode`, 89,251 match exactly four decimal digits. A postcode on a feature
does not make it an address point. There are 10,000 objects with both `name:bn` and `name:en`.

### What the current code does

These are function and in-memory SQLite checks at `7abe0b4`, not searches of a BD address index.

| Input | Result |
|---|---|
| `House 12A Road 7`, `12/A Road 7`, `12A, Road 7` | All fail the number-first gate in `is_address_query()`. |
| `12A Road 7 Dhaka 1000` | `_parts()` keeps `12A` as the number and `rd 7 dhaka 1000` as words. The postcode field stays empty. |
| `১২ রোড ৭ ঢাকা ১০০০` | The first digit passes the Unicode number gate. ASCII filtering then leaves no street words. |
| `ঢাকা` and `Ḍhākā` | `normalize()` returns the empty string and `h k` respectively. |
| `1000 Dhaka` | Treated as house number 1000. The place fallback for German five-digit codes does not apply. |

[Address search](../engine/address_search.py#L220) discovers SQLite files but dispatches only the
US and German rules. [The US builder](../tools/build_addresses.py) filters for US rows, requires
a number and street, keeps five postcode characters and truncates regions to two letters.
A future BD index needs its own matching and indexing rule, including village-only searches.

[The place builder](../tools/build_places_region.py#L48) keeps `name` and at most one explicit
language alternate. Its list omits `name:bn`. [The server](../server.py#L1428) splits queries with
`\w+`. In SQLite 3.50.4 the builder's FTS5 `unicode61` tokenizer and the server split `ঢাকা` into
`ঢ` and `ক` and `চট্টগ্রাম` into `চট`, `টগ`, `র` and `ম`. In a two-row test,
`"ঢ"* AND "ক"*` matched both `ঢাকা` and `ঢেকে`. Indexing and querying must agree about marks.
Test both positive aliases and near misses before advertising Bengali search.

The scratch index also exposed a separate alias problem. OSM nodes `3442474911` (ঢাকা) and
`8541366252` (চট্টগ্রাম) both have `name:bn` and `name:en`. The builder chose `name:zh` as
the single alternate for each. Direct FTS prefix queries for `Dhaka`, `Chattogram` and `Chittagong`
returned six, one and three rows respectively, **none of them the corresponding city**. The Bengali
queries found both cities. Make those two city rows regression cases for the next search change.

## Licences and attribution

The links below were **opened**. Keep the notices with the offline files and make the map credits
visible. Record the source version and any changes. The fixed US `MAP_CREDIT` needs review before release.

- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode)** — no share-alike. [HDX licence guidance](https://docs.humdata.org/about/data-licenses)
  calls for credit, the licence link and changes. Retain the source URI and notices. No fixed sentence
  was found. Proposed credit with links to the catalogue and licence follows. “Bangladesh Bureau of Statistics (BBS), Bangladesh - Subnational Administrative Boundaries, via OCHA Field Information Services Section (FISS) / HDX, CC BY 3.0 IGO. Division envelopes and counts derived by Lastbook.”
- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** — share-alike for publicly used derivative databases.
  Use “© OpenStreetMap contributors” with the [copyright URL](https://www.openstreetmap.org/copyright) and ODbL notice.
  Keep notices and make the derivative database or reconstructible changes available under ODbL.
  See [OSMF attribution guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and [Geofabrik terms](https://www.geofabrik.de/data/download.html).
  Overture's example is “© OpenStreetMap contributors, Overture Maps Foundation”. Check additional
  upstream credits for the chosen features. Keep administrative reference data separate from OSM.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf)** — no share-alike. Use the free GLO-30-F
  licence on pp. 22–24, article 6. For modified terrain use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For unchanged data the credit starts at “© DLR”. In either case add “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  Pass these duties on and imply no endorsement.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** — no share-alike. The WorldCover map notice is
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Cite [Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221), link the licence,
  keep notices and identify edits.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/)** — no share-alike or fixed credit. Supply the
  agreement text with shared data, modified or unchanged. Suggested credit for the direct file is
  “Microsoft Global ML Building Footprints, 2026-11-12”. The [repository licence file](https://raw.githubusercontent.com/microsoft/GlobalMLBuildingFootprints/main/LICENSE)
  spells the acronym “CLDA”. The README links CDLA. Keep this release out of the pilot.
- **Checks only.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) is public domain (terms opened through a web
  reader after a direct 406). Optional credit is “Made with Natural Earth.” The geoBoundaries
  metadata reports [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en). The project asks for credit to
  [geoBoundaries](https://www.geoboundaries.org/). Neither comparison file supplies the proposed boxes.
  The underlying Wikimedia terms are **not checked**.

## Suggested first pilot build

Start with **BD, places and help points only**. Pin the dated PBF and the COD-AB archive and ADM1
hashes in the JSON. Use the existing [regional builder](../tools/build_places_region.py) against the full
extract. Use the polygons separately for coverage checks. This keeps all eight divisions in one small
test and needs no decision on division address-index names.

Budget about **4 MiB** for the pair at this snapshot. The scratch pass wrote 1,454,080 bytes for
`places.sqlite` and 2,547,712 for `national.sqlite`. The source PBF alone is about 340 MiB.
These sizes exclude a road network, address index and every other layer.

```powershell
python -B tools/build_places_region.py D:\lastbook-builds\regions\bd\bangladesh.osm.pbf --region BD --out D:\lastbook-builds\regions\bd\pilot-BD
```

Use an empty output directory. Record the input hashes, SQLite sizes, counts per class, rerun counts
and `PRAGMA quick_check`. Compare both scripts in Dhaka and Chattogram, confirm that a transport
shelter is excluded, and inspect the detached Rangpur part and southern islands for dropped rows.
Report out-of-bound points for review before clipping. A future division cut should use membership
in the polygon or an administrative ID, with a separate margin for cross-border context.

This is a builder test. Its `national.sqlite` supplies `poi` and build metadata only. A complete map
also needs `feat` and `feat_idx`. Defer roads and coastlines, buildings, terrain, land cover, flood
defences, official shelter claims, address indexes, tokenizer changes, Setup, packaging and publication.
Revisit division downloads once the size of the heavier layers is measured.
