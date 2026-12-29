# Detailed maps for Belgium: a proposal

**Proposal for discussion, 28 December 2026.** Start with one map of Belgium, with the three regions as possible
smaller downloads if a full build proves too large. This follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md)
and the [UAE](REGIONS-AE.md) and [Netherlands](REGIONS-NL.md) proposals. The maintainers have yet to decide.
No code reads [regions-be-proposed.json](regions-be-proposed.json). Nothing here ships or changes the app or builds.

**How things were checked.** An AI assistant read the linked records, licence texts and public responses on
28 December 2026, without an account or API key. **opened** means the page, file or indicated part of it was
read. **search only** means the page could not be read and only a listing or snippet was available.
**not checked** identifies the missing test or evidence. The JSON gives direct URLs, notices and file hashes.
A successful ZIP prefix check proves access to those bytes only. Counts below come from the downloaded files
or from running the repository's existing code at `a6f85ba`.

Four findings shape the proposal.

- **Brussels would appear three times.** Both other regions' padded boxes contain the entire capital region.
  All 663,992 current Brussels address rows fall in all three boxes.
- **There is a national address download.** FPS BOSA combines three registers in BeSt Address. Its weekly
  CSVs carry CC BY 4.0. The direct regional products have their own terms.
- **A current address can have no usable point.** For 130,462 Walloon rows, the original coordinates are zero
  and the converted point falls outside Belgium. Keep these out of the map.
- **A hospital symbol needs more than a type code.** The national POI file includes 60 hospital records for
  former, demolished or unfinished sites.

## What a region is

Belgium has three territorial regions. Flanders and Wallonia have five provinces each. The 19 Brussels-Capital
municipalities form no province. The German-speaking municipalities belong to Wallonia. Language communities
are a different division ([FPS Home Affairs][admin], **opened**).

**Use one country, `BE`.** One [Geofabrik Belgium extract][osm] covers the country in 669.8 MiB of
compressed input, and the three BeSt CSV ZIPs total 220.5 MiB. The nationwide padded box is 4.17° by
2.32°. Three box cuts would write 65.4% more address rows. A split can still help a person who needs only
Brussels, but it should assign addresses by register and use actual outlines for other data. The download size
of a complete nine-layer map is **not checked**.

### Codes

The region codes appear in the box table. The provinces use the following codes.

- Flanders — `BE-VAN` Antwerpen, `BE-VBR` Vlaams-Brabant, `BE-VLI` Limburg, `BE-VOV` Oost-Vlaanderen,
  `BE-VWV` West-Vlaanderen.
- Wallonia — `BE-WBR` Brabant wallon, `BE-WHT` Hainaut, `BE-WLG` Liège, `BE-WLX` Luxembourg, `BE-WNA` Namur.

**opened** — [ISO 3166-2:BE][isocopy] and a [second transcription][isojs]. The [geoBoundaries ADM1][adm1]
`shapeISO` fields agree on `BRU`, `VLG` and `WAL`. ISO's own [browser][iso] is **not checked** beyond a
403 challenge and a JavaScript shell.

- Tested `BE`, all 13 hyphenated codes and all 13 three-letter suffixes against the 52 entries in
  `engine/address_search.py` (`STATE_CODES`) and the 52 keys in `packaging/state_maps.py` (`NAMES`).
  No exact collision in either. Shortening `VAN` or `WAL` to two letters would give Virginia (`VA`) or
  Washington (`WA`). Keep Berlin's `DE-BE` intact too.
- **The existing country map key is `eu-be`.** `packaging/build_packs.py` routes uppercase pairs like `BE`
  to the US state builder. Leave the country under `eu-be` in `packaging/europe-countries.json`.
  `packaging/country-publication.json` opts in no countries. A pilot limited to places and help
  points cannot pass the detail checks in `packaging/state_maps.py`.
- For a later national address index, `addresses/BE.sqlite` fits the two-letter rule in
  `engine/setup/manifest.py` and `engine/setup/install.py`. Neither `eu-be` nor `BE-BRU` fits that rule.

### Boxes

