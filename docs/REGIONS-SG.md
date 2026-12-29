# Detailed maps for Singapore: a proposal

This is a proposal for discussion, subject to the maintainers’ decision. It follows [MAPS.md](MAPS.md),
[REGIONS.md](REGIONS.md) and the [UAE proposal](REGIONS-AE.md). The recommendation is **one map, `SG`**,
for Singapore (新加坡, Singapura, சிங்கப்பூர்). The [companion JSON](regions-sg-proposed.json) puts that
map under `country` and the five district alternatives under `regions`. No code reads it. Nothing here ships or
changes the app, the engine or the builders.

## How things were checked

On **28 December 2026** an AI assistant read the linked records, licences and anonymous responses, processed
the boundary files and tried two cuts of the same OpenStreetMap extract. There has been no human review.
**opened** means the page, file or API answer was read, including the stated ranges for large files.
**search only** means only an indexed result was available. **not checked** identifies missing evidence.
The JSON gives the page titles, stable download endpoints and full file hashes where measured.
The trial below used scratch databases. No map pack was installed.

Four findings shape the proposal.

- **The district boxes repeat almost the whole city.** Of 1,235 Singapore place rows in the trial, 1,094
  fall inside all five padded district boxes.
- **A rectangle both adds and loses places.** The planning box takes in Johor Bahru, Malaysia, and reaches
  northern Batam, Indonesia. Even with the margin it misses Pedra Branca to the east.
- **Singapore publishes usable emergency data with different limits.** The shelter list and newer AED list
  lack coordinates. The AED points date from 2020.
- **The address file needs a licence check before distribution.** Overture credits a Singapore open licence,
  but its December GeoParquet records carry `LicenseRef-Proprietary`. The two sources are linked below.

## What a region is

