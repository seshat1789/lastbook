# Detailed maps for Peru: a proposal

**28 December 2026** · This proposal is for discussion. The choice of regions and sources remains open. It follows
[MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). No code reads [regions-pe-proposed.json](regions-pe-proposed.json).
Nothing here ships or changes the app, engine or build tools.

## How things were checked

An AI assistant read public pages and licences, fetched files anonymously and ran the existing place builder at
`7abe0b4`. Dates use Peru time. **opened** means the page, file or API answer was actually read. For large rasters
it means the stated listing or header only. **search only** means a search result was visible but the page was
blocked. **not checked** identifies the missing test or evidence. The JSON gives source URLs, licence links,
input hashes and full-precision boxes. Counts below describe the specified snapshots.

- **26 codes, 24 proposed downloads.** The national file has 25 features. Splitting Lima gives 26 units. Shipping
  Lima department, Metropolitan Lima and Callao together avoids repeating the metropolitan street network.
- **The coast needs an island check.** Two boundary sources miss a documented point on San Lorenzo in their raw
  Callao boxes. The usual margin brings it back into the rectangle.
- **The Andes need a terrain adapter.** The public GLO-30 list covers all 147 degree cells touched by the national
  polygons. The tile names and pixel positions differ from the US builder's assumptions.
- **House-number coverage is limited.** One Lima settlement has 13 codes in the postal workbook. Only 45,159 objects
  in the Peru OSM extract have both a street and a house number. Start with places and help points.

## What a region is