**opened** — FPS Finance, General Administration of Patrimonial Documentation (GAPD),
[Administrative units - current situation][gapd], CC BY 4.0. Downloaded all three `CL:Region` features through
[WFS 2.0.0][wfs] in one anonymous request. The 3,089,520-byte response has SHA-256 `80821fec…9612e04d`
(full digest and exact query under `bbox_source` in the JSON).

**Watch the axis order.** This service's EPSG:4326 GeoJSON puts latitude first. Reverse each pair, then take
the longitude and latitude extrema over all 123,472 coordinate pairs, including closing vertices and holes.
Take the country extrema over all three features. Apply the `map_sets.state` margin of 0.15° on each side,
then round west and south down and east and north up to 0.01° for this table.

| Code | Name | GAPD AdReKey | Polygons | Holes | Box (west, south, east, north) | With 0.15° margin |
|---|---|---|---:|---:|---|---|
| `BE` | Belgium | — | 27 | 14 | 2.54135357, 49.49695550, 6.40809818, 51.50511388 | 2.39, 49.34, 6.56, 51.66 |
| `BE-BRU` | Brussels-Capital | `04000` | 1 | 0 | 4.24376565, 50.76368105, 4.48227164, 50.91390246 | 4.09, 50.61, 4.64, 51.07 |
| `BE-VLG` | Flanders | `02000` | 24 | 9 | 2.54135357, 50.68749295, 5.91111112, 51.50511388 | 2.39, 50.53, 6.07, 51.66 |
| `BE-WAL` | Wallonia | `03000` | 2 | 5 | 2.84212017, 49.49695550, 6.40809818, 50.81212155 | 2.69, 49.34, 6.56, 50.97 |

The country counts are sums over the three regions before dissolving internal boundaries.

- The Brussels outline and a hole in the main Flemish polygon have the same set of vertices. Flanders
  completely surrounds Brussels. The other Flemish parts include a detached eastern piece and the
  22 Belgian enclaves of Baarle-Hertog in Baarle-Nassau. Seven Dutch enclaves sit inside two of those
  Belgian pieces. Another lies in mainland Belgium ([30 enclaves - Gemeente Baarle-Hertog][baarle],
  **opened**). Keep the interior rings. Test both sides of the border. Wallonia also has a detached western
  part and five holes along the German border. There is no separate overseas map in this proposal.
- **Cross-check, opened.** [geoBoundaries BEL ADM0][adm0] (2022, built 2 November 2026) gives
  2.546011, 49.497238, 6.405029, 51.502464. Each edge is within 0.00466° of GAPD. Its companion ADM1 file
  has just two Flemish polygons and misses the detail at Baarle. The [NGI AdminVector feed][adminvector]
  lists a wider product extent of 2.52232, 49.48926, 6.42323, 51.50983.
