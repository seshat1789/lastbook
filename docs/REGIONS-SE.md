# Detailed maps for Sweden

This proposal for discussion follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and the
[Netherlands](REGIONS-NL.md) and [UAE](REGIONS-AE.md) proposals. The maintainers still have to decide how
to package Sweden. No code reads [regions-se-proposed.json](regions-se-proposed.json). Nothing here ships or
changes the app, the engine or a build.

**How things were checked.** On 28 December 2026 an AI assistant read the publishers’ material and tested
downloads without signing in. **opened** means the named page, response or file was read. A sample marks how
much was read. **search only** means only an indexed result was readable. **not checked** identifies a gap,
including the contents of files that required permission. Counts below come from the specified files or queries.
No human review or installed-app test is claimed. The JSON gives source links and full digests.

Four findings shape the proposal.

- **One map fits the existing country scheme.** `eu-se` already has a box. A simple cut into 21 padded county
  rectangles would copy 2,009 statistical localities across 3,619 rows.
- **An island can disappear even after padding.** Gotland’s statistical outline misses Gotska Sandön.
  A second outline gives us a practical test for a small pilot.
- **A free product can still require permission.** Lantmäteriet lists addresses under CC BY 4.0. It also
  reviews the purpose of use. An anonymous request for a municipality’s file returned HTTP 401.
- **File dates can mislead.** The dam register dates to 2012–13. Parcel features sampled from a June 2026
  agricultural feed carry 2024 dates.

## What a region is

