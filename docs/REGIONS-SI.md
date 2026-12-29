# A detailed map for Slovenia

**Proposal for discussion, 28 December 2026.** Start with one map of Slovenia (*Slovenija*, `SI`). The twelve
statistical regions make useful search areas. Their boundaries and boxes are here so a split can be tested later.
The maintainers have yet to decide on the cut. This follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and
the single-country example in [REGIONS-AE.md](REGIONS-AE.md). No code reads
[regions-si-proposed.json](regions-si-proposed.json). Nothing here ships or changes the app or the build.

## How things were checked

An AI assistant read the linked records, terms and service responses on 28 December 2026. **opened** means the
named page, file or response was read. A sample is marked with its size. **search only** means a search result
without a readable source page. **not checked** identifies the missing test or evidence. No recommendation relies
on a search snippet. Downloads used no login or API key. The JSON gives the requests, including the exact samples.
Counts reported by a service are distinguished from rows counted locally.

- **One map avoids duplicates.** Of 66 pairs of regional boxes, 38 overlap after padding. Selecting the same
  pilot rows by those boxes would more than triple the total.
- **The house point and the postal address live in different tables.** A unit in the address register could be
  joined to a cadastral point even though its own GeoJSON geometry was null.
- **Open files and usable rights vary by layer.** The national water directorate offers downloadable CC BY data.
  The farm parcel ZIP also opened, but its catalogue gives no licence.
- **A four-digit postcode can take the place of the house number in search.** The German parser reads
  `Slovenska cesta 12A, 1000 Ljubljana` as house `1000`. A separate Slovenian rule is needed.

## What a region is

