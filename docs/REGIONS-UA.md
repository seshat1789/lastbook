# Detailed maps for Ukraine: a proposal

This proposal is for discussion on [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). No decision has been made.
No code reads [regions-ua-proposed.json](regions-ua-proposed.json). Nothing here changes the app or a build, and
nothing here ships.

**How things were checked.** On 28 December 2026 (UTC) an AI assistant read the linked sources without an account
or API key, downloaded two boundary files and a dated OpenStreetMap extract, and ran the existing place builder
outside the library. **opened** means the named page, response, file or indicated sample was read. **search only**
means just a search result was available. **not checked** identifies the missing test or evidence. The counts
describe those files on that date. No installed map or current service availability was tested.

- **Start with Kyiv city.** One small offline download could keep local names and help points searchable during a
  power or telecom outage. Show the extract date. A stored pin cannot tell someone whether a pharmacy has power.
- **City and oblast need separate IDs.** Kyiv city fits entirely inside the surrounding oblast's box. Only about
  17% of the padded city rectangle lies in the city polygon, measured in square degrees.
- **A postcode is optional for search.** Of 1,250,266 OSM objects with both a number and a street, 228,073 have
  a postcode. Requiring one would rule out over four fifths of these candidates.
- **Public data varies by service.** The national names register yielded a CSV without coordinates. Some land
  services restrict access. All 110 one-degree cells intersecting the OCHA polygons appeared in the public
  Copernicus GLO-30 list.

## What a region is

