# Detailed maps for Colombia: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
It makes no decision about coverage. No code reads [regions-co-proposed.json](regions-co-proposed.json).
Nothing here ships or changes the app, engine or build.

## How things were checked

On **28 December 2026** (UTC), an AI assistant read publisher records and licences, tried public downloads
without an account or API key and ran local checks at `7abe0b4`. **Opened** means the named page, response
or file was read. A prefix or sample is identified as such. **Search only** means a result was visible but
the page itself could not be read. **Not checked** marks a missing test or evidence. The JSON gives source
URLs, checks and hashes. The figures below come from source files and small probes. No complete pack was built.

- **`CO` already means Colorado.** Bogotá's suffix `DC` also means District of Columbia. Keep the whole
  subdivision code, including the hyphen.
- **Give the Caribbean islands their own download.** Including `CO-SAP` makes a single padded country rectangle
  about 29% larger, mostly by adding sea. Other boxes overlap enough to duplicate entire cities.
- **Bogotá has usable local address points.** Its cadastre supplied 1,804,478 plaque records under CC BY 4.0.
  They include secondary entrances. A reusable nationwide door file remains unconfirmed.
- **Two numbers after the street matter.** In `Calle 72 # 10-34`, the 10 identifies the cross street and
  the 34 helps locate the entrance. The current search splits them incorrectly.
- **Eight AED tags in the entire extract** make OpenStreetMap a poor basis for claims of emergency coverage.
  The regional builder also has no defibrillator class.

## What a region is

Propose **33 downloads**, one for each of the 32 departments (*departamentos*) plus Bogotá, Distrito Capital. The capital
district has its own code even where a surrounding department's box contains it. A common country extract can
feed all 33 builds. Someone installing just the islands should not have to take Bogotá's roads and addresses.

