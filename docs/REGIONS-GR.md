# Detailed maps for Greece: a proposal

This is a proposal for discussion, not a decision. It follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
The [machine-readable version](regions-gr-proposed.json) gives a country box and the fourteen alternatives.
No code reads this JSON. Nothing here changes the app or a build, and nothing ships.

**How things were checked.** On 28 December 2026 an AI assistant read the publishers’ pages, requested files and
services without an account or API key, and ran local checks against this repository at `a6f85ba`.
**opened** means the named page, file, response or stated byte range was read. **search only** means only a search
result was readable. **not checked** says which check is missing, including failed requests. Where a direct request
failed but a web reader could read the document, both results are given. Counts refer to these snapshots.
The SQLite tests used scratch files, without installing a map or running the app.

Four findings shape the proposal.

- **One map avoids substantial duplication.** The 14 boxes with the usual margin hold 25,402 copies of 13,584
  ELSTAT settlement points. In the OpenStreetMap trial the same cuts increased the help-point row count by 79%.
- **The remote islands change the cut.** Twelve settlement points lie east of the Natural Earth country box.
  Even geoBoundaries’ unpadded box misses four there. ELSTAT’s regional file keeps them.
- **Greek, romanised Greek and English need separate search entries.** The trial found the city `Αθήνα` but
  missed `Αθηνα`, `Athina` and `Athens`. The source supplied the accented Greek name, romanisation and English name.
- **An anonymous download can still have unsettled terms.** The ministry’s river and flood services returned
  geometry. Both dataset records question the approval of the licence named on the portal.

## What a region is