[Article 133 of the Constitution](https://data.rada.gov.ua/ogd/zak/perv/text/d12934.htm) (opened) lists 24 oblasts, the Autonomous Republic of Crimea
and two cities with special status, Kyiv and Sevastopol. Use **one selectable region per first-level unit**.
Keep the existing national packaging entry for a possible combined download.

A nationwide source is practical on a build machine. Geofabrik's single Ukraine PBF was 889,246,385 bytes
(848 MiB) and Microsoft's alternative building index alone lists 288 Ukraine files. The country rectangle
with margin spans 18.40° × 8.30°. Kyiv's spans 0.90° × 0.69°. Those dimensions and the source sizes describe
work a builder can skip or share. They do not predict the size of a finished map. Read the national extract once
for a batch and let people download the places they need. Measure duplication before offering all 27 together.

### Codes

Use the full ISO 3166-2:UA codes below, including leading zeroes. The [UK PCGN factfile](https://assets.publishing.service.gov.uk/media/68f0de991c9076042263ef60/Ukraine_Toponymic_Factfile.pdf) (pp. 5–6),
[Slovak subdivision table](https://www.gku.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/ukrajina.pdf), [pycountry list](https://raw.githubusercontent.com/pycountry/pycountry/main/src/pycountry/databases/iso3166-2.json) and all 27 `shapeISO` fields in
geoBoundaries agree on the codes (opened). ISO's own entry was **not checked** because its site returned 403.

- At `7abe0b4`, I compared `UA`, `eu-ua`, all 27 IDs and their two-digit suffixes with the 52
  [STATE_CODES](../engine/address_search.py) and the 52 [NAMES](../packaging/state_maps.py) keys.
  Neither set has a collision. Keep `UA` as country metadata. [europe-countries.json](../packaging/europe-countries.json)
  already calls the national pack `eu-ua`. [country-publication.json](../packaging/country-publication.json)
  does not opt it in. A second national pack called `UA` would duplicate that entry.
- [Setup](../engine/setup/manifest.py) accepts `UA-30` as a map ID. Address-index IDs and the
  [installer's carry-over filenames](../engine/setup/install.py) still require two uppercase letters.
  [region_box](../packaging/build_packs.py) would send an unlisted `UA-30` to the US ZIP-centre lookup.
  A pilot can supply the box directly.
- The [national KATOTTG lookup](https://data.gov.ua/katottg/list) returned 27 first-level names (opened). All match OCHA's
  `adm1_name1`. The HDX source IDs agree with the KATOTTG prefixes, but **five differ from ISO** even after
  adding a hyphen. Map `UA44 → UA-09`, `UA80 → UA-30`, `UA85 → UA-40`, `UA01 → UA-43` and `UA73 → UA-77`
  by name. Keep the separate HDX P-codes such as `UKR.026` for Kyiv city. The JSON records both identifiers.

### Boxes

Use [Ukraine - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-ukr) from Kartographia via the OCHA Ukraine country
office (COD-AB version 01, opened). The [HDX record](https://data.humdata.org/api/3/action/package_show?id=cod-ab-ukr) dates the boundaries to 11 November 2026.
The features say `updated = 2026-12-18`. The [GeoJSON ZIP](https://data.humdata.org/dataset/d23f529f-31e4-4021-a65b-13987e5cfb42/resource/329f4f3d-66e6-4e52-bc39-b06525b511cf/download/ukr_admin_boundaries.geojson.zip) was 67,322,606 bytes.
Its `ukr_admin1.geojson` member was 11,697,805 bytes, SHA-256 `a501df45…ddfc21e1`. The JSON gives both
complete hashes. The 27 MultiPolygons have **201 polygon parts and 9 interior rings**.

Take the minima and maxima of every original vertex in CRS84, longitude first. Subtract 0.15° on the west
and south and add it on the east and north, the margin in [map_sets.state](../derived/packs/pack-spec.json).
Then round minima down and maxima up to 0.01° as in [REGIONS-NL.md](REGIONS-NL.md). The US function itself
adds the margin without rounding. Raw values here are displayed to six decimals. The JSON retains the source
precision. Parts count polygons, including islands, and exclude holes.

| ISO | Name | Ukrainian | HDX source ID | Parts | West, south, east, north | With 0.15° margin |
|---|---|---|---|---:|---|---|
| `UA` | Ukraine (combined extent) | Україна | | 201 | 22.137078, 44.386411, 40.220480, 52.379371 | 21.98, 44.23, 40.38, 52.53 |
| `UA-05` | Vinnytska oblast | Вінницька область | UA05 | 1 | 27.372911, 48.065508, 30.021144, 49.889071 | 27.22, 47.91, 30.18, 50.04 |
| `UA-07` | Volynska oblast | Волинська область | UA07 | 1 | 23.604115, 50.287237, 26.107308, 51.969142 | 23.45, 50.13, 26.26, 52.12 |
| `UA-09` | Luhanska oblast | Луганська область | UA44 | 1 | 37.836961, 47.824976, 40.220480, 50.088345 | 37.68, 47.67, 40.38, 50.24 |
| `UA-12` | Dnipropetrovska oblast | Дніпропетровська область | UA12 | 1 | 32.959397, 47.456514, 36.936546, 49.193454 | 32.80, 47.30, 37.09, 49.35 |
| `UA-14` | Donetska oblast | Донецька область | UA14 | 6 | 36.541782, 46.864864, 39.090939, 49.237605 | 36.39, 46.71, 39.25, 49.39 |
| `UA-18` | Zhytomyrska oblast | Житомирська область | UA18 | 1 | 27.186381, 49.583541, 29.735193, 51.681864 | 27.03, 49.43, 29.89, 51.84 |
| `UA-21` | Zakarpatska oblast | Закарпатська область | UA21 | 1 | 22.137078, 47.896432, 24.627089, 49.097284 | 21.98, 47.74, 24.78, 49.25 |
| `UA-23` | Zaporizka oblast | Запорізька область | UA23 | 14 | 34.139283, 46.264447, 37.244555, 48.143880 | 33.98, 46.11, 37.40, 48.30 |
| `UA-26` | Ivano-Frankivska oblast | Івано-Франківська область | UA26 | 1 | 23.544621, 47.724060, 25.653022, 49.559353 | 23.39, 47.57, 25.81, 49.71 |
| `UA-30` | Kyiv | Київ | UA80 | 1 | 30.236491, 50.213303, 30.826537, 50.590758 | 30.08, 50.06, 30.98, 50.75 |
| `UA-32` | Kyivska oblast | Київська область | UA32 | 7 | 29.267282, 49.178566, 32.161006, 51.553080 | 29.11, 49.02, 32.32, 51.71 |
| `UA-35` | Kirovohradska oblast | Кіровоградська область | UA35 | 1 | 29.749390, 47.748902, 33.893760, 49.246188 | 29.59, 47.59, 34.05, 49.40 |
| `UA-40` | Sevastopol | Севастополь | UA85 | 4 | 33.431322, 44.495875, 33.621891, 44.647505 | 33.28, 44.34, 33.78, 44.80 |
| `UA-43` | Autonomous Republic of Crimea | Автономна Республіка Крим | UA01 | 138 | 32.479925, 44.386411, 36.646226, 46.229699 | 32.32, 44.23, 36.80, 46.38 |
| `UA-46` | Lvivska oblast | Львівська область | UA46 | 1 | 22.640710, 48.718300, 25.426929, 50.648927 | 22.49, 48.56, 25.58, 50.80 |
| `UA-48` | Mykolaivska oblast | Миколаївська область | UA48 | 6 | 30.206640, 46.372599, 33.183583, 48.232284 | 30.05, 46.22, 33.34, 48.39 |
| `UA-51` | Odeska oblast | Одеська область | UA51 | 3 | 28.212889, 45.205561, 31.305053, 48.233298 | 28.06, 45.05, 31.46, 48.39 |
| `UA-53` | Poltavska oblast | Полтавська область | UA53 | 1 | 32.084138, 48.723054, 35.490682, 50.553599 | 31.93, 48.57, 35.65, 50.71 |
| `UA-56` | Rivnenska oblast | Рівненська область | UA56 | 1 | 25.084089, 50.002946, 27.729880, 51.949713 | 24.93, 49.85, 27.88, 52.10 |
| `UA-59` | Sumska oblast | Сумська область | UA59 | 1 | 32.942484, 50.109657, 35.692727, 52.366851 | 32.79, 49.95, 35.85, 52.52 |
| `UA-61` | Ternopilska oblast | Тернопільська область | UA61 | 1 | 24.717722, 48.507544, 26.443789, 50.266828 | 24.56, 48.35, 26.60, 50.42 |
| `UA-63` | Kharkivska oblast | Харківська область | UA63 | 1 | 34.856180, 48.531454, 38.093697, 50.459510 | 34.70, 48.38, 38.25, 50.61 |
| `UA-65` | Khersonska oblast | Херсонська область | UA65 | 4 | 31.511624, 45.822330, 35.277659, 47.599993 | 31.36, 45.67, 35.43, 47.75 |
| `UA-68` | Khmelnytska oblast | Хмельницька область | UA68 | 1 | 26.132702, 48.451096, 27.898656, 50.594694 | 25.98, 48.30, 28.05, 50.75 |
| `UA-71` | Cherkaska oblast | Черкаська область | UA71 | 1 | 29.605943, 48.451988, 32.892619, 50.228609 | 29.45, 48.30, 33.05, 50.38 |
| `UA-74` | Chernihivska oblast | Чернігівська область | UA74 | 1 | 30.484425, 50.345666, 33.500672, 52.379371 | 30.33, 50.19, 33.66, 52.53 |
| `UA-77` | Chernivetska oblast | Чернівецька область | UA73 | 1 | 24.908426, 47.725017, 27.533350, 48.675838 | 24.75, 47.57, 27.69, 48.83 |

### What the boxes include

- Of 351 pairs, 58 raw rectangles and 75 padded rectangles overlap in positive area. In both cases, `UA-32`
  encloses the `UA-30` rectangle and `UA-43` encloses `UA-40`. Use boxes to fetch roads across edges.
  Use the source polygon or a reliable administrative ID to assign places. Deduplicate overlapping downloads
  by source, object type and ID.
- The Kyiv city outline fills a hole in Kyivska oblast. Two holes in the city are parts of the oblast.
  Four more parts of Kyivska match holes in Chernihivska. One part of Sevastopol fills a hole in Crimea.
  This accounts for eight rings. The ninth is in Donetska. Shapely 2.2.0 reports self-intersections in
  Donetska and Zaporizka. The extrema above use the untouched file. Review those shapes before clipping.
- [geoBoundaries](https://www.geoboundaries.org/) (opened, [gbOpen UKR ADM1](https://www.geoboundaries.org/api/current/gbOpen/UKR/ADM1/), [full file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/UKR/ADM1/geoBoundaries-UKR-ADM1.geojson),
  SHA-256 `4e6c81b6…02a49f7e`) represents 2017, built 2 November 2026. Its envelope is
  `22.137059, 44.184598, 40.2275801, 52.3791473`. The west, east and north edges differ by under 0.008°.
  Crimea's southern edge in that file extends 0.202° farther south. Its Sevastopol feature alone spans
  33.0912–33.9262° E. Substituting it would materially change the cut. HDX's own ADM0 agrees with ADM1 on
  all four edges.
- [Geofabrik's clipping polygon](https://download.geofabrik.de/europe/ukraine/ukraine.geojson) (opened) spans `22.13264, 44.00862, 40.23811, 52.38650`,
  consistent with the rounded `eu-ua` configuration. A comparison after in-memory geometry repair for this check alone
  found small portions of seven HDX units outside the clip. A larger box cannot recover omitted data. Check edge towns before release.
- HDX includes Crimea and Sevastopol separately. Its note about government code `UA8500000` under two
  parents concerns **ADM3**. It adds no first-level unit. The file groups islands with their parent units and
  supplies no separate overseas unit. Following [REGIONS.md](REGIONS.md), these observations describe the
  published geometries only. They imply nothing about territorial claims, control, access or safe routes.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). All successful downloads below were anonymous. Each **OSM** row
uses the same [Geofabrik Ukraine extract](https://download.geofabrik.de/europe/ukraine.html), OpenStreetMap contributors, ODbL 1.0.
The [JSON](regions-ua-proposed.json) links the exact files, listings, samples and licence texts.

| Layer | US source today | Proposed source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), EU and ESA / DLR and Airbus | WorldDEM-30 | opened, public AWS list and five TIFF headers |
| Water (`water.sqlite`) | USGS NHD | OSM river lines, water polygons and reservoirs | ODbL 1.0 | opened, national PBF |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM `waterway=dam` and `man_made=dyke` | ODbL 1.0 | opened, PBF. National engineering inventory not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover consortium](https://esa-worldcover.org/en/data-access), 2021 v200 | CC BY 4.0 | opened, public AWS lists and one TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Overture Maps Foundation](https://docs.overturemaps.org/guides/buildings/) or [Microsoft Global ML Building Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints), OSM heights | ODbL 1.0, direct Microsoft release CDLA Permissive 2.0 | opened, public indexes and byte samples. OSM height coverage not checked |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM names, Kartographia / OCHA ADM1 for boxes, StateGeoCadastre for spelling checks | ODbL 1.0, CC BY 3.0 IGO, CC BY version unspecified | opened, PBF, ZIP and CSV |
| Roads (base map) | OSM | OSM highways, access, bridges and ferries | ODbL 1.0 | opened, PBF. Road completeness not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM `addr:*` candidates | ODbL 1.0 | opened, PBF counts and Overture source list. Coverage by household not checked |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, shops and emergency tags | ODbL 1.0 | opened, PBF counts and Kyiv subset. Operational status not checked |

### What the downloads give us

**OpenStreetMap.** “Download OpenStreetMap for Ukraine | Geofabrik Download Server” redirected to the new
directory. Its `latest` link resolved to [ukraine-261227.osm.pbf](https://download.geofabrik.de/europe/ukraine/ukraine-261227.osm.pbf) (data through 27 December 2026,
21:21:36 UTC). The full file matched the [published MD5](https://download.geofabrik.de/europe/ukraine/ukraine-261227.osm.pbf.md5). SHA-256 `79edf91d…49f22822`.
[Taginfo](https://taginfo.geofabrik.de/europe:ukraine) was **not checked** (429). I counted tagged nodes, ways and relations directly with
pyosmium 4.4.0. These are counts across the extract, including any border overlap. A river can consist of
many ways, and an amenity can appear as both a point and a building.

| Tags | Objects | How to use them |
|---|---:|---|
| `natural=water` / `waterway=river` | 149,511 / 23,025 | Draw water and river segments. Neither establishes drinking-water quality. |
| `waterway=dam` / `man_made=dyke` | 4,729 / 404 | Map features only. No inspection, protection level or flood forecast. |
| `amenity=hospital` / `amenity=pharmacy` | 3,578 / 14,201 | Keep names and access information where available. |
| `amenity=drinking_water` | 2,393 | The regional builder downgrades `drinking_water=no` to `water_point`. Availability can change. |
| `amenity=shelter` | 10,395 | 3,153 also say `shelter_type=public_transport`. Do not present generic shelters as civil-protection sites. |
| `emergency=ambulance_station` / `emergency=defibrillator` | 254 / 71 | Count separately. The current regional builder skips the AED tag. |

[build_places_region.py](../tools/build_places_region.py) keeps weather shelters, basic huts and named shelters
without a type. It filters explicit bus shelters. It has no class for a verified air-raid shelter or a staffed
charging or warming point. An offline reader needs the source date, access details and a clear distinction
between a mapped facility and a service confirmed open. National AED, shelter and outage-service feeds were **not checked**
for redistribution. Leave those services out of the first build.

**Terrain.** The [AWS registry](https://registry.opendata.aws/copernicus-dem/) warns of incomplete public coverage. Intersecting one-degree
cell interiors with HDX ADM1 and comparing the [GLO-30 index](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/tileList.txt) gave 110/110 listed.
The union of the 27 padded rectangles intersects 129 cells, of which 126 are listed. `N44E032`, `N44E036`
and `N45E031` are absent. The latter two returned 404 at both 30 m and 90 m. The reason is **not checked**.
Keep missing cells as unknown. Five anonymous range requests including [Kyiv](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/Copernicus_DSM_COG_10_N50_00_E030_00_DEM/Copernicus_DSM_COG_10_N50_00_E030_00_DEM.tif) returned
206 and TIFF headers. No full rasters were read. The [COG documentation](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) explains why a tile
drops from 3,600 to 2,400 columns at 50° N. Read its geotransform. Roofs and tree canopy affect this surface model.

**Land cover.** All 20 three-degree WorldCover tiles over the polygons were listed (1,365,781,029 bytes).
The padded boxes touch 22 tiles, 21 listed, missing `N42E030`. An anonymous [N48E030 sample](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N48E030_Map.tif)
returned 206. The 10 m cropland class cannot supply the orchard, vineyard and berry kinds in
[build_crops.py](../tools/build_crops.py). Keep it as a separate land-cover proposal.

**Buildings.** The [Overture collection](https://stac.overturemaps.org/2026-12-16.0/buildings/building/collection.json) for 16 December 2026 marks buildings ODbL.
[Item 00246](https://stac.overturemaps.org/2026-12-16.0/buildings/building/00246/00246.json) has a box covering Kyiv and much more. A 64 KiB range returned
a Parquet header. Ukrainian rows were **not checked**. The [direct Microsoft index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv)
of 12 November lists 288 distinct Ukraine QuadKeys. In the first 64 KiB of compressed tile `120303211`,
697 complete polygons decoded and all had null heights. That single prefix cannot establish national height
coverage. Keep the two releases separate until their different Microsoft licence statements are reconciled.

### National records and access during martial law

- The Ministry of Digital Transformation's [portal](https://data.gov.ua/), [terms](https://data.gov.ua/pages/about) and [API documentation](https://data.gov.ua/api/docs)
  opened. Public reads need a named user agent, at most one request per second and no token. Check
  `organization.title`, `license_id` and `license_title` for each dataset. The footer defaults to CC BY 4.0
  unless otherwise stated. The API describes this for new datasets.
- [Law 2939-VI, article 10¹](https://data.rada.gov.ua/ogd/zak/perv/text/d343023.htm) (opened, Rada open-data copy) allows reuse of public information
  released as open data, including commercial use and combination, with a source reference. The Cabinet sets
  publication requirements. [Resolution 835](https://www.kmu.gov.ua/npas/248573101) of 21 October 2015 (opened, original §17) calls for a link
  to the publisher's open-data page. Publication rules alone do not establish rights to an unpublished register.
- The [State Register of Geographical Names](https://geonames.land.gov.ua/) and its [data.gov.ua record](https://data.gov.ua/dataset/869fe510-26dd-4456-a64d-4964038618fc) opened.
  The [administrative CSV](https://data.gov.ua/dataset/553987c7-9db2-46d0-ae18-dd645bd40ed9/resource/a9c6ce26-6c41-40e4-95a8-d00cd0b48996/download/administrativeterritorialobjectsukraine.csv) labelled 20 January 2025 had 48,342 rows excluding the header,
  including a test row `А-0` and 8,070 rows marked `не існує`. The [schema](https://data.gov.ua/dataset/553987c7-9db2-46d0-ae18-dd645bd40ed9/resource/59aed268-653f-41ab-8dd6-ffa107c0f27f/download/schema.csv) pairs
  `NAMEOBJECT` with `NAMEOBJLAT` and gives region and district but no coordinates. Among settlement rows marked
  `існує`, 119 are called Іванівка. Never join on name alone. The dataset says Creative Commons Attribution
  and links to [several versions](https://opendefinition.org/licenses/cc-by/). Use it to check spellings. It is **not usable as found** as a point layer.
- [Resolution 564](https://www.kmu.gov.ua/npas/deyaki-pitannya-vedennya-ta-funkcionuvannya-derzhavnogo-zemelnogo-kadastru-v-umovah-voyennogo-s564-070522?=print) of 7 May 2022 (opened, original §1, subparagraphs 4–6) suspends ordinary
  publication duties and limits cadastral vertex access during martial law and for one month afterwards.
  A [regional StateGeoCadastre notice](https://donetska.land.gov.ua/info/shhodo-vedennya-ta-funkczionuvannya-derzhavnogo-zemelnogo-kadastru-v-umovah-voyennogo-stanu/) dated 14 January
  2025 reports public cadastral map publication suspended. [Electronic services](https://e.land.gov.ua/) require sign-in.
  The [national geoportal documentation](https://nsdi.gov.ua/docs/about/) restricts wartime access to local self-government and
  central authorities (opened via web reader). The [public map](https://map.land.gov.ua/) and [geoportal](https://nsdi.gov.ua/) timed out
  here. A timeout alone says nothing about national availability. The [2026 agency report](https://land.gov.ua/vidbulosya-zasidannya-kolegiyi-derzhgeokadastru-pidbyto-pidsumky-diyalnosti-sluzhby-za-2026-rik-ta-vyznacheno-priorytety-na-2027-rik/) describes
  continued cadastral and metadata work. No anonymous licensed extract from either restricted service was
  verified. Both are **not usable as found**.
- Consolidated Cabinet texts on zakon.rada.gov.ua were **not checked** (403). The Cabinet links above are
  original publications. Recheck amendments and access terms before a build.

## How addresses are written

[Ukrposhta's envelope](https://www.ukrposhta.ua/content/doc/kutochok-spozhyvacha/Poriadok_napysannia_adresy_na_poshtovykh_vidpravlenniakh.pdf) and the [July 2023 UPU Ukraine sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/ukrEn.pdf) (both opened) put the
recipient first, street with house and apartment next, then locality, raion and oblast where relevant.
The **five-digit postcode** goes on its own line below. Add the country for international mail. Keep postcodes
as text, including the first zero. The UPU illustrates two groupings with `15432`. Read `15 / 4 / 32` as
province, town district and post office or rural post-office locality, or `15 / 432` as administrative
unit and urban post office. Store the five digits together. Neither prefix is a reliable ISO code.

The sender block in Ukrposhta's example includes

> вул. Хрещатик, 15, кв.2<br>
> м. Київ<br>
> 01001

- **Numbers.** The [Cabinet's Resolution 690](https://www.kmu.gov.ua/npas/pro-zatverdzhennya-poryadku-prisvoyennya-adres-obyektam-budivnictva-obyektam-neruhomogo-majna-i070721-690) and [numbering procedure](https://www.kmu.gov.ua/storage/app/uploads/public/60e/6e2/a30/60e6e2a30fc21069180535.doc) (opened, original
  publication of 7 July 2021) distinguish a house from a building section and apartment. Preserve `12-А`
  with its Ukrainian letter, a corner number like `12/14`, and `12, корпус 1` as distinct forms.
  Recognise `буд.` (будинок) and `кв.` (квартира). Keep the apartment as a qualifier when the only known
  coordinates are for the building.
- **Street types.** Match `вул.` / `вулиця`, `просп.` / `проспект` and `пл.` / `площа` as whole words.
  Accept punctuation and spacing variants. Keep numbers in street names. Use locality, district, oblast
  and postcode where supplied to rank repeated names.
- **Scripts.** Keep the source label and a case-folded search key in Unicode NFC. Preserve `і ї є ґ`, distinguish
  `г` from `ґ`, and match straight and typographic apostrophes. Generate a separate Latin key using the
  [Cabinet's transliteration table](https://www.kmu.gov.ua/npas/243262567) (Resolution 55, opened). І gives i. Initial ї and є give yi and ye,
  elsewhere i and ie. Ґ gives g, г gives h, зг gives zgh. The apostrophe and soft sign drop out only in
  transliteration. A Latin key cannot recover every Ukrainian spelling.
- **Aliases.** Prefer the Ukrainian name, then the official Latin form. Try legacy Russian forms and exonyms
  as lower-ranked queries for a known locality. Use these examples as tests. Avoid blanket substitutions.
  Keep sourced minority-language forms too, such as Berehove / Beregszász
  ([EC Country Compendium](https://knowledge-centre-translation-interpretation.ec.europa.eu/sites/default/files/ckeditor5-files/styleguide_english_dgt_country_compendium_en.pdf), opened). Index dated former street names separately where a source
  connects them. [build_places_region.py](../tools/build_places_region.py) puts only the first matching
  alternate language in `detail`. It checks English before Russian, with no explicit `name:uk` fallback.

| Display | Latin | Also try in search |
|---|---|---|
| Київ | Kyiv | Kiev, Киев |
| Львів | Lviv | Lvov, Львов |
| Одеса | Odesa | Odessa, Одесса |
| Харків | Kharkiv | Kharkov, Харьков |
| Дніпро | Dnipro | Dnepr, Днепр |

All five display/Latin pairs occur in the opened national CSV. Separate the city Дніпро from
Дніпропетровська область. The MFA's [CorrectUA page](https://mfa.gov.ua/en/correctua) was **search only** (403).

**Address points.** Ukraine's [Unified State Address Register](https://e-construction.gov.ua/ua/edini-derjavni-reestr-adres-jak-ukraiina-budue-cifrovu-osnovu-prostorovogo-rozvitku-i-mistobuduvannja) covers streets and building
numbers with spatial references. Its [28 October 2026 update](https://kadastr.gov.ua/news-page/4017810294574155585) reports over 8.1 million addresses
processed (both opened). This is an administrative progress count. I could verify neither an anonymous
point file nor its redistribution terms. The register is **not usable as found** for an offline pack.

The opened [Overture guide](https://docs.overturemaps.org/guides/addresses/) and [attribution list](https://docs.overturemaps.org/attribution/)
gave no identified Ukrainian address source. A country count was **not checked**. Treat this as **not usable as found** for Ukraine.

The OSM extract has 1,715,056 objects with a nonempty `addr:housenumber`. Of the 1,250,266
also carrying `addr:street`, 94,572 are nodes, 1,151,085 ways and 4,609 relations. Only 54,189 of the pairs
also have `addr:city`. A node-only importer would lose most candidates. These counts include possible duplicates
and give no measure of household coverage.

### What the current search does

I called [address_search.py](../engine/address_search.py) at `7abe0b4` with these inputs.

| Query | Observed result |
|---|---|
| `вул. Хрещатик, 15, кв.2, м. Київ, 01001` | Both normalizers return `15 2 01001`. The number-first test fails and `_parts_de` returns `None`. |
| `просп. Свободи, буд. 12-А, кв. 8` | Both reduce it to `12 8`, losing the suffix and the distinction between house and unit. |
| `01001 Київ` | `is_address_query` accepts it. `_parts` makes `01001` a house number with an empty street. |
| `Khreshchatyk, 15, Kyiv 01001` | `_parts_de` takes `01001` as the house number and folds `15 kyiv` into the street. |

`find_addresses` dispatches only US and `de-1` rules. [build_addresses.py](../tools/build_addresses.py)
selects `country = 'US'`, keeps five postcode characters and cuts the region to two. A later address proposal
needs a matching Ukrainian rule in builder and reader, a postcode-plus-place path and a full region ID.
Test the five pairs above, ambiguous settlements, letter suffixes, slash numbers and US/German regressions.

## Licences and attribution

Carry credits on the offline map and full notices with each pack. [MAP_CREDIT](../packaging/build_packs.py)
alone does not cover these sources. The following texts and links were **opened**. Keep independent sources
separate and check compatibility before merging databases.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**, database share-alike. Show “© OpenStreetMap contributors” and link
  [OSM copyright](https://www.openstreetmap.org/copyright). Name and link the licence in data distributions. Keep notices and offer the
  derivative database or machine-readable changes under §§4.4–4.6. See the [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  Overture's example is “© OpenStreetMap contributors, Overture Maps Foundation”. Check the upstream credits
  for the selected release. For the boundary comparison credit [geoBoundaries](https://www.geoboundaries.org/) (OpenStreetMap,
  Wambacher). Include “geoBoundaries https://www.geoboundaries.org/” in product credits if used.
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode)**, no share-alike. Retain the notices, identify changes and avoid implying
  endorsement. HDX gives no fixed sentence. The credit for these boxes is “Adapted from Ukraine - Subnational Administrative Boundaries (COD-AB, 11 November 2026), State Scientific Production Enterprise "Kartographia", via the OCHA Ukraine country office, published on HDX, https://data.humdata.org/dataset/cod-ab-ukr, CC BY 3.0 IGO https://creativecommons.org/licenses/by/3.0/igo/legalcode. Lastbook calculated ADM1 extents and padded boxes.”
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23)**, no share-alike. Article 6 requires the following credit for
  modified data and the disclaimer. Pass those obligations on to recipients.

  > produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

  > The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)**, no share-alike. Credit the provider, include source and licence links, keep
  supplied notices and identify edits. Cite [WorldCover 2021 v200](https://doi.org/10.5281/zenodo.7254221) and use its map credit
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”. For a Ukrainian portal record use the actual agency, title and linked source. No fixed
  sentence was found. Check the record's version and exceptions first.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/)**, no share-alike or fixed credit. Section 2.1 requires the agreement
  text when sharing data, including modifications. Microsoft's own README points here. Overture lists Microsoft
  under ODbL. Keep the licence evidence with the exact input.

## Suggested first pilot build

Start with **Kyiv city (`UA-30`)**. Sevastopol has the smallest raw rectangle, but its source extents differ
substantially. Kyiv is the next smallest, has a useful two-script test and exposes the city/oblast overlap
without requiring a national download on the reader's device.

**Measured with the existing builder** at `7abe0b4`, pyosmium 4.4.0 and the dated PBF above.
With `--region UA-30 --bbox=30.08,50.06,30.98,50.75` and an empty output directory, expect about
**1.50 MiB** for the two SQLite files on this input. Both passed SQLite integrity checks. Every stored
point was inside the padded box. The counts below are after the builder's deduplication.

| File | Rows | Inside Kyiv city | Outside the city | Bytes |
|---|---:|---:|---:|---:|
| `places.sqlite` | 1,567 | 727 | 840 | 368,640 |
| `national.sqlite` (pins only) | 10,434 | 7,010 | 3,424 | 1,200,128 |

Membership uses the stored point or area centroid against the original Kyiv polygon, boundary included.
The builder puts the region name into every place's detail. Without a membership check, even the
840 outside places get the city ID. Either label those records with their own region or
keep them only as surrounding context.

**Search test.** Direct SQLite `place_fts MATCH` queries show why the pilot needs both scripts.
`Київ` returned two city rows and two Старий Київ quarter rows. `Kyiv` returned only the two quarters
through “Old Kyiv”. Both city rows have “基辅” in `detail` because `local_name` tries Chinese first.
Neither `Kiev` nor `Киев` matched. These are index results. The app's ranking was **not checked**.

For a first builder PR, pin the PBF and HDX member hashes in the JSON, record source dates and use the exact
padded rectangle above. Reuse the place builder with a region-owned output directory. In that output, index
both Ukrainian and Latin names and keep the city distinct from the surrounding oblast. Require `Київ` and
`Kyiv` to find the city, and check a neighbouring town such as Бровари retains its own region. Test reruns
for duplicates and review same-name node and area pairs before merging records. Include a reproducible
receipt. Check that the source date and ODbL notice travel with the files. Keep the outputs local until
the maintainers decide how to integrate them.

Leave road rendering, routing, additional source licences, verified emergency services, building and terrain
tiles, crop classes, address indexes, Setup changes and publication for later work. The two databases supply only
a place finder and pins. A complete map also needs road features, a manifest and a packaging decision.
