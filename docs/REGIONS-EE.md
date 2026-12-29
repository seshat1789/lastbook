# Detailed maps for Estonia

**A proposal for discussion, 28 December 2026.** The suggested download is one map for Estonia (*Eesti*), with all
15 counties kept as a possible split. This leaves the decision to the maintainers. It answers the questions in
[MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md), following the [UAE](REGIONS-AE.md) and
[Netherlands](REGIONS-NL.md) proposals. No code reads [regions-ee-proposed.json](regions-ee-proposed.json).
Nothing here ships or changes the app, the engine or a build.

**How things were checked.** An AI assistant read the publishers’ pages, licences and data without an account or API
key. **opened** means the named page, API response or file was read. A range check covers only the specified bytes.
**search only** means only a search result was readable. **not checked** means the check is missing or the response
was unusable. Counts below come from the named snapshots, API replies or a run of the existing place builder at
`7abe0b4`. No complete map set was built. The JSON gives the download URLs, hashes and limits of each check.

- **Half the addresses would be repeated in a box-only split.** Of 1,377,222 addresses with postcodes, 688,214 fall in at least two
  county boxes with the usual margin. One national box holds all of them.
- **A street and number are optional.** The official list has 347,956 short addresses without an ASCII digit.
  A farm name alone can be the part that identifies the property.
- **The licence depends on the layer.** The national registers release attributes and reference coordinates under
  CC0. The terrain, county outlines and farm parcels each have different terms.
- **Two public shelter lists disagree.** The direct Rescue Board files hold 329 points. The national points of
  interest export carries 299 shelter records from an older source. Neither should become a live availability claim.
- **A small test is already possible.** One country extract produced a place finder and help points in 2.27 MiB
  of SQLite files. Those files contain no road network or terrain.

## What a region is

