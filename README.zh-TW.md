# TaiwanNFI-Landsat 資料集：第三次全國森林資源調查格點 1986–2025 年的逐年 Landsat 類別機率

[English](README.md)

本資料集提供第三次全國森林資源調查（NFI3）288,092 個航照判釋格點在 1986 至 2025 年每一年的針葉林、闊葉林、竹林與非森林機率，由 Landsat 4、5、7、8、9 Collection 2 Level-2 地表反射率以三種分類設計估計。另附各格點的 NFI3 與第四次調查（NFI4）類別、事件型崩塌目錄紀錄、Landsat 景清單、感測器調和表、地形照度校正的紀錄，以及四個 3 km × 3 km 方格的逐年 Landsat 合成影像。

本資料集建立在下列不是作者製作的公開資料上：美國地質調查所的 Landsat 典藏、林業及自然保育署的 NFI3 格點與 NFI4 林型分布圖、農村發展及水土保持署的事件型崩塌目錄，以及內政部的 20 m 數值地形模型（見[來源資料](#來源資料)）。類別機率、合成影像與表格由這些資料計算；格點與調查類別是兩次調查的原有紀錄。

本資料集是國立中興大學森林學系與[智慧永續新農業研究發展中心（SMARTer）](https://smarter.nchu.edu.tw/)以開放授權公開的獨立資料集，供各種研究與教學使用，不是單一研究的附屬資料。類別機率可用於以逐年影像檢驗歷次調查的林型紀錄、判定森林消失與成林的年份，以及比較四十年間三代感測器下的分類設計與地形校正。

## 資料概要

| 項目 | 內容 |
|---|---|
| 格點 | NFI3 航照判釋格點 288,092 點，系統交錯格，每點代表 12.5 公頃（500 m × 250 m），座標為 TWD97 二度分帶（EPSG:3826） |
| NFI3 航照 | 99.9% 的格點為 1990–1993 年 |
| 年份 | 1986–2025 年，每種設計每年一個檔 |
| 機率的類別 | CON 針葉林、BRD 闊葉林、BAM 竹林、NF 非森林 |
| 調查類別 | CON、BRD、BAM、MIX（針闊混淆林與竹闊混淆林）、NF（含更新地與裸露地） |
| 設計 | SPEC4t 地形校正光譜、SPEC4 未校正光譜、JST4 諧波與地形 |
| Landsat | Collection 2 Level-2、Tier 1，WRS-2 路徑列 117/043–045 與 118/043–044，取自 Microsoft Planetary Computer |
| 重點方格 | 四個 3 km × 3 km 方格，1986–2025 年 30 m 逐年合成影像 |

## 檔案

| 路徑 | 內容 |
|---|---|
| `data/points/points.parquet` | `pid`（由 0 起算的格點索引，各表共用）、`OBJECTID`（NFI3 圖資服務的樣點編號）、`geom_x`、`geom_y`（EPSG:3826，公尺） |
| `data/points/nfi_classes.parquet` | `pid`、`OBJECTID`、`nfi3_class`、`nfi4_class`（代碼同上）、`nfi3_photo_year`、`nfi4_share_3x3` 與 `nfi4_share_5x5`（第四次林型網格圖 30 m 網格在 3 × 3 與 5 × 5 鄰域中與格點所在網格同類的比例） |
| `data/points/landslide_points.parquet` | `pid`、`ls_bits`：格點的 3 × 3 像元視窗位於 *y* 年事件型崩塌目錄的多邊形內時，第 *y* − 2004 位元為 1（2004–2025 年） |
| `data/probabilities/<設計>/prob_<設計>_<年>.parquet` | `pid`、`n_obs`（格點當年可用的 Landsat 觀測數）、`p_CON`、`p_BRD`、`p_BAM`、`p_NF`（float16） |
| `data/probabilities/<設計>/meta_<設計>.json` | 設計的特徵、分類器與類別順序 |
| `data/landsat/scenes.parquet` | 五個路徑列 1986–2025 年全部 Collection 2 Level-2 景，含日期、衛星、雲覆蓋、太陽角度、等級與各波段的網址 |
| `data/landsat/harmonisation/harm_TM_to_ETM.json`、`harm_OLI_to_ETM.json` | TM 與 OLI 對 ETM+ 反射率的偏移量，依波段、NDVI 分箱與反射率分箱 |
| `data/landsat/topo_logs_SCSC_1986_2025.zip` | 每景每波段的 C 係數、迴歸斜率、迴歸點數與是否校正 |
| `data/focal_cells/composites_1986_2025.zip` | 四個方格的逐年合成影像，共 160 個 GeoTIFF 檔 `<方格>_<年>.tif`（藍、綠、紅、近紅外、第一短波紅外的反射率 × 10,000，int16；第 6 波段為可用觀測數；無資料為 −32768） |
| `data/focal_cells/cells.json`、`scene_log.csv` | 方格範圍與每個方格讀取的景 |
| `scripts/verify_release.py` | 依 `SHA256SUMS.txt` 核對資料檔與程式 |
| `scripts/example_read.py` | 讀取一年的機率並連結調查類別 |

## 來源資料

| 來源資料 | 提供者與取得方式 | 用於 | 條款 |
|---|---|---|---|
| Landsat 4–5 TM、Landsat 7 ETM+、Landsat 8–9 OLI Collection 2 Level-2 地表反射率與像元品質，Tier 1（[10.5066/P9IAXOVV](https://doi.org/10.5066/P9IAXOVV)、[10.5066/P9C7I13B](https://doi.org/10.5066/P9C7I13B)、[10.5066/P9OGBGM6](https://doi.org/10.5066/P9OGBGM6)） | 美國地質調查所（U.S. Geological Survey）；經 Microsoft Planetary Computer 的 `landsat-c2-l2` 讀取 | `data/probabilities/`、`data/landsat/`、`data/focal_cells/` | 公共領域，使用與再散布不受限制；請註明 Landsat data courtesy of the U.S. Geological Survey |
| 第三次台灣森林資源及土地利用調查（NFI3）的航照判釋樣點 | 臺灣省政府農林廳林務局（今農業部林業及自然保育署）；該署公開圖資服務 [MA_Map0210](https://gis.forest.gov.tw/arcgis/rest/services/MA_Map0210/MapServer) 的圖層 1「第三次森林資源調查照片樣點位置圖」，2026 年 11 月 11 日讀取 | 格點座標與 `OBJECTID`（`points.parquet`）；`nfi3_class` 與 `nfi3_photo_year`（`nfi_classes.parquet`）；分類器的訓練標籤 | 機關公開圖資服務，免登入；服務未載明授權條款 |
| 第四次森林資源調查全島森林林型分布圖 | 農業部林業及自然保育署；政府資料開放平臺[資料集 57873](https://data.gov.tw/dataset/57873) | `nfi4_class`、`nfi4_share_3x3` 與 `nfi4_share_5x5`（`nfi_classes.parquet`）；分類器的訓練標籤 | 政府資料開放授權條款－第 1 版 |
| 事件型崩塌目錄（2004–2025 年） | 農業部農村發展及水土保持署；政府資料開放平臺，每年一個資料集（2025 年為[資料集 177455](https://data.gov.tw/dataset/177455)） | `landslide_points.parquet` | 政府資料開放授權條款－第 1 版 |
| 內政部20公尺網格數值地形模型資料 | 內政部地政司；政府資料開放平臺[資料集 35430](https://data.gov.tw/dataset/35430) | SPEC4t 的地形校正（`topo_logs_SCSC_1986_2025.zip`）；JST4 的海拔、坡度與北向度 | 政府資料開放授權條款－第 1 版 |

[政府資料開放授權條款－第 1 版](https://data.gov.tw/license)要求利用者標示提供機關、年份與資料名稱，並與 CC BY 4.0 相容。

## 處理流程

- **觀測**：QA_PIXEL 標為晴空、且不是填補值、雲、擴張雲、雲影或雪的像元才使用；反射率為 DN × 2.75 × 10⁻⁵ − 0.2。每個格點取以其為中心的 3 × 3 像元視窗內可用像元的平均。`scenes.parquet` 的 5,259 個 Tier 1 景中，在格點上有可用觀測的 4,980 景進入逐年特徵（各景紀錄見 `topo_logs_SCSC_1986_2025.zip`）；Tier 2 景未使用。
- **感測器調和**：以同一穩定格點 10 天內配對觀測的中位差，依波段反射率與 NDVI 分箱，把 TM 與 OLI 的反射率調整到 ETM+。
- **地形校正**（SPEC4t）：太陽–林冠–感測器 + C（SCS+C）法，照度由太陽角度與內政部 20 m 數值地形模型的坡度、坡向計算；C 依每景每波段，以任一次調查為森林的格點迴歸估計。
- **特徵**：每年六個波段與三個指數（NDVI、NDMI、NBR）的百分位、乾濕季中位數與一階諧波，光譜設計共 64 項。JST4 使用三個指數三年視窗的諧波常數項、振幅與相位、第 10 與第 90 百分位，以及海拔、坡度與北向度。
- **分類器**：SPEC4t 與 SPEC4 為 LightGBM，JST4 為隨機森林；以穩定格點（兩次調查為同一非混淆林類別）在 NFI3 航照年份與 2008–2014 年的特徵訓練，每類每折最多 12,000 點，並以 10 km 方格分五折交叉擬合，每個格點的機率都來自沒有看過該格點的模型。
- **重點方格的合成影像**：以相同的景、像元規則與調和，取每年可用觀測的逐像元中位數，網格為 EPSG:3826 的 30 m，不做地形校正。

格點當年可用觀測少於 3 次時機率較不可靠；除非用途可接受較少的觀測，建議使用 `n_obs` ≥ 3。

## 範例

```python
import pandas as pd
cls = pd.read_parquet('data/points/nfi_classes.parquet')
p = pd.read_parquet('data/probabilities/SPEC4t/prob_SPEC4t_2025.parquet')
d = cls.merge(p, on='pid')
d = d[d.n_obs >= 3]
print(d.groupby('nfi4_class')[['p_CON', 'p_BRD', 'p_BAM', 'p_NF']].mean().round(3))
```

## 授權

本資料集製作的類別機率、合成影像、表格與程式採[創用 CC 姓名標示 4.0 國際授權（CC BY 4.0）](LICENSE)。格點座標、調查類別與崩塌紀錄取自或衍生自上列來源資料，仍適用各提供者的條款，使用時請依上表標示提供者。

## 引用

Hsu, Y.-C. (2026). TaiwanNFI-Landsat dataset: annual Landsat class probabilities at the grid points of Taiwan's third national forest inventory, 1986–2025 (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25295803

這是 1.0.0 版的 DOI；https://doi.org/10.5281/zenodo.25295802 指向最新版本。`CITATION.cff` 有相同的引用資料，GitHub 顯示在「Cite this repository」。

## 聯絡

許鈺群，國立中興大學森林學系，bigq@nchu.edu.tw
