# TaiwanNFI-Landsat dataset: annual Landsat class probabilities at the grid points of Taiwan's third national forest inventory, 1986–2025

[中文說明](README.zh-TW.md)

This dataset gives, for every year from 1986 to 2025, the probabilities of conifer, broadleaf, bamboo and non-forest at the 288,092 photo-interpretation grid points of Taiwan's third national forest inventory (NFI3), estimated from Landsat 4, 5, 7, 8 and 9 Collection 2 Level-2 surface reflectance with three classifier designs. It also gives the NFI3 and fourth-inventory (NFI4) classes of the points, the event-based landslide catalog records of the points, the Landsat scene list, the sensor harmonization tables, the logs of the terrain-illumination correction, and annual Landsat composites of four 3 km × 3 km cells.

The dataset is built on public data that the author did not produce: the Landsat archive of the U.S. Geological Survey, the NFI3 grid points and the NFI4 forest-type map of the Forestry and Nature Conservation Agency, the event-based landslide catalogs of the Agency of Rural Development and Soil and Water Conservation, and the 20 m terrain model of the Ministry of the Interior (see [Source data](#source-data)). The probabilities, composites and tables were computed from these data; the grid points and the inventory classes are those of the two inventories.

The dataset is an independent, openly licensed resource of the Department of Forestry, National Chung Hsing University, and the [Smart Sustainable New Agriculture Research Center (SMARTer)](https://smarter.nchu.edu.tw/en/index.php), Taichung, Taiwan, released for any research or teaching use rather than as supplementary material of a single study. Among other uses, the probabilities serve to test the forest-type records of successive inventories against annual imagery, to date forest loss and gain, and to compare classifier designs and terrain correction over four decades and three sensor generations.

## Overview

| Item | Content |
|---|---|
| Points | 288,092 NFI3 photo-interpretation grid points on a systematic staggered grid with one point per 12.5 ha (500 m × 250 m), coordinates in TWD97 / TM2 (EPSG:3826) |
| NFI3 photographs | 1990–1993 for 99.9% of the points |
| Years | 1986–2025, one file per design and year |
| Classes of the probabilities | CON conifer, BRD broadleaf, BAM bamboo, NF non-forest |
| Inventory classes | CON, BRD, BAM, MIX (conifer–broadleaf and bamboo–tree mixed forest), NF (including regenerating and bare land) |
| Designs | SPEC4t, terrain-corrected spectral; SPEC4, uncorrected spectral; JST4, harmonic–terrain |
| Landsat | Collection 2 Level-2, Tier 1, WRS-2 path/rows 117/043–045 and 118/043–044, Microsoft Planetary Computer |
| Focal cells | Four 3 km × 3 km cells, annual composites 1986–2025 at 30 m |

## Files

| Path | Content |
|---|---|
| `data/points/points.parquet` | `pid` (0-based point index used by every table), `OBJECTID` (point number of the NFI3 map service), `geom_x`, `geom_y` (EPSG:3826, m) |
| `data/points/nfi_classes.parquet` | `pid`, `OBJECTID`, `nfi3_class`, `nfi4_class` (codes above), `nfi3_photo_year`, `nfi4_share_3x3` and `nfi4_share_5x5` (share of the 30 m cells of the rasterized NFI4 map in the 3 × 3 and 5 × 5 neighbourhoods with the class of the cell at the point) |
| `data/points/landslide_points.parquet` | `pid`, `ls_bits`: bit *y* − 2004 is set when the 3 × 3 pixel window of the point lies in a polygon of the event-based landslide catalog of year *y* (2004–2025) |
| `data/probabilities/<design>/prob_<design>_<year>.parquet` | `pid`, `n_obs` (usable Landsat observations of the point in the year), `p_CON`, `p_BRD`, `p_BAM`, `p_NF` (float16) |
| `data/probabilities/<design>/meta_<design>.json` | Features, classifier and class order of the design |
| `data/landsat/scenes.parquet` | All Collection 2 Level-2 scenes of the five path/rows, 1986–2025, with date, platform, cloud cover, sun angles, tier and the URLs of the bands |
| `data/landsat/harmonisation/harm_TM_to_ETM.json`, `harm_OLI_to_ETM.json` | Offsets from TM and OLI to ETM+ reflectance by band, NDVI bin and reflectance bin |
| `data/landsat/topo_logs_SCSC_1986_2025.zip` | Per scene and band: the C coefficient, regression slope, number of points and whether the correction was applied |
| `data/focal_cells/composites_1986_2025.zip` | Annual composites of the four cells as 160 GeoTIFF files `<cell>_<year>.tif` (int16 reflectance × 10,000 of blue, green, red, NIR and SWIR1, band 6 the number of usable observations; nodata −32768) |
| `data/focal_cells/cells.json`, `scene_log.csv` | Cell extents and the scenes read for each cell |
| `scripts/verify_release.py` | Checks the data files and scripts against `SHA256SUMS.txt` |
| `scripts/example_read.py` | Reads one year of probabilities with the inventory classes |

## Source data

| Source data | Provider and access | Used for | Terms |
|---|---|---|---|
| Landsat 4–5 TM, Landsat 7 ETM+ and Landsat 8–9 OLI Collection 2 Level-2 surface reflectance and pixel quality, Tier 1 ([10.5066/P9IAXOVV](https://doi.org/10.5066/P9IAXOVV), [10.5066/P9C7I13B](https://doi.org/10.5066/P9C7I13B), [10.5066/P9OGBGM6](https://doi.org/10.5066/P9OGBGM6)) | U.S. Geological Survey; read through the Microsoft Planetary Computer, collection `landsat-c2-l2` | `data/probabilities/`, `data/landsat/`, `data/focal_cells/` | Public domain, with no restriction on use or redistribution; credit: Landsat data courtesy of the U.S. Geological Survey |
| Photo-interpretation points of the Third Forest Resources and Land Use Inventory in Taiwan (NFI3) | Taiwan Forestry Bureau, now the Forestry and Nature Conservation Agency, Ministry of Agriculture; layer 1 (第三次森林資源調查照片樣點位置圖) of the agency's public map service [MA_Map0210](https://gis.forest.gov.tw/arcgis/rest/services/MA_Map0210/MapServer), read on 11 November 2026 | Point coordinates and `OBJECTID` (`points.parquet`); `nfi3_class` and `nfi3_photo_year` (`nfi_classes.parquet`); training labels of the classifiers | Public map service open without sign-in; the service states no licence |
| Forest-type distribution map of the Fourth National Forest Resources Inventory (第四次森林資源調查全島森林林型分布圖) | Forestry and Nature Conservation Agency, Ministry of Agriculture; Government Open Data Platform, [dataset 57873](https://data.gov.tw/dataset/57873) | `nfi4_class`, `nfi4_share_3x3` and `nfi4_share_5x5` (`nfi_classes.parquet`); training labels of the classifiers | Open Government Data License, version 1.0 |
| Event-based landslide catalogs (事件型崩塌目錄), 2004–2025 | Agency of Rural Development and Soil and Water Conservation, Ministry of Agriculture; Government Open Data Platform, one dataset per year (2025: [dataset 177455](https://data.gov.tw/dataset/177455)) | `landslide_points.parquet` | Open Government Data License, version 1.0 |
| 20 m grid digital terrain model (內政部20公尺網格數值地形模型資料) | Department of Land Administration, Ministry of the Interior; Government Open Data Platform, [dataset 35430](https://data.gov.tw/dataset/35430) | Terrain correction of SPEC4t (`topo_logs_SCSC_1986_2025.zip`); elevation, slope and northness of JST4 | Open Government Data License, version 1.0 |

The [Open Government Data License, version 1.0](https://data.gov.tw/license) asks users to name the providing agency, the year and the dataset, and it is compatible with CC BY 4.0.

## Processing

- **Observations**: a pixel was used when QA_PIXEL flagged it as clear and not as fill, cloud, dilated cloud, cloud shadow or snow; reflectance is DN × 2.75 × 10⁻⁵ − 0.2. Each point took the mean of the usable pixels in the 3 × 3 pixel window centred on it. Of the 5,259 Tier 1 scenes in `scenes.parquet`, the 4,980 with usable observations at the grid points entered the annual features (their records are in `topo_logs_SCSC_1986_2025.zip`); Tier 2 scenes were not used.
- **Sensor harmonization**: TM and OLI reflectance was adjusted to ETM+ with the median paired differences of observations of the same stable points within 10 days, binned by band reflectance and NDVI.
- **Terrain correction** (SPEC4t): sun–canopy–sensor + C, with the illumination from the solar angles and the slope and aspect of the 20 m digital terrain model of the Ministry of the Interior; C was fitted per scene and band at the points that were forest in either inventory.
- **Features**: per year, percentiles, seasonal medians and first-order harmonics of six bands and three indices (NDVI, NDMI, NBR); 64 features for the spectral designs. JST4 uses the harmonic constants, amplitudes and phases of the three indices in a three-year window, their 10th and 90th percentiles, elevation, slope and northness.
- **Classifiers**: LightGBM (SPEC4t, SPEC4) and random forest (JST4), trained on stable points (the same non-mixed class in both inventories) with the features of the NFI3 photo year and of 2008–2014, at most 12,000 points per class and fold, and cross-fitted in five folds of 10 km blocks, so that the probability of every point comes from a model that did not see the point.
- **Focal composites**: the per-pixel median of the usable observations of each year, with the same scenes, pixel rule and harmonization, on a 30 m grid in EPSG:3826, without terrain correction.

Probabilities of point-years with fewer than three usable observations are less reliable; use `n_obs` ≥ 3 unless a lower count is acceptable for the purpose.

## Example

```python
import pandas as pd
cls = pd.read_parquet('data/points/nfi_classes.parquet')
p = pd.read_parquet('data/probabilities/SPEC4t/prob_SPEC4t_2025.parquet')
d = cls.merge(p, on='pid')
d = d[d.n_obs >= 3]
print(d.groupby('nfi4_class')[['p_CON', 'p_BRD', 'p_BAM', 'p_NF']].mean().round(3))
```

## Licence

The class probabilities, composites, tables and scripts produced for this dataset are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](LICENSE). The point coordinates, the inventory classes and the landslide records are taken or derived from the source data above and remain under the terms of their providers, who should be credited as listed there.

## Citation

Hsu, Y.-C. (2026). TaiwanNFI-Landsat dataset: annual Landsat class probabilities at the grid points of Taiwan's third national forest inventory, 1986–2025 (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25295803

This DOI is that of version 1.0.0; https://doi.org/10.5281/zenodo.25295802 resolves to the latest version. `CITATION.cff` holds the same citation data, which GitHub shows under "Cite this repository".

## Contact

Yu-Chun Hsu, Department of Forestry, National Chung Hsing University, bigq@nchu.edu.tw
