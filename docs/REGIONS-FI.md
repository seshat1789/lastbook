# Detailed maps for Finland: a proposal

**Start with one map of Finland, including Åland.** This is a proposal for discussion, dated 28 December 2026.
It leaves the choice of regions to the maintainers. It answers the questions in [MAPS.md](MAPS.md) and
[REGIONS.md](REGIONS.md). No code reads [regions-fi-proposed.json](regions-fi-proposed.json).
Nothing here changes the app or the build, and nothing here ships.

**How things were checked.** An AI assistant read the publishers’ pages, licences and data without an account on
28 December 2026, and checked the code at `a6f85ba`. **opened** means the named page, response or file was read,
to the extent specified. **search only** means a snippet was all that was available. No recommendation relies
on a snippet. **not checked** identifies missing evidence, including blocked requests. Counts below are measurements
of specific files. The JSON gives source URLs, dates and hashes.

- **One download avoids repeated addresses.** The 19 padded boxes would take 7,661,354 rows from a national
  file of 3,883,708. Nine boxes pick up more addresses from other regions than their own.
- **Addresses are available in bulk.** The Finnish Environment Institute (Syke) publishes a daily download with
  building locations and street names in Finnish and Swedish. It has no field for an apartment.
- **A free licence and anonymous access are separate questions.** The National Land Survey of Finland (MML)
  offers open data by email. Its automated file service returned HTTP 401 without a key.
- **The islands and the far north need explicit checks.** Åland has 685 parts in the statistical boundary file.
  Lapland reaches 70.09266043° N. A national pilot can test both ends of the country.

## What a region is

