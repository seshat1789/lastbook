# Detailed maps for Iceland

**Proposal for discussion, 28 December 2026.** The suggestion is one detailed map of Iceland (*Ísland*).
The eight regional boxes below let maintainers compare the alternatives. This follows [MAPS.md](MAPS.md),
[REGIONS.md](REGIONS.md) and the one-map example in [REGIONS-AE.md](REGIONS-AE.md). No decision has been made.
No code reads [regions-is-proposed.json](regions-is-proposed.json), and nothing here ships.

## How things were checked

An AI assistant read the public pages, licence texts, metadata and downloads on 28 December 2026 without an account
or API key. **Opened** means the page, file or stated portion was fetched and read. **Search only** would mean
only a search result was available. No recommendation depends on one. **Not checked** identifies the missing
evidence, including blocked records. Counts below come from the downloaded files and a scratch run of the existing
place builder at `7abe0b4`. No full map pack or installed app was tested.

- **One national download is enough for the first test.** Geofabrik's Iceland extract was 62.1 MiB. The place
  finder and help points together took 728 KiB.
- **Eight rectangular cuts would duplicate most address points.** Of 140,157 HMS rows, 87,775 fall into at least
  two padded boxes. The boundaries also predate a change in the southeast.
- **The existing country box keeps two extra islets.** A tighter cut would lose Hvalbakur and Kolbeinsey from the
  place finder even after padding.
- **The address register supplies two grammatical forms.** Both matter for search. HMS publishes it under its own
  reuse terms. The national mapping institute uses CC BY 4.0 for its open maps.

## What a region is