Singapore is a city-state. [SingStat](https://www.singstat.gov.sg/find-data/explore-data-themes/society/environment/latest-news-data)
reports **745.1 km² in June 2026**. [SLA’s annual file](https://data.gov.sg/datasets/d_f74e5ee9575e98ba439bee67e8f9b097/view) gives 735.7 km² in December 2024 and 744.3
in December 2025 (both opened). These are land statistics. A planning polygon, a district including water and
a sea boundary measure different things.

The [five Community Development Council districts](https://www.cdc.gov.sg/about-us/five-districts/) group constituencies (opened).
The Urban Redevelopment Authority (URA) uses a separate hierarchy for planning. The **Master Plan 2025**
[regions](https://data.gov.sg/datasets/d_4ce0038f7ac689652350bb91b7fb92ed/view), [planning areas](https://data.gov.sg/datasets/d_2cc750190544007400b2cfd5d7f53209/view) and [subzones](https://data.gov.sg/datasets/d_704b5fbe9ee060fee8c73287ea023668/view) have 5, 55 and 332 features respectively.
The **2019** [planning area](https://data.gov.sg/datasets/d_4765db0e87b9c86336792efe8a1f7a66/view) and [subzone](https://data.gov.sg/datasets/d_8594ae9ff96d0c708bc2af633048edfb/view) files also have 55 and 332. All five no-sea files
were opened and counted. URA describes the boundaries as indicative and forward-looking. The People’s
Association’s [Community Devt Councils](https://data.gov.sg/datasets/d_8e5abb957e8988af63b6bafcac6880c6/view) file (opened) holds five office points. It cannot define districts.

### Codes

Use ISO 3166-1 `SG` for the country. The [UN geographical names dashboard](https://ungegn.un.org/dashboard/countries/details?id=702) gives the four short names
above. [ISO 3166-2 newsletter I-9](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/newsletter_i-9.pdf), p. 27, and a [secondary listing](https://en.wikipedia.org/wiki/ISO_3166-2:SG) give the district codes
below (opened, ISO through the web reader after direct HTTP 403). The current ISO browsing platform was
**not checked**. The Chinese labels in the table are OSM’s `name:zh`.

- I checked `STATE_CODES` in [address_search.py](../engine/address_search.py) and `NAMES` in
  [state_maps.py](../packaging/state_maps.py). Both have the same 52 US keys. Neither contains `SG` or any
  of the five district codes. `Lastbook-Map-SG.zip` and `derived/geo/addresses/SG.sqlite` have no US collision.
- `SG` fits the two-letter address-index checks in `engine/setup/manifest.py` and `engine/setup/install.py`.
  `SG-01` does not. In `packaging/build_packs.py`, `build_map` still routes every two-capital-letter name to
  the US state cut, which expects ZIP area centroids. Country publication in `state_maps.py` is opt-in.
  The builder would need an explicit SG selection rule.

### Boxes

**Planning envelope.** The primary file is URA’s **Master Plan 2025 Region Boundary (No Sea)**, updated
29 December 2025 (opened, Singapore Open Data Licence v1.0). The [anonymous request](https://api-open.data.gov.sg/v1/public/api/datasets/d_4ce0038f7ac689652350bb91b7fb92ed/poll-download)
returned a temporary download URL. SHA-256 of the 1,538,413 downloaded bytes is `532ab664…d11f5c89`.
The five valid MultiPolygons have 51 component polygons before dissolving shared edges and 47 afterwards.
The component counts are Central 17, East 5, West 22, North 2 and North-East 5. These counts include offshore pieces. A polygon can also be part of a shared island.

Take the extrema of all 29,746 coordinate pairs, including closing vertices and interior rings. The boxes
below are **west, south, east, north** in degrees. Subtract 0.15° on the first two sides and add 0.15° on
the last two, the `map_sets.state` margin. Round minima down and maxima up to 0.01° for this proposal.
The packer itself adds the margin without this extra rounding.

| Map | Raw box | With 0.15° margin |
|---|---|---|
| `SG` | 103.60570070513404, 1.1586987006322145, 104.08855774623707, 1.4707748320860872 | 103.45, 1.00, 104.24, 1.63 |

That is about 0.483° by 0.312° before padding and 0.79° by 0.63° afterwards. The 2025 planning areas and
subzones give the same four extremes. One subzone (`BSSZ01`, Upper Thomson) has a ring self-intersection
in Shapely 2.2.0. Use the region file for this measurement. Even a split along URA’s regions would put
55.3% of the dissolved shape in all five padded boxes, by planar area in longitude and latitude.

**District alternative.** These are the five `boundary=political` relations in the [dated Geofabrik PBF](https://download.geofabrik.de/asia/malaysia-singapore-brunei/malaysia-singapore-brunei-261227.osm.pbf)
(opened, SHA-256 `288f9f00…4d4d9bf4`). Each assembled into one polygon. The 108 distinct ways and all
1,257 referenced nodes were present. They include water. Whether these lines match the latest constituency
changes is **not checked**. The last column counts rows from the same 1,235-row place finder inside each
padded rectangle, including places in other districts.

| ISO | District | OSM relation | Raw box | With 0.15° margin | Places |
|---|---|---:|---|---|---:|
| `SG-01` | Central Singapore 中区 | 3831712 | 103.7711989, 1.1803027, 103.9184897, 1.4454088 | 103.62, 1.03, 104.07, 1.60 | 1,227 |
| `SG-02` | North East 东北区 | 3831713 | 103.8568297, 1.2569573, 104.1305702, 1.4465999 | 103.70, 1.10, 104.29, 1.60 | 1,163 |
| `SG-03` | North West 西北区 | 3831714 | 103.7396002, 1.3072986, 103.8778899, 1.4787511 | 103.58, 1.15, 104.03, 1.63 | 1,208 |
| `SG-04` | South East 东南区 | 3831715 | 103.8600404, 1.2181955, 104.0297834, 1.3557197 | 103.71, 1.06, 104.18, 1.51 | 1,139 |
| `SG-05` | South West 西南区 | 3831716 | 103.5655797, 1.1266175, 103.8264917, 1.4599673 | 103.41, 0.97, 103.98, 1.61 | 1,189 |

Every padded rectangle intersects all five districts. The rectangle common to all five is
`103.71, 1.15, 103.98, 1.51`. Shipping five sets would repeat at least the 1,094 place rows in it.

**Cross-checks and edges**

- [geoBoundaries gbOpen SGP ADM1](https://www.geoboundaries.org/api/current/gbOpen/SGP/ADM1/) (opened, full GeoJSON `0c7e7843…11f84573`) has five
  planning regions, 49 polygons and blank `shapeISO` fields. It represents 2016, derived from URA subzones,
  so it is a related check. Its east edge is 104.08848306516335 and the other three edges agree within
  0.000001°. The padded box is identical. Metadata names ODbL but points to the Singapore licence and a
  [2014 record](https://data.gov.sg/dataset/master-plan-2014-subzone-boundary-no-sea) that ends on “Dataset not found”. **Not usable as found** for redistribution.
- The independent [Natural Earth 1:10m countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) [file](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson) gives
  `103.640391, 1.264309, 104.003429, 1.448635` (opened). Its generalised outline misses outlying pieces.
  Both Malaysian and Indonesian land intersect even the raw URA rectangle. The [Geofabrik footprint](https://download.geofabrik.de/asia/malaysia-singapore-brunei/malaysia-singapore-brunei.geojson)
  covers Johor Bahru but has no intersection with that Indonesian land inside the padded box at this scale.
  A global raster or address file has no such protection. Test for Batam separately on each source.
- The five OSM districts together cover the main polygon of Singapore relation `536780`. Its 17 outer ways
  form **three** polygons, two detached to the east. Their combined extent is
  `103.5655797, 1.1266175, 104.5712337, 1.5143183`. In the trial the named islet Pedra Branca appeared
  near 104.406° E. Treat the URA box as a main-area envelope and check offshore pieces separately.
  The [Ministry of Foreign Affairs account](https://www.mfa.gov.sg/about-mfa/key-issues/pedra-branca/) (opened) reports the 2008 court ruling assigning
  Pedra Branca to Singapore and Middle Rocks to Malaysia, with South Ledge following the territorial waters
  it lies in. Treat the file as a selection aid. Do not infer maritime jurisdiction from a rectangle or
  assign unnamed rocks by proximity. No other boundary claims were investigated.

## Sources, layer by layer

All proposed inputs are build-time files. The app stays offline. **SODL** denotes the Singapore Open Data
Licence v1.0. **OSM** means OpenStreetMap contributors via the [shared Geofabrik extract](https://download.geofabrik.de/asia/malaysia-singapore-brunei.html), ODbL 1.0.
The tables distinguish source availability from coverage.

| Layer | US source today | Proposed for Singapore and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), ESA / Airbus | WorldDEM-30 | opened, anonymous AWS TIFF headers, full elevations not checked |
| Water (`water.sqlite`) | USGS NHD | OSM waterways and water areas, PUB projects for context | ODbL, SODL | opened, anonymous PBF and two GeoJSON files |
| Dams and flood defences | USACE NID | OSM dams, weirs and dykes where tagged, PUB totals for comparison | ODbL, SODL | opened, anonymous, national structure coverage not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium | CC BY 4.0 | opened, anonymous AWS TIFF header, pixels not checked |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM outlines and heights, HDB block information as a check | ODbL, SODL | opened, anonymous, footprint coverage not checked |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM places, URA planning names separately | ODbL, SODL | opened, anonymous, place finder tried |
| Roads and base map | OSM | OSM highways, LTA transport features as supplements | ODbL, SODL | opened, anonymous, road counts not checked |
| Addresses (`addresses/SG.sqlite`) | Overture | Overture / OpenAddresses / SLA on hold, partial SLA points and OSM tags | unresolved, SODL, ODbL | opened, anonymous Parquet ranges, GeoJSON and PBF |
| Help points (`national.sqlite`, `poi`) | OSM | OSM amenities, SCDF lists for a later check | ODbL, SODL | opened, anonymous, no live availability check |

[Copernicus](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) measures a surface including roofs and trees. Its 30 m grid cannot establish street-level
flood safety. The [public AWS copy](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) served the first 4,096 bytes of each N01 E103 and E104 tile and the N00 pair south of the box without registration. The Copernicus portal requires registration for downloads.
[WorldCover](https://doi.org/10.5281/zenodo.7254221) has 11 broad classes at 10 m. Its `N00E102` tile covers the box. A cropland pixel
cannot identify the orchards, vineyards or berries that `tools/build_crops.py` expects.

### What the national files contain

All 17 [data.gov.sg](https://data.gov.sg/) datasets selected for comparison, their licence links and their files were **opened**.
Each file was obtained without a key or account via `poll-download` and the returned URL. Two initial
HTTP 429 responses (ABC Waters Sites and HDB Property Information) succeeded on retry. Pin the bytes,
record URL and access date. A saved temporary URL is unsuitable for a reproducible build.

| Record | Downloaded contents and limits |
|---|---|
| PUB [ABC Waters Sites](https://data.gov.sg/datasets/d_b76264072198a51af7f7a8b8e1005591/view) and [ABC Waters Completed](https://data.gov.sg/datasets/d_b5f239cc954bb7920245a7b8ad95dde8/view) | 38 and 75 project features respectively. The newer file includes sites such as Lower Seletar Reservoir – Family Bay. A project boundary need not follow the water’s edge. |
| PUB [Flood Prone Areas](https://data.gov.sg/datasets/d_c4aed98f1533eb3a66f65dbb1a30da46/view) | Four annual totals in hectares, 2022–25. No flood polygons or defence locations. |
| [HDB Property Information](https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view) | 13,392 records with block, street, maximum floor level and year. No outline, coordinates or postcode. The publisher directs postcode enquiries to SingPost and mentions possible fees. |
| [SLA Dwelling Information](https://data.gov.sg/datasets/d_e4495201ba4f77fa2ef9855bad6d2cd1/view) | 1,420 points with house or block, street and postcode. Covers state properties for private residential use only. |
| [LTA Gantry (GEOJSON)](https://data.gov.sg/datasets/d_753090823cc9920ac41efaa6530c5893/view) and [LTA Bus Stop](https://data.gov.sg/datasets/d_3f172c6feb3f4f92a2f47d93eed2908a/view) | 106 gantry lines and 5,205 stop points. Neither supplies a street network. A stop with a roof is no evidence of a civil defence shelter. |

PUB’s [reservoir guide](https://www.pub.gov.sg/public/places-of-interest/our-reservoirs-and-waterways) lists reservoirs, rivers, drains and canals. [Water from Local Catchment](https://www.pub.gov.sg/Public/WaterLoop/OurWaterStory/Local-Catchment-Water)
describes 17 reservoirs (both opened through the web reader after HTTP 403). No open grant was verified for
copying the website map. It is **not usable as found**. Do not infer drinking water from a mapped waterway.

### Shelters, AEDs and other help points

| SCDF record | Last updated | What the file supports |
|---|---|---|
| [Civil Defence Public Shelters](https://data.gov.sg/datasets/d_291795a678b8cf82f108780a6235ce18/view) | 3 Dec 2024 | 589 address and description rows. No coordinates. Seven postcode fields contain five digits. |
| [AED Locations](https://data.gov.sg/datasets/d_e8934d28896a1eceecfe86f42dd3c077/view) | 19 Dec 2024 | 11,637 rows, 8,003 distinct raw postcode strings. Building and location descriptions, no coordinates. 550 five-digit postcodes. |
| [Public Access AEDs](https://data.gov.sg/datasets/d_4e6b82c58a8a832f6f1fee5dfa6d47ea/view) | 10 Feb 2020 | 9,644 points. Hours populated on 9,637 and floor on 9,439. Historical only. |

SCDF refers readers to the [myResponder App](https://www.scdf.gov.sg/home/community-and-volunteers/community-resources/myresponder-app) (opened) and warns that access depends on premises
hours. The current feed is **not usable as found**. No open export was verified and app access was
**not checked**. A postcode can lead to several devices on different floors. Do not copy the old point onto
every newer row or count the lists together. Check a licensed match, floor, access, date and source before
showing any pin.

The PBF has 238 `emergency=defibrillator` nodes inside the URA union. The regional place builder does
not classify this tag. It accepts some named and weather shelters, which carry no guarantee of civil
defence use. The pilot’s ordinary help points include clinic, hospital, pharmacy, police, fire station
and drinking-water classes. Neither tags nor row counts establish that a facility is open.

### The address licence conflict

[Overture’s attribution page](https://docs.overturemaps.org/attribution/) identifies Singapore Land Authority via OpenAddresses, accessed
8 December 2026, and links to the [OneMap open licence](https://www.onemap.gov.sg/legal/opendatalicence.html). The [address guide](https://docs.overturemaps.org/guides/addresses/)
and [schema](https://docs.overturemaps.org/schema/reference/common/source_item/) describe source-specific licences. All were opened.

In release `2026-12-16.0`, anonymous byte ranges from [item 00056](https://stac.overturemaps.org/2026-12-16.0/addresses/address/00056/00056.json) gave **142,210 rows** with `country=SG` across zero-based row groups 65–70. The count uses Parquet statistics and decoded country columns
in mixed groups. In group 65, all 3,286 Singapore rows read `sg/countrywide` and `LicenseRef-Proprietary`.
The licence minima and maxima in groups 66–70 have that same value. This could be a generic label. It leaves
the grant unresolved. **Not usable as found** until the distributor reconciles the two records. Unique
buildings, positional accuracy and completeness were **not checked**.

As a partial alternative, 6,665 OSM nodes inside the URA polygons had `addr:housenumber`, `addr:street`
and a six-digit `addr:postcode` together. That excludes ways and gives no national coverage rate.

## How addresses are written

The [UPU sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/sgpEn.pdf), [IRAS address order](https://www.iras.gov.sg/taxes/property-tax/property-professionals/architect/apply-for-house-and-unit-numbers) and [House and Unit Numbering Handbook](https://www.iras.gov.sg/docs/default-source/uploadedfiles/pdf/hn-handbook.pdf)
were opened. Use the house or block number and street, optional `#floor-unit` and building name, then
`SINGAPORE` and the six-digit postal code. Two digits give the sector and four the delivery point, generally
a building or house. The unit identifies the flat or office. Preserve leading zeros as text.

- `Blk 123 Ang Mo Kio Ave 6 #04-567` is a format example. Keep the `6` with the street, `04` as floor
  and `567` as unit. A house suffix (`12A`), basement (`#B1-01`) and unit suffix (`#05-01A`) are separate.
- A [onePA listing](https://www.onepa.gov.sg/passion-card/passion-merchants/lac) (opened through the web reader) gives `2 Orchard Turn`, `#B4-44`, ION Orchard,
  `Singapore 238801`. Another listed code is `059413`. Validate short strings like the ones in the SCDF
  files against the source before adding a leading zero.
- [Hack for Public Good’s Polyglot page](https://www.hack.gov.sg/2026/polyglot/) (opened) identifies English, Chinese (Mandarin), Malay and Tamil as the four official languages.
  [Article 153A](https://sso.agc.gov.sg/Act/CONS1963?ProvIds=pr153A-&WiAl=1) was **search only**. Keep the original street and town forms, accents,
  punctuation and `name:en`, `name:zh`, `name:ms`, `name:ta` where present. Index aliases alongside them.
  The PBF records Ang Mo Kio as `宏茂桥` and `ஆங் மோ கியோ`. `tools/build_places_region.py` takes one
  alternate name, preferring Chinese, and does not ask for Malay or Tamil.

I called the functions in `engine/address_search.py` at `a6f85ba` with these inputs.

| Query | Current result |
|---|---|
| `238801` | Neither address parser accepts a lone six-digit code. |
| `Singapore 238801` | `_parts_de` takes `238801` as a house number. |
| `Blk 123 Ang Mo Kio Ave 6 #04-567` | `is_address_query` is false. `_parts_de` takes `567` as the house number. |
| `123A Ang Mo Kio Avenue 6 #04-567 Singapore 238801` | `_parts` keeps `123A` but leaves `04 567 singapore 238801` among the street words. Its postcode field is empty. |
| `123 新加坡 சிங்கப்பூர் Café` | `normalize` gives `123 caf`. Both scripts and the accented letter disappear. |

`find_addresses` selects `us` and `de-1` indexes only. `tools/build_addresses.py` still filters to
`country = 'US'` even with a box and takes only the first five postcode characters. A later SG rule
would need Unicode preservation, optional accent-folded aliases, `Blk` and number-first forms,
postcode-only lookup and separate unit parsing. Never promise a flat-level fix from a building point.

## Licences and attribution

- **Singapore Open Data Licence v1.0** ([opened](https://data.gov.sg/open-data-licence), no share-alike). Worldwide, perpetual,
  royalty-free, non-exclusive use includes commercial copying, adaptation and distribution. Offline files
  fit those permissions. Credit the source conspicuously and link the latest licence. The licence gives
  an example, with no fixed mandatory sentence. For the boundary, use the following notice and change
  the dataset, source and date for each other file.

  > Contains information from Master Plan 2025 Region Boundary (No Sea) accessed on 28 December 2026 from
  > [Urban Redevelopment Authority](https://data.gov.sg/datasets/d_4ce0038f7ac689652350bb91b7fb92ed/view) which is made available under the terms of the
  > [Singapore Open Data Licence version 1.0](https://data.gov.sg/open-data-licence)

  No endorsement. Personal data, unauthorised third-party rights, patents, trademarks and designs are
  excluded. Sublicensing is limited to what app or site users need. Downstream sub-licensees get no
  automatic rights. Direct further reusers to the source for their own licence. Keep the indemnity,
  termination for breach and acceptance of revisions by continued use in view. Keep these records
  separate from an ODbL database pending a review of onward distribution.
- **SLA OneMap** ([site terms](https://www.onemap.gov.sg/legal/termsofuse.html), [API terms](https://www.onemap.gov.sg/legal/apitermsofservice.html), [map guide](https://www.onemap.gov.sg/docs/maps/), all opened).
  Site §§3 and 6 give revocable, non-transferable access and download rights, restrict further
  storage, distribution and integration, and require erasure on termination. The API permits commercial
  requests and refers to SODL for offered datasets. I found no universal ban on caching every API result.
  The basemap calls for its logo and linked `OneMap © contributors | Singapore Land Authority`.
  Map services are exempt from token authentication. [Search](https://www.onemap.gov.sg/apidocs/search) requires registration and a token.
  The anonymous sample returned 401. No bulk permission was established for a tile mirror or scraped
  search database. Both are **not usable as found**.
- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** (opened, database share-alike). Display [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
  with the [required credit visible](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Name and link ODbL in the pack, retain notices and
  make a publicly used derivative database or its complete changes available under ODbL, free online.
  The [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/) (opened) place its comparison data in the public domain.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf)** (opened, pp. 22–24, no share-alike). Commercial and offline
  adaptation and redistribution allowed. Pass both notice duties on to recipients. For modified data use

  > produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

  All redistributors must also carry

  > The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** (opened, no share-alike). Credit the source, retain notices, link the licence
  and mark changes. Cite [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221) and use the map credit
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.

## Suggested first pilot build

Start with **one `SG` place finder and help-point database**. Pin the [27 December PBF](https://download.geofabrik.de/asia/malaysia-singapore-brunei/malaysia-singapore-brunei-261227.osm.pbf)
(255,639,586 bytes, data through `2026-12-27T21:21:36Z`, full SHA-256 in `osm_extract`).
Use the OSM country relation from those same bytes. Pin the URA file separately for extent checks.
The [regional place builder](../tools/build_places_region.py) accepts a box. A first builder PR could
add a polygon check after assembling complete ways and relations, then pass accepted node coordinates
and area centroids through the existing classifiers. Keep the output in an isolated directory.

I tried that selection in scratch using pyosmium 4.4.0, Shapely 2.2.0 and the repository’s place
and POI routines. These are stored rows after the builder’s uniqueness checks.

| Selection | Place rows | Help rows | `places.sqlite` | `national.sqlite` (POIs only) |
|---|---:|---:|---:|---:|
| Padded URA rectangle | 1,865 | 6,118 | 417,792 bytes | 647,168 bytes |
| OSM relation `536780`, all three polygons | 1,235 | 4,678 | 286,720 bytes | 499,712 bytes |

Expect about **768 KiB uncompressed** for the pair from this snapshot. Both passed SQLite integrity checks.
The difference between cuts is not a count of foreign facilities. A node and an area can describe the
same place. Ang Mo Kio, for instance, appears twice at slightly different coordinates.

Turn the checks that passed into regression tests. The relation excluded the Johor Bahru city node
(103.7649059, 1.4581986) and a control point on northern Batam (104.02, 1.16) inside Natural Earth’s
Indonesian polygon. Both points fit the raw URA box. The finder kept Sentosa, Pulau Ubin, Pulau Tekong
and the named Pedra Branca islet. Searching for 宏茂桥 returned Ang Mo Kio. Review duplicates and
offshore results. Keep roads, buildings, terrain, water, crops, address
search, emergency-register imports, new UI classes, Setup and publication outside this first PR.
The size and completeness of a full installed map are **not checked**.