- **The existing country cut differs.** [Geofabrik's clipping polygon][gfpoly] (**opened**) spans
  2.340725, 49.494890, 6.410265, 51.598390. Its rounded extent is the one in `europe-countries.json`.
  `map_sets.country` adds 0.15° directly. This proposal measures administrative boxes independently.
  The national box includes sea and parts of France, the Netherlands, Germany and Luxembourg. An extract
  can also retain cross-border features. No box guarantees national membership or coverage beyond the extract.

**Baarle check.** The Geofabrik clip has one outer ring and no holes. It contains all 973 exterior vertices
of the 22 Belgian enclaves (closing repeats omitted), but it also contains the Dutch counter-enclaves.
Of 1,719 current BeSt rows with `municipality_name_nl=Baarle-Hertog`, all are inside the clip. A point-in-polygon
test against the 22 GAPD parts with their holes puts 1,511 inside those enclaves. Use the register to
assign addresses even where the surrounding streets come from the same extract.

### What three box cuts would repeat

**opened** — all rows of the [three BOSA CSV ZIPs][bestfiles] dated 27 December. The last three columns count
`status=current` rows from each register whose `EPSG:4326_lon` and `EPSG:4326_lat` lie inside each padded
box, edges included. Each unit counts separately, even at a shared entrance.

| Register | All rows | Current | Current with box number | In Brussels box | In Flanders box | In Wallonia box |
|---|---:|---:|---:|---:|---:|---:|
| `BE-BRU` | 849,674 | 663,992 | 437,216 | 663,992 | 663,992 | 663,992 |
| `BE-VLG` | 4,230,609 | 3,890,576 | 1,125,290 | 499,253 | 3,890,576 | 1,341,667 |
| `BE-WAL` | 2,111,047 | 2,111,047 | 491,684 | 146,464 | 956,428 | 1,980,585 |
| **All** | 7,191,330 | 6,665,615 | 2,054,190 | 1,309,709 | 5,510,996 | 3,986,244 |

A single country cut holds 6,535,153 current rows. Three padded cuts would write 10,806,949 rows in total,
4,271,796 extra copies (65.4% more). This compares row counts only. It does not predict compressed file sizes.

The Walloon CSV has 130,462 current rows with `EPSG:3812_x` and `EPSG:3812_y` both zero. Each becomes
longitude −3.77998, latitude 44.50415. Merely checking that both columns are populated would accept them.
The [direct ICAR file][icar] also has 130,462 rows lacking X or Y.
The two sets of affected rows match exactly on ICAR `ADR_ID` and BeSt `address_id`.
Require usable source coordinates, check the transformed point against the country and flag outliers for review.
Keep the official `region_code` and `address_id`. Check status in the source actually used.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). **NGI** is Belgium's National Geographic Institute (IGN in French).
For the five large NGI downloads, **opened** covers the individual geo.be record and the first 2,048 bytes
of the linked ZIP. Each returned HTTP 200 without credentials. The NGI POI archive was read in full.

| Layer | US source today | Proposed for Belgium | Publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Digital terrain model INSPIRE][terrain], 20 m ground grid | NGI | CC BY 4.0 | **opened** · GeoTIFF ZIP prefix |
| Water (`water.sqlite`) | USGS NHD | [Top10Vector - Hydrography][hydro], streams, water surfaces, wetlands and points | NGI | CC BY 4.0 | **opened** · WGS84 GeoPackage ZIP prefix |
| Dams and flood defences (`water.sqlite`) | USACE NID | [Top10Vector – Constructions][constructions] dam polygons, [OSM][osm] dykes separately | NGI, OSM contributors | CC BY 4.0, ODbL 1.0 respectively | **opened** · ZIP prefix, specification and full PBF. Defence coverage **not checked** |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [Top10Vector – Land cover and vegetation][land], orchard class | NGI | CC BY 4.0 | **opened** · GeoPackage ZIP prefix and specification |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Top10Vector – Constructions][constructions] building outlines, [UrbIS][urbis] in Brussels | NGI, Paradigm | CC BY 4.0, CC0 1.0 respectively | **opened** · NGI ZIP prefix, complete Brussels Buildings ZIP |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | [OSM][osm] named places, [GAPD][gapd] boundaries as a separate input | OSM contributors, FPS Finance | ODbL 1.0, CC BY 4.0 respectively | **opened** · full PBF and WFS region response |
| Roads and base map | OSM | [Belgium PBF][osm], alternatively [Top10Vector - Road network][roads] | OSM contributors via Geofabrik, NGI | ODbL 1.0, CC BY 4.0 respectively | **opened** · full PBF, NGI ZIP prefix. Road build **not checked** |
| Addresses (`addresses/BE.sqlite`) | Overture addresses | [Adresses BeSt, fichiers csv dérivés][dcat] | FPS BOSA and the three regions | CC BY 4.0 | **opened** · all three CSV ZIPs, full national ZIP and XML prefixes |
| Help points (`poi` in `national.sqlite`) | OSM | [OSM][osm] amenities, [POI - Elements of general interest][pois] as a check | OSM contributors, NGI | ODbL 1.0, CC BY 4.0 respectively | **opened** · full PBF and GeoPackage ZIP |

- **Terrain.** The national 20 m DTM is resampled from regional 1 m ground data. Check vertical units, datum
  and void handling before tiling EPSG:3812. Finer alternatives are [Digitaal Hoogtemodel Vlaanderen II,
  DTM, raster, 5 m][vldtm] for Flanders and Brussels (**opened** metadata, Flemish licence, download 403)
  and [Relief de la Wallonie - Modèle Numérique de Terrain - 1m (MNT) 2021-2022][wadtm] (**opened**
  metadata and anonymous ZIP prefix, CC BY 4.0). Full raster contents **not checked**.
