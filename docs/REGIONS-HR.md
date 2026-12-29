# Detailed maps for Croatia

This is a proposal for discussion on **28 December 2026**. It follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md),
[the Netherlands](REGIONS-NL.md) and [the United Arab Emirates](REGIONS-AE.md). The recommendation is
**one Croatian map**, with a first trial limited to places and help points. The
[companion JSON](regions-hr-proposed.json) records the country and all 21 alternatives. No decision has been made.
No code reads this JSON, nothing here ships and the app, engine and packaging are unchanged.

## How things were checked

An AI assistant read the linked pages, licences and files on 28 December 2026 and ran the repository's existing
place builder with all downloads and outputs on a separate drive. **opened** means the named content was fetched and read, including just a
header where indicated. **search only** means a result was visible but the page could not be read.
**not checked** identifies a missing verification. A successful response from a viewer says nothing by itself
about permission to distribute its data. All working downloads below were tested without an account or API key.

Four findings shape the proposal.

- **One extract is manageable.** The [Geofabrik Croatia download](https://download.geofabrik.de/europe/croatia.html) was 203,296,238 bytes.
  Copying its place and help rows into 21 padded county boxes would store 2.60 times as many rows as the extract.
- **The coast changes the cut.** The land curves around Bosnia and Herzegovina. A rectangle takes in much of the
  Adriatic as well. Keep the country extract, its island connections and both approaches to the Pelješac bridge.
- **Croatia has a national address file.** The anonymous ZIP contained 1,684,554 address members. Its open-data
  record and its download feed disagree about access. Leave that file out pending clarification.
- **The official water file is useful on its own.** It contains 1,103 combined dam-or-weir features. Counting
  them all as dams would overstate what the source tells us.

## What a region is

The [Ministry's description of regional government](https://mpudt.gov.hr/sustav-lokalne-i-podrucne-regionalne-samouprave-23640/23640) (opened) gives 20 counties (*županije*) and
the City of Zagreb (*Grad Zagreb*), which exercises both city and county functions. Zagreb County and the city
are separate units. Use the country for installation and keep those 21 units for labels, checks and possible
future cuts.

### What the alternatives would copy

I counted each point stored by [build_places_region.py](../tools/build_places_region.py) once per containing
rectangle, including its edges. The input is the full dated extract, including any border fringe. Every option
uses the padded boxes below. A repeated row is counted once in that column however many boxes it hits.

| Cut | Place copies | Help-point copies | Rows in multiple boxes | Rows outside all boxes | Copies per input row |
|---|---:|---:|---:|---:|---:|
| One country | 26,947 | 13,869 | 0 | 0 | 1.00× |
| Adriatic and inland | 34,988 | 18,512 | 12,684 | 0 | 1.31× |
| 21 first-level units | 68,000 | 37,934 | 33,417 | 18 | 2.60× |

The two-map test groups the seven counties with an Adriatic coast (`08`, `09`, `13`, `15`, `17`, `18`, `19`)
and the other fourteen units. Its rectangles overlap from 14.81° to 18.69° E and 44.69° to 45.83° N.
These are planning groups without ISO codes. County boxes intersect in 42 of 210 pairs before padding and 63
afterwards, counting positive area only. The padded Zagreb County box contains the city's entire padded box.
The padded Varaždin box contains the raw Međimurje box too.

This comparison measures duplication for two point tables. It cannot predict road, raster or building storage.
If the full national pack proves too large, test two cuts by membership and retain connecting ways and ferry
routes across the seam. Never use the national rectangle alone to select mainland rows from a world dataset.

### Codes

The [ISO 3166-2 Newsletter II-3, Croatia table](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf) (opened with a web reader) and a
[secondary list](https://en.wikipedia.org/wiki/ISO_3166-2:HR) (opened) agree with all 21 `shapeISO` fields. The
[current ISO browsing platform](https://www.iso.org/obp/ui/#iso:code:3166:HR) was **search only** after an HTTP 403 challenge.
Use `HR` for the country and `HR-01` through `HR-21` for subdivisions, preserving both digits.

- At `a6f85ba`, I compared `HR`, all 21 full codes and all 21 suffixes against the 52 entries in each of
  [STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py). **No collisions.**
  Numeric suffixes alone lack the country and fail the two-capital address rule.
- The [European country list](../packaging/europe-countries.json) already maps **`eu-hr`** to Croatia,
  ISO `HR`, extract `croatia`. Reuse that packaging ID. The [publication list](../packaging/country-publication.json)
  is empty. A country needs opt-in and [coverage checks](../packaging/state_maps.py) before publication.
- `HR.sqlite` fits the address index ID in [manifest.py](../engine/setup/manifest.py) and the carry-over
  filenames in [install.py](../engine/setup/install.py). `HR-21.sqlite` and `eu-hr.sqlite` do not.
  A valid filename alone does not enable Croatian search.

### Boxes

The full [geoBoundaries gbOpen HRV ADM1 GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/HRV/ADM1/geoBoundaries-HRV-ADM1.geojson) and its
[metadata](https://www.geoboundaries.org/api/current/gbOpen/HRV/ADM1/) were **opened**. The snapshot is `HRV-ADM1-27960609`, from OpenStreetMap via
Wambacher under ODbL 1.0. It represents **2017**, built 6 November 2026. SHA-256 `a9c6bb80…1dc821fd`
(full digest in JSON), 6,643,071 bytes. I took the extrema of all 238,909 coordinate pairs in CRS84.
The 107 pieces count Polygon members across 21 features, before any union. Names in English follow the file.

Boxes are **west, south, east, north** in degrees. Combine raw boxes first, subtract 0.15° west and south,
add 0.15° east and north, then round outward to 0.01° using decimal arithmetic. The margin comes from
[`map_sets.state`](../derived/packs/pack-spec.json). The rounding follows the proposals.
[build_packs.py](../packaging/build_packs.py) adds the margin without that rounding.

| Code | Name | Croatian | Pieces | Raw box | With 0.15° margin |
|---|---|---|---:|---|---|
| `HR` | Croatia | Hrvatska | 107 | 13.4896679, 42.3921674, 19.4470842, 46.555029 | 13.33, 42.24, 19.60, 46.71 |
| `HR-01` | Zagreb County | Zagrebačka županija | 1 | 15.3227524, 45.4653678, 16.7108588, 46.0695048 | 15.17, 45.31, 16.87, 46.22 |
| `HR-02` | Krapina-Zagorje | Krapinsko-zagorska županija | 1 | 15.5961165, 45.9038397, 16.2527709, 46.2783206 | 15.44, 45.75, 16.41, 46.43 |
| `HR-03` | Sisak-Moslavina | Sisačko-moslavačka županija | 1 | 15.7675521, 44.9956636, 17.1928593, 45.6704006 | 15.61, 44.84, 17.35, 45.83 |
| `HR-04` | Karlovac | Karlovačka županija | 2 | 14.9634785, 44.8866602, 15.9250366, 45.7625465 | 14.81, 44.73, 16.08, 45.92 |
| `HR-05` | Varaždin | Varaždinska županija | 1 | 15.8715045, 46.0097384, 16.7619043, 46.4052022 | 15.72, 45.85, 16.92, 46.56 |
| `HR-06` | Koprivnica-Križevci | Koprivničko-križevačka županija | 1 | 16.3416995, 45.8841833, 17.3062389, 46.3552104 | 16.19, 45.73, 17.46, 46.51 |
| `HR-07` | Bjelovar-Bilogora | Bjelovarsko-bilogorska županija | 1 | 16.4890336, 45.4706157, 17.498959, 46.0905172 | 16.33, 45.32, 17.65, 46.25 |
| `HR-08` | Primorje-Gorski Kotar | Primorsko-goranska županija | 17 | 14.107188, 44.4406776, 15.2277504, 45.6729436 | 13.95, 44.29, 15.38, 45.83 |
| `HR-09` | Lika-Senj | Ličko-senjska županija | 2 | 14.7322121, 44.2704727, 16.1411255, 45.1236372 | 14.58, 44.12, 16.30, 45.28 |
| `HR-10` | Virovitica-Podravina | Virovitičko-podravska županija | 1 | 17.1139238, 45.4725567, 18.0732689, 45.9960781 | 16.96, 45.32, 18.23, 46.15 |
| `HR-11` | Požega-Slavonia | Požeško-slavonska županija | 1 | 16.9288964, 45.1823804, 18.1115591, 45.5814187 | 16.77, 45.03, 18.27, 45.74 |
| `HR-12` | Brod-Posavina | Brodsko-posavska županija | 1 | 17.076453, 45.0436482, 18.5723722, 45.3928924 | 16.92, 44.89, 18.73, 45.55 |
| `HR-13` | Zadar County | Zadarska županija | 26 | 14.5822937, 43.8456715, 16.2192131, 44.5386184 | 14.43, 43.69, 16.37, 44.69 |
| `HR-14` | Osijek-Baranja | Osječko-baranjska županija | 1 | 17.8841419, 45.209935, 19.1023716, 45.9180493 | 17.73, 45.05, 19.26, 46.07 |
| `HR-15` | Šibenik-Knin | Šibensko-kninska županija | 18 | 15.2204848, 43.4867718, 16.5447328, 44.2197912 | 15.07, 43.33, 16.70, 44.37 |
| `HR-16` | Vukovar-Syrmia | Vukovarsko-srijemska županija | 1 | 18.4955241, 44.8498014, 19.4470842, 45.4891528 | 18.34, 44.69, 19.60, 45.64 |
| `HR-17` | Split-Dalmatia | Splitsko-dalmatinska županija | 12 | 15.725228, 42.9534249, 17.4490613, 43.974109 | 15.57, 42.80, 17.60, 44.13 |
| `HR-18` | Istria | Istarska županija | 5 | 13.4896679, 44.766083, 14.2285548, 45.5199807 | 13.33, 44.61, 14.38, 45.67 |
| `HR-19` | Dubrovnik-Neretva | Dubrovačko-neretvanska županija | 12 | 16.4871692, 42.3921674, 18.5338663, 43.1774762 | 16.33, 42.24, 18.69, 43.33 |
| `HR-20` | Međimurje | Međimurska županija | 1 | 16.2408179, 46.2907027, 16.8532044, 46.555029 | 16.09, 46.14, 17.01, 46.71 |
| `HR-21` | City of Zagreb | Grad Zagreb | 1 | 15.7736053, 45.6142055, 16.2269382, 45.9691466 | 15.62, 45.46, 16.38, 46.12 |
| | Adriatic group | | | 13.4896679, 42.3921674, 18.5338663, 45.6729436 | 13.33, 42.24, 18.69, 45.83 |
| | Inland group | | | 14.9634785, 44.8498014, 19.4470842, 46.555029 | 14.81, 44.69, 19.60, 46.71 |

**Cross-checks (opened).** The [Natural Earth 1:10m country file](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson) gives
`13.501475, 42.416327, 19.407838, 46.546979` for `ADM0_A3=HRV`. Its largest difference is about 0.0393° on the
east edge. [Geofabrik's extract polygon](https://download.geofabrik.de/europe/croatia/croatia.geojson) spans `13.089160, 42.164830, 19.459970, 46.557560`.
The existing `eu-hr` box is that extent to four decimals (`13.0892, 42.1648, 19.46, 46.5576`) before
the packaging margin. Retain the extract cut. The table above measures administrative geometry separately.

The official [Upravne jedinice feed](https://geoportal.dgu.hr/services/atom/au/xml) declares `13.2858, 42.3982, 19.6392, 46.5321`.
That metadata extends west and east of the padded proposal and stops short in the north. Only the ZIP directory
and a sample of `AdministrativeUnit.gml` were opened. Recompute the official polygons before using them to clip
data. The declared rectangle alone would miss northern vertices.

**Border and island checks.** The [European Commission](https://ec.europa.eu/regional_policy/whats-new/newsroom/27-07-2022-bridging-gaps-with-eu-funds-the-inauguration-of-the-peljesac-bridge-in-croatia_en) (opened) describes how Bosnia and
Herzegovina's Neum corridor interrupts the coastal land route to Dubrovnik. The bridge to the Pelješac peninsula
provides a road connection within Croatia. The extract has `bridge=yes` trunk ways `1025189044` and
`1118026914` named *Pelješki most*. A road build should test both approaches. The 2017 outline predates the bridge.

The [government island programme](https://hrvatskiotocniproizvod.gov.hr/en) (opened) counts 1,244 **islands, islets, rocks and reefs**
together, 53 permanently inhabited. A polygon count cannot test completeness. For example, the extract's
Palagruža dwelling at 16.2594947, 42.3923768 is just 0.0002094° north of the country box's
raw southern edge. It falls outside **every** padded county box, as do Mala Palagruža and the islet of Jabuka.
Of the 18 missing places, 15 are islets, two are archipelagos and one is that dwelling. This includes fringe
objects and does not assign sovereignty. Check remote features and ferry landings individually. Karlovac has a second
small detached part near 15.30° E, 45.69° N in this file. No legal status follows from that geometry.
The [Danube border with Serbia](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=oj%3AJOC_2014_343_R_0001) and [Slovenia land and sea case](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A62018CJ0457_RES) are documented
historical issues (opened). These boxes express no position on delimitation. Present-day settlement of those
issues and any additional enclaves were **not checked**. No separate overseas pack is proposed.

## Sources, layer by layer

OSM means OpenStreetMap contributors via Geofabrik. DGU is the State Geodetic Administration (*Državna geodetska
uprava*). OD is Croatia's *Otvorena dozvola*. Each **opened** check describes the actual response. HTTP 206
means a partial read. The JSON carries the exact download URLs, licence links and hashes for the complete inputs.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | DGU [Visine INSPIRE](https://registri.nipp.hr/izvori/455), Copernicus GLO-30 as fallback | OD, WorldDEM-30 | **opened** · GML and [DGU TIFF](https://geoportal.dgu.hr/services/atom/RH_ELEV_17.tif) headers 206, unsigned AWS TIFF 206 |
| Water (`water.sqlite`) | USGS NHD | DGU [Hidrografija INSPIRE](https://data.gov.hr/ckan/dataset/hidrografija-inspire), OSM for base water | OD, ODbL 1.0 | **opened** · complete hydrography ZIP and PBF 200 |
| Dams and flood defences (`water.sqlite`) | USACE NID | DGU [Hydrography](https://geoportal.dgu.hr/services/atom/hy-p/en.xml), separate dam/weir and embankment features | OD | **opened** · counted ZIP members' features, no engineering inventory inferred |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM vineyards and orchards, DGU [land cover](https://registri.nipp.hr/izvori/1139) or ESA WorldCover for broad classes | ODbL 1.0, OD, CC BY 4.0 respectively | **opened** · PBF 200, DGU ZIP and ESA TIFF samples 206 |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM footprints and explicit heights, compare [DGU topographic buildings](https://registri.nipp.hr/izvori/1138) | ODbL 1.0, OD | **opened** · PBF 200, ZIP sample 206 with `Building.gml`. Heights and completeness **not checked** |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM names and islands, DGU [Upravne jedinice INSPIRE](https://registri.nipp.hr/izvori/446) for administrative context | ODbL 1.0, OD | **opened** · PBF trial, DGU ZIP ranges 206 |
| Roads and base map | OSM | OSM streets, bridges and ferry links, DGU [transport networks](https://registri.nipp.hr/izvori/1142) for comparison | ODbL 1.0, OD | **opened** · PBF and road ZIP sample (`RoadArea.gml`). Connectivity **not checked** |
| Addresses (`addresses/HR.sqlite`) | Overture Maps, US filter | DGU [Adrese INSPIRE](https://data.gov.hr/ckan/en/dataset/adrese-inspire) on hold, partial OSM `addr:*` as fallback | OD record with conflicting feed, ODbL 1.0 | **opened** · both full files 200. No Croatian index built |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, emergency and shelter tags | ODbL 1.0 | **opened** · PBF 200 and local SQLite counts below |

### DGU and the national registers

[Geoportal DGU](https://geoportal.dgu.hr/) and [Uređena zemlja](https://oss.uredjenazemlja.hr/) returned JavaScript
shells (**opened** shells only). The NIPP home page timed out, but the [NIPP register](https://registri.nipp.hr/izvori/442) and the
[keyless ATOM catalogue](https://geoportal.dgu.hr/services/atom/xml) both opened. Use the individual records. The
[Registar prostornih jedinica](https://registri.nipp.hr/izvori/8) covers boundaries, settlements, streets, house numbers and postal areas.
The [original RPJ WFS](https://registri.nipp.hr/izvori/414) requires an agreement for eligible public authorities. **Not usable as found.**
[Državna geodetska uprava - Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596) (opened)
lists high-value datasets including addresses, buildings, elevation and hydrography. DGU explicitly offers
the address feed to anonymous users and gives OD terms for reuse. Check each release's metadata too.

- **Relief and imagery (opened).** The [elevation feed](https://geoportal.dgu.hr/services/atom/el-cov/xml) lists 82 GeoTIFFs. The first sampled
  grid uses EPSG:3045 at about 20 m spacing. Check vertical datum, holes and seams before resampling. The
  separate [DMR WCS](https://registri.nipp.hr/izvori/440) has restrictions and is **not usable as found**. DGU's
  [2025/26 orthophoto WMS](https://registri.nipp.hr/izvori/1988) lists OD. Anonymous capabilities opened. The separate 2019/20 WCS is listed for registered users.
  Bulk imagery **not checked**.
  Do not point the offline client at a view service. The [Copernicus fallback](https://registry.opendata.aws/copernicus-dem/) is a surface model
  including buildings and tree canopy. The public list contains 34 of 35 one-degree tile origins N42–46 × E013–019.
  N43 E014 is absent. A missing tile over sea alone says little about land coverage.
- **Place names (opened).** The [Registar geografskih imena - ATOM INSPIRE](https://transformiraj.nipp.hr/services/bsp/org.9.1b49fe7f-bc6d-4049-beb4-78db1ea67734/service/atom/id_predefined_dataset)
  describes named points, spelling, language, status and feature type. The anonymous GML request returned
  2,048 bytes (206, EPSG:3765 per feed). Despite the general OD statement, the [dataset metadata](https://transformiraj.nipp.hr/services/bsp/org.9.1b49fe7f-bc6d-4049-beb4-78db1ea67734/md/dataset/dataset1)
  says the terms of use are unknown. **Not usable as found** until the specific grant is clear.
- **Buildings (opened).** Keep the topographic ZIP distinct from the [cadastral polygons](https://registri.nipp.hr/izvori/1709).
  The [cadastral WFS record](https://registri.nipp.hr/izvori/1711) names OD but its capabilities timed out twice. Anonymous features
  **not checked**. Choose one footprint per source area after checking overlaps and CRS.
- **Water (opened).** The [national ZIP](<https://geoportal.dgu.hr/services/atom/INSPIRE_Hydro_Physical_Waters_(HY-P).zip>) contains ten GML files. In the
  8 April 2024 data (EPSG:3035) I counted 546,143 watercourse members (513,912 lines and 32,231 surfaces),
  11,255 standing-water surfaces, 1,103 `DamOrWeir` members (1,076 lines and 27 surfaces) and 231,353
  `Embankment` lines. Keep intermittent flow, distinguish barriers from reservoirs and retain the combined
  class until a subtype is known. These features cannot establish potability, dam condition or flood protection.
  The feed lists 268,194,175 bytes, the ZIP actually returned 268,459,052. Pin the downloaded bytes.
- **Flood scenarios (opened).** [Hrvatske vode](https://www.voda.hr/hr/geoportal) describes probability and failure scenarios. Its
  [WMS capabilities](https://servisi.voda.hr/wms?service=WMS&version=1.3.0&request=GetCapabilities) expose surface water and flood layers.
  The [2019 record](https://registri.nipp.hr/izvori/933) links to a 404. `AccessConstraints=NONE` on a view service does not establish
  an open redistribution licence. **Not usable as found.**
- **Crops (opened).** The PBF contains 34,802 `landuse=orchard` and 13,108 `landuse=vineyard` objects.
  Do not infer the crop species. [APPRRR's ARKOD](https://www.apprrr.hr/prostorni-podaci-servisi/) returned SQLite GeoPackage headers for the weekly
  file and the 2025 archive. The [2026 codebook](https://www.apprrr.hr/wp-content/uploads/2026/09/Sifrarnik_2026.xlsx) distinguishes vineyard
  (410), cleared vineyard (411), olive grove (421) and orchard (422). [Current terms](https://registri.nipp.hr/izvori/44) call for
  agreements, and WFS access requires approval. The [2025 archive record](https://registri.nipp.hr/api/izvori/2104/pdf/)
  says no conditions, but I found no explicit open redistribution licence for either geometry file. **Not usable as found.** OD on statistical tables does not transfer to parcels.
  [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access) is a 10 m alternative for land cover only. Its
  [manual, table 3](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) puts annual crops in class 40 and woody crops under tree or
  shrub cover. Do not turn either into vineyard, orchard or berry pins.

### Help points

I counted tagged OSM nodes, ways and relations in the whole [27 December extract](https://download.geofabrik.de/europe/croatia/croatia-261227.osm.pbf) before any filters.
These counts include the fringe and can include multiple objects for one site. The second column of figures
counts actual stored rows after the regional builder's class rules and SQLite deduplication.

| OSM tag | Extract objects | Stored class and rows |
|---|---:|---|
| `amenity=hospital` | 90 | hospital 89 |
| `amenity=clinic` | 320 | clinic 320 |
| `amenity=doctors` | 538 | doctors 538 |
| `amenity=pharmacy` | 920 | pharmacy 920 |
| `amenity=police` | 295 | police 295 |
| `amenity=fire_station` | 688 | fire_station 688 |
| `emergency=ambulance_station` | 28 | ambulance_station 25 |
| `amenity=fuel` | 982 | fuel 982 |
| `amenity=drinking_water` | 1,091 | drinking_water 1,090 |
| `amenity=shelter` | 1,861 | shelter 307, including selected huts |
| `amenity=ferry_terminal` | 325 | no corresponding class |
| `emergency=defibrillator` | 109 | no corresponding class |

Of the shelters, 1,208 have `shelter_type=public_transport`. Retain the builder's filter. A bus stop gives
no evidence of an emergency refuge. The builder also separates water tanks from drinking water. AED access,
opening hours, operating status and actual emergency departments were **not checked**.

[Civil Protection](https://civilna-zastita.gov.hr/podrucja-djelovanja/zastita-i-spasavanje/sustav-112/112) and [HGSS](https://hgss.hr/kontakt/) confirm **112** (opened).
The [HGSS directory](https://hgss.hr/stanice/) lists 25 mountain rescue stations. It supplies neither a verified open bulk licence
nor evidence of permanent staffing at every point. The [HZHM AED map](https://www.hzhm.hr/mreza-avd-uredaja-u-republici-hrvatskoj/) is publicly viewable, but
[its terms](https://www.hzhm.hr/uvjeti-koristenja/) restrict commercial reuse (opened). These are references only, **not usable as found**
as offline POI feeds. No emergency content changes are proposed.

## How addresses are written

[Hrvatska pošta](https://www.posta.hr/primjeri-pravilnog-adresiranja/274), its [addressing leaflet](https://www.posta.hr/UserDocsImages/posta/Dokumenti/2021/HP_pravilno%20adresiranje_a4_v04.pdf), the [UPU Croatia sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/hrvEn.pdf) (May 2014)
and [numbering rules, articles 12–13 and 17–18](https://narodne-novine.nn.hr/clanci/sluzbeni/2022_10_117_1798.html) were **opened**.

- On domestic mail put the recipient first, then the settlement if different from the delivery office, the street
  or square and house number, then five unbroken digits and the delivery office in capitals. Keep a settlement
  name where there is no street. Examples for parsing are `Ilica 12, 10000 ZAGREB` and
  `Trg bana Josipa Jelačića 1, 10000 ZAGREB`. The postcode file also contains `21000 SPLIT` and
  `20000 DUBROVNIK`. Accept the incoming international form `HR-10000` and a country line.
- Keep the complete number as text. `22A` and `16/1` can be building identifiers. In the UPU example
  `Krapinska 17/I stan 4`, the floor and apartment qualify number 17. Preserve both fields without replacing
  the house number. For unnumbered sites, including rural searches, accept `bb` or `b.b.` (*bez broja*,
  [documented legacy usage](https://glas-slavonije.hr/osijek/2018/11/27/nije-b-b-ali-je-ipak-bez-broja-38130/), opened). Offer place or street matches without inventing house zero.
- Preserve **č ć đ š ž** in the displayed name. Index a second spelling with `č/ć → c`, `š → s`, `ž → z`
  and both `đ → d` and `đ → dj`. Rank the exact name first. Preserve attested bilingual names, for example
  [Rovinj / Rovigno and Ulica Andree iz Bala / Via Andrea da Valle](https://www.rovinj-rovigno.hr/wp-content/uploads/2025/04/Rjesenje-o-odredivanju-birackih-mjesta.pdf) (opened). The place builder's
  `local_name` selects one alias and skips `name:hr` and `name:it` as explicit alternatives.

### What the address download actually contains

[Adrese INSPIRE - Dataset - CKAN](https://data.gov.hr/ckan/en/dataset/adrese-inspire) and [NIPP](https://registri.nipp.hr/izvori/447) identify OD. The
[ATOM feed](https://geoportal.dgu.hr/services/atom/ad/xml) explicitly cites restricted public access under INSPIRE Article 13(1)(e).
All three were **opened**. The [27 December ZIP](<https://geoportal.dgu.hr/services/atom/INSPIRE_Addresses_(AD).zip>) downloaded with
no credentials (90,192,367 bytes, SHA-256 `be67cef2…6544ea79`). **Hold redistribution until DGU resolves
the conflicting notices.** Public access alone cannot resolve them.

I counted `wfs:member` elements in each file. `Address.gml` contains 1,684,554 members despite a header
saying `numberReturned=10000`. The other files contain 54,480 thoroughfare names, 6,760 administrative names
and 900 postal descriptors. There are 288,174 `addressNumberExtension` occurrences. These counts describe the
snapshot. Uniqueness, all joins and geocoding accuracy were **not checked**.

Match each `ad:component` XLink fragment to `gml:id`. For `Address.2010882620` the links resolved to
Brežna ulica, settlement Andraševec, postal office 49243 Oroslavje and Republika Hrvatska. The point uses
EPSG:3035. Transform to longitude and latitude with the declared axis order and check against known places.
`Address.2010883020` separates 45 and A. `Address.2010883900` separates 117 and a second extension 1
for `117/1`. Build from the locator types, preserving the original string.

For comparison I counted 277,326 OSM objects with a nonempty `addr:housenumber`, of which 236,728 also have
`addr:street`, 37,859 `addr:place` and 121,211 `addr:postcode`. These subsets overlap. There are 274
`bb` values after ignoring case, dots and surrounding spaces. The OSM and RPJ counts use different units
and extents, so their ratio would give a misleading coverage estimate.

### Current search behaviour

Direct calls to [address_search.py](../engine/address_search.py) at `a6f85ba` gave these results.

| Query | Observed reading |
|---|---|
| `Ilica 12 A, 10000 Zagreb` | `is_address_query` is false. `_parts_de` gets 12A, 10000 and Zagreb, but searches only German indexes. |
| `Trg bana Josipa Jelačića 1, 10000 Zagreb` | Both normalizers split the surname into `jela i a`. |
| `10000 Zagreb` | The US path reads house 10000 and street Zagreb. The postcode-and-place exception checks German indexes. |
| `Ilica 12, HR-10000 Zagreb` | `_parts_de` reads 10000 as the house. |
| `Ilica 12/1, 10000 Zagreb` or `Ilica 12, stan 3` | The German parser chooses 1 or 3 respectively. |
| `Selo bb` or `Selo bb, 21000 Split` | No German parts for the first, house 21000 for the second. |

`find_addresses` dispatches only to `us` (also the default) and `de-1`. [build_addresses.py](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, takes five postcode characters and truncates the region to two.
A future `hr-1` rule needs the full locator, postcode and place fields above. Test both sides of each alias.
In the separate trial `place_fts` table, `Cakovec` found Čakovec and `Zupanja` found Županja.
`Đakovo` matched, while neither `Dakovo` nor `Djakovo` did. Those are direct SQLite searches, outside the app.

## Licences and attribution

These texts and the dataset-specific records above were **opened**. Keep the notices with the offline files.
Separate source databases make the origin and terms of each layer easier to preserve.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), database share-alike.** Use “[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)” on the map,
  name and link the licence in the data, retain notices and offer the derivative database or machine-readable
  changes including additional contents as required by §§4.2–4.6. Follow the [OSMF display guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  Credit Geofabrik for the extract and geoBoundaries / Wambacher for the administrative source. The HRV record
  specifically names ODbL.
- **[Otvorena dozvola](https://data.gov.hr/otvorena-dozvola), no share-alike.** The portal returned a shell. The governing
  [NN 67/2017, article 5 and Annex I](https://narodne-novine.nn.hr/clanci/sluzbeni/full/2017_07_67_1577.html) permits reuse and modification, including commercial
  redistribution. Keep the provider's source statement and last modification date where supplied, authority name,
  published dataset URI, OD mark and licence link. If no source statement is supplied, use
  “Sadrži informacije tijela javne vlasti u skladu s Otvorenom dozvolom”. Identify modifications and avoid implying endorsement.
- **[WorldDEM-30, article 6](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), no share-alike.** For modified GLO-30 tiles use
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. For unchanged data use “© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.”
  Include “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”. Pass the obligations on and avoid implying endorsement.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), no share-alike.** For [WorldCover](https://esa-worldcover.org/en/data-access) use “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Retain notices, link the licence and indicate changes. Cite Zanaga et al. (2022), *ESA WorldCover 10 m 2021 v200*,
  DOI `10.5281/zenodo.7254221` as given by ESA (DOI target **not checked**).
- **[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain.** Comparison only. No share-alike.
  Its optional short credit is “Made with Natural Earth.”

## Suggested first pilot build

Start with **Croatia (`HR`, packaging ID `eu-hr`)** and one ODbL input. The smallest useful builder change
would pin the [dated Geofabrik PBF](https://download.geofabrik.de/europe/croatia/croatia-261227.osm.pbf) and add a reproducible Croatian run and checks around the
existing place builder. The extract's data timestamp is `2026-12-27T21:21:36Z`. Its
[published checksum](https://download.geofabrik.de/europe/croatia/croatia-261227.osm.pbf.md5) matched. Pin SHA-256
`014844180c58cb6c479552fd7f490d5a09a4b9ba6a8196305e2c2668dd10e464` and keep a local copy because dated downloads rotate.
Use the ADM1 snapshot above only for the comparison test.

```text
python -B tools/build_places_region.py croatia-261227.osm.pbf --region Croatia --out <new-scratch-directory>
```

With Python 3.13 and osmium 4.4.0, using the whole PBF without a bounding box, the trial at `a6f85ba` produced
the following files. The builder reported 26,949 and 13,871 candidates. The rows below are from SQLite after
duplicate suppression. Both files passed `PRAGMA quick_check`.

| Output | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite` with its full-text index | 26,947 | 4,481,024 |
| `national.sqlite`, help points only | 13,869 | 1,421,312 |
| **Total** | **40,816** | **5,902,336** |

Expect roughly **5.63 MiB** installed for these two files on the same input. Check Zagreb, Split,
Dubrovnik, Vis, Lastovo, Jabuka and Palagruža by name and kind. Preserve the island and town rows for Vis.
Record counts, attribution, source hashes and a repeat-run duplicate check. The trial verified stored rows and
sample searches. A rerun, full map size, road routing, all ferry links and the installed app were **not checked**.

Keep detailed roads, buildings, all raster and water overlays, third-party rescue directories, address search,
pack integration, Setup and publication outside the first change. A POI-only `national.sqlite` cannot replace
a complete base map. The next decision is whether the full pack needs a split once those larger layers have
been measured.