Sweden (*Sverige*) has 21 counties (*län*) and 290 municipalities (*kommuner*). The historical *landskap*
are a different division. See the [Sweden Toponymic Factfile](https://assets.publishing.service.gov.uk/media/69b175fc1daa1b70ca2331ae/Sweden_Toponymic_Factfile.pdf),
February 2026, pp. 5–6 (opened). Both 2025 statistical divisions below contain 21 distinct county codes and
290 municipality codes.

**Start with one detailed national map if it passes the size and coverage checks.** Keep county identifiers for
source selection, testing and smaller downloads. The Geofabrik input is about 1.12 GB compressed. The size of
a complete Swedish map with buildings and terrain is **not checked**. Measure that before committing to one
download. If it proves too large, test three groups before publishing 21 overlapping maps.

### Codes

- [ISO 3166-2 Newsletter II-3](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf#page=64),
  corrected 15 December 2011, p. 64 (opened via web reader, direct HTTP 403) pairs each letter code with the
  two-digit number used in SCB’s `LnKod`. The table agrees with the 2026 factfile. The current ISO online
  register was **not checked**.
- I compared `SE`, all suffixes (`AB C D E F G H I K M N O S T U W X Y Z AC BD`) and all 21 full codes
  against [STATE_CODES](../engine/address_search.py) and the keys of [NAMES](../packaging/state_maps.py)
  at `a6f85ba`. **Zero matches** in either set of 52. Still use `SE-AB` for Stockholm. Bare `AB` would be
  ambiguous with [Alberta](REGIONS-AB.md) (`CA-AB`). The US search also treats `se` as southeast.
- Keep ISO country `SE` separate from map ID `eu-se`. [europe-countries.json](../packaging/europe-countries.json)
  already defines the latter. [country-publication.json](../packaging/country-publication.json) enables no
  countries. Passing `SE` or `SE-I` to `region_box` would take the US state path. Setup’s
  [manifest](../engine/setup/manifest.py) allows hyphens in map IDs, but address index IDs and the
  [installer](../engine/setup/install.py) carry-over rule require two uppercase letters.

### Boxes

Statistics Sweden’s [Digitala gränser](https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/?menu=open) (SCB, CC0, opened) links the
[ArcView archive](https://www.scb.se/contentassets/3443fea3fa6640f7a57ea15d9a372d33/shape_svenska_260225.zip) (214,808 bytes, SHA-256 `26a7030a…693f51f4`).
Inside `LanSweref99TM.zip`, `Lan_Sweref99TM_region.shp` has 21 features, 48 outer polygons and three holes
(SHA-256 `b17e1f9d…30963650`). SCB describes these as simplified outlines for statistical maps and cautions
against analysis. Use these envelopes for planning only. The ZIP date does not date the underlying survey.

I transformed all 3,849 vertices including ring closures from SWEREF 99 TM to WGS 84 (EPSG:3006 → 4326,
longitude first), then took each extreme. The raw box displays five decimals. The JSON retains the computed
values. Following `map_sets.state`, subtract 0.15° on the west and south and add it on the east and north.
For this proposal round **out** to 0.01° after adding the margin. [build_packs.py](../packaging/build_packs.py)
adds the same margin without that rounding.

| ISO | SCB | Swedish name | Polygons | West, south, east, north | With 0.15° margin | Localities in padded box |
|---|---|---|---:|---|---|---:|
| `SE` | — | Sverige | 48 | 11.13145, 55.34003, 24.14957, 69.04783 | 10.98, 55.19, 24.30, 69.20 | 2,009 |
| `SE-AB` | 01 | Stockholms län | 20 | 17.24034, 58.80240, 19.08446, 60.21286 | 17.09, 58.65, 19.24, 60.37 | 235 |
| `SE-C` | 03 | Uppsala län | 1 | 16.69192, 59.47435, 18.60047, 60.65233 | 16.54, 59.32, 18.76, 60.81 | 202 |
| `SE-D` | 04 | Södermanlands län | 1 | 15.60587, 58.62203, 17.61895, 59.49943 | 15.45, 58.47, 17.77, 59.65 | 197 |
| `SE-E` | 05 | Östergötlands län | 1 | 14.53765, 57.70091, 16.90309, 59.03876 | 14.38, 57.55, 17.06, 59.19 | 209 |
| `SE-F` | 06 | Jönköpings län | 1 | 13.08603, 56.88247, 15.65324, 58.15166 | 12.93, 56.73, 15.81, 58.31 | 218 |
| `SE-G` | 07 | Kronobergs län | 1 | 13.29628, 56.36330, 15.84144, 57.23775 | 13.14, 56.21, 16.00, 57.39 | 136 |
| `SE-H` | 08 | Kalmar län | 2 | 15.33574, 56.20229, 17.12967, 58.15799 | 15.18, 56.05, 17.28, 58.31 | 147 |
| `SE-I` | 09 | Gotlands län | 1 | 18.08273, 56.91290, 19.30580, 58.00456 | 17.93, 56.76, 19.46, 58.16 | 18 |
| `SE-K` | 10 | Blekinge län | 1 | 14.38963, 55.99962, 16.05206, 56.51534 | 14.23, 55.84, 16.21, 56.67 | 91 |
| `SE-M` | 12 | Skåne län | 1 | 12.45937, 55.34003, 14.59491, 56.53281 | 12.30, 55.19, 14.75, 56.69 | 285 |
| `SE-N` | 13 | Hallands län | 1 | 11.92681, 56.32852, 13.69306, 57.60418 | 11.77, 56.17, 13.85, 57.76 | 225 |
| `SE-O` | 14 | Västra Götalands län | 8 | 11.13145, 57.14914, 14.72147, 59.27357 | 10.98, 56.99, 14.88, 59.43 | 477 |
| `SE-S` | 17 | Värmlands län | 1 | 11.69625, 58.89779, 14.46346, 61.05808 | 11.54, 58.74, 14.62, 61.21 | 114 |
| `SE-T` | 18 | Örebro län | 1 | 14.26796, 58.69694, 15.77171, 60.12262 | 14.11, 58.54, 15.93, 60.28 | 119 |
| `SE-U` | 19 | Västmanlands län | 1 | 15.40180, 59.28523, 16.90482, 60.19991 | 15.25, 59.13, 17.06, 60.35 | 104 |
| `SE-W` | 20 | Dalarnas län | 1 | 12.16087, 59.86115, 16.72044, 62.26155 | 12.01, 59.71, 16.88, 62.42 | 211 |
| `SE-X` | 21 | Gävleborgs län | 1 | 14.50071, 60.19991, 17.50728, 62.35826 | 14.35, 60.04, 17.66, 62.51 | 219 |
| `SE-Y` | 22 | Västernorrlands län | 1 | 14.78034, 62.14740, 19.27815, 64.02686 | 14.63, 61.99, 19.43, 64.18 | 84 |
| `SE-Z` | 23 | Jämtlands län | 1 | 11.96219, 61.58619, 17.01187, 65.13104 | 11.81, 61.43, 17.17, 65.29 | 105 |
| `SE-AC` | 24 | Västerbottens län | 1 | 14.33014, 63.44318, 21.56848, 66.35449 | 14.18, 63.29, 21.72, 66.51 | 131 |
| `SE-BD` | 25 | Norrbottens län | 1 | 15.38848, 65.08057, 24.14957, 69.04783 | 15.23, 64.93, 24.30, 69.20 | 92 |

**Cross-checks (opened).** [Natural Earth](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) 1:10m v5.1.1
gives `11.10816, 55.34268, 24.16341, 69.03636` for `ADM0_A3=SWE`, within 0.024° on all four sides.
The [Geofabrik clip](https://download.geofabrik.de/europe/sweden/sweden.poly) reaches `10.54138, 55.02652, 24.22472, 69.06643`,
which reproduces the repository’s country box at four decimals. Keep the **existing** padded country box
`10.3914, 54.8765, 24.3747, 69.2164` for `eu-se`. It includes sea and parts of neighbouring countries.
Only source coverage supplies rows there. The SCB comparison box above is narrower.

**Islands and borders.** The single Gotland polygon stops at 58.00456° N. The
[Gotland County Administrative Board](https://www.lansstyrelsen.se/gotland/besoksmal/nationalparker/gotska-sandons-nationalpark.html) (opened)
places Gotska Sandön 37 km north of Fårö. Natural Earth has a separate polygon there from 58.34284° to
58.39496° N. Even the padded box stops short. SCB’s RegSO polygons for county 09, which include water,
reach 58.59778° N. Keep island checks for Fårö, Gotska Sandön, Öland in Kalmar and the Stockholm archipelago.
A count of polygons is no inventory of islands or exclaves. The three holes are in Dalarna, Jämtland and
Norrbotten. No separate overseas region appears in the source. Legal enclaves and exact maritime limits
were **not checked**. Do not assign jurisdiction from a rectangle.

### How much would repeat?

I took one GEOS point on surface per feature in SCB’s 2025 *tätorter* file, in the original projection,
then reprojected the points and counted every containing rectangle. These 2,009 localities favour built-up areas.
They say little about the cost of northern terrain or the density of addresses in Stockholm.

| Cut | Total point appearances | Points appearing more than once | Zoom 12 tile positions |
|---|---:|---:|---:|
| Existing `eu-se` with margin | 2,009 | 0 | 57,120 |
| Three groups with margin | 2,592 | 583 | 52,237 |
| 21 counties before margin | 2,813 | 731 | — |
| 21 counties with margin | 3,619 | 1,229 | 51,761 |

The experimental south combines SCB 05–14, the centre 01, 03, 04 and 17–20, and the north 21–25.
Each uses the combined extent of its members then the same padding. The groups have no proposed IDs.
Of 210 county pairs, 44 boxes overlap in area before padding and 49 after. Gävleborg’s padded box
intersects eight others, Gotland’s none. For separate packs, select by administrative code or a
suitable outline first, then add deliberate edge coverage and deduplicate by source ID.

Tile positions use `tile_range` in the pack builder, including ocean and empty cells. Norrbotten alone
accounts for 13,104 at zoom 12. At 69° N a 0.15° longitude margin spans about 6 km, compared with about
17 km north to south. A high-latitude build should check both tile cost and roads crossing the edge.

## Sources, layer by layer

OSM means OpenStreetMap contributors via [Geofabrik Sweden](https://download.geofabrik.de/europe/sweden.html) (opened).
The public extract omits contributor metadata. No county extracts were listed. All downloads below would be
build inputs. The app would use local files only.

| Layer | US source today | Proposed Swedish input and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), ESA / Airbus via Sinergise. Lantmäteriet grids below | WorldDEM-30 | opened list and three TIFF headers without keys |
| Water (`water.sqlite`) | USGS NHD | OSM lakes and watercourses. [SMHI Hydrografi](https://www.smhi.se/data/sjoar-och-vattendrag/hydrografi) for catchments | ODbL 1.0, CC BY 4.0 respectively | opened PBF and WFS sample, anonymous. SMHI lake and river shapes view-only |
| Dams and flood defences | USACE NID | [SMHI dam register](https://www.smhi.se/data/sjoar-och-vattendrag/vattenwebb/om-tjanster-i-vattenwebb/damm--och-sjoregister) and OSM checks | CC BY 4.0, ODbL 1.0 | opened anonymous SHAPE-ZIP. Current flood defences not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Jordbruksverket [parcels](https://cdn.jordbruksverket.se/inspire/atom/jordbruksskiften/atom-datasetfeed-jordbruksskiften.xml) and [blocks](https://cdn.jordbruksverket.se/inspire/atom/jordbruksblock/atom-datasetfeed-jordbruksblock.xml) | CC BY 4.0 on both Atom feeds | opened feed rights and anonymous GML samples. Class mapping not checked |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM outlines and explicit heights. Lantmäteriet Byggnad as a later option | ODbL 1.0, CC BY 4.0 respectively | opened PBF. Coverage not checked. Official ZIP returned 401 |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM names and SCB statistical localities and boundaries | ODbL 1.0, CC0 | opened anonymous PBF, ZIP and three GeoPackages |
| Roads and base map | OSM | OSM streets, paths and ferry links. Lantmäteriet overview maps below | ODbL 1.0 | opened anonymous PBF. Connectivity not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | OSM `addr:*` as a partial source. Lantmäteriet Belägenhetsadress excluded | ODbL 1.0, official data CC BY 4.0 with additional conditions | opened PBF, product and terms. Official ZIP returned 401 |
| Help points (`poi` in `national.sqlite`) | OSM | OSM health, water, fuel, police, fire, shelter and AED tags | ODbL 1.0 | opened anonymous PBF. Official AED register has no verified open grant |

### What Lantmäteriet actually offers

[Öppna data](https://www.lantmateriet.se/sv/geodata/vara-produkter/avgiftsfria-produkter/oppna-data/) covers designated CC0 products.
[Geotorget](https://www.lantmateriet.se/sv/geodata/vara-produkter/geotorget/) requires an account to order. The
[vector](https://api.lantmateriet.se/stac-vektor/v1/collections) and [height](https://api.lantmateriet.se/stac-hojd/v1/collections) STAC catalogues and sample item
metadata answered anonymously. Requests for the first 64 bytes of seven advertised assets all returned
**401**. The seven were elevation, names, addresses, property divisions, buildings, administrative
boundaries and land cover. All product pages below were **opened**. Protected contents and order
fulfilment were **not checked**.

| Product | Licence and access | Consequence for a builder |
|---|---|---|
| [Topografi 1M](https://geotorget.lantmateriet.se/dokument/projects/topografi-1m-nedladdning-vektor/released/2023.02/), [250](https://geotorget.lantmateriet.se/dokument/projects/topografi-250-nedladdning-vektor/released/2026.05/) and [50](https://geotorget.lantmateriet.se/dokument/projects/topografi-50-nedladdning-vektor/released/2026.05/), vector | CC0, free order | Possible overview layers at 1:1,000,000, 1:250,000 and 1:50,000 |
| [Topografi 10](https://geotorget.lantmateriet.se/dokument/projects/topografi-10-nedladdning-vektor/released/2026.05/) and [Byggnad](https://geotorget.lantmateriet.se/dokument/projects/byggnad-nedladdning-vektor/released/2025.02/) | Free, CC BY 4.0 with personal data terms | Hold both pending clarification of review requirements |
| [Markhöjdmodell grid 50+](https://geotorget.lantmateriet.se/dokument/projects/markhoejdmodell-nedladdning-grid-50/released/1/) | [HDB catalogue card](https://geotorget.lantmateriet.se/geodataprodukter/markhojdmodell-nedladdning-grid-50) shows CC0, no fee or legal review, ordered ASCII | 50 m, last revised in 2004. The [withdrawn 50 + NH and 1+](https://www.lantmateriet.se/sv/geodata/vara-produkter/Produktnyheter/Geografisk-information/kommande-produktforandringar/) are different products |
| [Markhöjdmodell Nedladdning](https://geotorget.lantmateriet.se/dokument/projects/markhoejdmodell-nedladdning/released/1/) | Free 1 m terrain model, CC BY 4.0, order and Basic or OAuth2 | Better ground reference than a surface model if authorised |
| [Ortnamn](https://geotorget.lantmateriet.se/dokument/projects/ortnamn-nedladdning-vektor/released/2025.02/) | CC BY 4.0, free, account and permission, no legal review shown | Label positions, use care when turning these into search destinations |
| [Belägenhetsadress](https://geotorget.lantmateriet.se/dokument/projects/belaegenhetsadress-nedladdning-vektor/released/2025.02/) and [Fastighetsindelning](https://geotorget.lantmateriet.se/dokument/projects/fastighetsindelning-nedladdning-vektor/released/2026.12/) | Free, CC BY 4.0, account, purpose review under *fastighetsregisterlagen* and special terms | **Not usable as found** for unrestricted packs. Weekly municipal address points can locate an entrance. A cadastral polygon cannot |
| [Kommun, Län och Rike](https://geotorget.lantmateriet.se/dokument/projects/kommun-laen-och-rike-nedladdning/released/1/) and [Marktäcke](https://geotorget.lantmateriet.se/dokument/projects/marktaecke-nedladdning-vektor/released/2025.02/) | CC BY 4.0, permission required | Alternatives for boundaries and land cover if access is arranged |

The live [Byggnad](https://geotorget.lantmateriet.se/geodataprodukter/byggnad-nedladdning-vektor-api) and [Topografi 10](https://geotorget.lantmateriet.se/geodataprodukter/topografi-10-nedladdning-vektor)
cards say *Juridisk prövning Nej*. The [October fee and delivery schedule](https://www.lantmateriet.se/globalassets/geodata/geodataprodukter/avgifter_och_leveransinformation_for_geodata.pdf)
(pp. 18 and 38) indicates review. The [September notice](https://www.lantmateriet.se/sv/geodata/vara-produkter/Produktnyheter/Geografisk-information/forlangt-tillhandahallande-av-topografi-10-avslutas/)
also describes manual review for new Topografi 10 orders. Treat both as **not usable as found** for an
unattended build. I found no resolution of this conflict.

### What the downloads contain

- **Terrain.** The [AWS guide](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) describes a surface including roofs and trees.
  The first 16 KiB of each public GeoTIFF returned HTTP 206. The headers for N57 E018 and N58 E019 give
  2,400 × 3,600 pixels. N69 E020 gives 1,800 × 3,600. Read the transforms per tile, especially across
  60° N. Neither full coverage nor pixel quality was checked.
- **Water.** SMHI’s SVAR 2022 service reported 26,340 subcatchments. One anonymous feature was a
  MultiPolygon in EPSG:3006. The lake, river and coastal geometry on that service is **not usable as found**
  for a download. Catchments do not trace shores. Keep drinking water separate.
- **Dams.** The complete SMHI download contained 10,702 point records with distinct `dammid`, including
  10,697 marked SE and five NO. Filter by country and status. Retain the observation date, since the latest
  update reported by the publisher was 2013. Do not infer active barriers, safety or flood protection.
- **Crops.** [Jordbruksverket](https://jordbruksverket.se/e-tjanster-databaser-och-appar/e-tjanster-och-databaser-stod/kartor-och-gis) distinguishes eligibility blocks from individual fields.
  From each linked GML ZIP I read a 10,027,008-byte prefix. All 16,037 complete parcel features sampled
  were valid in 2024. The prefix is not a random sample. Check EPSG:4258 axis order and get the
  [matching year’s codes](https://jordbruksverket.se/stod/jordbruk-tradgard-och-rennaring/sam-ansokan-och-allmant-om-jordbrukarstoden/grodkoder) before assigning orchard, vineyard or berry classes.
  Separate 2025 WFS queries returned one feature each and reported 1,207,889 parcels and 1,312,829 blocks.
  The [parcel](https://www.geodata.se/geodataportalen/srv/eng/csw-inspire?request=GetRecordById&service=CSW&version=2.0.2&elementSetName=full&outputSchema=csw:IsoRecord&id=e317c48b-2a5e-4590-a2d5-c79900541d13) and [block](https://www.geodata.se/geodataportalen/srv/eng/csw-inspire?request=GetRecordById&service=CSW&version=2.0.2&elementSetName=full&outputSchema=csw:IsoRecord&id=df439ba5-014e-44ec-86cb-ddb9e5ba306c) metadata give unknown reuse conditions.
  The historical WFS layers are **not usable as found**. Use the explicitly licensed Atom distributions.
- **Places.** SCB’s [Statistiska tätorter](https://www.scb.se/vara-tjanster/oppna-data/oppna-geodata/statistiska-tatorter/) covers concentrated settlement of at least
  200 people. The 2,009 features have 1,982 distinct `officielltnamn` values. Key by `kod` and retain
  smaller OSM settlements. [RegSO](https://www.scb.se/vara-tjanster/oppna-data/oppna-geodata/regso/) has 3,363 rows and
  [DeSO](https://www.scb.se/vara-tjanster/oppna-data/oppna-geodata/demografiska-statistikomraden-deso/) 6,160, both statistical divisions. All three 2025 files opened directly
  through WFS in SWEREF 99 TM.

### Help points and addresses in OSM

The dated [Sweden PBF](https://download.geofabrik.de/europe/sweden/sweden-261227.osm.pbf) contains data through
27 December 2026 at 21:21:36 UTC. I downloaded all 1,124,388,766 bytes and matched Geofabrik’s MD5.
These are raw objects with non-empty tags, counted with pyosmium before filtering. The same facility can
occur more than once. Address counts include buildings and relations, and say nothing about missing streets.

| Tag or combination | Nodes | Ways | Relations | Total |
|---|---:|---:|---:|---:|
| `addr:housenumber=*` | 376,748 | 636,043 | 1,178 | 1,013,969 |
| `addr:housenumber + addr:street + addr:postcode` | 211,953 | 319,310 | 725 | 531,988 |
| `amenity=hospital` | 84 | 125 | 35 | 244 |
| `amenity=pharmacy` | 1,069 | 45 | 0 | 1,114 |
| `amenity=police` | 173 | 65 | 12 | 250 |
| `amenity=fire_station` | 182 | 405 | 19 | 606 |
| `amenity=drinking_water` | 1,010 | 1 | 0 | 1,011 |
| `amenity=shelter` | 10,921 | 6,876 | 2 | 17,799 |
| `amenity=shelter + shelter_type=public_transport` | 4,840 | 5,764 | 1 | 10,605 |
| `amenity=ferry_terminal` | 857 | 17 | 0 | 874 |
| `emergency=defibrillator` | 971 | 1 | 0 | 972 |

[SOS Alarm](https://www.sosalarm.se/112-och-andra-viktiga-nummer/viktiga-nummer/112) confirms **112** for emergencies (opened).
The [regional place builder](../tools/build_places_region.py) reads hospitals, clinics, pharmacies, fuel,
police and fire stations. It excludes public transport shelters, respects `drinking_water=no` on taps
and distinguishes ambulance stations. A shelter tag alone cannot identify a civil defence facility.
The builder has no `emergency=defibrillator` case. Keep access, location and opening hours with any
future AED points and never assume availability.

[HLR-rådet](https://www.hlr.nu/sveriges-hjartstartarregister/) and its [registration terms](https://www.hlr.nu/wp-content/uploads/2021/03/anvandarvillkor-hjartstartare.pdf) (opened)
describe a public AED map and partner access. The [viewer](https://www.hjartstartarregistret.se/) returned a JavaScript
shell (data **not checked**). A [reply on the OSM wiki](https://wiki.openstreetmap.org/wiki/Sv%3APermissions/Hj%C3%A4rtstartarregistret) (opened, secondary) discusses
referencing IDs and requesting an API key. No bulk redistribution grant was verified. The register
is **not usable as found**.

## How addresses are written

- **Order.** Name, street and number, then postcode and postal locality (*postort*). The
  [UPU Sweden sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/sweEn.pdf) (opened, November 2024) shows
  `EKVÄGEN 1` over `120 35 TYRESÖ`. Add `SWEDEN` on a separate line from abroad. Keep a postal box
  separate from a location someone can visit.
- **Number and unit.** A letter may follow the number. For example, parse the synthetic
  `Kungsgatan 12B lgh 1102` as house `12B`, apartment `1102`.
  [PostNord](https://www.postnord.se/privat/forberedelser/adressering) (opened through the web reader, direct 403) places the four-digit
  apartment number on the street line. Accept a space before a letter. Keep a five-digit postcode as
  text, display `123 45` and also match `12345`. These examples make no claim about an actual resident.
- **Location.** [Lantmäteriet](https://www.lantmateriet.se/sv/fastighet-och-mark/information-om-fastigheter/Lagenhetsregistret/registrets-innehall/) (opened) distinguishes the municipality’s
  *belägenhetsadress* from the postal fields. Allow a road, village or farm name and a municipal
  subdivision for disambiguation. Avoid treating the postal locality as a municipality or county.
- **Names.** Keep Swedish spellings for display and rank exact matches first. As a secondary search key,
  fold `å` and `ä` to `a`, `ö` to `o`. Thus `Åvägen` also matches `avagen`. Preserve supplied parallel
  street and town names. [Ortnamn på minoritetsspråk](https://www.lantmateriet.se/sv/kartor/Ortnamn/ortnamn-pa-minoritetssprak/) (opened) identifies Finnish,
  Meänkieli and Northern, Lule, Ume and Southern Sámi in map services. The regional builder’s
  `local_name` currently checks none of those language tags. Do not generate translations by folding.

I called [address_search.py](../engine/address_search.py) at `a6f85ba` with these inputs.

| Query | Observed reading |
|---|---|
| `Kungsgatan 12 B, 12345 Stockholm` | `_parts_de` gets house `12B` and postcode `12345`. Only German-normalised indexes are searched for this order. |
| `Kungsgatan 12B, 123 45 Stockholm` | `_parts_de` gets house `45`, street `kungsgatan 12b 123`, no postcode. |
| `Kungsgatan 12B lgh 1102` | `_parts_de` makes `1102` the house number. |
| `123 45 Stockholm` | `is_address_query` is true. The US parser takes `123` as the house. |
| `Åvägen 4, Örebro` | `normalize` gives `v gen 4 rebro`. `normalize_de` gives `vaegen 4 oerebro`. Both lose the initial Å. |

A Swedish rule would have to group the postcode and set the apartment aside before choosing the house number.
`find_addresses` dispatches only to `us` or `de-1` indexes. [build_addresses.py](../tools/build_addresses.py)
retains the US filter even with a custom box, keeps five postcode characters (`123 45` becomes `123 4`) and two region
characters. [Overture’s attribution page](https://docs.overturemaps.org/attribution/) (opened) has no Sweden entry in the
41 address headings. Release rows were **not checked**. Neither an official address index nor complete
OSM address coverage is assumed.

## Licences and attribution

The following terms were **opened**. Exact URLs, per-source checks and the WorldDEM notices are in the
[JSON licence entries](regions-se-proposed.json). Keep source receipts separate so a reader can identify what
was used and what changed.

- **[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en)** has no attribution or share-alike condition.
  [SCB](https://www.scb.se/vara-tjanster/oppna-data/) suggests “Källa: SCB”, “Källa: Statistiska centralbyrån” or
  “Source: Statistics Sweden” for unchanged data and says to omit a source credit for self-processed results.
  Document the calculation separately. Lantmäteriet welcomes voluntary credit for its CC0 products.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** has no share-alike condition. Preserve supplied notices and
  disclaimers, link the licence and the data, and describe changes. [SMHI](https://www.smhi.se/data/om-smhis-data/villkor-for-anvandning) asks to be
  named and to have modifications identified. Example credits for adapted data are “Källa: SMHI,
  Dammregistret (CC BY 4.0). Bearbetat av Lastbook.” and “Källa: Jordbruksverket, Jordbruksskiften
  (CC BY 4.0). Bearbetat av Lastbook.” Neither publisher supplied a fixed sentence in the sources checked.
- **Lantmäteriet CC BY products.** Both the [high-value terms](https://www.lantmateriet.se/globalassets/geodata/geodataprodukter/anvandningsvillkor_for_vardefulla_datamangder.pdf) and
  [personal data terms](https://www.lantmateriet.se/globalassets/geodata/geodataprodukter/anvandningsvillkor-for-avgiftsfria-geodataprodukter-som-innehaller-pu.pdf) §3.1 require the product name,
  `©Lantmäteriet`, change indication and licence. For example, “Markhöjdmodell Nedladdning
  ©Lantmäteriet, CC BY 4.0. Bearbetat av Lastbook.” Personal data conditions also address allowed
  purposes, minimisation and where processing and storage may occur. These require separate review.
- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**, share-alike for publicly used derivative databases.
  Use “© OpenStreetMap contributors. Data available under the Open Database License (ODbL) 1.0.”
  Follow the [copyright page](https://www.openstreetmap.org/copyright) and [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  Credit map and search visibly, include notices and the licence text or URI in the database and
  documentation, and offer the derivative database or the changes needed to recreate it.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23)**, Article 6. No share-alike.
  Carry the applicable original or modified credit and the liability notice verbatim from
  `licences.Copernicus-WorldDEM-30` in the JSON. Bind subsequent users to these obligations.
- **[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/)** (opened via web reader, direct 406) places its
  files in the public domain. No share-alike or mandatory credit. Optional wording is “Made with Natural Earth.”

## Suggested first pilot build

Start with **Gotlands län (`SE-I`)** in a private output directory. This is the only padded county
box that misses all other padded county boxes. Use the existing [place and help point builder](../tools/build_places_region.py)
with `--region SE-I --bbox=17.93,56.76,19.46,58.55` and an explicit `--out`.
The adjusted north edge is the Natural Earth island maximum plus 0.15°, rounded up to 58.55°.
The extension keeps all 18 SCB locality points in the box. The unadjusted county measurement stays in the table.

Pin `shape_svenska_260225.zip`, the Natural Earth 5.1.1 cross-check and `sweden-261227.osm.pbf`
(SHA-256 `97f892f7…8272e941`). Store the checksums and data date in the build receipt.
Only the OSM records go into the two databases. The first builder PR should fix the box in a reproducible
recipe, check the inputs and document the ODbL credit.

**Measured on 28 December 2026.** I ran the existing builder at `a6f85ba` with pyosmium 4.4.0 on the
dated national PBF. Expect roughly **612 KiB** for the two local outputs at this scope.

| File | Rows | Bytes | Rows north of 58.16° N |
|---|---:|---:|---:|
| `places.sqlite` | 2,988 places | 581,632 | 10 |
| `national.sqlite` | 267 help points | 45,056 | 13 |

Both passed SQLite integrity checks. All coordinates were in the adjusted box and the builder’s keys were
unique. Full-text searches matched Visby, Hemse, Slite, Fårö and Gotska Sandön. The last island’s place
point was at 58.36600° N. The additional 13 help points comprised three campsites, three drinking-water
tags and seven toilets. This is a place finder and a POI table only. The size excludes road geometry and
the rest of a detailed map. The input also had 14 defibrillator nodes inside the pilot box. The builder
kept no AED class.

Repeat the coordinate, key and search checks on the next snapshot. Investigate any missing island
before claiming coverage. A mapped ferry terminal does not establish that a crossing runs.
Leave road rendering, ferry routing, AED support, all
national registers, terrain, buildings, crops, a Swedish address parser and publication out of this PR.
A subsequent mainland trial should test the Stockholm–Uppsala overlap and the northern edge of Norrbotten
before choosing a release size.