The [Geofabrik Colombia extract](https://download.geofabrik.de/south-america/colombia/index.html) (opened) is 336,566,530 bytes compressed. This is the
national input size. A place and help-point sample using nodes alone took 64 KiB for the islands and
1,216 KiB for the Bogotá box. Those figures exclude streets, terrain, building outlines and address indexes.
A single national install would avoid duplicated border detail. Its installed size is **not checked**.

### Codes

[DIAN’s *Anexo técnico del Documento Equivalente Electrónico*, §16.15.2, p. 1510](https://www.dian.gov.co/impuestos/factura-electronica/Documents/Anexo-Tecnico-Documento-Equivalente-Electronico-V1-0-final.pdf#page=1510)
and the [secondary ISO 3166-2:CO list](https://en.wikipedia.org/wiki/ISO_3166-2:CO) (both opened) agree on the 33 suffixes.
[ISO's own record](https://www.iso.org/obp/ui/#iso:code:3166:CO) was **not checked** beyond a 403 challenge.
The table keeps the two-digit Colombian codes separately, including leading zeroes. It uses the boundary's
Spanish names, including the full archipelago name. All 33 `shapeISO` values were literally `ADM1`.
Matching the Spanish names to the ISO list gave one match per feature.

Compared with all 52 entries in each of [`STATE_CODES`](../engine/address_search.py) and
[`NAMES`](../packaging/state_maps.py), no full code collides. **Never use `CO` as a map ID or index stem.**
`Lastbook-Map-CO.zip` and `addresses/CO.sqlite` would refer to Colorado. Among bare suffixes only `DC`
collides. All 32 department suffixes, including `CAQ`, `BOL` and `SAP`, have three letters. Truncating
`CAQ` gives California's `CA`. Truncating any full code gives Colorado's `CO`.

[Setup's manifest](../engine/setup/manifest.py) allows hyphens in map IDs. Address-index IDs and
[files carried over at install](../engine/setup/install.py) still require `[A-Z]{2}`. Map ID syntax alone
does not add Colombia to the publisher or make a Colombian address index installable.

### Boxes

The [geoBoundaries gbOpen COL ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/COL/ADM1/) identifies IGAC's 2024 *Departamentos*,
built 6 November 2026, ID `COL-ADM1-41075838`. The [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/COL/ADM1/geoBoundaries-COL-ADM1.geojson)
(opened, 37,386,481 bytes, SHA-256 `541dc194…a462dc70`) yielded 33 features, 35 polygons and 850,259
coordinate pairs including ring closures. The [source ZIP](https://raw.githubusercontent.com/wmgeolab/geoBoundaries/main/sourceData/gbOpen/COL_ADM1.zip) (opened) preserves
the IGAC licence image and the compiler's notes. The [live IGAC viewer](https://www.colombiaenmapas.gov.co/?e=-100.75804154869174,-5.984010205931133,-62.39378373620192,19.997396869787522,4686&b=igac&l=659&u=0&t=29&servicio=609)
opened, but its service-detail request timed out.

Take the minimum and maximum of every longitude and latitude. Subtract 0.15° on the west and south and
add 0.15° on the east and north, the margin in [`map_sets.state`](../derived/packs/pack-spec.json).
Then round west and south down and east and north up to 0.01° as in [REGIONS-NL.md](REGIONS-NL.md).
The US [`state_box`](../packaging/build_packs.py) itself adds the margin without that rounding.
Raw values below are displayed to five decimals. The JSON keeps the source decimals and full SHA-256.

| ISO code | DANE | Name | Polygons | Raw (west, south, east, north) | With 0.15° margin |
|---|---|---|---:|---|---|
| `CO-AMA` | 91 | Amazonas | 1 | -74.38763, -4.22594, -69.39665, 0.09726 | -74.54, -4.38, -69.24, 0.25 |
| `CO-ANT` | 05 | Antioquia | 1 | -77.12783, 5.41856, -73.88128, 8.87397 | -77.28, 5.26, -73.73, 9.03 |
| `CO-ARA` | 81 | Arauca | 1 | -72.36662, 6.03623, -69.42885, 7.10315 | -72.52, 5.88, -69.27, 7.26 |
| `CO-ATL` | 08 | Atlántico | 1 | -75.24952, 10.25329, -74.71833, 11.10537 | -75.40, 10.10, -74.56, 11.26 |
| `CO-BOL` | 13 | Bolívar | 1 | -75.70325, 6.99916, -73.74578, 10.80147 | -75.86, 6.84, -73.59, 10.96 |
| `CO-BOY` | 15 | Boyacá | 1 | -74.66496, 4.65520, -71.94960, 7.05556 | -74.82, 4.50, -71.79, 7.21 |
| `CO-CAL` | 17 | Caldas | 1 | -75.92251, 4.79970, -74.62746, 5.77918 | -76.08, 4.64, -74.47, 5.93 |
| `CO-CAQ` | 18 | Caquetá | 1 | -76.30622, -0.70584, -71.25385, 2.93833 | -76.46, -0.86, -71.10, 3.09 |
| `CO-CAS` | 85 | Casanare | 1 | -73.07777, 4.28748, -69.83591, 6.34611 | -73.23, 4.13, -69.68, 6.50 |
| `CO-CAU` | 19 | Cauca | 1 | -77.92834, 0.95803, -75.74782, 3.32894 | -78.08, 0.80, -75.59, 3.48 |
| `CO-CES` | 20 | Cesar | 1 | -74.13916, 7.67435, -72.88577, 10.86779 | -74.29, 7.52, -72.73, 11.02 |
| `CO-CHO` | 27 | Chocó | 1 | -77.88378, 3.96488, -76.00185, 8.67773 | -78.04, 3.81, -75.85, 8.83 |
| `CO-COR` | 23 | Córdoba | 1 | -76.51453, 7.34709, -74.78095, 9.44775 | -76.67, 7.19, -74.63, 9.60 |
| `CO-CUN` | 25 | Cundinamarca | 1 | -74.89063, 3.73013, -73.05256, 5.83726 | -75.05, 3.58, -72.90, 5.99 |
| `CO-DC` | 11 | Distrito Capital de Bogotá | 1 | -74.45085, 3.73063, -73.98613, 4.83701 | -74.61, 3.58, -73.83, 4.99 |
| `CO-GUA` | 94 | Guainía | 1 | -70.94249, 1.16549, -66.85689, 4.04195 | -71.10, 1.01, -66.70, 4.20 |
| `CO-GUV` | 95 | Guaviare | 1 | -73.66391, 0.65541, -69.99511, 2.92499 | -73.82, 0.50, -69.84, 3.08 |
| `CO-HUI` | 41 | Huila | 1 | -76.62466, 1.55213, -74.41303, 3.84321 | -76.78, 1.40, -74.26, 4.00 |
| `CO-LAG` | 44 | La Guajira | 1 | -73.66493, 10.39676, -71.11296, 12.45944 | -73.82, 10.24, -70.96, 12.61 |
| `CO-MAG` | 47 | Magdalena | 1 | -74.94660, 8.93649, -73.54184, 11.34891 | -75.10, 8.78, -73.39, 11.50 |
| `CO-MET` | 50 | Meta | 1 | -74.93551, 1.61773, -71.07753, 4.89910 | -75.09, 1.46, -70.92, 5.05 |
| `CO-NAR` | 52 | Nariño | 1 | -79.01021, 0.36242, -76.83368, 2.68390 | -79.17, 0.21, -76.68, 2.84 |
| `CO-NSA` | 54 | Norte de Santander | 1 | -73.63379, 6.87220, -72.04759, 9.29129 | -73.79, 6.72, -71.89, 9.45 |
| `CO-PUT` | 86 | Putumayo | 1 | -77.18681, -0.55270, -73.84132, 1.46732 | -77.34, -0.71, -73.69, 1.62 |
| `CO-QUI` | 63 | Quindío | 1 | -75.89580, 4.07531, -75.38317, 4.72136 | -76.05, 3.92, -75.23, 4.88 |
| `CO-RIS` | 66 | Risaralda | 1 | -76.21143, 4.66317, -75.37550, 5.56775 | -76.37, 4.51, -75.22, 5.72 |
| `CO-SAN` | 68 | Santander | 1 | -74.52895, 5.70754, -72.47706, 8.14501 | -74.68, 5.55, -72.32, 8.30 |
| `CO-SAP` | 88 | San Andrés, Providencia y Santa Catalina | 3 | -81.73562, 12.48036, -81.34910, 13.39473 | -81.89, 12.33, -81.19, 13.55 |
| `CO-SUC` | 70 | Sucre | 1 | -75.70443, 8.27788, -74.53260, 10.14548 | -75.86, 8.12, -74.38, 10.30 |
| `CO-TOL` | 73 | Tolima | 1 | -76.10574, 2.87108, -74.47482, 5.31934 | -76.26, 2.72, -74.32, 5.47 |
| `CO-VAC` | 76 | Valle del Cauca | 1 | -77.54977, 3.09124, -75.70724, 5.04739 | -77.70, 2.94, -75.55, 5.20 |
| `CO-VAU` | 97 | Vaupés | 1 | -72.03319, -1.22788, -69.11863, 2.08040 | -72.19, -1.38, -68.96, 2.24 |
| `CO-VID` | 99 | Vichada | 1 | -71.07793, 2.73711, -67.42366, 6.32257 | -71.23, 2.58, -67.27, 6.48 |
| | | Excluding CO-SAP | 32 | -79.01021, -4.22594, -66.85689, 12.45944 | -79.17, -4.38, -66.70, 12.61 |
| | | All features | 35 | -81.73562, -4.22594, -66.85689, 13.39473 | -81.89, -4.38, -66.70, 13.55 |

**Overlap.** Of 528 distinct pairs of rectangles, 94 intersect with positive area before padding and 122
afterwards. The padded boxes of Cundinamarca and Meta each contain all of Bogotá's raw box, Tolima's contains
Quindío's, and Bolívar's contains Sucre's. The Bogotá sample includes Soacha and Facatativá. Use boxes to
fetch candidates, then assign addresses by department code and other points by polygon. Keep enough adjoining
roads for continuity and deduplicate by source and object ID when maps are combined.

**Islands and borders.** The 32 mainland units span 12.47° by 16.99° with padding. Adding San Andrés,
Providencia and Santa Catalina makes that 15.19° by 17.93°. The 29% comparison uses square degrees of envelope,
not land area or bytes. The archipelago's three pieces have a separate, non-overlapping box. The remaining
features each have one exterior ring and no holes. This file cannot prove the absence of enclaves or offshore
territory. [Parques Nacionales’ Malpelo research portfolio, p. 3](https://intranet.parquesnacionales.gov.co/wp-content/uploads/2016/05/Porta.InvestiSFFMalpelo.pdf#page=3)
(opened via web, direct 403) places the Pacific island at 4°00′08″ N, 81°36′31″ W, outside **every** padded
regional box. Check detached islands separately before claiming coverage. The source notes assign a disputed
tract between Huila and Cauca to Huila for coding. IGAC also cautions about river-bank lines. These are source
choices for map cuts and imply no position on land or maritime boundaries.

**Cross-checks** (both opened). [OCHA's Colombia COD-AB v01, from DANE](https://data.humdata.org/dataset/cod-ab-col) gave
`−81.73562, −4.22711, −66.84631, 13.39473` from both ADM0 and ADM1 in its GeoJSON ZIP. Every edge differs
by less than 0.011° from the IGAC-derived extent. [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)
v5.1.1 gave `−81.72370, −4.23648, −66.87506, 13.57836` for `ADM0_A3=COL`, about 0.184° farther north.
The cause of that difference is **not checked**. Geofabrik's extract polygon reaches 16.41924° N and
is a download cut, unsuitable for administrative boundaries.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). OSM means OpenStreetMap contributors via Geofabrik.
The [Colombia download page](https://download.geofabrik.de/south-america/colombia/index.html) and the [dated PBF](https://download.geofabrik.de/south-america/colombia/colombia-261227.osm.pbf) were **opened** anonymously.
Each OSM row below uses that same file and the ODbL 1.0. No listed source requires the app to go online.

| Layer | US source today | Proposed source and publisher | Licence | Anonymous access and check |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | ESA / Airbus [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) | WorldDEM-30 | **opened** [AWS listing](https://registry.opendata.aws/copernicus-dem/), tile list and two TIFF headers, Bogotá and San Andrés, HTTP 206 |
| Water (`water.sqlite`) | USGS NHD | OSM rivers and water areas, [IGAC basic cartography](https://www.arcgis.com/sharing/rest/content/items/b7bfa31d995d472aa98c48a2161cdbc9?f=json) for comparison | ODbL, CC BY 4.0 respectively | **opened** PBF and IGAC GeoJSON samples, no key |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams and dykes. [XM reservoir list](https://www.datos.gov.co/api/views/tyjy-jp88) excluded | ODbL. XM licence missing | **opened** PBF and XM metadata, linked SIMEM page 404 |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover consortium, 2021 v200](https://esa-worldcover.org/en/data-access) for land cover only. IDEAM candidate below | CC BY 4.0 for WorldCover | **opened** S3 TIFF prefix for N03W075 without login. Terrascope download needs login |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM nationally, [Construcción. Bogotá D.C](https://datosabiertos.bogota.gov.co/dataset/construccion) from UAECD locally | ODbL, CC BY 4.0 | **opened** PBF and anonymous city ZIP prefix, polygon schema read |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM plus [IGAC geographic names](https://mapas.igac.gov.co/server/rest/services/carto/nombresgeograficos/MapServer) | ODbL, CC BY 4.0 for IGAC's own open names | **opened** PBF, anonymous service count and one GeoJSON point |
| Roads and base map (`national.sqlite`) | OSM | OSM, with [IGAC 1:100,000](https://www.datos.gov.co/dataset/Base-de-datos-vectorial-b-sica-Colombia-Escala-1-1/dktp-7nb7) as an alternative | ODbL, CC BY 4.0 | **opened** PBF and IGAC catalogue. IGAC data request timed out |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [UAECD plaques](https://datosabiertos.bogota.gov.co/dataset/placa-domiciliaria) for urban Bogotá, [4-72 zones](https://visor.codigopostal.gov.co/472/visor/?hl=es) as reference, OSM tags elsewhere | CC BY 4.0, 4-72 terms, ODbL | **opened** city ZIP, postal CSV, postal ZIP header and PBF anonymously |
| Help points (`poi`) | OSM | OSM amenities and selected emergency features | ODbL | **opened** PBF, tag counts below. Real-world availability **not checked** |

### National and district sources

- **Terrain.** GLO-30 is a surface model. Trees and tall buildings can affect relief. The
  [IGAC catalogue](https://datos-abiertos-igac-igac-oit.hub.arcgis.com/data.json) (opened) marks *Modelo Digital de Elevación. Colombia. SRTM 30 Metros.
  Año 2011* CC BY 4.0. Its [WMS capabilities](https://mapas.igac.gov.co/server/services/relieve/srtm30metros/MapServer/WMSServer?SERVICE=WMS&REQUEST=GetCapabilities) stop at 79.622296° W, east of San Andrés.
  The raw height grid and upstream NASA/NGA terms are **not checked**. A rendered map cannot supply heights.
- **Hydrography.** The same catalogue (opened) links its 1:500,000 vector record dated 2014 to a service
  named [Carto500000_Colombia_2016](https://mapas.igac.gov.co/server/rest/services/carto/carto500000colombia2016/MapServer?f=json). A [drainage line](https://mapas.igac.gov.co/server/rest/services/carto/carto500000colombia2016/MapServer/22/query?where=1%3D1&outFields=*&outSR=4326&resultRecordCount=1&f=geojson) and an
  [Embalse de Chuza polygon](https://mapas.igac.gov.co/server/rest/services/carto/carto500000colombia2016/MapServer/39/query?where=1%3D1&outFields=*&outSR=4326&resultRecordCount=1&f=geojson) came back anonymously. Check the vintage before use.
  The finer 2022 record has [CC BY 4.0 metadata](https://www.datos.gov.co/api/views/dktp-7nb7) but its services timed out.
  IGAC's [names count](https://mapas.igac.gov.co/server/rest/services/carto/nombresgeograficos/MapServer/0/query?where=1%3D1&returnCountOnly=true&f=json) was 342,113. A [sample](https://mapas.igac.gov.co/server/rest/services/carto/nombresgeograficos/MapServer/0/query?where=1%3D1&outFields=*&outSR=4326&resultRecordCount=1&f=geojson) had
  `NGNPrincip` and the placeholder `Sin información` in `NGNAlterno`. Skip that placeholder.
- **Water and land cover.** IDEAM's [Zonificación Hidrográfica Colombia](https://www.datos.gov.co/api/views/5kjg-nuda)
  (opened, CC BY-SA 4.0) supplied a [basin polygon](https://www.datos.gov.co/resource/5kjg-nuda.json?$limit=1).
  It delineates catchments. It cannot replace river lines or dam locations. Its sensor disclaimer also needs
  clarification. IDEAM's [CORINE download FAQ](https://www.ideam.gov.co/atencion-y-servicios-a-la-ciudadania/preguntas-frecuentes/se-puede-descargar-la-informacion-cartografica-de-coberturas-de-la) opened, but
  [the 2024 layer](https://visualizador.ideam.gov.co/gisserver/rest/services/Estado_Cobertura_Tierra/FeatureServer/10) is **search only**. Its sample timed out. WorldCover's 11 classes
  include cropland. They cannot distinguish the orchards, vineyards and berries in `tools/build_crops.py`.
  Leave those kinds empty.
- **DANE.** The [2025 integrated Marco Geoestadístico Nacional](https://cdge.dane.gov.co/maps/798ecd3194794ed69653ea3f948a9f4b) and
  [2025 address level](https://cdge.dane.gov.co/maps/f4da68d803fe4e998885f940cb92e283) are public in the [DANE catalogue](https://cdge.dane.gov.co/data.json)
  (opened). The licence fields were empty and the map services failed TLS. The
  [Geoportal licence page](https://geoportal.dane.gov.co/acerca-del-geoportal/licencia-y-condiciones-de-uso/) mentioned CC BY 4.0 in **search only**. The separate
  [general site terms](https://www.dane.gov.co/index.php/terminos-y-condiciones) (opened via web)
  are insufficient evidence for these files. The HDX licence covers its own release.
- **Bogotá.** Unidad Administrativa Especial de Catastro Distrital (UAECD), via IDECA and Datos Abiertos
  Bogotá, labels both products CC BY 4.0 on the district pages and in the national metadata for
  [plaques](https://www.datos.gov.co/api/views/kqy8-739h) and [construction](https://www.datos.gov.co/api/views/3bic-iafs) (opened).
  After timeouts the [plaque ZIP](https://datosabiertos.bogota.gov.co/dataset/d4a31443-789c-478a-9db2-ff967e1d9a50/resource/d612e92f-1815-4db8-9756-23f877918c5f/download/pdom.gpkg.11.26.zip) downloaded in full (109,246,008 bytes).
  Its `PDOM` table has 1,804,478 EPSG:4326 points, 1,790,772 distinct non-null plaque codes and 1,120,249
  principal entries. There are 1,448 null road labels and 86 null plaque labels. Keep the type and test
  duplicates. The [construction ZIP](https://datosabiertos.bogota.gov.co/dataset/397ccbd8-e2c5-4700-b90e-b68d101ab0c5/resource/2e619105-f07a-45c9-944b-ecc8ee206ef1/download/const.gpkg.11.26.zip) reported 393,272,831 bytes. Its decompressed prefix
  showed `CONST` polygons with `CONNPISOS` and `CONALTURA`. Height units, completeness and total building
  count are **not checked**.

### Help points and other OSM checks

The Colombia extract lists data through 27 December 2026 at 21:21:36 UTC. A local PBF scan counted raw
objects by tag. These include border spill, ways and relations that can describe the same site, and features
the app would filter. Taginfo returned 429. No counts below depend on it.

| Tag | Nodes | Ways | Relations |
|---|---:|---:|---:|
| `highway=*` | 82,977 | 1,169,864 | 357 |
| `building=*` | 2,306 | 3,630,877 | 6,476 |
| `addr:housenumber=*` | 19,748 | 28,126 | 357 |
| `waterway=dam` | 26 | 94 | 5 |
| `waterway=river` | 27 | 15,332 | 98 |
| `natural=water` | 56 | 41,395 | 1,735 |
| `man_made=dyke` | 0 | 9 | 0 |
| `amenity=hospital` | 1,010 | 1,130 | 61 |
| `amenity=clinic` | 568 | 582 | 13 |
| `amenity=drinking_water` | 323 | 0 | 0 |
| `amenity=pharmacy` | 3,671 | 649 | 1 |
| `amenity=police` | 776 | 981 | 18 |
| `amenity=shelter` | 237 | 1,072 | 0 |
| `amenity=fire_station` | 187 | 175 | 4 |
| `emergency=defibrillator` | 8 | 0 | 0 |

[`build_places_region.py`](../tools/build_places_region.py) reads areas too, which matters for hospitals.
A hospital pin says nothing about an emergency department. Keep public-transport shelters out, distinguish
`drinking_water=no` from drinking water and keep reservoirs, dams and dykes distinct. No complete licensed
dam or AED inventory was verified. Neither the regional builder nor [the layer list](../web/map.js) offers
an AED class. Do not treat eight mapped defibrillators as a directory or infer access. The
[Policía Nacional's emergency listing](https://www.policia.gov.co/inicio) (opened) gives **123**. Emergency content changes
are outside this proposal.

## How addresses are written

The [UPU Colombia sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/colEn.pdf), [S42 format description](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/s42/colEn.pdf),
[Bogotá's nomenclature guide](https://bogota.gov.co/mi-ciudad/hacienda/nomenclatura-vial-y-domiciliaria-en-bogota-que-es-y-mas-informacion) and [4-72 visor](https://visor.codigopostal.gov.co/472/visor/?hl=es) were **opened**.

- **Street and entrance.** Start with the *vía principal* where the entrance is, then the intersecting
  *vía generadora*, then the *placa*. In the Bogotá grid the last number approximates metres from the
  reference axis, adjusted for the side's parity. Accept `Calle 72 # 10-34` and `Carrera 7 No. 32-16` as
  examples of the syntax, without asserting a real door. Accept `#`, `No.` and spaces as separators.
  Recognise Calle, Carrera, Avenida, Diagonal and
  Transversal and aliases such as `CL`, `KR`, `AV`, `DG` and `TV`. Keep letters, `Bis`, leading zeroes
  and `Sur` or `Este` with the correct component. S42 has two quadrant fields (`DG 59 SUR 17 59 ESTE`).
- **Units and places.** Preserve building, block, interior, floor and apartment separately. In
  `CL 4 71D 30 AP 103`, 103 is the apartment. Real Bogotá records include `KR 8FBIS` with plaque
  `156 13` and `KR 1A` with `IN 2`. Preserve the original label even if a parser cannot split it.
  Keep barrio or localidad, municipality, department when given and country for international mail.
  A rural address may identify a vereda and municipality without any numbered street.
- **Postcode.** UPU shows six digits with the locality. The pairs identify department, postal zone and
  district. S42 also shows codes on a separate line and examples without one. Make the code optional in
  search. How often people type it is **not checked**. The [4-72 CSV](https://visor.codigopostal.gov.co/472/visor/Codigos_Postales_Nacionales.csv) (opened)
  lists `110111` for Usaquén in Bogotá. Of 3,681 values, 460 had five digits. Restoring a leading zero to
  those yielded 3,681 distinct strings, every prefix matching its department. Validate the prefix before
  padding. The server's Last-Modified date was 16 March 2017. Confirm currency before shipping any zones.
- **Names.** Display `á é í ó ú ñ ü` intact. Match an unaccented fallback after exact spelling, preserving
  distinctions such as `ñ` for ranking. Keep street and town aliases in the language supplied.
  [IGAC's San Andrés project](https://expediciones.igac.gov.co/san_andres/) and [OCCRE](https://occre.gov.co/terms-of-service/) (opened) document
  Raizal Creole, English and Spanish. Providencia island is also called Old Providence. The regional
  builder takes one alternative from a fixed language list that includes English and Spanish. Additional
  local variants need separate indexing.

### What the current search does

These are calls to [`engine/address_search.py`](../engine/address_search.py) at the checked revision.
All four street-first examples fail `is_address_query`, which expects a leading number. They reach the
German-order parser, which can search only `de-1` indexes.

| Input | Result from `_parts_de` |
|---|---|
| `Calle 72 # 10-34` | House `34`, street `calle 72 10` |
| `Carrera 7 No. 32-16` | House `16`, street `carrera 7 no 32` |
| `Calle 72 # 10-34, Bogotá 110111` (parser test) | House `110111`, postcode empty |
| `CL 4 71D 30 AP 103` | House `103`, street ends in `ap` |

`normalize()` yields `bogot`, `nari o` and `itag` for Bogotá, Nariño and Itagüí. The US path takes
five-digit ZIPs including the base of ZIP+4. [`tools/build_addresses.py`](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, applies `left(postcode, 5)` and keeps `state.upper()[:2]`.
A Colombian index needs a matching search rule for the grid, units and optional postcode, with full
region IDs. Preserve the current `us` and `de-1` paths.

## Licences and attribution

The following licence texts were **opened**. Keep the source link, version and notices with each offline
layer. Store data under different terms separately until the obligations for a combined database are clear.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike.** Use “© OpenStreetMap contributors” visibly by the map,
  identify the licence and include its text or URL with the database. Follow the
  [OSMF guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and [OSM credits](https://www.openstreetmap.org/copyright). Offer a publicly used derivative
  database under the ODbL and provide the machine-readable database or complete changes under §4.6.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Retain supplied credits, copyright, licence and
  disclaimer notices, link the source where practicable and the licence, and identify changes. No universal
  fixed sentence. [IGAC Resolución 616 de 2020](https://www.igac.gov.co/sites/default/files/transparencia/normograma/resolucion_616_de_2020.pdf), articles 2, 3 III and 7, covers IGAC's own
  open data, including geographic names. Check joint products and reserved information separately.
  Use “Instituto Geográfico Agustín Codazzi - IGAC” and “Unidad Administrativa Especial de Catastro Distrital - UAECD”
  with the respective titles, version, URL and changes. The [geoBoundaries guidance](https://www.geoboundaries.org/) asks for
  its name in credits or help and the full web address offline. Proposed boundary credit follows.

  > Boundaries adapted from Instituto Geográfico Agustín Codazzi - IGAC (2024), via geoBoundaries
  > (https://www.geoboundaries.org/), COL-ADM1-41075838, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
  > Envelopes calculated and padded by Lastbook.

- **[WorldCover](https://esa-worldcover.org/en/data-access), CC BY 4.0.** Cite [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221)
  and describe changes. Use the published map credit “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[4-72 open licence](https://visor.codigopostal.gov.co/472/visor/Clausula_Licencia_Abierta.pdf).** The exact required credit is
  “Fuente: MINTIC- Servicios Postales Nacionales 4-72 (Unidad Código Postal Colombia)”. Retain usage and update metadata,
  state the last update if supplied, keep state data public, avoid distortion and protect personal data.
  No express same-licence requirement was found.
- **[Copernicus WorldDEM-30, article 6](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), no share-alike.** Use the following notice for
  adapted terrain. For the unmodified source begin at “© DLR”. Include the second notice in either case,
  pass the obligations on to subsequent distributors and avoid implying endorsement.

  > produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

  > The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

- **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en), share-alike.** IDEAM's zoning record credits
  “Instituto de Hidrología, Meteorología y Estudios Ambientales - IDEAM, Bogotá D.C.”. Credit the dataset, link
  the licence and source, record changes and use compatible share-alike terms for adaptations.
- **Cross-checks.** HDX names [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode) even though its API also says
  `isopen=false`. No share-alike or fixed sentence. Suggested credit “Colombia - Subnational Administrative Boundaries, DANE / OCHA, COD-AB v01, via HDX. Extents calculated by Lastbook.”
  Keep notices and both links. [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) is public domain. Its optional
  credit is “Made with Natural Earth.”
- **Not usable as found.** DANE MGN 2025 and its address level, the IDEAM 2024 land-cover layer and
  the XM reservoir list lack a verified open grant in these checks. Leave them out. The IGAC SRTM
  rendered service is also unsuitable as a raw elevation download.

## Suggested first pilot build

Start with **`CO-SAP`**, places and help points only. Its box is isolated and it exercises three islands
without requiring a national address parser. Quindío has a smaller padded rectangle but the same node
probe there returned 1,956 places and 1,159 help points, including neighbouring towns.

1. Pin the [27 December Colombia PBF](https://download.geofabrik.de/south-america/colombia/colombia-261227.osm.pbf) (SHA-256 `ec5e3551…4a7e9177`) and the
   2024 IGAC-derived snapshot above. Record their full hashes from the JSON, dates and notices.
   Keep the national input on the build machine.
2. Run `tools/build_places_region.py` in its own output directory with
   `--region CO-SAP --bbox=-81.89,12.33,-81.19,13.55`. Inspect area features as well as nodes.
   Check San Andrés, Providencia and Santa Catalina individually. Check San Andrés and Santa Isabel
   in the finder. Do not silently drop smaller islands when refining the cut.
3. Review the three offshore `place=locality` nodes labelled as Colombia–Nicaragua dispute points.
   A box admits them as ordinary place names. Keep boundary annotations separate from settlement results
   without deciding the boundary. Verify reruns, attribution and that existing US files stay unchanged.

**Expected size.** A scratch scan used the builder's place and help filters on nodes with plain region detail
and its SQLite schema and indexes. It produced 86 places including those three markers (45,056 bytes) and
47 help points (20,480 bytes). Twenty places and eleven help points were north of 13° N. Allow roughly
1 MiB for both files with areas and extra names. That is a planning allowance. The full builder and
installed size are **not checked**.

Leave the street base, terrain, water, crops, buildings, address search, new AED classes, Setup, publication
and country merge for later work. The two pilot databases alone would not constitute a complete map set.