Finland has 19 regions (*maakunnat* in Finnish, *landskap* in Swedish). The regions follow
administrative divisions. Statistics Finland’s [Regions 2026](https://stat.fi/en/luokitukset/maakunta/maakunta_1_20260101) and
[municipality correspondence](https://stat.fi/en/luokitukset/corrmaps/kunta_1_20260101%23maakunta_1_20260101) cover 308 municipalities
(opened). The proposal keeps the 19 regions as a possible split. Geofabrik lists one Finland extract, and
a single address index could serve the whole country. Measure terrain and building sizes before committing
to one download for all layers. Lapland’s box, the largest, is 9.77° wide and 4.85° high with the margin.

[Åland](https://finland.fi/life-society/aland-islands-to-commence-celebration-of-100-years-of-peaceful-autonomy/) is an autonomous archipelago between Finland and Sweden.
Swedish is its sole official language ([UK PCGN, *Toponymic Factfile*, pp. 1–2](https://assets.publishing.service.gov.uk/media/6672f206f92bc4be25da7e7f/Finland_Toponymic_Factfile.pdf), both opened).
Åland also has the country code `AX` ([secondary listing](https://en.wikipedia.org/wiki/ISO_3166-2%3AFI), opened).
Count it once, as `FI-01`. Municipal enclaves depend on scale. MML’s
[Division into administrative areas (vector)](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/division-administrative-areas-vector) (opened)
retains Hammarland’s enclave at 1:1,000,000 at municipal level and omits enclaves at regional level.
That product includes water without a shoreline. The statistical shapes below serve a different purpose.
Neither an island count nor a legal border can be inferred from these rectangles. They cross the sea and
reach into Sweden, Norway and Russia. No separate overseas pack is proposed.

### Codes

The [ISO 3166-2 Newsletter II-3, p. 23](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf) (opened via the web reader,
direct GET 403) and the PCGN table on pp. 4–5 give the 19 numeric codes. The current [ISO browsing platform](https://www.iso.org/obp/ui/#iso:code:3166:FI)
returned 403 (**not checked**). Names below follow the 2026 data, including Swedish *Satakunta* where the
2011 newsletter has *Satakunda*. Keep both digits and join by the crosswalk below.
The source’s `maakunta` field uses `21` for Åland, `01` for Uusimaa and `19` for Lapland.

- **Collision check.** Compared `FI`, `AX`, all suffixes `01`–`19` and all full `FI-01`–`FI-19` codes against
  the 52 entries in each of `STATE_CODES` in `engine/address_search.py` and `NAMES` in `packaging/state_maps.py`.
  No matches in either. Numeric suffixes alone would lose the country.
- **Packaging.** Use `FI` in the proposal and keep the existing `eu-fi` key in
  `packaging/europe-countries.json`. Its box comes from Geofabrik. `packaging/country-publication.json` has
  no country enabled. A map ID may contain a hyphen, but address index IDs in `engine/setup/manifest.py`
  and filenames carried over by `engine/setup/install.py` require two uppercase letters. `FI.sqlite` fits,
  `FI-01.sqlite` does not. A matching filename alone cannot enable Finnish search.

### Boxes

Statistics Finland’s [Municipality-based statistical units](https://stat.fi/en/services/statistical-data-services/geographic-data/statistical-areas/municipality-based-statistical-units)
links to the [series metadata](https://www.paikkatietohakemisto.fi/geonetwork/srv/api/records/b4693808-0f3b-4d5e-b366-c410b680ac19) (both opened).
The English page still ends at 2025, but the series lists 1 January 2026. The
[WFS capabilities](https://geo.stat.fi/geoserver/tilastointialueet/wfs?service=WFS&request=GetCapabilities) list *Maakunnat 2026 (1:1 000 000)*.
Their layer metadata link unexpectedly opens [Paavo postal areas](https://www.paikkatietohakemisto.fi/geonetwork/srv/api/records/ade7a36e-3beb-4e3d-821e-0652037e80f9).
Use the series record and the [dated GeoJSON](https://geo.stat.fi/geoserver/tilastointialueet/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=tilastointialueet:maakunta1000k_2026&outputFormat=application/json&srsName=EPSG:4326) (opened).
The file has 19 features for 2026, 2,291,800 bytes after HTTP decoding and SHA-256 `8e2fc8ba…f13df440`.
Source: Statistics Finland. Underlying municipal divisions by the National Land Survey of Finland.
Downloaded 28 December 2026 under CC BY 4.0. Extents and counts derived here.

Use every vertex of every ring in longitude, latitude order (EPSG:4326). Count separate polygons, including
islands, without dissolving adjacent regions. For `FI` use the extrema and sum of the 19 rows. Subtract
0.15° west and south, add 0.15° east and north, as for `map_sets.state` in `packaging/build_packs.py`.
Then round outward to 0.01° for this proposal. The code itself adds the margin without rounding.

| ISO | maakunta | Finnish / Swedish | Parts | West, south, east, north | With margin |
|---|---|---|---:|---|---|
| `FI` | – | Suomi / Finland | 2,981 | 19.30413386, 59.75809873, 31.58670344, 70.09266043 | 19.15, 59.60, 31.74, 70.25 |
| `FI-01` | 21 | Ahvenanmaa / Åland | 685 | 19.30413386, 59.77020215, 21.24337798, 60.65418889 | 19.15, 59.62, 21.40, 60.81 |
| `FI-02` | 09 | Etelä-Karjala / Södra Karelen | 1 | 27.12106943, 60.66715534, 30.14391463, 61.86431540 | 26.97, 60.51, 30.30, 62.02 |
| `FI-03` | 14 | Etelä-Pohjanmaa / Södra Österbotten | 1 | 21.52348901, 61.97975961, 24.58430595, 63.49804668 | 21.37, 61.82, 24.74, 63.65 |
| `FI-04` | 10 | Etelä-Savo / Södra Savolax | 1 | 26.22072254, 61.15206131, 29.69682563, 62.53001764 | 26.07, 61.00, 29.85, 62.69 |
| `FI-05` | 18 | Kainuu / Kajanaland | 1 | 26.74841807, 63.66881150, 30.55355760, 65.52088837 | 26.59, 63.51, 30.71, 65.68 |
| `FI-06` | 05 | Kanta-Häme / Egentliga Tavastland | 1 | 23.13563812, 60.55249151, 25.25986742, 61.32488128 | 22.98, 60.40, 25.41, 61.48 |
| `FI-07` | 16 | Keski-Pohjanmaa / Mellersta Österbotten | 29 | 22.78628850, 63.11642953, 25.03631555, 64.09526560 | 22.63, 62.96, 25.19, 64.25 |
| `FI-08` | 13 | Keski-Suomi / Mellersta Finland | 1 | 24.01300321, 61.60844944, 26.77612478, 63.61229325 | 23.86, 61.45, 26.93, 63.77 |
| `FI-09` | 08 | Kymenlaakso / Kymmenedalen | 123 | 26.23445045, 60.25606153, 27.99128251, 61.29257891 | 26.08, 60.10, 28.15, 61.45 |
| `FI-10` | 19 | Lappi / Lappland | 40 | 20.55232778, 65.55102024, 30.01704296, 70.09266043 | 20.40, 65.40, 30.17, 70.25 |
| `FI-11` | 06 | Pirkanmaa / Birkaland | 1 | 22.43416186, 60.93970585, 25.53522096, 62.49433633 | 22.28, 60.78, 25.69, 62.65 |
| `FI-12` | 15 | Pohjanmaa / Österbotten | 362 | 20.60026798, 61.95383209, 23.74408123, 63.92956400 | 20.45, 61.80, 23.90, 64.08 |
| `FI-13` | 12 | Pohjois-Karjala / Norra Karelen | 1 | 28.24477166, 61.72207283, 31.58670344, 63.88241469 | 28.09, 61.57, 31.74, 64.04 |
| `FI-14` | 17 | Pohjois-Pohjanmaa / Norra Österbotten | 52 | 23.50408367, 63.42912039, 30.13846542, 66.48585326 | 23.35, 63.27, 30.29, 66.64 |
| `FI-15` | 11 | Pohjois-Savo / Norra Savolax | 1 | 26.03983779, 61.98775915, 29.09760216, 64.03697385 | 25.88, 61.83, 29.25, 64.19 |
| `FI-16` | 07 | Päijät-Häme / Päijänne-Tavastland | 1 | 24.85549034, 60.67147628, 26.54496825, 61.80140790 | 24.70, 60.52, 26.70, 61.96 |
| `FI-17` | 04 | Satakunta / Satakunta | 102 | 21.32183609, 60.87200577, 23.00623431, 62.31112583 | 21.17, 60.72, 23.16, 62.47 |
| `FI-18` | 01 | Uusimaa / Nyland | 485 | 22.80956849, 59.76579587, 26.54429215, 60.84085115 | 22.65, 59.61, 26.70, 61.00 |
| `FI-19` | 02 | Varsinais-Suomi / Egentliga Finland | 1,093 | 21.00297981, 59.75809873, 23.92054909, 61.10143535 | 20.85, 59.60, 24.08, 61.26 |

**Second outlines (opened).** [geoBoundaries gbOpen FIN ADM0](https://www.geoboundaries.org/api/current/gbOpen/FIN/ADM0/) supplies a
[2017 OSM-derived outline](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/FIN/ADM0/geoBoundaries-FIN-ADM0.geojson) with 472 polygons.
Its box is 19.47125, 59.80025, 31.58671, 70.09229. East and north agree within 0.0004°,
but this outline starts about 0.167° farther east and 0.042° farther north. Do not silently drop the
outlying parts. The [Geofabrik clip](https://download.geofabrik.de/europe/finland/finland.poly) spans
19.02427, 59.28783, 31.61590, 70.09959. Rounded to four decimals it matches the repository’s
`eu-fi` box. The clip encloses more sea than the statistical box.

### How much would the maps overlap?

The [Ryhti file](https://paikkatiedot.ymparisto.fi/geoserver/www/open_address.csv.gz) (opened) is 349,841,398 bytes compressed,
last modified 28 December 2026 at 05:19 UTC. The 3,883,708 CSV rows agree with the
[API total](https://paikkatiedot.ymparisto.fi/geoserver/ryhti_building/ogc/features/v1/collections/open_address/items?f=application%2Fgeo%2Bjson&limit=1) (opened).
They count records. One building can have several addresses. For each row, join `municipality_number` to
the [2026 correspondence API](https://api.stat.fi/classificationservice/open/api/classifications/v2/correspondenceTables/kunta_1_20260101%23maakunta_1_20260101/maps?content=data&meta=min&lang=en&format=json) (opened).
All rows matched. Transform X,Y from EPSG:3067 to longitude and latitude with pyproj 3.8.0, then count
points inside each rectangle, edges included. The counts precede any filtering for a usable street or number.

| Region | Assigned by municipality | Other rows in raw box | Other rows in padded box | Own rows outside padded box |
|---|---:|---:|---:|---:|
| `FI-01` Åland | 32,621 | 1,358 | 13,844 | 0 |
| `FI-02` South Karelia | 119,622 | 90,416 | 155,409 | 0 |
| `FI-03` South Ostrobothnia | 177,642 | 148,130 | 245,639 | 0 |
| `FI-04` South Savo | 200,709 | 138,872 | 290,351 | 0 |
| `FI-05` Kainuu | 81,006 | 29,102 | 67,681 | 0 |
| `FI-06` Kanta-Häme | 147,726 | 98,251 | 292,711 | 0 |
| `FI-07` Central Ostrobothnia | 59,854 | 74,117 | 143,855 | 0 |
| `FI-08` Central Finland | 248,018 | 123,129 | 241,980 | 0 |
| `FI-09` Kymenlaakso | 122,732 | 53,416 | 105,499 | 0 |
| `FI-10` Lapland | 201,521 | 33,278 | 41,080 | 1 |
| `FI-11` Pirkanmaa | 335,330 | 208,196 | 397,910 | 0 |
| `FI-12` Ostrobothnia | 183,514 | 202,604 | 262,711 | 0 |
| `FI-13` North Karelia | 182,536 | 79,778 | 113,887 | 0 |
| `FI-14` North Ostrobothnia | 300,319 | 250,989 | 333,844 | 1 |
| `FI-15` North Savo | 251,686 | 101,125 | 194,502 | 0 |
| `FI-16` Päijät-Häme | 160,952 | 57,373 | 198,539 | 1 |
| `FI-17` Satakunta | 212,548 | 69,214 | 156,711 | 0 |
| `FI-18` Uusimaa | 503,816 | 151,266 | 297,686 | 0 |
| `FI-19` Southwest Finland | 361,556 | 118,620 | 223,810 | 0 |
| **Sum** | **3,883,708** | **2,029,234** | **3,777,649** | **3** |

“Other” counts rows assigned to a different region. The unpadded regional boxes miss 52 of their own rows.
With padding, 2,596,405 rows land in at least two boxes, including 7,300 in five. Two land in none.
The padded national box contains all rows. The regional total is 3,883,708 − 3 + 3,777,649 = 7,661,354.
For a split, assign each address by municipality and flag the three outliers for review. A postcode
prefix is unreliable too. Of Åland’s 32,621 rows, 350 lack the prefix `22`, and four mainland rows have it.
A statistical boundary at this scale is too coarse to decide which doorstep a point belongs to.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM means OpenStreetMap contributors via Geofabrik.
MML means the National Land Survey of Finland. Syke is the Finnish Environment Institute.
All proposed downloads are build inputs. The app would use local files only.

| Layer | US source today | Proposed source and publisher | Licence | Anonymous access | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | MML [Elevation model 10 m](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/elevation-model-10-m), [Elevation model 2 m](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/elevation-model-2-m) for detail | CC BY 4.0 | Email order or free API key | **opened** products and terms, API 401, files **not checked** |
| Water (`water.sqlite`) | USGS NHD | OSM water, Syke [Ranta10 - rantaviiva 1:10 000](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7BC40D8B4A-DC66-4822-AF27-7B382D89C8ED%7D) lakes and rivers and [Uomaverkosto](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7BE15CD0B3-3934-4ABC-BF23-A8C622FA6A57%7D) lines | ODbL 1.0, CC BY 4.0 with Ranta10 provenance check below | Public PBF and ZIPs | **opened** PBF and three ZIP samples |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM `waterway=dam`, Syke [Tulvavaaravyöhykkeet, perusskenaariot / Flood hazard zones, basic scenarios](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7BD8975CE2-CD68-4A0A-A628-D061BFAD9F2B%7D) as a separate layer | ODbL 1.0, CC BY 4.0 | Public PBF and ZIPs | **opened** PBF and two ZIP samples |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Syke [Corine maanpeite 2024](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7B65682849-C05E-4E7C-9C1C-1C94378BB166%7D), national 20 m raster | CC BY 4.0 | [Public ZIP](https://wwwd3.ymparisto.fi/d3/Static_rs/spesific/Clc2024_FI20m.zip) | **opened** metadata and raster class table |
| Buildings (`buildings.sqlite`) | Microsoft footprints, OSM heights | MML [Topographic Database](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/topographic-database) footprints, OSM buildings and heights as available | CC BY 4.0, ODbL 1.0 | MML email or key, public PBF | **opened** product and PBF, heights **not checked** |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM named places, MML [Geographical names](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/geographic-names), Statistics Finland regions | ODbL 1.0, CC BY 4.0 | Public PBF and WFS, MML email or key | **opened** PBF, WFS and MML page, MML file **not checked** |
| Roads (base map) | OSM | [Geofabrik Finland](https://download.geofabrik.de/europe/finland.html), MML road network as an alternative | ODbL 1.0, CC BY 4.0 | Public PBF, MML email or key | **opened** PBF and MML product, road continuity **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture US | Syke [Rakennetun ympäristön tietojärjestelmän rakennusten osoitetiedot](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7BDBD610F4-3392-44CD-B601-BAE8FA547A57%7D?language=all), Ryhti open subset | CC BY 4.0 | Direct CSV.gz, no key | **opened** full file, terms and sample API |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, rescue and shelter tags | ODbL 1.0 | Public PBF | **opened** dated extract, real-world availability **not checked** |

### Access, coverage and gaps

**MML (opened).** The [MapSite instructions](https://www.maanmittauslaitos.fi/en/e-services/mapsite) allow free ordering without
registration. Checkout requires email and the link lasts 30 days. The file pages loaded JavaScript shells.
No order was placed. [Paikkatiedon tiedostopalvelu (OGC API Processes)](https://www.maanmittauslaitos.fi/paikkatiedon-tiedostopalvelu)
lists all five products. A [free key](https://www.maanmittauslaitos.fi/rajapinnat/api-avaimen-ohje) requires OmaTili registration.
The [process list](https://avoin-paikkatieto.maanmittauslaitos.fi/tiedostopalvelu/ogcproc/v1/processes), five product processes,
topographic features, name features and elevation WCS all returned 401 anonymously. The JSON lists the probes.

- The 10 m ground model uses N2000 heights. Resample for terrain tiles and test the northern edge.
  The finer grid has gaps along the eastern border and in the outer archipelago.
- MML’s [GeoPackage version of the Topographic Database](https://www.maanmittauslaitos.fi/en/geopackage) puts the national download
  at about 23 GB compressed and 52 GB unpacked, excluding elevation. Prefer a
  [theme and area request](https://www.maanmittauslaitos.fi/paikkatiedon-tiedostopalvelu/tekninen-kuvaus) for buildings. Check the schema before pinning it.
  MML plans production of its [National Topographic database](https://www.maanmittauslaitos.fi/en/maps-and-spatial-data/datasets-and-interfaces/product-descriptions/national-topographic-database) in January 2027.
  Do not assume it includes the old product’s place names and administrative boundaries.

**Syke (opened).** The [download catalogue](https://www.syke.fi/fi/ymparistotieto/ladattavat-paikkatietoaineistot) led to six ZIP probes,
each HTTP 206 for the first 65,536 bytes. Full archives **not checked**. The river network includes
links across lakes for connectivity. Drawing every link as a stream would misrepresent the water.
No water geometry establishes drinking quality. The sea and inland flood packages are each over 5 GB.
They show modelled flooding, with no live warning or individual dam status.

The 49 records in `Clc2024_FI20m.tif.vat.dbf` include class `2221`, “Fruit trees and berry plantations”.
It groups two kinds the US tool separates. No vineyard class was visible. Keep the combined label or
omit it until the maintainer decides how to map it. The national raster and European vector have different credits.

**Dam registers (opened, not usable as found).** [Penkereet ja padot (viivamainen)](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7BB8F46CEA-3BA7-4F63-A188-A1D06F3355E6%7D)
requires agreement with Syke and the dam safety authority. [Patoturvallisuuden tietoaineisto PATOTURVA](https://metatieto.ymparisto.fi/geonetwork/srv/api/records/%7B87FB981C-2691-4503-8A59-BD740ECF38D9%7D)
requires credentials. Neither record establishes an open redistribution licence. Mapped OSM dams are a
partial inventory. Do not assign hazard classes or turn flood zones into dam points.

### Help points

[Suomi.fi](https://www.suomi.fi/services/112-emergency-number-in-finland-emergency-response-centre-agency-finland/01a571b5-3eb9-4b49-a27e-ec8427737c5b) explicitly excludes Åland from its service area.
[Åland Living](https://www.alandliving.ax/sv/valkomstguide/valkomstguide-inom-utanfor-eu/halsotjanster-sjukvard) confirms the same emergency number, **112** (both opened).
Keep hospitals, clinics, pharmacies, police, fire and ambulance stations distinct. A hospital tag alone
cannot establish emergency care. `tools/build_places_region.py` rejects public transport shelters, accepts
basic huts and weather shelters, and keeps a named shelter with no type. In the [dated Finland PBF](https://download.geofabrik.de/europe/finland/finland-261201.osm.pbf)
(opened), 2,472 of 9,666 `amenity=shelter` objects are tagged `public_transport`, and 3,318 are
`lean_to`. The latter also fall outside this filter. Review lean-tos separately before treating
them as weather shelters.

The same scan found 202 `emergency=defibrillator` objects, 458 `waterway=dam` and 452
`amenity=ferry_terminal`. They have no dedicated class in this builder. Counts cover nodes, ways and
relations before clipping or deduplication. [Taginfo](https://taginfo.geofabrik.de/europe:finland) returned 429
(**not checked**). These are direct counts from the extract.

[Defi.fi](https://defi.fi/tietoa-defi-fi-palvelusta/) (opened) reported 12,885 registered defibrillators.
Registration is voluntary and access can depend on time. Its [terms](https://defi.fi/tietosuojaseloste/) allow
attributed quotation and linking of text, prohibit commercial use and give no verified open licence for
the locations. **Not usable as found.** Never infer access from a map pin.

## How addresses are written

[Posti’s letter instructions](https://www.posti.fi/lahettaminen/kirjeet-ja-postikortit/kirjeen-postitusohjeet), [business examples](https://www.posti.fi/yrityksille/asiakastuki/ohjeet/kirjeiden-lahettaminen)
and [postcode guide](https://www.posti.fi/postinumeroalueet) (opened) put the recipient first, followed by the street
and house number, staircase and apartment or door where needed, then the postcode and postal town.

```text
Mannerheimintie 12 A 5
00100 HELSINKI
```

The Ryhti file has *Mannerheimintie 12* and *Mannerheimvägen 12*. The staircase A and apartment 5
illustrate syntax only. A `PL` box number describes mail delivery. It supplies no building location.
Postcodes have five digits, with the first two giving the broader area and the last three narrowing it
to a delivery office. Store text. There are 466,863 rows starting with zero, including placeholders,
and five rows with no postcode. A postal town can cross a municipality line. For example, Ryhti has
`22120 MARIEHAMN` in Jomala ([Åland Post](https://www.alandpost.ax/en/private/sending/postal-code-search), opened).

### What the address file gives a builder

MML [announced the closure of DVV’s INSPIRE address services](https://www.maanmittauslaitos.fi/palvelutiedotteet/muutoksia-inspire-palveluihin-rakennuksista-ja-osoitteista) for 30 May 2025.
The [Avoindata.fi entry](https://avoindata.suomi.fi/data/en_GB/dataset/rakennetun-ympariston-tietojarjestelman-rakennustiedot) and
[Ryhti download page](https://ryhti.syke.fi/palvelut/palvelut-tiedon-hyodyntajille/) (opened) describe the successor data.
Earlier records come from the Digital and Population Data Services Agency (DVV). During the 2025–28
transition, coverage and quality can vary by municipality. Use the open bulk file. Under the
[API instructions](https://ryhti.syke.fi/palvelut/ohjeet-ryhti-jarjestelman-avoimien-rajapintojen-kayttoon/) (opened), one-off requests work without a key,
while sustained or heavy use requires an application identifier.

- **Which number?** On the Mannerheimintie row, `address_number` is `1` and
  `number_part_of_address_number` is `12`. Retain the supplied display text and both sets of numeric and
  letter components. The file has 342,446 first letters and 21,914 second numeric components. Examples
  include *Kiviperäntie 41a* and *Kavallintie 7a-1*. Do not expand hyphenated values into guessed houses.
  Both field dictionaries returned 503 (**not checked**). These observations come from the CSV.
- **Which rows?** 314,760 lack a first number, including 139,738 with neither street name.
  The remaining 3,568,948 have a street and first number, including 411 with `0`.
  These are candidates before validation and deduplication. A result points to a building. The CSV
  cannot establish the location of a particular stairwell or flat.
- **Which language?** 548,977 rows have different nonempty Finnish and Swedish street names.
  Of the Åland rows, 27,133 have only the Swedish street field. Preserve both fields and postal names.
  [Municipality names](https://geo.stat.fi/geoserver/tilastointialueet/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=tilastointialueet:kunta1000k_2026&outputFormat=application/json&propertyName=kunta,nimi,namn) (opened) give Helsinki/Helsingfors,
  Turku/Åbo and Maarianhamina/Mariehamn. For Inari the OSM extract also carries *Anár* (Northern Sámi),
  *Aanaar* (Inari Sámi), *Aanar* (Skolt Sámi) and *Enare* (Swedish). Store aliases with the same place ID.
  MML’s place products give distinct names in these five languages. Map labels can repeat.
  `tools/build_places_region.py` currently passes over `name:fi`, `name:sv`, `name:se`, `name:smn` and
  `name:sms` when picking an alternate name.

### Current search behaviour

Measured by calling `engine/address_search.py` at `a6f85ba` with these queries.

| Input | Result |
|---|---|
| `Mannerheimintie 12, 00100 Helsinki` | `_parts_de` finds house `12`, postcode `00100` and qualifier `helsinki`. |
| `Mannerheimintie 12 A, 00100 Helsinki` | It treats the A as a suffix and returns `12A`. |
| `Mannerheimintie 12 A 5, 00100 Helsinki` | It takes `5` as the house and `mannerheimintie 12 a` as the street. |
| `00100 Helsinki` | `is_address_query` is true. US `_parts` takes `00100` as the house. `00100` alone stays a place query. |
| `Hämeentie`, `Åbo`, `Övägen` | `normalize` gives `h meentie`, `bo`, `v gen`. `normalize_de` gives `haemeentie`, `bo`, `oevaegen`. |

`find_addresses` searches only `us` (also the default) and `de-1` indexes. The special postcode-and-town check
requires a German index. `tools/build_addresses.py` keeps `country = 'US'` even with a box, truncates region to two
characters and keeps only five postcode characters. Five is the right length here. A Finnish search rule would
need Unicode normalization that preserves ä, ö and å, explicit aliases, separate building and unit parsing and
postcode-plus-town lookup. Prefer exact spelling before any accent-tolerant fallback.

## Licences and attribution

The following licence pages and source notices were **opened**. Keep the credits with the files and make them
readable offline. The fixed US list in `packaging/build_packs.py` cannot describe these inputs.

- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** has no share-alike requirement. Keep supplied copyright,
  attribution, licence and disclaimer notices and source links. Name changes such as reprojection or clipping.
- **[Statistics Finland](https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use)** requires at least “Source: Statistics Finland”.
  Also name the National Land Survey of Finland for the underlying map. The date and changes are above the boxes.
- **[MML](https://www.maanmittauslaitos.fi/en/opendata-licence-cc40)** requires the licensor, product and delivery time.
  Its example is “contains data from the National Land Survey of Finland Topographic Database 06/2014”.
  Substitute the actual product and delivery month and year. Keep the municipal input notice, Syke and
  Finnish Transport Infrastructure Agency rights for routes, and Syke rights for depth contours where used.
- **[Syke](https://www.syke.fi/fi/ymparistotieto/kayttolupa-ja-vastuut)** asks for the dataset and licensor. Use the product-specific
  credits below. The old CORINE terms link returned 404. The metadata and current terms agree on CC BY 4.0.

| Syke product | Credit to retain |
|---|---|
| Ranta10 | Rantaviiva10-aineisto, Lähde: Syke, MML |
| Uomaverkosto | Uomaverkosto, Lähde: Syke |
| Flood hazard zones | Lähde: Syke ja Elinvoimakeskukset |
| Corine maanpeite 2024, national raster | Lähde: Syke (osittain Luke, Ruokavirasto, Väylävirasto, DVV, EU, MML Maastotietokanta 01/2024). Also retain “Copyright Copernicus Programme.” |
| Ryhti open building addresses | Lähde: Syke Ryhti |

Ranta10 explicitly cites [MML’s earlier licence](https://www.maanmittauslaitos.fi/avoindata-lisenssi-versio1) for its source.
That licence applies by acquisition date through 15 January 2015. Before using these polygons,
establish the upstream date and pass on any required credit and licence link. The pilot avoids that issue.

**[OpenStreetMap](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** has database share-alike.
Use “© OpenStreetMap contributors” and identify the licence. Include its text or URL in the database
and follow the [OSMF display guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). For a publicly used derivative database,
offer the database or the complete changes in machine-readable form. Keep independent CC BY sources
separate and review the obligations before combining records. The two restricted dam datasets and
Defi.fi remain **not usable as found**.

## Suggested first pilot build

Start with **`FI`, places and help points only**. One national pass tests Åland, the mainland and
northern Lapland. Both tables draw only on OSM. Retain the Statistics Finland and MML boundary
credits with the build receipt. Pin the [1 December Geofabrik extract](https://download.geofabrik.de/europe/finland/finland-261201.osm.pbf)
(779,111,449 bytes, SHA-256 `5c54e41c…f496f013`) and the 2026 statistical boundary above for the box.
Keep both hashes in a build receipt. The moving `latest` link resolved to the 27 December file
(782,110,183 bytes from a 2,048-byte range response). It is a different snapshot.

Use `tools/build_places_region.py` with `--region Finland --bbox=19.15,59.60,31.74,70.25` and an
isolated output directory. Check Helsinki, Mariehamn, Kökar and Utsjoki, inspect names with diacritics
and test that a second pass adds no duplicate rows.

**Size check (opened).** The two files totalled **11.25 MiB** in a local sizing run. I used
pyosmium 4.4.0 to retain objects with a supported `place` value or accepted by `poi_class`, then
`BackReferenceWriter` with relation depth 1 for dependencies. The unchanged builder read that
36,822,272-byte subset. Count the rows in SQLite after the unique indexes have suppressed duplicates.

| File | Rows | Bytes on first build |
|---|---:|---:|
| `places.sqlite` | 57,504 places | 9,682,944 |
| `national.sqlite` | 20,417 help points | 2,113,536 |

Both files passed `PRAGMA quick_check` before and after a second pass. Row counts and sizes stayed
the same. Direct `place_fts` queries found Helsinki, Inari, Kökar, Mariehamn, Utsjoki and Hillágurra
(70.0916° N). They missed Helsingfors, Maarianhamina, Anár, Aanaar and Aanar despite the tags in the
extract. Include those misses as test cases for a later alias change. A build from the unfiltered PBF,
parity of area features, the installed app and full map size are **not checked**.

Defer roads, terrain, water resources, crops, buildings, address search, new POI classes and Setup.
A `national.sqlite` containing only the `poi` table and builder metadata cannot supply a base map or
pass country publication checks. No change to `eu-fi`, the release manifest or the offline app belongs
in that first builder change.