Greece has 13 administrative regions (*περιφέρειες*) and a self-governed monastic part, Mount Athos
(*Άγιο Όρος*). The [Ministry of the Interior’s Article 3](https://ta.ypes.gov.gr/vivlio-a/meros-a/kefalaio-b/arthro-3) distinguishes regions from regional units and
preserves the special status of Athos (opened). The regions are the nearest equivalent to the state level for
this proposal.

**Propose one map of Greece, `GR`, with Crete as the first small build.** Geofabrik provides one country extract.
The dated PBF was 344,295,533 bytes (328.3 MiB). The place and help-point tables together took 6.91 MiB across
Greece. Roads, buildings and especially terrain still need sizing before deciding the download limit. The country
box is 10.58° by 7.25° with the margin and includes a lot of sea. A later split could save space for a single
island group if it used source membership or polygons and kept ferry connections across cuts.

| What was counted | Once nationwide | Sum across 14 padded boxes | Extra rows |
|---|---:|---:|---:|
| ELSTAT 2021 settlement points | 13,584 | 25,402 | 11,818 |
| OpenStreetMap places in the trial | 19,039 | 34,629 | 15,590 |
| OpenStreetMap help points in the trial | 32,397 | 57,915 | 25,518 |

We counted each point once per rectangle containing it, edges included. Even without a margin the settlement count
across boxes was 19,667. With the margin, 8,585 points occur more than once, including 31 in five boxes.
Western and Central Greece share 1,943 points in their boxes, Epirus and the Ionian Islands 1,289.
The ELSTAT file includes named islets. These figures measure repeated points, not population or duplicated bytes.

### Codes

The table uses ISO 3166-2:GR. The [ISO newsletter, corrected 19 February 2010, pp. 15–16](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-1_corrected_2010-02-19.pdf#page=15)
and the [secondary list](https://en.wikipedia.org/wiki/ISO_3166-2:GR) were **opened** by web reader (direct 403 and 429).
Use the thirteen letters and `69` only. The older newsletter also lists departments. The
[current ISO record](https://www.iso.org/obp/ui/#iso:code:3166:GR) was **not checked** because the site returned a challenge (403).

- The 52 keys in `STATE_CODES` in [engine/address_search.py](../engine/address_search.py) and `NAMES` in
  [packaging/state_maps.py](../packaging/state_maps.py) match. **No collision** for `GR`, `GR-A` through `GR-M`,
  `GR-69` or their suffixes. Keep the prefix. In the [Netherlands proposal](REGIONS-NL.md), `NL-GR` is Groningen.
- [packaging/europe-countries.json](../packaging/europe-countries.json) already maps `eu-gr` to Greece, ISO `GR`,
  extract `greece`. Keep that map key. `GR` here identifies the country. [country-publication.json](../packaging/country-publication.json)
  has no opt-ins. A bare `GR` in the US state builder would seek ZIP centroids. For address indexes,
  `engine/setup/manifest.py` and `engine/setup/install.py` still require two uppercase letters. `GR.sqlite` fits,
  `eu-gr.sqlite` and `GR-M.sqlite` do not.
- ELSTAT’s `KALCODE` is a separate field. Match regional names and geometry to ISO. The settlement file uses
  different codes. Neither taking its first three characters nor using the order of the regions is a safe join.

### Boxes

ELSTAT’s [Ψηφιακά Χαρτογραφικά Υπόβαθρα - ELSTAT](https://www.statistics.gr/digital-cartographical-data) links the same
[Περιφέρειες ZIP](https://www.statistics.gr/documents/20181/1194366/perifereies.zip/0ba1ee1a-e94d-e1f7-5c8d-09478aaf1b11) under the 2011 and 2021 censuses (both links inspected, archive **opened**).
The SHP member is dated 29 May 2013 in the ZIP. ELSTAT says the lines are for census purposes and cannot
establish administrative boundaries. The archive is 3,753,270 bytes, SHA-256 `a52db90d…fe2941c0`
(SHP `626b1e31…7a3a946f`). The JSON contains both full digests.

Read `LEKTIKO` as Windows-1253. Transform all 727,016 vertices, including closing vertices, from Greek Grid
(EPSG:2100) to WGS 84 (EPSG:4326), longitude first, with pyproj 3.8.0 / PROJ 9.8.1, `always_xy=True`,
GGRS87 to WGS 84 (1). Take each feature’s extrema and then the extrema across features. The 14 features
contain 2,053 exterior rings and no holes. Pieces below count polygons before dissolving. Add the
`map_sets.state` margin used by `packaging/build_packs.py` and round **out** to 0.01° for this proposal
(floor west and south, ceil east and north). The builder itself just adds the margin. Raw values below show
five decimal places. The JSON retains the unrounded calculation. The last column counts 2021 points in each padded box.

| Code | KALCODE | Name / Ελληνικά | Pieces | Box (west, south, east, north) | Box with 0.15° margin | Points |
|---|---|---|---:|---|---|---:|
| `GR` | — | Greece / Ελλάδα | 2,053 | 19.37359, 34.80202, 29.64306, 41.74911 | 19.22, 34.65, 29.80, 41.90 | 13,584 |
| `GR-A` | 111 | Eastern Macedonia and Thrace / Ανατολική Μακεδονία και Θράκη | 18 | 23.62307, 40.39132, 26.63494, 41.74911 | 23.47, 40.24, 26.79, 41.90 | 1,007 |
| `GR-B` | 112 | Central Macedonia / Κεντρική Μακεδονία | 255 | 21.70428, 39.90782, 24.11834, 41.40671 | 21.55, 39.75, 24.27, 41.56 | 1,519 |
| `GR-C` | 121 | Western Macedonia / Δυτική Μακεδονία | 1 | 20.77541, 39.83048, 22.19556, 40.94401 | 20.62, 39.68, 22.35, 41.10 | 1,053 |
| `GR-D` | 122 | Epirus / Ήπειρος | 64 | 20.00887, 38.94434, 21.42886, 40.37675 | 19.85, 38.79, 21.58, 40.53 | 1,912 |
| `GR-E` | 231 | Thessaly / Θεσσαλία | 120 | 21.12011, 38.96959, 24.33326, 40.19702 | 20.97, 38.81, 24.49, 40.35 | 2,450 |
| `GR-F` | 241 | Ionian Islands / Ιόνια Νησιά | 135 | 19.37359, 37.24206, 21.12001, 39.90076 | 19.22, 37.09, 21.28, 40.06 | 1,885 |
| `GR-G` | 242 | Western Greece / Δυτική Ελλάδα | 183 | 20.71827, 37.37636, 22.37796, 39.17461 | 20.56, 37.22, 22.53, 39.33 | 3,301 |
| `GR-H` | 232 | Central Greece / Στερεά Ελλάδα | 145 | 21.37427, 37.93045, 24.68568, 39.27369 | 21.22, 37.78, 24.84, 39.43 | 3,553 |
| `GR-I` | 351 | Attica / Αττική | 166 | 22.89033, 35.82366, 24.11652, 38.34104 | 22.74, 35.67, 24.27, 38.50 | 1,124 |
| `GR-J` | 243 | Peloponnese / Πελοπόννησος | 61 | 21.53882, 36.38539, 23.45443, 38.14266 | 21.38, 36.23, 23.61, 38.30 | 2,963 |
| `GR-K` | 461 | North Aegean / Βόρειο Αιγαίο | 186 | 24.97062, 37.50312, 27.07026, 40.03694 | 24.82, 37.35, 27.23, 40.19 | 853 |
| `GR-L` | 462 | South Aegean / Νότιο Αιγαίο | 616 | 24.10057, 35.33987, 29.64306, 37.99959 | 23.95, 35.18, 29.80, 38.15 | 2,115 |
| `GR-M` | 471 | Crete / Κρήτη | 84 | 23.47332, 34.80202, 26.35299, 35.69565 | 23.32, 34.65, 26.51, 35.85 | 1,596 |
| `GR-69` | 991 | Mount Athos / Άγιο Όρος | 19 | 23.99232, 40.11289, 24.40048, 40.45634 | 23.84, 39.96, 24.56, 40.61 | 71 |

### Checks on the islands and edges

- **ELSTAT** (opened). The [2021 settlement file](https://www.statistics.gr/documents/20181/1194366/OIKISMOI_2021.zip/fa7278b0-fc2c-c085-4c92-9b699fda7118) places Οθωνοί in the west and Μεγίστη
  (Kastellorizo) at 29.59038 E, 36.14628 N. A point on Στρογγυλή lies farther east at 29.63054 E.
  Testing the source polygons puts Κύθηρα in Attica, well south of Athens. The trial also found Γαύδος south of
  Crete. Keep these outlying pieces. The South Aegean alone has 616 polygons.
- **[geoBoundaries](https://www.geoboundaries.org/)** (opened). The 2016 gbOpen snapshots built 2 November 2026
  give **eight** [ADM1 features](https://www.geoboundaries.org/api/current/gbOpen/GRC/ADM1/) (seven decentralized administrations and Athos)
  and **fourteen** [ADM2 features](https://www.geoboundaries.org/api/current/gbOpen/GRC/ADM2/). ADM1 labels Athos `GR-MA`, ADM2 has blank
  `shapeISO` throughout. The full GeoJSONs (SHA-256 `0e7eca06…e5e05c69` and `24c6b335…59aaeb4e`) both give
  19.37376, 34.80344, 29.60676, 41.74907. The east edge falls about 0.0363° short of ELSTAT.
- **[Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)** (opened via web reader, direct 406).
  The [v5.1.1 ZIP](https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip) opened directly. `ADM0_A3=GRC` gives
  19.62648, 34.81501, 28.23976, 41.75048. Eighteen ELSTAT points are west of that box and twelve east of it.
- **[Geofabrik’s extract polygon](https://download.geofabrik.de/europe/greece/greece.poly)** (opened) includes all 13,584 points.
  Its envelope rounds to the stored `eu-gr` box (18.9706, 34.5911, 29.6568, 41.7495), a different input to
  `country_box()`. Always check the extract itself. Padding cannot add features it omits.

These rectangles include neighbouring land and water, especially between the Aegean islands and the opposite
coast. Use them only to select data. Neither the boxes nor inclusion in a source resolves sovereignty, maritime
limits, access to Athos or the availability of a crossing. No separate overseas group is proposed.

## Sources, layer by layer

**OSM** below is [Download OpenStreetMap for Greece | Geofabrik Download Server](https://download.geofabrik.de/europe/greece/index.html).
The [public PBF](https://download.geofabrik.de/europe/greece/greece-261227.osm.pbf) was **opened** anonymously and its
[dated checksum](https://download.geofabrik.de/europe/greece/greece-261227.osm.pbf.md5) matched. Data through 27 December 2026, 21:21:36 UTC.
Use the dated file and SHA-256 in the JSON. All successful data probes below worked without an account or key.
The JSON gives the exact request URLs, including range samples and service queries.

| Layer | US source today | Proposed for Greece | Publisher | Licence | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), 30 m | EU / ESA, Airbus via Sinergise | WorldDEM-30 | opened index and one TIFF header on AWS |
| Water (`water.sqlite`) | USGS NHD | OSM streams, rivers, lakes, reservoirs and intermittent flags | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, 5,007 `waterway=river`, 9,939 `natural=water` |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, weirs and dykes as distinct kinds | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, 321 dams, 478 weirs, 39 `man_made=dyke` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM orchards and vineyards, [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access) for general cover | OSM contributors via Geofabrik, ESA WorldCover consortium | ODbL 1.0, CC BY 4.0 respectively | opened PBF, 55,486 orchard and 2,471 vineyard tags, opened TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM closed outlines, multipolygons and known heights | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, 1,502,382 ways with a `building` key, height coverage not checked |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers and OSM | OSM nodes and areas, check against ELSTAT 2021 settlements | OSM contributors via Geofabrik, ELSTAT | ODbL 1.0, ELSTAT reuse policy separately | opened PBF and ZIP, 13,584 ELSTAT rows |
| Roads and base map (`national.sqlite`) | OSM | OSM streets, paths and coast, distinguish ferries | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, 1,416,707 ways with a `highway` key |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | Partial OSM `addr:*` candidates only | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, 171,241 objects with house-number key and nonempty street |
| Help points (`poi` in `national.sqlite`) | OSM | OSM medical, fire, police, fuel, water and shelter tags | OSM contributors via Geofabrik | ODbL 1.0 | opened PBF, trial counts below |

Tag counts cover the full extract before clipping, including any neighbouring detail. Exact key/value counts include
nodes, ways and relations. A way can be a fragment, a building key can say `no` and several objects may describe
one site. The counts measure tagging, not usable footprints, unique facilities or completeness.

- **Terrain and crops** (opened). The AWS [tile list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) includes all 54 one-degree cells
  touching the transformed ELSTAT polygons. The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) describes
  registered access, while the AWS mirror serves public tiles anonymously. A [Crete tile](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N35_00_E025_00_DEM/Copernicus_DSM_COG_10_N35_00_E025_00_DEM.tif)
  and a [WorldCover tile](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N33E024_Map.tif) both returned bytes 0–65,535 (206, TIFF signatures).
  Other pixel data **not checked**. Relief can follow vegetation and buildings. WorldCover’s 10 m cropland class
  cannot identify an orchard, berries or a particular crop. Keep only explicit crop evidence.
- **Help points** (opened). OSM has 401 `amenity=hospital`, 362 clinics, 5,729 pharmacies, 472 police,
  218 fire stations, 594 ferry terminals and 229 `emergency=defibrillator` objects. The current regional
  builder omits AEDs and ferry terminals. Its shelter filter excludes tagged bus shelters and most untyped
  shelters. It separates firefighting tanks from drinking water. Do not infer potability from a stream,
  emergency capacity from a shelter, or service times from a terminal.
- **Emergency information.** The [Ministry for Climate Crisis and Civil Protection](https://civilprotection.gov.gr/en/112)
  confirms **112** is free for emergencies (opened via web reader, direct 403). The iSAVELIVES AED map was
  **search only**. Its [site](https://www.isavelives.gr/) and [policy page](https://www.isavelives.gr/PrivacyPolicy) returned JavaScript shells.
  Bulk coordinates, permission to redistribute and actual AED availability are **not checked**.
  The register is **not usable as found**.

### National portals and what their files allow

- **[geodata.gov.gr](https://geodata.gov.gr/)** timed out over both HTTP and HTTPS. Its former role appears in
  [Open Government Partnership material](https://www.opengov.gr/ogp/?p=50) (**search only**, direct 403). Current terms,
  including any CC BY 3.0 grant, retirement or migration are **not checked**. [maps.gov.gr](https://maps.gov.gr/)
  **opened** as a language/login shell. No redirect established a move to it or to the environment ministry.
- **[data.gov.gr](https://data.gov.gr/)** (opened). The [terms](https://data.gov.gr/pages/terms-of-use) (§3, May 2026)
  permit anonymous use. Each dataset’s own licence governs. The [high-value datasets page](https://data.gov.gr/pages/hvd) and
  [CKAN search](https://data.gov.gr/api/3/action/package_search?fq=is_hvd:Yes&rows=100) opened without a key. The [Crete station record](https://data.gov.gr/dataset/apd-kritis-harv2-__-70) lists CC BY 4.0.
  Its [KMZ](https://data.apdkritis.gov.gr/sites/default/files/ydrologikoi_meteorologikoi_stathmoi.kmz) timed out (**not checked**). Stations would describe monitoring sites.
- **[Domokos fire hydrants](https://data.gov.gr/dataset/pyrosvestika-ydrostomia-dimoy-domokoy)** (opened). The anonymous
  [GeoJSON](https://data.gov.gr/dataset/45bcd7f2-3f37-42d3-a9d0-c41244366432/resource/19a9ccba-699d-40d7-9eb9-28c5e9c1deb2/download/ydrostomia_pk_domokou_2026.geojson) returned 67 points after a redirect. The resource lists CC BY 4.0.
  The file leaves a choice of CC BY 4.0 and/or CC0 to the authority. Retain the supplied credit and resolve that
  discrepancy before reuse. This is local firefighting infrastructure. Exclude it from drinking-water results.
- **[Hellenic Cadastre INSPIRE](https://ktimatologio.gr/pliroforiako-yliko/geoxorika/42)** (opened) advertises access without registration.
  It lists cadastral products and terrain metadata. The [linked catalogue](https://www.ktimanet.gr/geoportal/catalog/main/home.page) returned 404,
  [the data host](https://data.ktimatologio.gr/) returned 403. The DEM and file-specific grants are **not checked**.
  The [site terms](https://ktimatologio.gr/oroi-xrisis) require written permission for resale and take precedence on conflicts.
  Cadastre material is **not usable as found** for an unrestricted pack.
- **[Ministry of Environment and Energy](https://ypen.gov.gr/)** (opened via web reader, direct 403).
  Its [INSPIRE portal](http://geoportal.ypen.gr/) worked over HTTP. HTTPS refused the connection.
  The [portal terms](http://geoportal.ypen.gr/disclaimer.html) name CC BY-SA 4.0 for datasets and separately restrict commercial use of
  services. The [EU catalogue record](https://data.europa.eu/api/hub/repo/datasets/4af7a248-8a5f-4a69-9c68-d6ec965e0704.ttl) and the [river service record](http://geoportal.ypen.gr/geonetwork/srv/api/records/75b2b152-a551-4d24-9cce-59d99bd69a71/formatters/xml)
  do not settle the data rights. These four ministry layers are **not usable as found**.

| Ministry source | Anonymous sample, opened | What remains unresolved |
|---|---|---|
| [INSPIRE river bodies](http://geoportal.ypen.gr/geonetwork/srv/api/records/96e94573-281c-452b-b27a-f4428bac8147/formatters/xml) | [WFS](http://geoportal.ypen.gr/geoserver/am_wfd_rivers_line/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=am_wfd_rivers_line:ManagementRestrictionOrRegulationZone&count=1) returned one GML feature, 1,309 matches reported | Dataset metadata says CC BY-SA 4.0 has not been formally approved. |
| [Potential significant flood risk areas](http://geoportal.ypen.gr/geonetwork/srv/api/records/42b6dcb3-2ee7-44e2-84a9-70f14c8e9f7e/formatters/xml) | [WFS](http://geoportal.ypen.gr/geoserver/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=nz:NZ.RiskZone_FLD&count=1&outputFormat=application/json) returned one multipolygon on Rhodes, 124 matches reported | Same approval caveat. A risk area cannot stand in for a dam or defence. |
| [Flood plans portal](https://floods.ypeka.gr/geoportal/), district 01 hydrography | [WFS](https://gis.floods.ypeka.gr/geoserver/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=floods_rev1:el01_hntw&count=1&outputFormat=application/json) returned one multiline feature, 1,292 matches reported | No redistribution grant verified. |
| [Αισθητικά Δάση](https://mapsportal.ypen.gr/api/v2/datasets/?filter%7Bname%7D=aisthitiko_dasos) | [WFS](https://mapsportal.ypen.gr/geoserver/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=geonode:aisthitiko_dasos&count=1&outputFormat=application/json) returned one protected scenic forest, 19 matches reported | Licence field `not_specified`. The [forest maps](https://ypen.gov.gr/perivallon/dasi/anartimenoi-dasikoi-chartes/) (opened via web reader, direct 403) concern statutory classification. |

These are single-feature probes. Full national coverage, the condition of structures and a reusable national
inventory comparable to NID are **not checked**.

## How addresses are written

**Order and postcode** (opened). The [ELTA customer charter](https://media.elta.gr/uploads/media/etairia/politikes_kanonismoi/xyk.updated_041024.pdf) gives
`Αδριανουπόλεως 45, 160 70 ΚΑΙΣΑΡΙΑΝΗ` (p. 31) and discusses delivery where numbering is incomplete (p. 71).
The [General Secretariat for Coordination](https://gsco.gov.gr/communication/) uses `105 57, Αθήνα`.
The [Universal Postal Union sheet for Greece](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/grcEn.pdf) (March 2005) puts five digits before the locality,
with a space after the third digit. Its international home example starts `1, D. GOUNARI STREET`.
Support both orders. Treat `Ερμού 12` and `Ermou 12` as example queries. Accept `105 57` or `10557` and
store the five digits as text. A postcode plus locality can be a place query. Keep P.O. boxes out of street results.

**House number and unit.** The [Patras prosecutor’s office](https://eisaggeliaefeton-patron.gov.gr/?page_id=45) gives a compact postcode and
a separate floor (`2ος Όροφος`, opened). Keep a full number such as `12Α`, including its Greek letter.
A Latin `A` may be a useful alias, but discarding it could select house 12. Keep floor and apartment distinct from
the house token. A nationwide convention for every suffix and unit is **not checked**.

**What is available.** The [Overture address guide](https://docs.overturemaps.org/guides/addresses/) (opened, updated 16 December 2026) lists
41 countries without Greece. Bulk rows **not checked**. The opened OSM extract has 173,886 objects with an
`addr:housenumber` key. Of the 171,241 also carrying a nonempty `addr:street`, 64,585 have five contiguous
postcode digits, 3,436 have the exact three-space-two form, 17 have another nonempty form and 103,203 have none
or an empty value. In that same subset 3,004 house values match `[0-9]+[Α-Ωα-ω]` in full and 260 have
a nonempty `addr:unit`. These counts do not measure deliverability. Require an actual point or a defensible
building or entrance match and deduplicate before offering a result.

### Greek and Latin place names

The [Greek gazetteer paper](https://unstats.un.org/unsd/geoinfo/UNGEGN/docs/20th-gegn-docs/20th_gegn_WP91.pdf) describes ELOT 743. [UNGEGN](https://unstats.un.org/unsd/ungegn/Data_modelling/Chapter2.2.cshtml) distinguishes
romanisation from exonyms (both opened). A transliteration rule alone will not produce the English name Athens.
Keep the original monotonic accents for display in NFC. For search, case-fold Greek (including final sigma),
add a key without the tonos, preserve diaeresis and keep the original spelling too. Index `name`, `name:el`,
`int_name`, `name:en` and checked aliases together in `places.sqlite`. A generated romanisation should be a
search key, never a replacement label. Apply the same rules to streets.

| Greek display | Other search forms to test | Evidence in the opened PBF |
|---|---|---|
| Αθήνα | Αθηνα, ΑΘΗΝΑ, Athina, Athens | Node 441183 has `int_name=Athina` and `name:en=Athens`. |
| Θεσσαλονίκη | Θεσσαλονικη, Thessaloniki | Node 57554537 has `Thessaloniki` in both Latin fields. |
| Ηράκλειο | Ηρακλειο, Iraklio, Heraklion | City 29438069 in Crete has `name:en=Heraklion`. Suburb 612338261 in Attica has `name:en=Iraklio`. Keep both places. |

ELSTAT’s 13,584 distinct settlement codes have only 9,654 distinct trimmed labels. The DBF includes
`Αθήναι,αι` and three occurrences of `Ηράκλειον,το`. Retain the source string and distinguish namesakes with
locality and coordinates. Avoid a national merge keyed only on spelling.

[tools/build_places_region.py](../tools/build_places_region.py) indexes `name` and `detail` with FTS5
`unicode61`. Its `local_name()` picks one alternate, trying Chinese before English and skipping `int_name`.
For all three city rows the alternate was Chinese. Prefix queries restricted to `kind='city'` found the three
accented Greek names. `Αθηνα`, `ΑΘΗΝΑ`, `Athina`, `Athens`, `Thessaloniki`, `Iraklio` and `Heraklion` missed
the intended city. These are direct database tests. Other kinds or fallback sources can return other results.

### What the address code does today

These calls used [engine/address_search.py](../engine/address_search.py) at `a6f85ba`.

| Input | Result |
|---|---|
| `Ερμού 12`, `Ερμού 12Α` | `normalize()` and `normalize_de()` leave only `12`. The number-first test fails and `_parts_de()` returns `None`. |
| `Ermou 12Α` | The German parser loses the Greek suffix and reads house `12`. |
| `Ermou 12, 105 57 Athina` | `_parts_de()` reads house `57` and street words `ermou 12 105`. |
| `Ermou 12, 10557 Athens` | `_parts_de()` separates house `12` and postcode `10557`, but searches German indexes. |
| `105 57 Αθήνα` / `10557 Αθήνα` | The number-first path takes `105` with street `57` / `10557` with no street. Bare `10557` stays a place query. |

`find_addresses()` understands `us` and `de-1` only. [tools/build_addresses.py](../tools/build_addresses.py)
selects `country = 'US'`, keeps two characters of state and cuts `105 57` to `105 5`. A future Greek index
needs a shared build and lookup rule, for example `norm=gr-1`, with postcode recognition before number parsing,
a Greek-aware place fallback in `server.py` and tests that preserve the existing US and German behaviour.

## Licences and attribution

These texts and terms were **opened**. Keep the sources identifiable in the pack and credits available offline.
Only the OSM database would enter the first pilot. ELSTAT supplies the box and comparison figures.

- **[OpenStreetMap](https://www.openstreetmap.org/copyright) / [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**, share-alike for derived databases.
  Show “© OpenStreetMap contributors” and make the ODbL clear. Follow the [OSMF display guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  Keep notices and licence text or link, and offer the derivative database or machine-readable changes and inputs
  under §§4.4–4.6. A map image and the database behind it have different obligations.
- **[ELSTAT, COPYRIGHT AND REUSE OF DATA](https://www.statistics.gr/documents/20181/1412250/Copyright_Reuse_Policy_EN.pdf/dfacb7d1-3d9b-471f-851a-8b8b09994a74?t=1464603016196)**, no share-alike. It allows commercial and
  non-commercial reuse with credit. State modifications, including translations, and ELSTAT’s lack of responsibility.
  The exclusions cover identified third-party copyright and the logo outside an intact publication. The archive has
  no separate licence. The catalogue mentions underlying military maps and Cadastre orthophotos. Reusing those
  originals is outside this proposal. Suggested credit, with no fixed wording prescribed, follows.

  > Source: Hellenic Statistical Authority (ELSTAT), www.statistics.gr. Lastbook reprojected the census data, calculated boxes and counts and translated labels. ELSTAT bears no responsibility for these changes.

- **[WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=22)**, no share-alike. Use the free GLO-30-F section,
  pp. 22–24, Article 6. The notice for modified terrain and the accompanying liability notice are below.
  Pass the obligations to subsequent distributors and imply no endorsement. The JSON also includes the notice for
  unmodified copies.

  > produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

  > The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)**, no share-alike. Retain the source, supplied notices, licence link
  and change history. [WorldCover](https://esa-worldcover.org/en/data-access) requests the first line below for a 2021 map.
  The second line comes directly from the Domokos GeoJSON and applies only if that local layer is used.

  > © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium

  > «Υδροστόμια περιοχής ευθύνης Δήμου Δομοκού» © 2026 Δήμος Δομοκού (πηγή: Πυροσβεστικό Κλιμάκιο Δομοκού)

- **Boundary comparisons only.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) is public domain. “Made with Natural Earth.”
  is optional. [geoBoundaries](https://www.geoboundaries.org/) requires credit and a link. Suggested credit is
  “geoBoundaries (www.geoboundaries.org), EuroGeoGraphics, Regional IM Working Group - Europe. Greek extents calculated by Lastbook.”
  The snapshot APIs say CC BY 4.0, but their [upstream HDX link](https://data.humdata.org/dataset/gree) now points to a record under
  [CC BY-IGO](https://creativecommons.org/licenses/by/3.0/igo/) (neither licence has share-alike). Do not assume the current record
  describes the archived files. Keep those shapes out of a build pending clarification.
- **Excluded sources.** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en) would require credit, links, marking changes and sharing
  adaptations alike. The ministry records leave applicability unresolved. The Cadastre’s required credit is
  “Πηγή δεδομένων: Ν.Π.Δ.Δ. ΕΛΛΗΝΙΚΟ ΚΤΗΜΑΤΟΛΟΓΙΟ”. Credit alone does not resolve its resale condition.
  Leave layers with unverified grants out.

## Suggested first pilot build

Start with **Crete (`GR-M`)** in a local output folder. Its 84 pieces and the Gavdos check exercise island
coverage in a small box. Use a single country-wide input so the same procedure can later cover `GR`.

1. Pin `greece-261227.osm.pbf` (SHA-256 `1a1d59a6…386eafa1`) and the ELSTAT archive above. Verify the full
   digests in the JSON. Pass `--region Crete --bbox=23.32,34.65,26.51,35.85` and a dedicated `--out`
   to the existing regional place builder. Treat this as a rectangle, with possible neighbouring points.
2. Keep the first builder change to `places.sqlite` and the help-point table in `national.sqlite`. Add alternate
   search forms without losing existing languages. Test the Crete city against its Attica namesake, check
   Γαύδος and retain the water and shelter filters. In a country run also check Οθωνοί, Κύθηρα and Μεγίστη.
3. Record input hashes, counts after deduplication, SQLite integrity and credits. Compare with this scratch run.

| Cut | Place rows | Place bytes | Help rows | Help database bytes |
|---|---:|---:|---:|---:|
| Crete | 2,034 | 458,752 | 2,520 | 258,048 |
| Greece | 19,039 | 3,891,200 | 32,397 | 3,358,720 |

To limit memory, pyosmium 4.4.0 selected the 52,954 objects whose `place` value was in the builder’s `PLACE`
or whose tags passed `poi_class()`. `BackReferenceWriter` included their geometry dependencies.
The unchanged builder read that 8,372,456-byte subset twice, once per box, with nodes and areas.
The counts above come from SQLite after insertion. All four files passed `PRAGMA quick_check` and `PRAGMA integrity_check`.
The country run offered 32,398 help rows before duplicate removal. Equivalence to running the builder over
the unfiltered PBF is **not checked**.

Budget about **1 MiB** for the two Crete files with aliases, starting from 700 KiB measured. Alias growth and
full map size are **not checked**. This trial’s `national.sqlite` has no base geometry. Leave roads, terrain,
water resources, crops, buildings, address indexes, AED and ferry classes, runtime search changes, Setup and
publication to later work. The partial output cannot satisfy the country publication checks.