[Statistics Estonia’s 2026v1 classification](https://klassifikaatorid.stat.ee/item/stat.ee/079ed389-81f0-4171-8442-d8cf7412cdb7/5) and the
[ministry’s local government page](https://agri.ee/regionaalareng-uhistransport/kohalikud-omavalitsused) (both opened) distinguish 15 counties (*maakonnad*) from
the one level of local government, 15 cities and 63 rural municipalities. The
[classification CSV](https://klassifikaatorid.stat.ee/item/stat.ee/079ed389-81f0-4171-8442-d8cf7412cdb7/5/_classification-csv) has 15, 78 and 4,707 records at levels 1, 2 and 3. Count current municipalities
there. Older lists still separate Toila from Jõhvi, which [merged into Jõhvi](https://klassifikaatorid.stat.ee/item/stat.ee/30c12ab7-3f2c-4f4b-ae4c-fbe869937198/1) (opened).

**Use one country download.** The county shapes total 43,464 km² in the national grid, consistent with MaRu’s
[2026 administrative map](https://geoportaal.maaruum.ee/docs/haldus_asustus/Eesti-halduskaart-350000-2026.pdf) (opened). This measures the land shapes in the county file, excluding
water beyond their shoreline mask. The padded country rectangle spans 6.75° by 2.63°. Even a trip between the
mainland and either Saaremaa or Hiiumaa stays in one download. A county split could save space for a single
local trip if later terrain and building layers prove large.

### Codes

Use **`EE`** for the country in this proposal. In [the packaging catalogue](../packaging/europe-countries.json)
Estonia already has the build ID **`eu-ee`**, with the Geofabrik clip envelope
`20.8517, 57.4976, 28.2143, 59.9971` before padding. Reuse that ID if a country build follows.
[`country-publication.json`](../packaging/country-publication.json) currently opts in no countries.
Passing bare `EE` to `region_box` would send it down the US state path.

The two-digit county suffixes below agree in [Slovakia’s official *Estónsko* sheet](https://www.gku.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/estonsko.pdf) and
[the ISO 3166-2:EE copy and change log](https://en.wikipedia.org/wiki/ISO_3166-2:EE) (opened). The latter records 11 county code changes on
24 November 2020 following the 2017 reform. For example, use `EE-45` for Ida-Viru and `EE-79` for Tartu.
All 15 also match the last two digits of the four-character EHAK level-1 codes in both the CSV and the shapes.
[ISO’s own entry](https://www.iso.org/obp/ui/#iso:code:3166:EE) was **not checked** (403, JavaScript shell in the web reader).

- [`STATE_CODES`](../engine/address_search.py) and [`NAMES`](../packaging/state_maps.py) contain the same 52
  US keys. None matches `EE`, any full county code or any numeric suffix. Keep the prefix to identify the country.
- `EE` fits the address index ID and carry-over patterns in [manifest.py](../engine/setup/manifest.py) and
  [install.py](../engine/setup/install.py). Neither `EE-37` nor `eu-ee` fits `[A-Z]{2}`. A matching filename alone
  does not add Estonian search support.

### Boxes

The Land and Spatial Development Board (*Maa- ja Ruumiamet*, MaRu, formerly Maa-amet) publishes
[Haldus- ja asustusjaotus](https://geoportaal.maaruum.ee/est/Ruumiandmed/Haldus-ja-asustusjaotus-p119.html). Its [Maakonnad SHP](https://s3.pilw.io/rp-kemit-kataster/EHAK/maakond_shp.zip) ZIP (both opened) is
8,233,358 bytes, SHA-256 `8c48fabe…08926e46`. The file list says 9 November, but `EKSPORT` in all 15 records
says **1 November 2026**. Both the archive and the uncompressed SHP have full SHA-256 values in the JSON.

Count the clockwise exterior rings in the shapefile, including small offshore pieces. Transform all 891,182
vertices from L-EST97 (EPSG:3301) to WGS 84 (EPSG:4326) with longitude first. Take each county’s extrema, then
the extrema over all counties. Apply the 0.15° margin from `map_sets.state` before rounding west and south down
and east and north up to 0.01°. That last rounding follows the proposals. The existing
[pack builder](../packaging/build_packs.py) adds the margin without rounding. Raw figures here are displayed to
five decimals. Use the JSON for the unrounded values.

| Code | EHAK | Name / short form | Municipalities | Pieces | Box (west, south, east, north) | With 0.15° margin |
|---|---|---|---:|---:|---|---|
| `EE` | — | Eesti | 78 | 2,454 | 21.76454, 57.50931, 28.20896, 59.82201 | 21.61, 57.35, 28.36, 59.98 |
| `EE-37` | 0037 | Harju maakond / Harjumaa | 16 | 168 | 23.73008, 58.99169, 25.95512, 59.70014 | 23.58, 58.84, 26.11, 59.86 |
| `EE-39` | 0039 | Hiiu maakond / Hiiumaa | 1 | 308 | 22.03883, 58.68692, 23.18622, 59.09334 | 21.88, 58.53, 23.34, 59.25 |
| `EE-45` | 0045 | Ida-Viru maakond / Ida-Virumaa | 7 | 103 | 26.70228, 58.97226, 28.20896, 59.47024 | 26.55, 58.82, 28.36, 59.63 |
| `EE-50` | 0050 | Jõgeva maakond / Jõgevamaa | 3 | 1 | 25.75062, 58.47087, 27.14364, 59.07102 | 25.60, 58.32, 27.30, 59.23 |
| `EE-52` | 0052 | Järva maakond / Järvamaa | 3 | 1 | 25.04455, 58.60614, 26.16883, 59.26966 | 24.89, 58.45, 26.32, 59.42 |
| `EE-56` | 0056 | Lääne maakond / Läänemaa | 3 | 308 | 23.07787, 58.71595, 24.19261, 59.30436 | 22.92, 58.56, 24.35, 59.46 |
| `EE-60` | 0060 | Lääne-Viru maakond / Lääne-Virumaa | 8 | 47 | 25.53631, 58.87693, 26.96115, 59.82201 | 25.38, 58.72, 27.12, 59.98 |
| `EE-64` | 0064 | Põlva maakond / Põlvamaa | 3 | 6 | 26.56637, 57.89745, 27.55456, 58.40806 | 26.41, 57.74, 27.71, 58.56 |
| `EE-68` | 0068 | Pärnu maakond / Pärnumaa | 7 | 424 | 23.39980, 57.86454, 25.30732, 58.77438 | 23.24, 57.71, 25.46, 58.93 |
| `EE-71` | 0071 | Rapla maakond / Raplamaa | 4 | 1 | 24.07076, 58.65553, 25.33395, 59.22790 | 23.92, 58.50, 25.49, 59.38 |
| `EE-74` | 0074 | Saare maakond / Saaremaa | 3 | 1,064 | 21.76454, 57.77982, 23.44528, 58.68538 | 21.61, 57.62, 23.60, 58.84 |
| `EE-79` | 0079 | Tartu maakond / Tartumaa | 8 | 8 | 26.05190, 58.02768, 27.53259, 58.77025 | 25.90, 57.87, 27.69, 58.93 |
| `EE-81` | 0081 | Valga maakond / Valgamaa | 3 | 3 | 25.58044, 57.57223, 26.62493, 58.16563 | 25.43, 57.42, 26.78, 58.32 |
| `EE-84` | 0084 | Viljandi maakond / Viljandimaa | 4 | 5 | 24.97194, 57.95578, 26.19110, 58.69010 | 24.82, 57.80, 26.35, 58.85 |
| `EE-87` | 0087 | Võru maakond / Võrumaa | 5 | 7 | 26.37088, 57.50931, 27.81899, 58.10836 | 26.22, 57.35, 27.97, 58.26 |

**Cross-checks.** The [live county WFS](https://teenus.maaamet.ee/ows/ajakohane-haldusjaotus?service=WFS&version=2.0.0&request=GetFeature&typeNames=ms:maakond_pind&srsName=EPSG:4326&outputFormat=application/json) (opened, `IMP_STAMP` 28 December)
returned metre-scale coordinates despite the request for EPSG:4326. Reading them as EPSG:3301 reproduced all
15 ZIP extents to six decimals. Ring grouping differed, so the ZIP is the source of the piece counts.
[Natural Earth 1:10m](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) ([country file](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip), opened) gives
`21.83237, 57.51582, 28.18648, 59.67088` for `EST`. The smaller outline misses the northern limit by 0.151°.
The OSM place points for Vaindloo (59.81792° N) and Nootamaa (21.76652° E) both fall outside that outline’s
box and inside the MaRu box. Keep the small islands when computing extents.

**Borders and islands.** The boxes include sea, parts of Latvia and Russia and water on both sides of
[Lake Peipus](https://keskkonnaportaal.ee/sites/default/files/Teemad/Keskkonnaseire/Kaugseire%20kogumik%202022_veebi.pdf#page=56) (*Peipsi järv*, opened). Preserve Piirissaar and the shoreline holes when
drawing water. Near Saatse in Võru County, a projection of Russian territory interrupts the former road alignment.
The [Transport Administration](https://transpordiamet.ee/uudised/digiajakiri-teejuht-saatse-saapa-tee-ehitus-merendusteenistuse-kurss-ja-kestliku) describes closures and a bypass (opened). Do not infer a crossing
from a continuous line. The one interior ring in Rapla, about 2,121 m², shares no vertex with another county
ring. There is no basis in this file to assign it to another county. No separate overseas region is proposed.
The rectangles make no claim about jurisdiction or access.

### How much would be repeated

Of 105 pairs of padded county rectangles, 45 intersect with positive area. A more useful test is what a user would
download. The [20 December postcode ZIP](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv17_20261220_011757.zip) (opened) has one row per `adr_id`. Reproject each
reference point and count each inclusive rectangle containing it, without filtering by the address’s own county.

| County boxes containing the address | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Address IDs | 689,008 | 277,515 | 319,950 | 80,015 | 10,616 | 118 |

That gives **2,577,736 rows across 15 cuts versus 1,377,222 in one**, an 87% increase. These are addresses with
postcodes, including units that share coordinates. They cannot predict the byte increase for buildings or roads.
If counties become downloads, use EHAK membership for addresses and reserve overlap for map context.

## Sources, layer by layer

All the successful data requests below were anonymous. The names and US inputs follow [MAPS.md](MAPS.md).
ETAK is the Estonian Topographic Database. AKS publishes the address system (ADS) and Place Names Register (KNR).

| Layer | US source today | Proposed source | Publisher | Licence | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Ground model](https://geoportaal.maaruum.ee/est/ruumiandmed/korgusandmed/laadi-korgusandmed-alla-p614.html), 25 m nationally to start, 5 m or 1 m for detail | MaRu | MaRu 2025 | opened, TIFF headers by range |
| Water (`water.sqlite`) | USGS NHD | [ETAK](https://geoportaal.maaruum.ee/est/ruumiandmed/eesti-topograafia-andmekogu/laadi-etak-andmed-alla-p609.html) lakes, streams and river areas | MaRu | MaRu 2025 | opened, ZIP prefix and layers |
| Dams (same file) | USACE NID | ETAK hydraulic structures, filter to *pais* | MaRu | MaRu 2025 | opened, model and layer. Current codes and flood defence coverage not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [Agricultural parcels](https://metadata.geoportaal.ee/geonetwork/srv/api/records/2fa494d3-3f1d-4f76-9866-bedd005cada6/formatters/xml) by year, ETAK for coarse land cover | PRIA, MaRu | CC BY-SA 3.0 EE, MaRu 2025 respectively | opened, anonymous WFS samples and ETAK prefix |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | ETAK building areas | MaRu | MaRu 2025 | opened, layer and model. Heights not checked |
| Places (`places.sqlite`) | GNIS, Census, OSM | [Geofabrik Estonia](https://download.geofabrik.de/europe/estonia.html) first, then [KNR](https://geoportaal.maaruum.ee/est/Ruumiandmed/Kohanimed-p26.html) names and county outlines | OSM contributors, MaRu | ODbL 1.0, CC0 for register fields, cadastral terms for counties | opened, PBF and ZIPs read in full |
| Roads and base map | OSM | Same Estonia PBF, ETAK roads as a separate alternative | OSM contributors, MaRu | ODbL 1.0, MaRu 2025 | opened, road completeness not checked |
| Addresses (`addresses/EE.sqlite`) | Overture US addresses | [ADS](https://geoportaal.maaruum.ee/est/ruumiandmed/aadressiandmed-p112.html) object links and postcodes | MaRu | CC0 for attributes and reference coordinates | opened, both CSVs read in full |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities first, [AKS POIs](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv18_20261220_011004.zip) for comparison | OSM contributors, MaRu | ODbL 1.0, CC0 within AKS scope | opened, PBF and ZIP. External geometry rights need separate checks |

### Terrain, water, buildings and farm parcels

- [Kõrgusmudelid](https://geoportaal.maaruum.ee/est/ruumiandmed/korgusandmed/korgusmudelid-p508.html) (opened) describes terrain from airborne laser scanning. Use the ground model
  (DTM, EH2000), reproject and resample to the terrain tile grid. The [25 m file](https://geoportaal.maaruum.ee/index.php?lang_id=1&plugin_act=otsing&andmetyyp=mp_korgusmudelid&dl=1&f=DTM_25m_eesti.tif&page_id=614) is 359,569,515 bytes.
  The [5 m BigTIFF](https://geoportaal.maaruum.ee/index.php?andmetyyp=mp_korgusmudelid&dl=1&f=DTM_5m_eesti.tif&lang_id=1&page_id=614&plugin_act=otsing) is 8,269,192,832 bytes. For 1 m, [sheet 63363](https://geoportaal.maaruum.ee/index.php?lang_id=1&plugin_act=otsing&kaardiruut=63363&andmetyyp=dem_1m_geotiff&dl=1&f=63363_dtm_1m.tif&no_cache=6b32e8708534a&page_id=614) alone is
  71,161,870 bytes. These are HTTP range totals. Bytes 0–200000 confirmed Float32 EPSG:3301 headers for all three.
  National coverage at 1 m was **not checked**.
- The weekly [national GeoPackage ZIP](https://geoportaal.maaruum.ee/index.php?andmetyyp=ETAK&dl=1&f=ETAK_EESTI_GPKG.zip&lang_id=1&page_id=609&plugin_act=otsing) is 1,447,195,201 bytes. Inflating the same byte range
  exposed the SQLite header and layer names. The [layer list](https://geoportaal.maaruum.ee/est/ruumiandmed/topokaardid-ja-aluskaardid/eesti-pohikaart-1-10000/etak-kihtide-ja-nahtuste-loetelu-p519.html) and [2017 model](https://geoportaal.maaruum.ee/docs/ETAK/etak_andmemudel_20170330.pdf)
  (opened) suggest `E_202_seisuveekogu_a` and `E_203_vooluveekogu_a` / `_j` for water and `E_501_tee_j` for
  roads. In `E_205_hudrotehniline_rajatis_j`, 30 means a dam, 40 a boat landing and 50 a mole. Keep only the
  dam type after confirming the current domain. These lines supply no verified NID hazard rating.
  For `E_401_hoone_ka`, separate buildings (10/20 in that model) from foundations, ruins and construction.
  Full tables and feature counts were **not checked**.
- The Agricultural Registers and Information Board (PRIA) publishes *Geospatial Aid Application Estonia
  Agricultural parcels*. The [current WFS query](https://kls.pria.ee/geoserver/inspire_gsaa/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=inspire_gsaa:LU.GSAA.AGRICULTURAL_PARCELS&count=1) matched 160,702 features and the
  [2025 query](https://kls.pria.ee/geoserver/inspire_gsaa/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=inspire_gsaa:LU.GSAA.AGRICULTURAL_PARCELS_2025&count=1) matched 163,283. Each returned one requested polygon (opened).
  The current sample says `taotlusaasta=2026`. Both examples describe grassland. Check each year’s
  `taotletud_kultuur` and `taotletud_maakasutus` values before mapping orchards, vineyards and berries.
  Exclude applicant names and identifiers. ETAK’s `E_303_haritav_maa_a` distinguishes fields and horticultural
  land but cannot supply that crop split.

### Addresses, names and help points in the registers

The old [open-data portal](https://avaandmed.eesti.ee/) timed out (**not checked**). The
[European catalogue lead](https://data.europa.eu/data/datasets/oai-andmed-eesti-ee-f5400a46-fcae-4fef-aae2-5a2f18fd9c1a?locale=en)
for KNR was **search only** (JavaScript shell). The publishers’ own data were accessible.
The [AKS download screen](https://aks.geoportaal.ee/aks/valjavotted) also needs JavaScript. Its [public list](https://aks.geoportaal.ee/aks-open-api/public/valjav6te) returned HTTP 500
on a plain request and 200 with `Accept-Language: et` and `Accept: application/json, text/plain, */*`.
Resolve dated files from that list. All four ZIPs below were **opened** in full. Counts exclude the CSV headers.

| AKS extract | December 2026 | Rows | What a row represents |
|---|---:|---:|---|
| [Jõusolevad aadressiobjektid koos aadressidega](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv1_20261220_013505.zip) | 20 | 2,458,398 | Object/address link, including pending objects |
| [Kehtivad aadressid koos sihtnumbriga](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv17_20261220_011757.zip) | 20 | 1,377,222 | Address with postcode and reference point |
| [Kehtivad kohanimeobjektid](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv20_20261213_001500.zip) | 13 | 366,353 | Place-name object, including features other than settlements |
| [Huvipunktid](https://aks.geoportaal.ee/aks-open-api/public/valjav6te/vv18_20261220_011004.zip) | 20 | 17,172 | POI, with origin and source date |

**Join by ID.** The first file has no postcode. It contains 2,444,222 links with `olek=K` and 14,176 with
`olek=O`. Before any status or type filter, 2,426,811 links match the second file on `adr_id`, leaving 31,587
unmatched. These include administrative and other objects. A left join keeps them available for classification.
Retain `ads_oid`, `adr_id`, object type, status, full and short address and levels 1–8. Select current records
and distinguish parcels, buildings and units before indexing. In the postcode CSV `viitepunkt_x` is northing
and `viitepunkt_y` easting. Feed **y, x** to an always-xy EPSG:3301 transformer. A reference point need not be
an entrance.

**Keep the feature type.** The anonymous [AKS-OWS](https://aks.geoportaal.ee/aks-ogc?service=wfs&version=2.0.0&request=getCapabilities) samples and hit queries (opened) reported
202,503 for [building points](https://aks.geoportaal.ee/aks-ogc?service=WFS&version=2.0.0&request=GetFeature&typeNames=aks:ads_hoone_p&count=2), 42,695 for [name points](https://aks.geoportaal.ee/aks-ogc?service=WFS&version=2.0.0&request=GetFeature&typeNames=aks:knr_nimeobjekt_p&count=2) and 17,172 for
[POIs](https://aks.geoportaal.ee/aks-ogc?service=WFS&version=2.0.0&request=GetFeature&typeNames=aks:ads_poi&count=2). The first two counts describe those point layers only. For KNR, keep `no_oid`,
`nimeobjekti_liik`, `valiknimi`, `koondnimi` and status. A stop, property and village can share a name.
For POIs, check `andmeallikas` and `andmeseis_kp` per row. The export includes 90 records grouped as
`haigla` and 140 as `perearst`. These counts say nothing about emergency departments or opening hours.
External POI geometries without verified reuse terms are **not usable as found**.

**Emergency points.** The [Emergency Response Centre](https://www.112.ee/en/emergency-phone-number-112) (opened) gives **112** for ambulance, police
and rescue. The PBF contains 34 nodes tagged `emergency=defibrillator` and no such ways or relations. The regional
place builder has no AED class. A national AED register remains **not checked**. No open national inventory was verified.
The [Tartu lead](https://tartu.ee/et/uudised/tartu-linna-kaardil-naeb-elustamisaparaatide-asukohti)
returned 403 and is **not usable as found**. Check public access, location inside a building and hours before
showing an AED.

**Shelters.** [Päästeamet](https://www.rescue.ee/et/juhend/avaandmed/avalikud-varjumiskohad) publishes both [CSV](https://opendata.smit.ee/gis/varjumiskohad.csv) and [GeoPackage](https://opendata.smit.ee/gis/varjumiskohad.gpkg)
(opened, 329 points each). AKS contains 299 `avalik varjumiskoht` rows attributed to SMIT / Päästeamet and
dated 21 April 2026. A newer archive date does not refresh those rows. Exclude both routes pending permission.
The Board’s [guidance](https://www.rescue.ee/et/juhend/varjumine/varjumise-uldmoisted-rollijaotus)
(opened) explains why a site may be closed or unprepared in ordinary use. Keep civil protection separate from
the builder’s 62 OSM `shelter` rows, which can include weather shelters and huts.

## How addresses are written

[Omniva](https://www.omniva.ee/abi/kiri/kuidas-kirja-adresseerida) and the [UPU sheet for Estonia](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/estEn.pdf) (opened) put the addressee first, then
street, house and apartment or the farm name, village and municipality as applicable, and the five-digit postcode
before the city or county. Add the country for mail from abroad. The register’s full address runs from county
down to the property. Keep that field and the short form separately. All linked MaRu handbook sections below
were **opened**.

- **Postcodes.** All 1,377,222 values in the postcode export matched `[0-9]{5}`, with 5,436 distinct codes.
  Keep them as text. `10111 Tallinn` occurs for `Rotermanni tn 10-201`. For `Vana-Viru tn 15`, ADS says
  `10148` while a [Tallinn event page](https://huvi.tallinn.ee/sundmus/uudistame-linnavolikogu-toid-ja-tegemisi-vana-viru-majas) (opened) says `10111`. Use the dated register value for
  the index and verify individual delivery questions with the postal operator.
- **House and unit.** The [address handbook](https://maaruum.ee/kaardid-geoandmed-ja-aadressid/aadressid-ja-kohanimed/aadressiandmete-ja-kohanimede-kasiraamat/15-koha-aadressidele-esitatavad-uldnouded) and its [slash guidance](https://maaruum.ee/kaardid-geoandmed-ja-aadressid/aadressid-ja-kohanimed/aadressiandmete-ja-kohanimede-kasiraamat/168-kaldkriipsu-ja-sidekriipsu-vale-kasutamine) (opened)
  distinguish apartment `12-4` from an additional number such as `12/4`. A slash can distinguish buildings
  or parts, as in `Lille tn 15/1` and `15/2`. A double slash separates parallel addresses. A
  [letter suffix](https://www.maaruum.ee/kaardid-geoandmed-ja-aadressid/aadressid-ja-kohanimed/aadressiandmete-ja-kohanimede-kasiraamat/1510-tahtlisandi-kasutamine-maauksuse-lahiaadressis) attaches directly, as in `Jõe tn 8a`. Parse separators before normalizing.
- **No street.** The UPU gives `Allika talu`. ADS has `Oona-Veski` in Rebaste küla, Elva vald, Tartu maakond
  (`67216`), without a street or house number. A standalone [*talu*](https://maaruum.ee/kaardid-geoandmed-ja-aadressid/aadressid-ja-kohanimed/aadressiandmete-ja-kohanimede-kasiraamat/47-moistetes-segadus) can be absent in the
  register. Preserve a joined name like *Metsatalu*. The digit-free count above includes many kinds of object.
- **Search spellings.** Recognize [`tn`, `mnt` and `pst`](https://www.maaruum.ee/aadressiandmete-kasiraamat/1121-luhendid) as *tänav*, *maantee* and *puiestee*.
  Keep *tee* intact. Preserve Unicode for display and exact matches. Add lower-ranked ASCII keys
  `õ → o`, `ä → a`, `ö → o`, `ü → u`, `š → s`, `ž → z`. Keep attested Russian aliases such as
  *Нарва* searchable. The [handbook on parallel names](https://maaruum.ee/kaardid-geoandmed-ja-aadressid/aadressid-ja-kohanimed/aadressiandmete-ja-kohanimede-kasiraamat/1115-pohi-ja-roopnimi) (opened) allows village pairs such
  as *Aulepa / Dirslätt* and *Sänna / Sännä*. Streets do not get official parallel names under this rule.
  Preserve sourced translations as aliases and keep the registered street name.

### What the current reader does

These are calls to [`engine/address_search.py`](../engine/address_search.py) at `7abe0b4`, without an installed index.

| Query | Observed result |
|---|---|
| `Narva mnt 12-4, 10124 Tallinn` | `is_address_query` is false. `_parts_de` keeps postcode 10124 but reads house 4 on street `narva mnt 12`. |
| `Narva mnt 12/4` | Same house and street. This is a separator test, with no claim that the address exists. |
| `Jõe tn 8a, 76608 Keila` | `_parts_de` keeps 8A and 76608 but splits `Jõe` into `j e`. |
| `Võru tänav 7` | `normalize` gives `v ru t nav 7`, `normalize_de` gives `v ru taenav 7`. |
| `Oona-Veski, Rebaste küla` | Neither order finds a house. Adding `67216 Tartumaa` makes the German parser take 67216 for the house. |
| `10111 Tallinn` | Number-first parsing takes 10111 for the house. |
| `12 Tartu tn` | The state-aware `_parts` reads `TN` as Tennessee. |

`find_addresses` selects `us` or `de-1` indexes. A new `ee-1` value alone would be skipped.
[`tools/build_addresses.py`](../tools/build_addresses.py) filters to US rows even with a box, requires street
and number, takes five postcode characters and cuts the region to two. A later Estonian reader should recognize
postcode and locality together, accept property-only lookups, keep units distinct and rank exact spelling first.

## Licences and attribution

These texts were **opened**. Keep the notices with the offline data. The fixed US credit in
[`build_packs.py`](../packaging/build_packs.py) does not cover these sources.

| Source and terms | Credit and conditions | Share-alike |
|---|---|---|
| County file, [cadastral service terms](https://kataster.ee/sites/default/files/documents/2024-03/MTP_andmeteenuste_kasutustingimused.pdf) §§1.5, 2.5 and the download page | Follow the page’s example with the file date, **“Haldus- ja asustusjaotus: Maa- ja Ruumiamet 01.11.2026”**. Unrestricted data may be made public. | No |
| ETAK and elevation, [Maa- ja Ruumiameti avaandmete litsents, 01.01.2025](https://geoportaal.maaruum.ee/docs/Avaandmed/ETAK_ruumiandmete_litsentsileping.pdf) | Name the Board, dataset and vintage or extraction date. One literal example is “Kõrgusandmed 2021-2024, Maa- ja Ruumiamet”. Use the actual vintage. Include the terms or link and remove credit on written request. | No general share-alike. Terms remain on the Board’s data. |
| AKS notice and [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) | No credit required for register attributes including reference point coordinates. Record MaRu, extract and date for traceability. Check other registers’ geometry separately. | No |
| [OSM](https://www.openstreetmap.org/copyright/en), [OSMF guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | Show **“© OpenStreetMap contributors”** with ODbL notice and link. Retain notices and offer the derivative database or qualifying changes under §4.6. | Yes for publicly used derivative databases |
| PRIA, [CC BY-SA 3.0 Estonia](https://creativecommons.org/licenses/by-sa/3.0/ee/legalcode) | Suggested credit “PRIA, Geospatial Aid Application Estonia Agricultural parcels, 2026, CC BY-SA 3.0 EE. Adapted by Lastbook.” Retain notices, link source and licence and state changes. | Yes for protected adaptations. §§3 and 4(d) treat database rights separately. Keep separate from OSM pending review. |
| [Päästeamet terms](https://www.rescue.ee/et/juhend/avaandmed), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.et) | **Not usable as found** for a freely redistributable adapted pack. Non-commercial only, no sharing adaptations. Carry source and licence notices for any permitted use. | No |
| [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) | Public domain, no credit required. Comparison only. | No |

[EU Implementing Regulation 2023/138](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R0138) (opened, Article 4(3) and Annex 1.2) covers high-value
geospatial data, including addresses, buildings and agricultural parcels. It provides for CC0,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) or equivalent or less restrictive terms. CC BY requires attribution, notices, the licence
and a change indication, without share-alike. The regulation alone does not establish a CC BY licence for an
individual download. In particular, PRIA’s own metadata links the Estonian ShareAlike port. Resolve that
difference before combining datasets.

## Suggested first pilot build

**Start with the place finder and help points for all of Estonia.** A first builder change could reproduce the
following small test with a pinned input, a receipt and checks for the islands and names. Use the existing
[`build_places_region.py`](../tools/build_places_region.py) with `--region Estonia`, an isolated `--out`
directory and the complete [dated PBF](https://download.geofabrik.de/europe/estonia/estonia-261227.osm.pbf) without a further cut. Pin the county ZIP above to test
coverage. Keep the Geofabrik source envelope and the administrative box distinct.

The PBF is 125,603,972 bytes, through `2026-12-27T21:21:36Z`, SHA-256 `fb794441…fbc66a6f`. Pin by digest
and retain the input at build time as dated downloads can rotate. The JSON carries both full hashes.

| Output of the local test with pyosmium 4.4.0 | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite` with full-text index | 9,845 | 1,822,720 |
| `national.sqlite` with help points only | 5,198 | 557,056 |
| Total | | 2,379,776 |

Both SQLite integrity checks returned `ok`. The builder reported 5,199 candidate POIs before its uniqueness
constraint. Stored rows include 59 hospitals, 482 pharmacies, 99 fire stations and 63 police points. These are
map records, with no completeness guarantee. All stored coordinates fit the national box. Twelve island or islet
place rows fall outside every padded county box. Do not assign everything in the extract to an Estonian county.

Check for Kärdla, Kuressaare **as a town**, Ruhnu, Piirissaar, Tallinn, Tartu, Narva and Võru. The finder also
contains a hamlet named Kuressaare and two city rows for Tallinn. Test kind and location as well as spelling.
The PBF has 78 nodes, two ways and one relation tagged `amenity=ferry_terminal`. Those 81 objects do not count
distinct terminals or establish any service schedule.

The 2.27 MiB figure is for those two files only. The size of a complete map remains **not checked**. Leave the base geometry,
address reader, other national layers, civil shelters, AED display, Setup and publication outside the first change.
A POI-only database cannot meet the country publication checks in [state_maps.py](../packaging/state_maps.py).