Peru has 24 departments and the Constitutional Province of Callao. Below these come provinces and districts.
The [INEI geographic codes](https://catalogo.datosabiertos.gob.pe/dataset/ubigeos-codigos-de-ubicacion-geografica-instituto-nacional-de-estadistica-e-informatica-in) (opened) identify those three levels in pairs of digits.
The 2022 file has 25 department-level codes, 196 provinces and 1,891 districts. These are counts in that file.

[INEI's statistical notes](https://www.inei.gob.pe/peru_en_cifras/) (opened, notes 1–2) separate **Lima Metropolitana**, the 43 districts of
Lima province (`1501`), from the 128 districts in the nine remaining provinces of Lima (`1502`–`1510`). Those are Barranca, Cajatambo,
Canta, Cañete, Huaral, Huarochirí, Huaura, Oyón and Yauyos. Use `PE-LMA` for the first and `PE-LIM` for the nine.
Callao (`07`, province `0701`) remains `PE-CAL`. The wider urban area is a poor boundary for any one of these codes.

**Offer 23 individual department maps and one Lima–Callao map.** Keep the three member codes for search. The
group has no ISO code. Keep `PE` for country context and as a possible national alternative. A countrywide place
index is practical, but the national rectangle is 12.98° by 18.63° and the 26 whole WorldCover tiles alone take
806,493,731 bytes before clipping. Tumbes needs only a 1.23° by 1.16° rectangle. Those figures compare inputs
and extents. Finished street-map sizes remain **not checked**.

### Codes

The [ISO 3166-2 Newsletter II-2](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-2_2010-06-30.pdf) (opened via the web reader,
30 June 2010, pp. 54–55) gives the codes and Spanish, Quechua and Aymara forms in the JSON. Its `PE-LMA*`
also appears in geoBoundaries. Use `PE-LMA` as the identifier. The [secondary ISO list](https://en.wikipedia.org/wiki/ISO_3166-2:PE)
(opened) reports the 2014 category change to 25 regions and one municipality. The [current ISO entry](https://www.iso.org/obp/ui/#iso:code:3166:PE)
was **search only** (403 and a JavaScript shell). The JSON records the historical spellings separately,
including `Ancash` alongside Áncash and Cusco alongside Cuzco.

- I compared `STATE_CODES` in `engine/address_search.py` with `NAMES` in `packaging/state_maps.py`.
  Both have the same 52 keys. There are no collisions with `PE`, the 26 full IDs or their three-letter suffixes.
  [Statistics Canada](https://www.statcan.gc.ca/en/subjects/standard/sgc/2021/introduction) (opened, table of codes) gives **PE** for Prince Edward Island, **CA-PE**
  internationally. Keep the country prefix on subdivisions in both countries.
- Taking two characters from the full ID collapses every region to `PE`. Taking two from the suffix gives
  `ARE → AR` (Arkansas), `CAJ/CAL → CA` (California), `LAL/LAM → LA` (Louisiana), `MDD → MD` (Maryland),
  `MOQ → MO` (Missouri) and `PAS → PA` (Pennsylvania).
- A hyphenated map ID fits Setup. At this revision `engine/setup/manifest.py:97` still limits address-index IDs
  to `[A-Z]{2}` and `engine/setup/install.py:472` carries over only matching `.sqlite` and `.json` names.
  Publishing an index such as `PE-TUM.sqlite` needs separate work.

### Boxes

Use IGN's [Limites Departamentales](https://catalogo.datosabiertos.gob.pe/dataset/limites-departamentales) (opened, national open data catalogue, ODC-By).
These are 1:100,000 **reference** boundaries. The two WGS 84 shapefiles name INEI in `FUENTE`. Their metadata
mentions 2022 inputs. The catalogue date of 31 March 2026 is not a survey date. The advertised IP addresses
returned 404. The same paths on the HTTPS catalogue host worked without a key.

| Archive | Contents measured | Bytes | SHA-256, abbreviated |
|---|---|---:|---|
| [departamentos_limites.zip](https://catalogo.datosabiertos.gob.pe/dataset/5fa6cdf8-4649-4428-b32e-e18834c67396/resource/4b23da27-29e2-4884-9e08-e0a303680f79/download/departamentos_limites.zip) | 25 records, 34 exterior rings, 6 holes, 334,429 vertices | 4,039,979 | `bcb056f4…03ce58df` |
| [distritos_limites.zip](https://catalogo.datosabiertos.gob.pe/dataset/5fa6cdf8-4649-4428-b32e-e18834c67396/resource/2e5af59a-d9b6-4cce-970a-c4ecf813feb8/download/distritos_limites.zip) | 1,891 records, 171 used to split Lima | 18,752,137 | `6e305a08…564e1842` |

For each feature take the minimum and maximum longitude and latitude of **all vertices**, including every part.
Use `CODDEP` except for Lima, where the district `UBIGEO` prefixes select the two sets. The raw departmental
Lima box before splitting is `-77.886310, -13.323514, -75.507500, -10.274186` (four parts). The separate
[IGN provincial layer](https://www.idep.gob.pe/geoportal/rest/services/DATOS_GEOESPACIALES/L%C3%8DMITES/MapServer/4) (opened, ten Lima features queried) agrees with both grouped
district extents to within 0.000001°. No open licence was verified there. It is **not usable as found**.

The margin follows `map_sets.state` in `derived/packs/pack-spec.json`. Subtract 0.15° west and south, add 0.15°
east and north, then round the lower edges **down** and upper edges **up** to 0.01°. The last step follows the
[Netherlands proposal](REGIONS-NL.md). `state_box` itself adds the margin without rounding. Raw values below
are displayed to six decimals. Padding uses the original coordinates.

| Code | CODDEP | Name | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---|---:|---|---|
| `PE` |  | Peru | 34 | -81.328230, -18.350928, -68.652279, -0.038606 | -81.48, -18.51, -68.50, 0.12 |
| `PE-AMA` | 01 | Amazonas | 1 | -78.712290, -6.986759, -77.132303, -2.986125 | -78.87, -7.14, -76.98, -2.83 |
| `PE-ANC` | 02 | Áncash | 1 | -78.658480, -10.786450, -76.725970, -8.049707 | -78.81, -10.94, -76.57, -7.89 |
| `PE-APU` | 03 | Apurímac | 1 | -73.847446, -14.842730, -72.051200, -13.170715 | -74.00, -15.00, -71.90, -13.02 |
| `PE-ARE` | 04 | Arequipa | 1 | -75.073326, -17.285007, -70.804085, -14.632745 | -75.23, -17.44, -70.65, -14.48 |
| `PE-AYA` | 05 | Ayacucho | 1 | -75.139826, -15.630065, -72.846825, -12.167880 | -75.29, -15.79, -72.69, -12.01 |
| `PE-CAJ` | 06 | Cajamarca | 1 | -79.458571, -7.763461, -77.741302, -4.623873 | -79.61, -7.92, -77.59, -4.47 |
| `PE-CAL` | 07 | Callao | 1 | -77.187963, -12.079514, -77.077731, -11.817827 | -77.34, -12.23, -76.92, -11.66 |
| `PE-CUS` | 08 | Cusco | 1 | -73.973997, -15.458288, -70.345072, -11.212293 | -74.13, -15.61, -70.19, -11.06 |
| `PE-HUV` | 09 | Huancavelica | 1 | -75.809658, -14.129920, -74.271292, -11.984680 | -75.96, -14.28, -74.12, -11.83 |
| `PE-HUC` | 10 | Huánuco | 1 | -77.317486, -10.488891, -74.525351, -8.305107 | -77.47, -10.64, -74.37, -8.15 |
| `PE-ICA` | 11 | Ica | 1 | -76.398363, -15.443375, -74.646241, -12.964933 | -76.55, -15.60, -74.49, -12.81 |
| `PE-JUN` | 12 | Junín | 1 | -76.519227, -12.683716, -73.355129, -10.652894 | -76.67, -12.84, -73.20, -10.50 |
| `PE-LAL` | 13 | La Libertad | 1 | -79.690621, -8.970890, -76.901243, -6.941453 | -79.85, -9.13, -76.75, -6.79 |
| `PE-LAM` | 14 | Lambayeque | 1 | -80.627133, -7.177127, -79.120848, -5.480387 | -80.78, -7.33, -78.97, -5.33 |
| `PE-LIM` | 15 | Lima | 128 | -77.886310, -13.323514, -75.507500, -10.274186 | -78.04, -13.48, -75.35, -10.12 |
| `PE-LMA` | 15 | Lima Metropolitana | 46 | -77.198803, -12.519932, -76.620824, -11.572407 | -77.35, -12.67, -76.47, -11.42 |
| `PE-LOR` | 16 | Loreto | 1 | -77.825958, -8.715191, -69.949039, -0.038606 | -77.98, -8.87, -69.79, 0.12 |
| `PE-MDD` | 17 | Madre de Dios | 1 | -72.428739, -13.341720, -68.652279, -9.873393 | -72.58, -13.50, -68.50, -9.72 |
| `PE-MOQ` | 18 | Moquegua | 1 | -71.490797, -17.821483, -69.995052, -15.975964 | -71.65, -17.98, -69.84, -15.82 |
| `PE-PAS` | 19 | Pasco | 1 | -76.730241, -11.155770, -74.130981, -9.445704 | -76.89, -11.31, -73.98, -9.29 |
| `PE-PIU` | 20 | Piura | 1 | -81.328230, -6.372080, -79.210040, -4.082922 | -81.48, -6.53, -79.06, -3.93 |
| `PE-PUN` | 21 | Puno | 7 | -71.118092, -17.295470, -68.814217, -13.003926 | -71.27, -17.45, -68.66, -12.85 |
| `PE-SAM` | 22 | San Martín | 1 | -77.775677, -8.785857, -75.486765, -5.406467 | -77.93, -8.94, -75.33, -5.25 |
| `PE-TAC` | 23 | Tacna | 1 | -71.139441, -18.350928, -69.467316, -16.770432 | -71.29, -18.51, -69.31, -16.62 |
| `PE-TUM` | 24 | Tumbes | 1 | -81.041911, -4.231900, -80.126792, -3.381773 | -81.20, -4.39, -79.97, -3.23 |
| `PE-UCA` | 25 | Ucayali | 1 | -75.947886, -11.448342, -70.494417, -7.262049 | -76.10, -11.60, -70.34, -7.11 |

The national row counts polygons in the department file. The two Lima rows count district exterior rings **before**
merging. The 46 in Lima Metropolitana describe 43 districts, not 46 isolated pieces. Puno has seven exterior
rings and three holes. Arequipa, Ayacucho and Cusco each have one hole. Ring counts alone do not establish
legal enclaves or exclaves. No separate overseas unit appears in these files.

### Where a rectangle misleads

- **Overlap.** 72 of 325 pairs of padded boxes intersect in positive area. `PE-LIM` contains the entire padded
  `PE-LMA` box, which contains padded `PE-CAL`. The group can use `-78.04, -13.48, -75.35, -10.12`.
  Padded Cusco also encloses padded Apurímac. A separate Apurímac download still gives a smaller cut.
  Padded Loreto contains the raw San Martín box. In the trial, the three Lima–Callao boxes held 12,930,
  11,053 and 9,902 help rows respectively. One cut keeps all 12,930 distinct rows and avoids 20,955 repeated
  rows across the three downloads. Use a box to fetch candidates, then a reliable administrative
  code or polygon for membership. Preserve a little cross-border road context separately.
- **Cross-check.** [Peru - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-per) (OCHA HDX, IGN via OCHA ROLAC,
  CC BY 3.0 IGO, opened) has 25 ADM1 features and 26 parts. Its ADM0 and combined ADM1 yield
  `-81.328230, -18.352311, -68.652329, -0.038777`, within 0.0014° per edge of IGN. The sources share IGN ancestry. COD-AB v01
  has 196 provinces but only 1,873 districts, and the catalogue flags it for update. `PER.015` includes the
  capital. `PER.015.001` isolates Lima province. The [GeoJSON ZIP](https://data.humdata.org/dataset/54fc7f4d-f4c0-4892-91f6-2fe7c1ecf363/resource/760d9671-f602-4e77-86ae-7c05ebb1d86b/download/per_admin_boundaries.geojson.zip) (`6afa22ab…fbb0e6c1`)
  was repackaged in December 2026. Its source boundaries are dated 24 July 2015.
- **Islands.** [geoBoundaries gbOpen PER ADM1](https://www.geoboundaries.org/api/current/gbOpen/PER/ADM1/) (opened, 2008 reference year,
  `979cbfd1…6d57f4e7`) has 26 features and 29 parts. Its extent is `-81.327698, -18.359440, -68.642818, -0.014090`. It has three
  Callao parts where IGN and HDX each have one. [INEI's Callao table 1.4](https://prototipo.regioncallao.gob.pe/contenidos/contenidosGRC/DATAINTRANET/estadisticaNacional/CE%20Callao%202023-INEI-2_archivos/sheet006.htm) (opened)
  puts a San Lorenzo mark at about `-77.223889, -12.089722`, west and south of both raw Callao boxes but
  inside both padded boxes. A strict mainland clip would lose it. Check offshore features separately.
- **Borders.** The Tumbes rectangle reaches towards Ecuador, the Puno cut includes Lake Titicaca and the
  padded northern edge of Loreto crosses the equator. These rectangles say nothing about jurisdiction.
  Other remote islands, river movements and legal border questions were **not checked**.

## Sources, layer by layer

The shared OSM source in the table is [Download OpenStreetMap for Peru | Geofabrik Download Server](https://download.geofabrik.de/south-america/peru/index.html)
(opened). The [dated PBF](https://download.geofabrik.de/south-america/peru/peru-261228.osm.pbf) came through without credentials, **260,130,874 bytes**,
SHA-256 `8bce5209…59008d12`. Its [published MD5](https://download.geofabrik.de/south-america/peru/peru-261228.osm.pbf.md5) matched. The moving page said data to
27 December at 21:21:36 UTC. The actual PBF header says **28 December 2026 at 21:21:02 UTC**. Use the latter
for the counts here. Taginfo returned 429. I counted nodes, ways and relations in the file with pyosmium 4.4.0.
These are counts of tagged objects in the extract, including border context. A single facility can have several
objects. No completeness estimate follows from these counts.

| Layer | US source today | Proposed source and publisher | Licence | Anonymous access | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), Airbus / EU / ESA | WorldDEM-30 | AWS list and TIFF byte ranges | opened |
| Water (`water.sqlite`) | USGS NHD | OSM contributors via Geofabrik, channels and areas | ODbL 1.0 | Peru PBF | opened |
| Dams and flood defences | USACE NID | OSM contributors, dams, reservoirs and dykes. ANA candidates below | ODbL for OSM only | Peru PBF | opened |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), consortium / VITO | CC BY 4.0 | AWS list and TIFF byte ranges | opened |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM contributors, closed outlines and tagged heights | ODbL 1.0 | Peru PBF | opened |
| Places (`places.sqlite`) | USGS GNIS, Census, OSM | OSM contributors for names, IGN for cuts, INEI for codes | ODbL for OSM and INEI, ODC-By for IGN | PBF, two ZIPs and [CSV ZIP](https://www.inei.gob.pe/media/DATOS_ABIERTOS/UBIGEOS/UBIGEOS_2022_1891_distritos.zip) | opened |
| Roads and base map | OSM | OSM contributors, roads and paths via Geofabrik | ODbL 1.0 | Peru PBF | opened |
| Addresses (`addresses/<code>.sqlite`) | Overture US | OSM contributors, partial `addr:*`. [Postal workbook](https://catalogo.datosabiertos.gob.pe/dataset/mtc-codigo-postal-peru) for localities only | ODbL and ODC-By respectively | PBF and XLSX | opened |
| Help points (`poi` in `national.sqlite`) | OSM | OSM contributors, amenities and emergency tags | ODbL 1.0 | Peru PBF | opened |

### Terrain and cover

- **Relief.** The [AWS mirror](https://registry.opendata.aws/copernicus-dem/) describes the [2021 release](https://copernicus-dem-30m.s3.amazonaws.com/readme.html). Bulk access via
  Copernicus Data Space needs an account. AWS accepted unsigned requests. Clipping every IGN ring against
  one-degree cells, subtracting holes and requiring positive area gave **147 of 147** keys in the
  [tile list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt). HDX yielded the same set. Sample 206 responses include
  [S10W078](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_S10_00_W078_00_DEM/Copernicus_DSM_COG_10_S10_00_W078_00_DEM.tif) and [S14W072](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_S14_00_W072_00_DEM/Copernicus_DSM_COG_10_S14_00_W072_00_DEM.tif) in the Andes.
  Only the first 4,096 bytes per sample were read. Pixel coverage and accuracy are **not checked**.
- **Registration.** GLO-30 is a surface model at one arc-second, roughly 30 m, with EGM2008 heights in metres.
  It includes canopy and buildings. S14W072 is named for the southwest corner, but its 3,600 × 3,600
  `PixelIsPoint` grid starts at (-72, -13). `tools/build_terrain.py` indexes cells by their **north** edge and
  subtracts a half-cell for sampling. Adapt both conventions. Check ridges, deep valleys, seams and voids before
  drawing Andean contours. An inland void must not become sea level.
- **Missing file.** The Tumbes polygon touches three listed DEM cells (78,396,351 source bytes). Its padded
  rectangle touches six. Five files total 165,229,189 bytes. `S04W082` returned 404. The portion of that cell
  in this rectangle misses all IGN and HDX Peru polygons. A rectangle-only test would report a false land gap.
- **Crops.** The [AWS listing](https://esa-worldcover.s3.eu-central-1.amazonaws.com/?list-type=2&prefix=v200/2021/map/ESA_WorldCover_10m_2021_v200_S) includes all 26 matching 3° WorldCover Map tiles. Four TIFF
  headers were sampled. [Product User Manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) p. 15 puts annual cropland in class 40 and woody
  perennials with trees or shrubs. A 10 m cropland pixel cannot identify a vineyard, orchard or berry field.
  Omit the US crop-specific pins unless a suitable source is found.

### Water, buildings and access

The extract contains 10,713 `waterway=river`, 38,487 `waterway=stream`, 556 `waterway=dam`,
1,643 `water=reservoir` and 13 `man_made=dyke` objects. Keep intermittent channels and reservoirs distinct
from drinking-water points. No dam condition, flood protection or passability is implied. The 985,637
`highway` tags include non-road features. Retain ways by type and check bridge, ford and footpath continuity.
Of the building-related tags, `building` occurs 2,883,924 times and `building:levels` 78,816 times.
Count valid polygons separately before estimating footprint coverage. Floors do not give measured heights.

The following candidates are **not usable as found**.

| Candidate | What the check established | Checked |
|---|---|---|
| [IGN Hidrografía](https://www.idep.gob.pe/wms/wms_ign.html) | [WMS capabilities](https://www.idep.gob.pe/geoportal/services/SERVICIOS_IGN/HIDROGRAFIA_100K/MapServer/WMSServer?SERVICE=WMS&REQUEST=GetCapabilities) list river lines, areas and lakes. No express open licence verified. | opened |
| [ANA services on IDEP](https://www.idep.gob.pe/wms/wms_ana.html) | Unidades Hidrográficas lists catchments. The service hostname failed DNS. No bulk redistribution terms verified. | opened directory, service not checked |
| [ANA dam inventory, part one, 2015](https://www.ana.gob.pe/sites/default/files/publication/files/inventario_de_presas.pdf) | Page 2 requires permission and credit to author and source. | opened via web reader, direct timeout |
| [ANA Puntos Críticos](https://catalogo.datosabiertos.gob.pe/dataset/puntos-criticos) | Flood, debris-flow and erosion hazards. No files or declared licence in the record. | opened |
| [IGN Dataset Centros Poblados](https://catalogo.datosabiertos.gob.pe/dataset/dataset-centros-poblados) | ZIP accessible, 136,587 DBF rows. Catalogue says “No se especificó la licencia”. | opened |

### Help points

| Raw OSM tag | Objects | What to keep distinct |
|---|---:|---|
| `amenity=hospital` / `clinic` / `pharmacy` | 726 / 3,088 / 4,490 | Emergency departments and opening hours remain unverified. |
| `amenity=police` / `fire_station` / `fuel` | 1,512 / 229 / 3,399 | Include mapped areas as well as nodes. |
| `amenity=drinking_water` | 490 | Respect explicit negative drinking-water tags. |
| `amenity=shelter` | 617 | 32 also have `shelter_type=public_transport`. A bus stop is no evidence of an evacuation centre. |
| `emergency=ambulance_station` / `water_tank` | 9 / 16 | Neither implies a walk-in clinic or a drinking tap. |
| `emergency=defibrillator` | **4** | No inference about access, working order or national AED coverage. |

`tools/build_places_region.py` already filters shelters and preserves distinct ambulance and tank classes. It
does not ingest AEDs, and `web/map.js` has no AED layer. A national AED register and the actual availability of
each site are **not checked**. The [MINCETUR visitor sheet](https://turismofen.mincetur.gob.pe/assets/cartillas/turistas.pdf) (opened, p. 2) lists police 105,
fire 116, civil defence 115 and SAMU 106 subject to local coverage. Emergency-number configuration is separate
from the map builder.

## How addresses are written

- **Order.** The [UPU sheet “Peru”](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/perEn.pdf) (opened, January 2013) puts the recipient first, followed by
  `Av. Larco 1301, Miraflores`, then `15074`, `LIMA` and `PERU` on separate lines. The street type matters.
  `Av.` is avenida, `Jr.` jirón, `Ca.` calle and `Psje.` pasaje. With a numbered street, keep the separator in
  `Calle 10 Nº 985`. The UPU writes out Calle. [INEI's directory](https://censo2017.inei.gob.pe/directorio-de-oficinas-departamentales/) (opened) also uses `Ca.`.
- **Premises.** Keep suffix letters such as `123A`, interior, apartment, office and floor apart. The
  [MTC contact page](https://portal.mtc.gob.pe/comunicaciones/regulacion_internacional/contactenos.html) (opened) includes `Piso 10-B`. INEI gives `Urb. Los Pinos Mz. A2 Lt. 1`
  in Chimbote. This means urbanización, manzana (block) and lote (lot). Preserve the whole tuple, kilometre
  references and `S/N` (sin número). [INEI's form](https://proyectos.inei.gob.pe/EEA/2017/formulario/registro/docs/ins11/index.htm) (opened, chapter 01, items 7–15)
  separates these fields. A lot number alone cannot locate a door.
- **Postcode.** Store five digits as text, including the leading zero of `01001`. UPU splits `15074` into
  department `15`, postal zone `0` and urban segment `74`. [Congress](https://www.congreso.gob.pe/blog/sedes/) (opened) writes
  `Av. Abancay 251, Cercado de Lima 15001`. The [older Lima system](https://codigopostal.pe/guias/codigos-postales-antiguos-lima/) (secondary source, opened)
  used `Lima 01` for Cercado. Keep this as a district hint. Do not convert it mechanically to `15001`.
- **Coverage.** The [catalogue XLSX](https://catalogo.datosabiertos.gob.pe/dataset/bc7630f8-a386-4430-b663-e798e935a977/resource/9e844356-6670-48e7-86a7-4cd0fdd58e33/download/codigo_postal.xlsx) and [legacy copy](https://www.datosabiertos.gob.pe/sites/default/files/codigo_postal.xlsx) (opened) match byte
  for byte. Sheet `Listado CPN-MTC` contains 98,378 data rows, 97,992 settlement IDs, 2,669 different postcodes
  and no street points. Lima settlement `1501010001` alone has 13 codes. The catalogue lists an unknown author
  under Independientes and a 2018 legacy date. [El Peruano](https://www.elperuano.pe/noticia/234087-no-sabes-tu-codigo-postal-conoce-aqui-el-de-lima-callao-y-todo-el-pais) (opened) reported 2,670 in 2024.
  Neither count is a claim about today. The [official lookup](https://www.codigopostal.gob.pe/) timed out (**not checked**).
- **Language.** Preserve Unicode, including ñ, accented vowels and apostrophes. Index accent-tolerant aliases
  separately. Keep the written street and locality with recorded Spanish, Quechua and Aymara variants.
  The ISO table has Cusco / Qusqu / Kusku. OSM node `59115290` gives Cuzco and Qusqu. Only 30 objects have both
  `place` and `name:qu`, and four have `place` and `name:ay`. `local_name` in the regional builder considers
  `name:es` but neither of those keys. Do not generate translations from spelling alone.

The [Overture address guide](https://docs.overturemaps.org/guides/addresses/) and [attribution page](https://docs.overturemaps.org/attribution/) (opened) gave no PE source
among 41 listed countries and territories. Underlying Parquet was **not checked**. The Peru PBF has 369,624
`addr:housenumber` objects, of which 45,159 also have a nonempty `addr:street` and 13,552 have both plus
a five-digit `addr:postcode`. Another useful field, `addr:block`, occurs 28,832 times. These fields can overlap.

### What the current search does

I called the functions in `engine/address_search.py` at `7abe0b4`. The following are parser results, without
an installed Peruvian index.

| Query | Observed result |
|---|---|
| `Av. Larco 1301, Miraflores 15074` | `is_address_query` is false. `_parts_de` reads **15074** as the house number. |
| `Av. Larco 1301, 15074 Lima` | The German parser gets 1301 and 15074 right in this order, but searches `de-1` only. |
| `15001 Lima` | The US parser treats 15001 as a house number. |
| `Urb. Santa Rosa Mz. B Lt. 8` | `_parts_de` returns house 8 and treats the block and lot markers as street words. |
| `Av. Perú 145, Dpto. 302` | `_parts_de` returns 302 as the house number. |
| `Jirón Áncash, Ñaña` | `normalize` gives `jir n ncash a a`. It also changes `Av.` to `ave`. |

`find_addresses` dispatches to `us` and `de-1` indexes. `tools/build_addresses.py` filters to US rows, requires
street and number and stores `state.upper()[:2]`. A future Peru index needs a shared builder and query rule for
street-first addresses, locality qualifiers, blocks and lots, and five-digit postcodes. Until then, return a
named place when available and never invent a house match.

## Licences and attribution

[Peru's public-sector publishing guide](https://cdn.www.gob.pe/uploads/document/file/6134846/5419541-guia-para-publicar-datos-abiertos_entidadespublicas_2024.pdf) (PCM, 2024, p. 49, opened) instructs publishers to choose the
Open Data Commons Attribution License. The [metadata guidance](https://guias.servicios.gob.pe/creacion-servicios-digitales/apertura-datos/pasos) requires a licence field.
The [catalogue](https://catalogo.datosabiertos.gob.pe/) and [IDEP](https://www.idep.gob.pe/) were opened anonymously. The legacy portal home
returned 418. A general open-data policy cannot resolve missing terms on a specific record. The IGN boundary
record, INEI codes and IGN settlement file illustrate three different outcomes.

**[ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/) — opened, no ODbL-style share-alike.** Use the section 4.3 example adapted to each
database used. Credit IGN and INEI for the bounds. Link the dataset title and licence in each notice or supply
both URLs in plain text. Keep the licence or URI and existing notices in distributed databases, derivatives and
documentation under section 4.2. Check separate content rights. The workbook notice applies only if that source is used.

> Contains information from [Limites Departamentales](https://catalogo.datosabiertos.gob.pe/dataset/limites-departamentales) which is made available under the [ODC Attribution License](https://opendatacommons.org/licenses/by/1-0/).

> Contains information from [MTC - CODIGO POSTAL PERU](https://catalogo.datosabiertos.gob.pe/dataset/mtc-codigo-postal-peru) which is made available under the [ODC Attribution License](https://opendatacommons.org/licenses/by/1-0/).

**[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) — opened, share-alike for derivative databases.** Use
“[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)” visibly on the map with the ODbL reference, as allowed by the
[attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). If including the INEI codes, a proposed separate credit is
“Contains information from INEI, Ubigeos (Códigos de Ubicación Geográfica), which is made available here under the Open Database License (ODbL).” Include the licence or URI in the database
and documentation, retain existing notices and offer the derivative database or machine-readable changes
under sections 4.4–4.6. Keep unrelated source databases separate. The US `MAP_CREDIT` constant alone omits these terms.

**[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf) — opened, Article 6, p. 23, no share-alike.**
For modified data such as relief tiles use the first line below. For an unchanged copy omit the prefix up to
the first ©. Include the second line in either case, pass these obligations on and avoid implying endorsement.

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

**[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) — opened, no share-alike.** Link the WorldCover source and licence, retain notices
and identify cropping or resampling. Cite Zanaga et al. (2022), DOI `10.5281/zenodo.7254221` as listed by ESA.
The DOI destination failed TLS verification. ESA supplies this 2021 map credit.

> © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium

**[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode) — opened, no share-alike.** The [HDX API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-per)
names `cc-by-igo` and links the licence despite `isopen: false`. Keep notices, link the source and licence and
identify changes. No fixed sentence was found. Proposed credit for this comparison is “Peru - Subnational Administrative Boundaries (COD-AB v01), Instituto Geográfico Nacional - IGN via OCHA ROLAC and OCHA FISS, HDX, CC BY 3.0 IGO. Extents calculated from GeoJSON.”

**[geoBoundaries](https://www.geoboundaries.org/) — opened, comparison only.** Its PER metadata and [Commons source](https://commons.wikimedia.org/wiki/File:Peru_Provinces.png)
identify a public-domain original, with no share-alike. Follow the service's attribution guidance in credits or
help with “geoBoundaries — <https://www.geoboundaries.org/>”. Neither comparison layer is needed in the pilot.

## Suggested first pilot build

Start with **Tumbes (`PE-TUM`), places and help points only**. It has the smallest padded rectangle outside
the Lima–Callao group and the fewest places and help points of all 26 cuts. Its single IGN polygon has no
holes and gives a useful boundary test on the Ecuador side.
Pin `departamentos_limites.zip` and `peru-261228.osm.pbf` by the full SHA-256 values in the JSON. Derive the
box from `CODDEP=24`. Run the existing builder with a dedicated output directory.

```sh
python -B tools/build_places_region.py peru-261228.osm.pbf --region Tumbes --bbox=-81.20,-4.39,-79.97,-3.23 --out pe-tum
```

I ran that cut and an unfiltered Peru pass with the same PBF. SQLite integrity checks passed. Counts are stored
rows after the builder's deduplication. `national.sqlite` here holds POIs and builder metadata only.

| Scratch run | Places | Help points | `places.sqlite` bytes | `national.sqlite` bytes | Total bytes |
|---|---:|---:|---:|---:|---:|
| Tumbes with margin | 553 | 256 | 143,360 | 53,248 | 196,608 |
| Peru extract | 59,584 | 34,491 | 10,145,792 | 3,526,656 | 13,672,448 |

**Size budget.** Expect about 192 KiB for the two uncompressed pilot databases from this input.
A finished street map would require a separate measurement. The padded boxes are useful for context but expensive
as ownership rules. Across the 26 rectangles, 45,466 place rows and 27,121
help rows match two or more boxes. Counting a row once per matching box gives 131,630
and 79,932 respectively. Four island or islet points in the unfiltered extract fall outside every padded box.
Their jurisdiction was **not checked**. These are point-in-rectangle counts on the national output.

For Tumbes, a ray-crossing check places **357** of the place rows and **134** of the help rows inside
the IGN polygon. The builder uses points or area centroids. Tumbes city and Zarumilla town fall inside.
Máncora town and the Huaquillas town point at (-80.238797, -3.479960) fall outside. Two other places named
Huaquillas are inside. Label outside matches as nearby context. Never assign jurisdiction from the box or name.

**A search test that can fail silently.** `--region Tumbes` puts Tumbes into every indexed detail line.
`MATCH 'Tumbes*'` matches all 553 rows before the server's limit. The city still sorts first. Restricting the
check to `MATCH 'name:Tumbes*'` returns just that city. Test its name, kind and position, not just a nonempty
result. Also verify the input hashes, account for the outside points, check a repeat build for duplicates and
carry the IGN and OSM notices.

Leave road rendering, buildings, terrain, land cover, dams, addresses, new AED classes, Setup, publishing and
runtime changes for later. The installed app, a complete map set and a repeat run were **not checked**.