Iceland has national and municipal government ([Country deep dive on the well-being economy, Iceland](https://www.government.is/library/01-Ministries/Prime-Ministrers-Office/WHO00082_WELLBEING_ECONOMY_AW_WEB.pdf),
p. 1, opened). The eight regions (*landsvæði*, also *landshlutar*) are useful geographic groupings for this
comparison. There were 62 municipalities and 394,324 residents on 1 January 2026
([Statistics Iceland](https://www.statice.is/publications/news-archive/inhabitants/population-1-january-2026/), opened). [Nordic cooperation](https://www.norden.org/en/information/facts-about-iceland) gives
103,492 km² and no international land border (opened). The map needs to include offshore islands.

### Codes

- **`IS`** is free in the two US lists. Checked all 52 entries in each of `STATE_CODES` in
  `engine/address_search.py` and `NAMES` in `packaging/state_maps.py`. A future `derived/geo/addresses/IS.sqlite`
  fits the two-capital rule in `engine/setup/manifest.py` and `engine/setup/install.py`. The regional codes do not.
- **`eu-is`** already names Iceland in `packaging/europe-countries.json`. Keep that map ID and use `IS` as the
  country code. Passing bare `IS` to `packaging/build_packs.py` would take the US state branch and look for ZCTAs.
  The publication list in `packaging/country-publication.json` is empty.
- **`IS-1` through `IS-8`** agree in geoBoundaries' `shapeISO` fields and the regional table in
  [ISO 3166-2:IS - Wikipedia](https://en.wikipedia.org/wiki/ISO_3166-2:IS) (opened). The latter writes *Höfuðborgarsvæði* for the
  capital region, also called *Höfuðborgarsvæðið*. [ISO's own record](https://www.iso.org/obp/ui/#iso:code:3166:IS) was **not checked**
  beyond a 403 and a JavaScript shell.

### Boxes

The [geoBoundaries gbOpen ISL ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/ISL/ADM1/) and [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/ISL/ADM1/geoBoundaries-ISL-ADM1.geojson)
were opened. `ISL-ADM1-53860390` represents **2017**, from OpenStreetMap via Wambacher, built 2 November 2026.
The file is 3,012,141 bytes, SHA-256 `fa428e05…b5302aa7` (full digest in the JSON). Its eight features have 27
polygon parts and six interior rings. A hole alone establishes no enclave or territorial claim.

Take every ring vertex in longitude, latitude order (CRS84). For the country use all eight features together.
Subtract 0.15° on the west and south and add it on the east and north, the margin in `map_sets.state` in
`derived/packs/pack-spec.json`. Then round the lower edges down and the upper edges up to hundredths of a degree.
Raw values in the table are shown to seven decimals. The JSON retains the source precision.

| Code | Icelandic name | Parts | West, south, east, north | With 0.15° margin | HMS points in padded box |
|---|---|---:|---|---|---:|
| `IS` | Ísland | 27 | -24.5317483, 63.2959374, -13.4948065, 66.5664169 | -24.69, 63.14, -13.34, 66.72 | 140,157 |
| `IS-1` | Höfuðborgarsvæðið | 1 | -22.1254545, 63.9774124, -21.1826773, 64.3842428 | -22.28, 63.82, -21.03, 64.54 | 61,422 |
| `IS-2` | Suðurnes | 2 | -22.7537756, 63.7997787, -21.6694852, 64.0830828 | -22.91, 63.64, -21.51, 64.24 | 58,526 |
| `IS-3` | Vesturland | 11 | -24.0482947, 64.2984538, -19.8794169, 65.4839272 | -24.20, 64.14, -19.72, 65.64 | 36,634 |
| `IS-4` | Vestfirðir | 1 | -24.5317483, 64.9452973, -20.9777269, 66.4694971 | -24.69, 64.79, -20.82, 66.62 | 9,993 |
| `IS-5` | Norðurland vestra | 3 | -21.1144200, 64.7762306, -18.2890012, 66.1593048 | -21.27, 64.62, -18.13, 66.31 | 12,232 |
| `IS-6` | Norðurland eystra | 4 | -19.0441637, 64.6309351, -14.5294319, 66.5664169 | -19.20, 64.48, -14.37, 66.72 | 18,508 |
| `IS-7` | Austurland | 2 | -17.3598101, 63.7709701, -13.4948065, 65.9544271 | -17.51, 63.62, -13.34, 66.11 | 10,883 |
| `IS-8` | Suðurland | 3 | -21.9130850, 63.2959374, -17.3029904, 64.8622221 | -22.07, 63.14, -17.15, 65.02 | 90,369 |

**Overlap.** Fifteen of the 28 pairs of padded regional rectangles intersect. An inclusive test on the HMS
longitude and latitude columns found 52,382 points in one box, 30,996 in two, 42,923 in three and 13,856 in four.
That makes **298,567 selections** if each box is built separately. For example, Bergstaðastræti 45A in Reykjavík
falls in boxes 1, 2, 3 and 8. The last column counts points inside rectangles, regardless of which region they belong to.

**The southeast changed.** [Statistics Iceland](https://statice.is/publications/news-archive/inhabitants/a-change-to-the-regional-classification/) moved Sveitarfélagið Hornafjörður
into the South on 1 December 2020 and gave it number `8401` (opened). Of the 1,562 HMS rows with that municipality
number, all fit the padded East box and only two fit the padded South box. A split would need current municipality
membership and new boundaries. IS 50V Mörk includes municipalities and judicial districts. Its eight district
court areas would answer a different question.

### Which coast to keep

- **North and south.** The ADM1 file reaches the northern Grímsey in `IS-6` and Surtsey in `IS-8`. The
  Vestmannaeyjar settlement on Heimaey and the Grímsey hamlet both have HMS points inside their respective
  boxes. [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) (opened, five parts for `ISL`)
  gives −24.539906, 63.396715, −13.502919, 66.564154. Its southern limit misses Surtsey.
- **Small outliers.** The [IS 50V Strandlína export](https://atlas.lmi.is/heikir/downloadData/is_50v_strandlina_epsg_4326.gpkg.zip) (opened, 6,244 polygon rows)
  spans −24.532681, 63.295769, −13.494616, 67.150172. It reaches Kolbeinsey. Its
  [change history](https://gatt.lmi.is/geonetwork/srv/api/records/FE3E66F8-7749-409A-8795-02207CE27613/formatters/xml) (opened) says Hvalbakur was added on 23 November 2026, but the
  eastern Hvalbakur point in IS 50V Örnefni (−13.275936, 64.596191) lies beyond this particular export.
  Check the data version before using its coastline as a mask.
- **Pilot cut.** The [Geofabrik clip](https://download.geofabrik.de/europe/iceland/iceland.geojson) (opened) extends offshore.
  Lastbook records its envelope as `-25.7, 62.8455, -12.4171, 67.5008`. The actual country rule in
  `packaging/build_packs.py` adds the margin without rounding, giving **`-25.85, 62.6955, -12.2671, 67.6508`**.
  Use this existing box for the pilot. Of the 2,981 stored places, exactly two lie outside the padded ADM1 envelope,
  Hvalbakur and Kolbeinsey. These are map cuts, not maritime boundaries.

## Sources, layer by layer

Landmælingar Íslands joined the new **Náttúrufræðistofnun** (Natural Science Institute of Iceland) on
[1 July 2024](https://www.natt.is/is/frettir/2024/07/ny-natturufraedistofnun-tekur-til-starfa-i-dag) (opened). Its [Base map data](https://www.natt.is/en/resources/geospatial-data/base-map-data) page
describes IS 50V at 1:50,000. [Data download](https://www.natt.is/en/resources/open-data/data-download) leads to [Niðurhal gagna](https://atlas.lmi.is/heikir-html/download)
(all opened). The eight Atlas API calls returned download paths. All eight EPSG:4326 GeoPackage ZIPs
downloaded anonymously. Seven theme metadata records opened. The linked Örnefni XML returned 404.
The [Geographical names](https://www.natt.is/en/resources/geospatial-data/geographical-names) page and the file itself opened. Exact dataset titles,
URLs and verification limits are in the JSON.

**OSM** below means OpenStreetMap contributors via [Geofabrik Iceland](https://download.geofabrik.de/europe/iceland/index.html).
Its public [PBF](https://download.geofabrik.de/europe/iceland/iceland-261227.osm.pbf) opened without authentication. All OSM counts below refer to that one extract.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | Náttúrufræðistofnun, ÍslandsDEM v1.0, try 20 m | CC BY 4.0 | opened, TIFF range requests |
| Water (`water.sqlite`) | USGS NHD | OSM streams and water areas. Compare IS 50V Vatnafar from Náttúrufræðistofnun | ODbL 1.0. CC BY 4.0 with conflicting access metadata for Vatnafar | opened, PBF and ZIP. Hold Vatnafar pending clarification |
| Dams and flood defences | USACE NID | OSM dams, reservoirs and dykes | ODbL 1.0 | opened, PBF. Official inventory coverage not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Leave empty. IS 50V Yfirborð from Náttúrufræðistofnun provides general land cover | CC BY 4.0 | opened, ZIP |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM outlines and heights. Compare IS 50V Mannvirki from Náttúrufræðistofnun | ODbL 1.0 and CC BY 4.0 respectively | opened, PBF and ZIP. Height coverage not checked |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM first. Supplement with Náttúrufræðistofnun's Örnefnagrunnur (IS 50V Örnefni) | ODbL 1.0 and CC BY 4.0 respectively | opened, PBF and ZIP. Separate Örnefni XML not checked |
| Roads and base map | OSM | OSM. Compare IS 50V Samgöngur and Strandlína from Náttúrufræðistofnun | ODbL 1.0 and CC BY 4.0 respectively | opened, PBF and ZIPs |
| Addresses (`addresses/IS.sqlite`) | Overture addresses | HMS, Staðfangaskrá | HMS public information reuse terms | opened, full anonymous CSV |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, services and shelters | ODbL 1.0 | opened, PBF. National AED register excluded |

### What the files contain

- **Terrain.** The [release announcement](https://www.natt.is/is/frettir/2021/09/ny-uppfaersla-haedarlikani-af-islandi) gives a 2 m grid.
  [DEM 1.0](https://gatt.natt.is/geonetwork/srv/api/records/e6712430-a63c-4ae5-9158-c89d16da6361) and the [raster directory](https://ftp.natt.is/gisdata/raster/) were opened.
  HTTP 206 returned TIFF headers for ISN2016 `zmasl` elevations at 10, 20 and 50 m. The
  [20 m file](https://ftp.natt.is/gisdata/raster/IslandsDEMv1.0_20x20m_isn2016_zmasl.tif) is 719,018,748 bytes.
  At 65° N, zoom 12 with 256-pixel tiles is about 16 m per pixel on the ground. Check alignment against
  EPSG:8088 before reprojection because the TIFF reports a custom CRS. Mask NoData and use elevation, not hillshade.
  The mosaic includes ArcticDEM and Copernicus inputs. Upstream notices, full grids and 2 m tile access were
  **not checked**. IS 50V Hæðargögn provides vector contours and spot heights.
- **Water and ice.** The [Vatnafar record](https://gatt.lmi.is/geonetwork/srv/api/records/83E61CBF-8498-4259-A40C-3B628EA34FB7/formatters/xml) links CC BY 4.0 and also carries
  the INSPIRE Article 13(1)(d) confidentiality flag (opened). The publisher uses this layer as its open-data
  example. Resolve the discrepancy before redistribution. In the file, `vatnafar_flakar.yfirbordsvatn` separates
  34,358 lake/pond features (3) from 208 glacier features (4). Keep those apart. Neither an artificial water feature
  nor a ditch identifies a dam. OSM had 168 `waterway=dam`, 72 `water=reservoir` and 6 `man_made=dyke` objects.
  These counts say nothing about condition, hazard or drinking-water safety.
- **Crops and structures.** Yfirborð's 4,503 polygons describe broad surface classes. OSM had three
  `landuse=orchard` objects and one `landuse=vineyard`. Neither result supports national crop coverage.
  Mannvirki has 23,607 points and 110 urban-area polygon rows. Individual outlines need another source.
  OSM had 138,260 closed ways with `building` other than `no` before relation assembly and deduplication.
- **Roads and names.** OSM had 118,362 ways with `highway`, paths included. Samgöngur had 58,285 line rows.
  These are different units and neither count establishes passability. Örnefni had 45,563 point, 43,530 line
  and 112,495 polygon rows. Select by type and location and keep the UUID. Five polygon rows alone are called
  Grímsey, including both the northern island and its settlement.

### Help points

The [Icelandic emergency hotline](https://www.112.is/en/112) is **112** nationwide (opened). Keep that separate
from map pins. No change to emergency content is proposed.

The extract had 148 `amenity=shelter` objects, 84 tagged `shelter_type=public_transport`, and 37
`emergency=defibrillator` objects. These are counts of tagged nodes, ways and relations before the builder's
filters. `tools/build_places_region.py` excludes bus shelters, admits certain huts and has no defibrillator
class. The stored results included 171 shelters, 29 hospitals, 69 clinics, 107 pharmacies, 30 police stations,
46 fire stations, 264 fuel points and 105 drinking-water points. Neither availability nor emergency department
status was checked.

The [Ministry of Health announcement](https://www.stjornarradid.is/efst-a-baugi/frettir/stok-frett/2026-10-15-hver-minuta-skiptir-mali-skraum-oll-hjartastudtaeki-i-kortasja/) (opened) lets AED owners restrict visibility to
emergency dispatch. An anonymous licensed bulk feed was **not checked**. The national AED register is
**not usable as found**. Do not copy the viewer or treat OSM's 37 objects as a complete register.

## How addresses are written

The [Universal Postal Union's Iceland sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/islEn.pdf) (July 2002, opened) puts the recipient
first, then street and house number, then a **three-digit postcode before the locality**, then ICELAND for
international mail. A `Pósthólf` number is for a post office box. The locality table embedded in
[Pósturinn's page](https://posturinn.is/einstaklingar/ymsar-upplysingar/verdskra/svaedaskipting-postnumera/) (opened) includes 101 Reykjavík, 611 Grímsey and 900 Vestmannaeyjar.
Keep postcodes as text. No five-digit padding or US state belongs here.

[Staðfangaskrá](https://hms.is/gogn-og-maelabord/grunngogntilnidurhals/stadfangaskra), [Skráning staðfanga](https://hms.is/fyrir-fagadilaa/skipulags--ogeda-byggingarfulltrui/skraning-stadfanga) and the
[official metadata](https://gatt.natt.is/geonetwork/srv/api/records/%7BA879D973-CA98-49D7-AA50-7BC35047E461%7D) were opened. Direct requests to the HMS pages hit HTTP 429.
The web reader returned the text, and the metadata and [CSV](https://hmsstgsftpprodweu001.blob.core.windows.net/fasteignaskra/Stadfangaskra.csv) were accessible directly.
The 38,414,600-byte UTF-8 CSV was completed with a range request after a timeout, matching the original ETag.

- **Count the right thing.** The 140,157 coordinate rows (`HNITNUM`) refer to 138,006 different address IDs
  (`HEINUM`). Every `POSTNR` matched three digits, with 175 distinct values. Only 7,913 rows had `TEGHNIT=2`
  (main entrance). Check type and review status (`YFIRFARID`) before presenting a point as an entrance. Use
  `E_HNIT_WGS84` for longitude and `N_HNIT_WGS84` for latitude. Exclude staff identifiers and free-text notes.
- **Number, letter and additions.** 24,284 rows had no `HUSNR`, 14,175 had a `BOKST` letter, 12,462 a `VIDSK`
  suffix and 878 a `SERHEITI` special name. These categories overlap. Keep named sites and letters such as
  Bergstaðastræti 45A. One Fiskislóð row has number 49 and suffix 49-51. Avoid printing the number twice.
  Municipalities can register separate stairwells. Keep an explicit apartment or unit separate from a house
  letter. The checked CSV has no general apartment field or postal town string. A reusable locality lookup
  remains **not checked**. The municipality code `SVFNR` alone cannot supply the postal town.
- **Case and language.** 103,545 rows have a nonempty dative different from the nominative. Index both
  `HEITI_NF` and `HEITI_TGF`, for example Hafnargata and Hafnargötu at number 21 in 611 Grímsey. Preserve the
  original street and town in NFC and prefer exact matches. Keep real alternative labels such as the OSM
  English *Westman Islands* for Vestmannaeyjar. Do not generate English translations of streets.
- **Forgiving search.** For a secondary key, lowercase and map `á ð é í ó ú ý þ æ ö` to
  `a d e i o u y th ae o`. Removing combining marks alone misses `ð`, `þ` and `æ`. This is a proposed
  search rule, not a change to the spelling shown on the map.

Calls to [the current address reader](../engine/address_search.py) at `7abe0b4` gave these results.

| Input | Current behaviour | Proposed reading or secondary key |
|---|---|---|
| `Bergstaðastræti 45A, 101 Reykjavík` | `is_address_query` is false. `_parts_de` takes 101 as the house and puts 45a in the street. | house 45A, postcode 101, locality Reykjavík |
| `101 Reykjavík` | US number-first query, house 101 and no ZIP | postcode and locality |
| `Reykjavík` | `normalize` gives `reykjav k` | `reykjavik` |
| `Hafnarfjörður` | `hafnarfj r ur`, or `hafnarfjoer ur` with `normalize_de` | `hafnarfjordur` |
| `Þingvellir` | `ingvellir` | `thingvellir` |
| `Ísafjörður` | `safj r ur` | `isafjordur` |
| `Ægisíða 2` | `gis a 2` | `aegisida 2` |
| `Vestmannaeyjar` | `vestmannaeyjar` | unchanged |

Both postcode parsers look for five digits. `find_addresses` searches only `us` (also the default) and `de-1`
indexes. A future Icelandic rule such as `is-1` needs matching builder and reader support. In
`tools/build_addresses.py`, even a supplied box leaves `country = 'US'` in force. It also requires a street
and number, takes the first two region characters and uses `left(postcode, 5)`. That last expression would
preserve three characters, but the reader would still misinterpret them.

## Licences and attribution

- **ODbL 1.0, share-alike** (opened). Show **© OpenStreetMap contributors** legibly on the map, identify
  [OpenStreetMap](https://www.openstreetmap.org/copyright) and link the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/).
  Keep notices and include the licence or URI with the database and documentation. For a publicly used
  derivative database, offer it under ODbL with machine-readable access to the database or the qualifying
  changes. See [OSMF's attribution guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and §§4.2–4.6. For the boundary work also credit
  [geoBoundaries](https://www.geoboundaries.org/) in credits or help, with the full URL offline. The Iceland file's own
  metadata names ODbL. Keep separately sourced databases distinct.
- **CC BY 4.0, no share-alike** (opened). [Open data](https://www.natt.is/en/resources/open-data) requires original author, dataset name
  and licence. Its example is **"IS 50V Vatnafar" by Náttúrufræðistofnun is licensed under CC BY 4.0.**
  Use the actual layer name each time, for example **"Hæðarlíkan útgáfa 1.0" by Náttúrufræðistofnun is
  licensed under CC BY 4.0.** Link the source and [licence](https://creativecommons.org/licenses/by/4.0/), keep applicable notices and
  indicate changes such as clipping or resampling ([legal code §3](https://creativecommons.org/licenses/by/4.0/legalcode.en), opened).
  The Vatnafar metadata conflict above remains unresolved.
- **HMS reuse terms, no share-alike clause** (opened). The inline *Leiðbeiningar varðandi endurnot opinberra
  upplýsinga* on [Staðfangaskrá](https://hms.is/gogn-og-maelabord/grunngogntilnidurhals/stadfangaskra) allow copying, redistribution, adaptation and commercial use
  indefinitely without a fee. Credit the source. The suggested fallback with HMS as rights holder is
  **Byggir á upplýsingum frá HMS**. Link the guidelines as recommended and imply no endorsement.
- **Natural Earth, public domain** (opened). [Terms of Use](https://www.naturalearthdata.com/about/terms-of-use/) make the credit
  **Made with Natural Earth.** optional. Used only for comparison.
- **Not usable as found.** No open bulk licence was verified for the Pósturinn locality table or the national
  AED register. Both are excluded from redistribution.

## Suggested first pilot build

Start with **one Iceland place finder and help-point build**. Pin [`iceland-261227.osm.pbf`](https://download.geofabrik.de/europe/iceland/iceland-261227.osm.pbf)
(65,087,113 bytes, data through 27 December 2026 21:21:36 UTC, SHA-256 `cf5f4e95…900f1a2d`) and the existing
`eu-is` cut at `7abe0b4`. Fail on a digest mismatch. The only geographic input needed for this step is the PBF.
Run the existing builder in an isolated output directory, as in the scratch test.

```text
python -B tools/build_places_region.py iceland-261227.osm.pbf --region IS --bbox=-25.85,62.6955,-12.2671,67.6508 --out pilot-is
```

| File | Rows stored | Bytes |
|---|---:|---:|
| `places.sqlite` | 2,981 places plus search index | 520,192 |
| `national.sqlite` | 2,117 help points | 225,280 |

The console counted 2,118 help-point candidates before `INSERT OR IGNORE`. Both files passed SQLite
`quick_check`. Full-text searches returned Reykjavík, Ísafjörður, Þingvellir, Höfn, Grímsey, Heimaey,
Vestmannaeyjar and Kolbeinsey. Test locations as well as names, since several islands share names.
A first builder PR could record the input and counts, test these locations and reruns, and attach the ODbL credit.

Expect about **0.71 MiB for those two files** with this snapshot. This is a partial build. It has no road
`feat` table, address index, terrain, water resources, crops or building layer. Full pack size is **not checked**.
Leave those layers, national data merges, new AED classes, runtime search, setup and publication for later.
A places-only result would fail the detailed country coverage check in `packaging/state_maps.py`.