Slovenia has [212 municipalities and 12 statistical regions](https://www.stat.si/statweb/en/News/Index/14129)
(*občine* and *statistične regije*). Its [area on 1 January 2024](https://www.stat.si/obcine/en/Region/Index/8)
was **20,271 km²** (Source: SURS, both **opened**). The
[SURS classification](https://www.stat.si/dokument/12675/NUTS_pojasnilo_2024_angl.pdf) (**opened**) distinguishes two
cohesion regions at NUTS 2 from the twelve at NUTS 3. Use the latter to group places within a single download.
The padded national rectangle spans 3.53° by 1.76°. Geofabrik already supplies one country extract.

### Codes

- **`SI`** is the ISO 3166-1 country code. At revision `7abe0b4`, `STATE_CODES` in
  [engine/address_search.py](../engine/address_search.py) and `NAMES` in
  [packaging/state_maps.py](../packaging/state_maps.py) have the same 52 keys. Neither contains `SI`.
  A future `derived/geo/addresses/SI.sqlite` would have no US name collision.
- **`eu-si` already exists** in [europe-countries.json](../packaging/europe-countries.json) with `iso: SI` and
  extract `slovenia`. Keep that key for packaging. `SI` identifies the country in this proposal.
  [country-publication.json](../packaging/country-publication.json) has no opt-ins. This proposal adds none.
- **ISO 3166-2:SI covers municipalities.** The [secondary list](https://g3n-data.com/subdivisions/slovenia/)
  and [ISO table copy](https://en.wikipedia.org/wiki/ISO_3166-2:SI) (**opened**) give 200 municipalities and
  12 urban municipalities. The codes run from `SI-001` to `SI-213` with `SI-145` absent. Žalec is `SI-190` and
  Ankaran `SI-213`. All 212 [municipality features](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:OBCINE&srsName=EPSG:4326&outputFormat=application/json)
  (**opened**) have the same set of numeric `SIFRA` values. [ISO's own table](https://www.iso.org/obp/ui/#iso:code:3166:SI)
  was **not checked** beyond a 403 challenge.
- **`SI031` through `SI038`** belong to `SI03` Vzhodna Slovenija. **`SI041` through `SI044`** belong to `SI04`
  Zahodna Slovenija. These are [NUTS 2024](https://eur-lex.europa.eu/eli/reg_del/2023/674/oj/fra/pdf#page=48)
  identifiers. The statistical regions have no ISO 3166-2 codes. Match by name and vintage. For example, RPE
  `SIFRA` 10 corresponds to `SI038`. For [transmission from 1 January 2027](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL_202600195),
  [Eurostat's 2027 edition, table 4 and p. 133](https://ec.europa.eu/eurostat/documents/3859598/24754980/KS-01-26-063-EN-N.pdf/b42e5caf-888b-ca1f-0fc9-777164bc7359?download=true&t=1797332562761&version=1.2)
  gives **Istrsko-kraška** for `SI044`, the same code and territory. Keep Obalno-kraška as an alias
  (classifications **opened**, EUR-Lex via web reader after empty direct responses).

### Boxes

The Surveying and Mapping Authority (GURS) served the full
[Register prostorskih enot, STATISTICNE_REGIJE](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:STATISTICNE_REGIJE&srsName=EPSG:4326&outputFormat=application/json)
as GeoJSON on 28 December at 22:50:05 UTC (**opened**, CC BY 4.0, 4,008,611 bytes, SHA-256
`91427186…44b6e10a`). The JSON records the full digest. Retain the response itself. A new WFS response
includes a new timestamp even when no vertex changes.

Take the extrema of all 155,305 coordinate pairs, including ring closures, in the returned EPSG:4326 longitude,
latitude order. The country row spans all 12 features without dissolving them. Subtract 0.15° on the west and
south and add it on the east and north, as for `map_sets.state`. For the proposed boxes, round lower limits
down and upper limits up to 0.01°. [build_packs.py](../packaging/build_packs.py) adds the margin without
this final rounding.

| Code | Name in RPE | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---:|---|---|
| `SI` | Slovenija | 12 | 13.37546410, 45.42143004, 16.59670033, 46.87666753 | 13.22, 45.27, 16.75, 47.03 |
| `SI031` | Pomurska | 1 | 15.78664872, 46.46624495, 16.59670033, 46.87666753 | 15.63, 46.31, 16.75, 47.03 |
| `SI032` | Podravska | 1 | 15.31120712, 46.25436820, 16.30786931, 46.70755932 | 15.16, 46.10, 16.46, 46.86 |
| `SI033` | Koroška | 1 | 14.67487596, 46.38666904, 15.44803725, 46.65984027 | 14.52, 46.23, 15.60, 46.81 |
| `SI034` | Savinjska | 1 | 14.56505055, 45.99612847, 15.80157702, 46.48021004 | 14.41, 45.84, 15.96, 46.64 |
| `SI035` | Zasavska | 1 | 14.71171200, 45.96304534, 15.18887840, 46.20782671 | 14.56, 45.81, 15.34, 46.36 |
| `SI036` | Posavska | 1 | 15.06610528, 45.79119592, 15.73248305, 46.09364897 | 14.91, 45.64, 15.89, 46.25 |
| `SI037` | Jugovzhodna Slovenija | 1 | 14.53750971, 45.42143004, 15.40646165, 46.02219722 | 14.38, 45.27, 15.56, 46.18 |
| `SI038` | Primorsko-notranjska | 1 | 14.04255107, 45.46927133, 14.57903628, 45.89417547 | 13.89, 45.31, 14.73, 46.05 |
| `SI041` | Osrednjeslovenska | 1 | 14.09792923, 45.72660558, 14.94916061, 46.36780109 | 13.94, 45.57, 15.10, 46.52 |
| `SI042` | Gorenjska | 1 | 13.67630216, 46.00338153, 14.57405873, 46.52346308 | 13.52, 45.85, 14.73, 46.68 |
| `SI043` | Goriška | 1 | 13.37546410, 45.76149530, 14.14607113, 46.44670572 | 13.22, 45.61, 14.30, 46.60 |
| `SI044` | Obalno-kraška | 1 | 13.56294688, 45.42512601, 14.13113745, 45.86341772 | 13.41, 45.27, 14.29, 46.02 |

- **Overlap.** Requiring a positive intersection in both axes gives 25 overlapping pairs before padding,
  38 afterwards. The twelve padded rectangles sum to 10.2185 square degrees against 6.2128 for the country,
  about 1.64 times as much. This compares rectangle sizes only. See the measured row counts below.
- **Cross-checks.** The two [GURS cohesion polygons](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:KOHEZIJSKE_REGIJE&srsName=EPSG:4326&outputFormat=application/json)
  give exactly the same national extrema. [geoBoundaries gbOpen SVN ADM1](https://www.geoboundaries.org/api/current/gbOpen/SVN/ADM1/)
  contains two 2021 macroregions and only 82 coordinate pairs. Its box is 13.40087, 45.42709, 16.59681, 46.86907,
  within 0.026° on the west and 0.008° elsewhere (both **opened**). Use GURS for the cut.
- **Existing window.** [Geofabrik's clipping polygon](https://download.geofabrik.de/europe/slovenia/slovenia.geojson)
  (**opened**) gives 13.30509, 45.42081, 16.60034, 46.87956. Rounded to four decimals it agrees with
  `eu-si`, which reaches farther west offshore. The GURS window and the packager's window serve different
  purposes. Neither supplies missing coverage outside an extract.
- **Borders.** The country box reaches into Italy, Austria, Hungary and Croatia and includes part of the Adriatic.
  No separate overseas or detached regional box is needed. The two interior rings in `SI037` lie near
  15.30° E, 45.69° N. [GURS, p. 91](https://www.e-prostor.gov.si/projekt/fileadmin/user_upload/gradiva/Slovenska_zemlja_na_katastrskih_nacrtih.pdf#page=90)
  describes an enclave at Brezovica pri Metliki / Brezovica Žumberačka. Ring counts alone cannot settle jurisdiction.
  The [Court of Justice summary of C-457/18](https://curia.europa.eu/site/upload/docs/application/pdf/2020-01/cp200009en.pdf)
  records different positions on the land and maritime border (both **opened**). Use the rectangles for fetching
  and indexing only. They express no view on sovereignty.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM means OpenStreetMap contributors via
[Geofabrik Slovenia](https://download.geofabrik.de/europe/slovenia.html) (**opened**, public PBF).
GURS publishes the national registers, DRSV is the water directorate and ARSO the environment agency.
OPSI is the national open data catalogue. Its GERK record names the publisher as *Ministrstvo za kmetijstvo*.

| Layer (file) | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | GURS [CLSS ground model](https://www.gov.si/novice/2026-06-03-lidarski-podatki-za-celotno-slovenijo-dostopni-v-pregledovalniku-3d-podatkov/) or [Digitalni model višin](https://podatki.gov.si/dataset/digitalni-model-visin) | CC BY 4.0 | **opened** announcement, catalogue and viewer. Free public sheets advertised. LAZ and national archive **not checked**. |
| Water (`water.sqlite`) | USGS NHD | DRSV [Hidrografija](https://podatki.gov.si/dataset/hidrografija1) lines and surfaces, OSM fallback | CC BY 4.0, ODbL 1.0 respectively | **opened** catalogue and first 4 KiB of both ZIPs over HTTP. Full PBF **opened**. |
| Dams and flood defences (`water.sqlite`) | USACE NID | DRSV hydrographic objects, [IKPN flood extents](https://podatki.gov.si/dataset/integralna-karta-poplavne-nevarnosti-ikpn) separately | CC BY 4.0 | **opened** three full object ZIPs, three flood ZIP headers. No key. |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM orchards and vineyards. Agriculture ministry (MKGP) [Blok/GERK](https://podatki.gov.si/dataset/identifikacijski-sistem-za-zemljisca-blok-gerk) for comparison only | ODbL 1.0 for OSM. GERK licence unspecified | **opened** PBF and GERK catalogue and ZIP header. GERK **not usable as found**. |
| Buildings (`buildings.sqlite`) | Microsoft footprints, OSM heights | GURS [Kataster nepremičnin](https://podatki.gov.si/dataset/kataster-nepremicnin), optionally OSM heights | CC BY 4.0, ODbL 1.0 respectively | **opened** five anonymous outline features. Heights and full archive **not checked**. |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM named places, GURS [Register prostorskih enot](https://podatki.gov.si/dataset/register-prostorskih-enot) (RPE) for official names and areas | ODbL 1.0, CC BY 4.0 respectively | **opened** PBF, full administrative layers and samples of settlements, streets and postal districts. |
| Roads and base map | OSM | OSM Slovenia. GURS [DTM](https://podatki.gov.si/dataset/zbirka-topografskih-podatkov-dtm) and [DTK 50](https://podatki.gov.si/dataset/drzavna-topografska-karta-merila-1-50-000) as cross-checks | ODbL 1.0. GURS public terms below | **opened** PBF, catalogues and a DTM label sample. National road files **not checked**. |
| Addresses (`addresses/SI.sqlite`) | Overture addresses | GURS [Register naslovov](https://podatki.gov.si/dataset/register-naslovov) (RN) with cadastral house points | CC BY 4.0 | **opened** five records of each and a one-ID lookup. Bulk paging **not checked**. |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, rescue, supplies and shelters | ODbL 1.0 | **opened** full anonymous PBF. AED count below is a separate tag scan. |

### What the national services returned

[GURS public access](https://www.e-prostor.gov.si/dostopi/javni-dostop/) (**opened**) describes free use without
registration. SI-PASS and a digital certificate apply to separate services such as non-public orders.
[EU Regulation 2023/138, annex 1](https://eur-lex.europa.eu/eli/reg_impl/2023/138/oj/eng) (**opened**) calls
for APIs and bulk access to the listed high-value geospatial data. OPSI marks RPE, RN, the cadastre and
*Digitalni model višin* as high-value. The [JGP archive interface](https://ipi.eprostor.gov.si/jgp/) returned 403
and `egp.gu.gov.si` failed DNS here. Neither failure establishes an account requirement. Some INSPIRE URLs
returned 404. The native Web Feature Service (WFS) worked.

| GURS WFS 2.0 layer, **opened** | Server `numberMatched` | Rows read in this request | What the response provides |
|---|---:|---:|---|
| [RPE NASELJA](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:NASELJA&srsName=EPSG:4326&outputFormat=application/json&count=2) | 6,035 | 2 | Settlement polygons, `ULICNI_SISTEM` and a second-name field |
| [RPE ULICE](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:ULICE&srsName=EPSG:4326&outputFormat=application/json&count=2) | 10,505 | 2 | Street lines, names and settlement links |
| [RPE POSTNI_OKOLISI](https://ipi.eprostor.gov.si/wfs-si-gurs-rpe/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RPE:POSTNI_OKOLISI&srsName=EPSG:4326&outputFormat=application/json&count=5) | 466 | 5 | Postal districts, distinct from a list of all valid postal codes |
| [KN STAVBE_OBRIS](https://ipi.eprostor.gov.si/wfs-si-gurs-kn/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.KN:STAVBE_OBRIS&srsName=EPSG:4326&outputFormat=application/json&count=5) | 1,173,405 | 5 | Building polygons keyed by `EID_STAVBA` |
| [KN HISNE_STEVILKE](https://ipi.eprostor.gov.si/wfs-si-gurs-kn/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.KN:HISNE_STEVILKE&srsName=EPSG:4326&outputFormat=application/json&count=5) | 580,838 | 5 | House-number points, suffix and building link |
| [RN REGISTER_NASLOVOV](https://ipi.eprostor.gov.si/wfs-si-gurs-rn/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.RN:REGISTER_NASLOVOV&srsName=EPSG:4326&outputFormat=application/json&count=5) | 1,104,593 | 5 | Address and unit fields, `E` and `N`, null GeoJSON geometry in all five |

The first RN row had a unit number. A [lookup by its house ID](https://ipi.eprostor.gov.si/wfs-si-gurs-kn/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.KN:HISNE_STEVILKE&srsName=EPSG:4326&outputFormat=application/json&CQL_FILTER=EID_HISNA_STEVILKA%3D%27100400000145456202%27)
(**opened**) returned one point with matching house and building identifiers. The national match rate remains unknown.
Keep `EID_NASLOV` and `EID_HISNA_STEVILKA` as strings to preserve 18 digits. Use the latter to join KN points
in the requested CRS. Do not plot RN's projected `E` and `N` as degrees. A later importer should verify paging,
dates, duplicate IDs and unmatched rows before sizing an address pack.

**Terrain and topography.** The 2023–25 CLSS LiDAR survey offers a bare-earth *digitalni model reliefa* (DMR)
as LAZ sheets of 1 km², up to ten sheets per download by the announcement. The [CLSS viewer](https://clss.si/)
opened as a JavaScript page. A builder still needs a repeatable tile source and vertical-reference checks.
[GURS topographic data](https://www.e-prostor.gov.si/podrocja/drzavni-topografski-sistem/topografski-podatki/)
(**opened**) links the DTK 5 key and describes a 1:5,000 topographic database (*Državni topografski model*,
DTM). Its [tested layer](https://ipi.eprostor.gov.si/wfs-si-gurs-dtm/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=SI.GURS.DTM:GN_NAPISI_L&srsName=EPSG:4326&outputFormat=application/json&count=5) returned five label lines.
Do not treat these as roads or as an elevation grid. [DTK 50](https://www.e-prostor.gov.si/podrocja/drzavni-topografski-sistem/drzavne-karte/)
(**opened**) offers raster and vector mapping at 1:50,000.

**Water.** [ARSO](https://gis.arso.gov.si/) and its [WFS catalogue](https://podatki.gov.si/dataset/spletna-objektna-storitev-wfs-za-izdajanje-okoljskih-prostorskih-podatkov)
opened. [Capabilities](https://gis.arso.gov.si/geoserver/ows?service=WFS&request=GetCapabilities) returned a temporary 503 and the directory returned 403.
The service record carries CC BY 4.0. The contents and terms of individual layers remain **not checked**.
DRSV's eight posted HTTP URLs returned ZIP bytes. HTTPS connections reset. Verify integrity against a trusted
copy before ingest. In the three complete archives, `jez` (weir or dam) appeared in
[534 point](http://www.statika.evode.gov.si/fileadmin/vodkat/DRSV_HIDRO5_TC.zip), [2,537 line](http://www.statika.evode.gov.si/fileadmin/vodkat/DRSV_HIDRO5_LIN_OBJ.zip) and
[430 polygon](http://www.statika.evode.gov.si/fileadmin/vodkat/DRSV_HIDRO5_OBM_OBJ.zip) records. There were 1,146 `nasip` lines and 130
`Zemeljska pregrada` polygons. These are geometry records. A single structure can contribute several.
They give no NID-style safety assessment. Keep modelled 10-, 100- and 500-year inundation in its area of
validity, separate from structures and current warnings. A mapped spring alone says nothing about potability.

**Crops.** The [GERK file of 30 June 2025](https://rkg.gov.si/razno/portal_analysis/GERK_RKG_30jun_2025.zip) returned HTTP 206
for the first 4,096 of 208,232,262 bytes. Both the agriculture ministry’s GERK catalogue and the
[agricultural and forest land-use record](https://podatki.gov.si/dataset/evidenca-dejanske-rabe-kmetijskih-in-gozdnih-zemljisc1) say *Licenca ni opredeljena*
(**opened**). Use neither pending a clear grant. The full OSM extract has 81,090 orchard ways and 14,398
relations, plus 49,655 vineyard ways and 767 relations. Resolve membership before counting plots. This gives
partial land use without a reliable berry class.

### Help points

[Emergency call, GOV.SI](https://www.gov.si/en/topics/emergency-call/) (**opened**) gives **112** for emergency
assistance, including medical, fire and mountain rescue, and **113** for urgent police intervention.
[build_places_region.py](../tools/build_places_region.py) keeps hospitals, clinics, pharmacies, police,
fire stations, fuel, water and some shelters. It distinguishes ambulance stations and water tanks and filters
shelter types. Check what the map displays separately from what the data holds.

A scan of the full PBF before clipping found **1,169** `emergency=defibrillator` nodes. Of those, 763 had
`access=yes`, 326 lacked an access tag and 80 had other access values, including 14 private and 9 marked no.
Only 284 had `opening_hours`. These are tagged nodes in the extract, including any border spill. The regional
builder has no AED class. Neither public availability nor a licensed, complete national AED register was
verified (**not checked**). Keep AEDs out of the first pilot.

## How addresses are written

[Pošta Slovenije's January 2026 manual, pp. 6 and 8–9](https://www.posta.si/zasebno-site/Documents/Priro%C4%8Dniki/Prirocnik-za-pravilno-naslavljanje-postnih-posiljk.pdf),
the [UPU Slovenia sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/svnEn.pdf) and the
[postal list](https://www.posta.si/zasebno-site/Documents/Seznami/Seznam%20po%C5%A1tnih%20%C5%A1tevilk%20za%20naslavljanje.pdf) were **opened** as references.

- Put the street and house number on one line, then a **four-digit** postcode and the delivery post office,
  for example `Prešernova ul. 16 / 4000 KRANJ`. The first digit indicates the postal region, the remaining
  three identify the post office. `1000 Ljubljana` and `1001 Ljubljana` (boxes) have different purposes.
  Do not geocode a box to a building.
- Where streets are unnamed, the settlement supplies the name. The manual's `Mezgovci 15 / 2252 Dornava`
  shows why the settlement must survive even when the postal locality differs. Keep the settlement for streets
  repeated within one postal area too. `Bled 14` is only a parser example, with no claim about a real address.
- Omit leading house zeros. Pošta writes a space before a letter (`Vrtna ulica 11 a / 5000 Nova Gorica`).
  Accept `11A` as well. A flat or floor may go above the addressee. The [GURS register](https://www.e-prostor.gov.si/podrocja/prostorske-enote-in-naslovi/register-naslovov/)
  (**opened**) distinguishes a house suffix (`HS_DODATEK`) from a unit (`ST_STANOVANJA`).
- Keep `č š ž` for display. Index Unicode spellings and accent-folded alternatives. Italian or Hungarian is also
  official in [designated areas](https://www.gov.si/teme/italijanska-in-madzarska-narodna-skupnost/).
  [Piran lists eight bilingual settlements out of eleven](https://www.gov.si/drzavna-uprava/upravne-enote/piran/o-upravni-enoti-piran/obcina-in-naselja-upravne-enote-piran/).
  Preserve both names in the [postal data](https://www.posta.si/zasebno-site/Documents/Seznami/Seznam%20po%C5%A1t%20in%20po%C5%A1tnih%20%C5%A1tevilk%20v%20Sloveniji%20za%20naslavljanje.csv), including `6000 Koper - Capodistria`, `6330 Piran/Pirano` and
  `9220 Lendava/Lendva`. A [Koper municipal letterhead](https://www.koper.si/wp-content/uploads/2024/12/Komisija-za-vprasanja-italijanske-narodnosti-vabilo12-18-12-2024-ita-slo.pdf)
  pairs `Verdijeva ulica 10` with `Via Giuseppe Verdi 10` (all **opened**). Retain `*_NAZIV_DJ` and
  index both street names against the same house ID.

**Tested against this checkout.** `normalize("Šoštanj")` returns `o tanj`. The US `is_address_query()`
accepts `1000 Ljubljana` as number-first and rejects `Slovenska cesta 12A, 1000 Ljubljana`. `_parts()`
expects a five-digit ZIP. `_parts_de()` accepts a trailing house and letter, but also looks for five postcode
digits. In the full Ljubljana example it returns house `1000`, street tokens `slovenska cesta 12a` and
no postcode. `find_addresses()` has only US and `de-1` searches. [build_addresses.py](../tools/build_addresses.py)
requires US rows and a non-null street and truncates the state to two characters. Its five-character limit
would leave four digits intact. A Slovenian index needs matching builder and reader rules for a postal pair,
a street or settlement, the house suffix, optional unit and local aliases.

## Licences and attribution

- **GURS, CC BY 4.0, no share-alike.** [Public terms](https://www.e-prostor.gov.si/dostopi/javni-dostop/),
  [Slovenian deed](https://creativecommons.org/licenses/by/4.0/deed.sl) and [legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)
  **opened**. The requested source line is “Geodetska uprava Republike Slovenije, vrsta podatka in čas, na katerega se podatki nanašajo oziroma datum stanja zbirke podatkov”.
  Fill in the dataset and date. For these boxes use “Geodetska uprava Republike Slovenije, Register prostorskih
  enot – statistične regije, stanje 28. 12. 2026. CC BY 4.0. Calculated envelopes and margins.”
  Link the response and licence. Retain supplied notices, describe changes and record the data epoch separately
  from retrieval time. The DTM and DTK 50 records point to the public terms but say
  *Licenca ni opredeljena* in their own licence fields. Treat those files as **not usable as found** until
  the terms on the actual downloads are confirmed.
- **DRSV, CC BY 4.0, no share-alike.** The [OPSI terms](https://podatki.gov.si/pogoji-uporabe) and
  [deed](https://creativecommons.org/licenses/by/4.0/) were **opened**. Use the appropriate source line
  “Hidrografija, MINISTRSTVO ZA OKOLJE IN PROSTOR, DIREKCIJA REPUBLIKE SLOVENIJE ZA VODE” or
  “Integralna karta poplavne nevarnosti (IKPN), MINISTRSTVO ZA OKOLJE IN PROSTOR, DIREKCIJA REPUBLIKE SLOVENIJE ZA VODE”.
  Add the record URL, retrieval date, licence link and changes. The JSON includes the corresponding ARSO service
  credit and GURS catalogue credits.
- **OSM, ODbL 1.0, share-alike for derivative databases.** Display
  [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and identify the
  [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). Carry notices and the licence URI in
  the files and accompanying documentation. For public use of a derivative database, offer it or all the
  alterations in machine-readable form under ODbL terms. Keep independently sourced registers separate.
  Copyright, [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  and §§4.2–4.6 **opened**.
- **Not usable as found.** No open redistribution licence was verified for GERK, the separate land-use record
  or Pošta's postcode list. Geofabrik's clipping polygon was used only for comparison. No separate licence
  for the polygon was verified. The [geoBoundaries file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/SVN/ADM1/geoBoundaries-SVN-ADM1.geojson)
  is a check only. Its metadata cites CC BY 4.0 via the [general Commission notice](https://ec.europa.eu/info/legal-notice_en).
  The [GISCO terms for statistical units](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units)
  restrict commercial use and require “© EuroGeographics for the administrative boundaries” in both the map
  legend and introduction (all **opened**). Leave that geometry out.

## Suggested first pilot build

Use **Slovenia nationwide, places and help points only**. A first builder PR could record a reproducible
invocation of the existing regional builder, input receipts and a small set of checks. No new national importer
is needed for that test.

1. Pin the GURS response above and the [dated Geofabrik PBF](https://download.geofabrik.de/europe/slovenia/slovenia-261227.osm.pbf)
   (OSM through 27 December 2026, 21:21:36 UTC). The complete anonymous download was 315,596,363 bytes.
   It matched the [published MD5](https://download.geofabrik.de/europe/slovenia/slovenia-261227.osm.pbf.md5) (both **opened**).
   Its SHA-256 is `a2298c44…8f62dee1`. Both full SHA-256 values are in the JSON. Save the original inputs
   with the receipts in case the dated link expires.
2. Run `tools/build_places_region.py` with that PBF, `--region Slovenia`,
   `--bbox=13.22,45.27,16.75,47.03` and a fresh, separate `--out` directory. At `7abe0b4` with pyosmium
   4.4.0 the two files measured **2.61 MiB** combined. Expect about 3 MiB uncompressed at this scope.
3. Check both SQLite files, search examples on the coast and in the northeast, and counts by class.
   The current `local_name()` looks for Chinese, English, Russian, Spanish, French and Arabic names.
   It skips explicit `name:sl`, `name:it` and `name:hu` fields. In direct `place_fts` tests both halves of Koper / Capodistria,
   Piran / Pirano and Lendava / Lendva still matched because both were in `name`. `Sostanj` and `Zalec`
   also found Šoštanj and Žalec. These place results do not test house search.

| Output measured in scratch | Stored rows | Bytes | Sum if selected by the 12 padded boxes |
|---|---:|---:|---:|
| `places.sqlite`, `place` | 11,041 | 1,929,216 | 34,058 |
| `national.sqlite`, `poi` | 7,467 | 811,008 | 22,558 |
| Total | 18,508 | 2,740,224 | 56,616 |

The last column counts a row once for every rectangle containing its stored point, inclusive of edges.
The two databases passed SQLite `quick_check` and `integrity_check`. The POI rows include 98 hospital, 323 pharmacy, 964 fire
station and 423 shelter records. These are builder classes, with no audit of individual facilities.

Leave road rendering, terrain, crops, hydrography, buildings, address import and search, AED support,
Setup and publication out of PR #1. The trial produced no complete map set, and the size of one is **not checked**.