- **Dams and land cover.** In [Top10Vector Product Specifications v8.1][topospec] (**opened**, pp. 35–36
  and 42), `particularpolyconstruction.type=8` means a dam and 7 a weir or sluice. In
  `landcoverzone.landcover`, 8 means orchard. These are feature definitions. The physical GeoPackage
  schema and vineyard and berry equivalents are **not checked**.
  Do not treat every embankment as a flood defence or infer drinking water from a water feature.
- **Buildings.** Keep bridges and other constructions out of the footprint layer. Height coverage is
  **not checked**. The [UrbIS – Parcelles et bâtiments][urbis] Buildings download had 247,626 rows in
  EPSG:31370. Its CC0 applies to Buildings and Addresses. The separate cadastral parcel terms returned a
  verification challenge. **CadastralParcels are not usable as found.**

### Help points

Counting raw objects in the entire [dated Belgium PBF][pbf] (**opened**) gave 5,764 `emergency=defibrillator`
objects. Of these, 3,443 have an `access` tag and 1,668 have `opening_hours`. Only 1,333 explicitly say
`opening_hours=24/7`, which alone says nothing about who can enter. The regional place builder has no AED
class. Of 17,549 `amenity=shelter` objects, 15,239 have `shelter_type=public_transport`. The builder excludes
those and keeps weather shelters, basic huts and named shelters without a type. The same file has 234
`waterway=dam` and 119 `man_made=dyke` objects. These counts precede filtering and deduplication.
They do not measure distinct facilities or coverage. Taginfo returned 429.

[POI Product specifications V1.0][poispec] (**opened**, pp. 7–8 and 28) explains why a second source needs
care. Grouping `healthcare` by `status` for `subtype=5513` in the NGI file yields 274 marked remarkable (2),
10 demolished or disappeared (4), 49 former (5) and one under construction (6). None of these codes
establishes that there is an emergency department. Keep this check separate from OSM.

The federal [AED registration page][aed] and [FAQ][aedfaq] (**opened**) describe an email request for the
list. Some registered devices are unavailable around the clock. The register itself, coordinates and reuse
terms are **not checked**. **Not usable as found.** No request was sent. [How to call 112 ?][emergency]
(**opened**) gives 112 for fire, ambulance or police and 101 for urgent police assistance in Belgium.
Emergency-number content belongs separately with #615.

## How addresses are written

[bpost's Belgium template][postal] and [1. Addressing and Franking][mass] (**opened**) put the street
before the house number. A letter (`21C`), numeric extension (`21/3`) or range (`4-8`) belongs to the house
number. Use `bus` in Dutch, `bte` or `boîte` in French and `box` in German before a separate unit.
Keep both fields as text.
A slash by itself does not introduce a box. Put the four-digit postcode and postal locality on the next line,
without a province or `B-` or `BE-` prefix. Use one language per printed address.

| Dutch | French |
|---|---|
| Clovislaan 12 bus 4 | Boulevard Clovis 12 bte 4 |
| 1000 Brussel | 1000 Bruxelles |

These are two readings of one Brussels record (`1690488`, [BeSt API sample][sample], **opened**).
Dutch `-straat` and German `-straße` often end the name, while French `Rue` usually comes first. Preserve the
original spelling for display. Index aliases from the same record, including Brussel/Bruxelles,
Antwerpen/Anvers, Gent/Gand and Luik/Liège/Lüttich ([municipalities][muni], **opened**).
Accent folding alone cannot supply those aliases. Keep the postal locality separate from the municipality,
as in Jambes and Namur.

**Postcodes.** The [bpost workbook][postcodes] (**opened**) has 2,764 data rows and 1,189 distinct four-digit
values from 1000 to 9992 with gaps. It also has a numeric 612 for Sinterklaas. Do not turn that into a map
point. Code 4000 occurs for Glain, Liège and Rocourt. The [site terms][postterms] (**opened**) reserve
database rights. No open licence was verified for the workbook. **Not usable as found** for redistribution.

### Which address file to use

[SPF BOSA DG SD - Open Data][bosa] and its [Catalog of FPS BOSA][dcat] (**opened**) identify the
federation of Adressenregister, ICAR and Paradigm. The [weekly XML][xml] bundles the three regions.
The first transfer broke. Range requests recovered the 311,157,907-byte ZIP. XML row counts are **not checked**.
The three derived CSVs need fewer joins and include regional IDs, status, box, street and municipality
names by language, postal fields and both projected and geographic coordinates. Brussels has 437,216 current
rows with a box number. Values such as `RDC` and Wallonia's `0003` would be lost by parsing integers.

The two BeSt API probes succeeded without a key or login using a `BelGov-Trace-Id` header, although
[OpenAPI 1.12.12][openapi] (**opened**) declares OAuth2. The address search defaults to
`firstOfBuilding=true`. The example above used `false` to see boxes. Build from files and keep lookup offline.

| Direct alternative | Rights and access checked on that copy |
|---|---|
| [Gebouwen- en adressenregister - adressen][vlg], Digitaal Vlaanderen | **opened** · Flemish model licence v1.0 for the bulk product. The [individual lookup][vlapi] worked anonymously. Reuse rights for API replies are **not checked**. [CRAB][crab] services ended 1 December 2023. Bulk download **not checked** beyond a 403 and a JS shell. The [ordering API][vlorder] documents a key or token. |
| [ICAR - Points d'adresses][icar], Service public de Wallonie (SPW) | **opened** · CC BY 4.0. Full anonymous CSV ZIP. Only addresses matched to PICC building centroids have X/Y. |
| [Registre bruxellois d’adresses][bru], Paradigm | **opened** · CC0 1.0. Full anonymous CSV ZIP in EPSG:3812 with separate address, street, postal and municipality tables. |

The [data.gov.be listing][datagov] and [Géoportail ICAR page][geowal] were **search only** after a
human-verification page and a timeout. [Geopunt][geopunt] and [Datastore.brussels][datastore] were
**not checked** beyond JavaScript shells or 403 responses. The open records above come directly from BOSA,
Metadata Vlaanderen, SPW Metawal and the Datastore metadata API.

### What the current search does

Called `engine/address_search.py` directly. These are parser results, without installing an index.

| Input | Result |
|---|---|
| `Clovislaan 12 bus 4, 1000 Brussel` | `is_address_query` is false. `_parts_de` takes 1000 for the house and includes `12 bus 4` in the street. |
| `Boulevard Clovis 12 bte 4` | `_parts_de` takes 4 for the house. |
| `Hauptstraße 12A, 4700 Eupen` | `normalize_de` makes `hauptstr`, but `_parts_de` takes 4700 as the house. |
| `1000 Bruxelles` | Passes the US number-first test. `_parts` sees house 1000 and no postcode. |
| `Liège` | Both normalizers return `li ge`. |

The US and German paths recognise five-digit postcodes. `find_addresses` dispatches only to `us` (including
legacy indexes) and `de-1`. A Belgian scheme needs a reader as well as an index. `tools/build_addresses.py`
filters to US addresses even when given a box, truncates region text to two letters and stores no separate box
number. A future Belgian reader should parse the optional unit and four-digit locality line, preserve letters
and leading zeros, and test that a search for a particular box cannot return a different one.

## Licences and attribution

**opened** — the linked terms and individual dataset records. Keep these sources identifiable in the pack
and show the relevant credits offline. Bracketed fields below are for the builder to fill in.

- **[ODbL 1.0][odbl] — share-alike.** Use “© OpenStreetMap contributors” on the map, an accepted form
  in the [OSMF guidelines][osmcredit]. Include the licence name and link or text with the database.
  For public use of a derivative database, make it available under ODbL and offer the database or the
  changes in machine-readable form as in §4.6. Keep separate registers in their own files.
- **[CC BY 4.0][cc] — no share-alike.** Keep supplied credits, copyright, licence and warranty notices,
  source links where practicable and previous change notices. Link the licence and state what changed.
  The [legal code][cclegal], [NGI FAQ][ngifaq] and [BeSt-Address License Info][bestlic] support the following
  suggested credits. No fixed phrasing was found for these three.
  - “FPS Finance – General Administration of Patrimonial Documentation (GAPD), Administrative units - current
    situation, 2026-12-28. Envelopes calculated by Lastbook.”
  - “National Geographic Institute (NGI/IGN), [product and edition]. [Changes by Lastbook].” Retain partner
    notices too. The [Federal download service][atom] has restrictive general wording. Use the individual
    CC BY records above and recheck notices in each complete archive before distribution.
  - “BeSt Address via FPS BOSA, 2026-12-27. DigitaalVlaanderen (Flemish Region), Paradigm (Brussels-Capital
    Region), Service public de Wallonie (Walloon Region). Filtered and indexed by Lastbook.” These are the
    provider names in the English notice in `best-ccby-license.docx` inside the [national ZIP][xml]
    (**opened**). The [BeST-in-a-Box conditions][bestterms] also identify the three regions.
- **Direct SPW files — CC BY 4.0.** Keep © SPW, fill in ICAR's actual update date and retain
  © SPW 2021-2022 on the DTM. SPW gives these source lines.
  - `Source : Service public de Wallonie (SPW) - ICAR - Points d'adresses (#date_dernière_miseàjour) - https://geodata.wallonie.be/id/2998bccd-dae4-49fb-b6a5-867e6c37680f`
  - `Source : Service public de Wallonie (SPW) - Relief de la Wallonie - Modèle Numérique de Terrain - 1m (MNT) 2021-2022 (2024-01-23) https://geodata.wallonie.be/id/fe13bc84-e371-46ca-9632-8ad4139f1ee5`
- **[Modellicentie voor gratis hergebruik v1.0][flterms] — no share-alike.** The two Digitaal Vlaanderen
  records specify “Bron: Digitaal Vlaanderen”. Avoid implying endorsement.
- **[CC0 1.0][cc0] — no attribution or share-alike required.** For the direct Brussels files keep
  “Paradigm — [product and date]” for provenance.
- **Not usable as found.** [NGI's BeStAddress feed][ngibest] mentions internal use, custodian credit and
  different regional terms for commercial use. BOSA describes the NGI GeoPackage and WMS as non-commercial.
  Clarify before using that copy. The geoBoundaries metadata says CC BY 4.0, but the NUTS source link returned
  404 and the current [GISCO terms for NUTS][gisco] limit use to non-commercial purposes and require
  “© EuroGeographics for the administrative boundaries”. Applicability to the historical outlines is
  **not checked**. Use only the FPS Finance geometry for a future build.

## Suggested first pilot build

**Build the place finder and help points for the whole country first.** A first builder PR can pin one
[Belgium PBF][pbf] and record the GAPD digest and padded country box. Geofabrik reports OSM data up to
27 December 2026, 21:21:36 UTC. The downloaded file was 702,306,651 bytes and matched its [checksum][md5].
The JSON records its SHA-256. Pin the bytes since dated downloads can disappear.

**Measured pilot size.** In a scratch directory, the unchanged `tools/build_places_region.py` with pyosmium
4.4.0, `--region Belgium` and `--bbox=2.39,49.34,6.56,51.66` produced 5.9 MiB in two files. Both passed
`PRAGMA integrity_check`. These are persisted row counts, after the builder’s uniqueness checks.

| File | Rows | Bytes |
|---|---:|---:|
| `places.sqlite` | 15,704 places | 2,801,664 |
| `national.sqlite` | 31,484 help points | 3,395,584 |

The builder reported 31,498 help points before insertion. The unique key on class, name and coordinates
removed 14 duplicates. Both Baarle-Hertog and Baarle-Nassau appear with “Belgium (OpenStreetMap)” in
their detail. Use a neutral source label for cross-border context. Budget about 6 MiB for the current two files and
measure the extra space for aliases.

**Place search test.** Direct `place_fts MATCH` queries for either Brussel or Bruxelles found the same
city. Gent and Antwerpen worked, but Gand, Anvers and Lüttich each gave zero rows. The only hit for Luik
was the neighbourhood Klein-Luik. The source PBF has all four missing names on the city nodes for
Gent (1668655163), Antwerpen (1765433658) and Liège (1689207163). Check which city comes back, since a
non-empty result alone would miss the Luik error.

In a first PR, run the builder in a region-owned directory, check SQLite integrity and the counts, retain the ODbL
notice and record a receipt. Test Brussels, Eupen and both sides of Baarle. Review cross-border matches
explicitly. `tools/build_places_region.py` picks only one alternate name and considers French but skips
`name:nl` and `name:de`. Include all three language tags in the place index and test the aliases above.

This output is only a place database and a `poi` table. It supplies no road features. Leave full map assembly,
Setup and publication, house and box lookup, terrain, water resources, flood defences, crops, buildings,
AED display and changes to emergency content for later work. Measure the complete map before revisiting a
three-way split.

[admin]: https://europeanelections.belgium.be/algemeen/belgische-parlementaire-verkiezingsstructuur
[osm]: https://download.geofabrik.de/europe/belgium.html
[isocopy]: https://en.wikipedia.org/wiki/ISO_3166-2:BE
[isojs]: https://raw.githubusercontent.com/wooorm/iso-3166/main/2.js
[adm1]: https://www.geoboundaries.org/api/current/gbOpen/BEL/ADM1/
[iso]: https://www.iso.org/obp/ui/#iso:code:3166:BE
[gapd]: https://publish.geo.be/geonetwork/srv/api/records/63b98ade-71dc-11eb-8bf5-3448ed25ad7c?language=eng
[wfs]: https://eservices.minfin.fgov.be/geoservices/arcgis/services/WMS/Cadastral_LayersWFS/MapServer/WFSServer?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=CL:Region&SRSNAME=EPSG:4326&OUTPUTFORMAT=GEOJSON
[baarle]: https://www.baarle-hertog.be/30-enclaves
[adm0]: https://www.geoboundaries.org/api/current/gbOpen/BEL/ADM0/
[adminvector]: https://ac.ngi.be/remoteclient-open/ngi-standard-open/ATOM/fb1e2993-2020-428c-9188-eb5f75e284b9-en.xml
[gfpoly]: https://download.geofabrik.de/europe/belgium/belgium.geojson
[bestfiles]: https://opendata.bosa.be/download/best/
[icar]: https://metawal.wallonie.be/geonetwork/srv/api/records/2998bccd-dae4-49fb-b6a5-867e6c37680f?language=fre
[terrain]: https://publish.geo.be/geonetwork/srv/api/records/6657e6da-7345-416f-bef6-c6a8b2def9bd
[hydro]: https://publish.geo.be/geonetwork/srv/api/records/f1e1b0d5-b8b3-4b6e-a2c7-e13e36c84315
[constructions]: https://publish.geo.be/geonetwork/srv/api/records/1f4296b0-76f6-4f1b-8880-315406b367e1
[land]: https://publish.geo.be/geonetwork/srv/api/records/a71223fd-0bef-44b5-afe4-e3cb3e58b2dc
[urbis]: https://backend.datastore.brussels/rest/metadata/datasetfulldetail/2cf42541-1813-11ef-8a81-00090ffe0001?language=FR
[roads]: https://publish.geo.be/geonetwork/srv/api/records/03417a9e-ef77-4da7-ba1d-116912c0c49a
[dcat]: https://opendata.bosa.be/download/best/dcat.rdf
[pois]: https://publish.geo.be/geonetwork/srv/api/records/6c697427-8b2e-4bc6-8737-50e7cf12f5b4
[vldtm]: https://metadata.vlaanderen.be/srv/api/records/9b0f82c7-57c4-463a-8918-432e41a66355
[wadtm]: https://metawal.wallonie.be/geonetwork/srv/api/records/fe13bc84-e371-46ca-9632-8ad4139f1ee5?language=fre
[topospec]: https://ac.ngi.be/remoteclient-open/ngi-standard-open/Specifications/Vectordata/Top10Vector_ProductSpecification_EN.pdf
[poispec]: https://ac.ngi.be/remoteclient-open/ngi-standard-open/Specifications/Vectordata/POI_spectech_EN.pdf
[aed]: https://www.health.belgium.be/fr/outils/enregistrer-defibrillateur-externe-automatique-dea
[aedfaq]: https://www.health.belgium.be/sites/default/files/media/files/2025-10/pr_faq-aed.pdf
[emergency]: https://112.be/en/how-call/how-call-112
[postal]: https://www.bpost.be/sites/default/files/commercial/addressing/Documentation_Belgian_Template.pdf
[mass]: https://www.bpost.be/sites/default/files/commercial/masspost/2026/Masspost_EN_1_Addressing_and_franking_2026_01.pdf
[sample]: https://best.pr.fedservices.be/api/opendata/best/v1/belgianAddress/v2/addresses?postCode=1000&houseNumber=12&firstOfBuilding=false
[muni]: https://best.pr.fedservices.be/api/opendata/best/v1/belgianAddress/v2/municipalities
[postcodes]: https://www.bpost.be/sites/default/files/zipcodes/zipcodes_num_fr_2025.xls
[postterms]: https://www.bpost.be/fr/disclaimer
[bosa]: https://opendata.bosa.be/index.fr.html
[xml]: https://opendata.bosa.be/download/best/best-full-latest.zip
[openapi]: https://best.pr.fedservices.be/api/opendata/best/v1/belgianAddress/v2/doc/openapi.yaml
[vlg]: https://metadata.vlaanderen.be/srv/api/records/ba7351f0-2a69-403f-9833-6be00ee93a54
[vlapi]: https://api.basisregisters.vlaanderen.be/v2/adressen/200001
[crab]: https://www.vlaanderen.be/digitaal-vlaanderen/onze-diensten-en-platformen/centraal-referentieadressenbestand-crab
[vlorder]: https://www.vlaanderen.be/digitaal-vlaanderen/onze-diensten-en-platformen/downloadtoepassing/download-api
[bru]: https://backend.datastore.brussels/rest/metadata/datasetfulldetail/a8c9ccde-5c2b-11ed-913a-900f0cda5d5c?language=FR
[datagov]: https://data.gov.be/dataset/fpsbosa/best/full
[geowal]: https://geoportail.wallonie.be/catalogue/2998bccd-dae4-49fb-b6a5-867e6c37680f.html
[geopunt]: https://www.geopunt.be/
[datastore]: https://datastore.brussels/web/data/dataset/a8c9ccde-5c2b-11ed-913a-900f0cda5d5c
[odbl]: https://opendatacommons.org/licenses/odbl/1-0/
[osmcredit]: https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
[cc]: https://creativecommons.org/licenses/by/4.0/
[cclegal]: https://creativecommons.org/licenses/by/4.0/legalcode.en
[ngifaq]: https://ngi.be/faq-open-data-en/
[bestlic]: https://opendata.bosa.be/download/best/bestinabox/best-webapi-licenses.pdf
[atom]: https://ac.ngi.be/remoteclient-open/ngi-standard-open/ATOM/52fa45ee-89df-11ee-b89a-089204088251-en.xml
[bestterms]: https://opendata.bosa.be/download/best/bestinabox/bestinabox_conditionsdutilisation.pdf
[flterms]: https://www.vlaanderen.be/digitaal-vlaanderen/onze-diensten-en-platformen/open-data/voorwaarden-voor-het-hergebruik-van-overheidsinformatie/modellicentie-gratis-hergebruik
[cc0]: https://creativecommons.org/publicdomain/zero/1.0/legalcode.en
[ngibest]: https://ac.ngi.be/remoteclient-open/ngi-standard-open/ATOM/ca0fd5c0-8146-11e9-9012-482ae30f98d9-en.xml
[gisco]: https://ec.europa.eu/eurostat/en/web/gisco/geodata/statistical-units
[pbf]: https://download.geofabrik.de/europe/belgium/belgium-261227.osm.pbf
[md5]: https://download.geofabrik.de/europe/belgium/belgium-261227.osm.pbf.md5
