# LAMOST 光谱数据处理与特征谱线证认（lamost-spectral-id）

本项目为天文学本科生科研训练与编程实践项目，旨在使用 Python 读取、清洗并可视化 **LAMOST DR12** 公开光谱数据，完成基础的恒星/天体特征谱线证认流程。

## 1. 数据来源（Data Source）
- **LAMOST DR12 (v2.0)** 公开低分辨率光谱巡天数据（LRS）：[https://www.lamost.org/dr12/v2.0](https://www.lamost.org/dr12/v2.0)
- 数据结构解析依据官方发布的 *Data Release Twelve of LAMOST Low-Resolution Spectroscopic Survey (LRS)* 文档，重点读取 FITS 文件的 Primary Header 与 `COADD` 扩展表（`FLUX`、`IVAR`、`WAVELENGTH`、`ANDMASK`、`ORMASK`、`NORMALIZATION` 等字段）。

## 2. 参考项目与工具（References & Tools）
- [astropy/astropy](https://github.com/astropy/astropy)：用于 FITS 文件读取（`astropy.io.fits`）与天文基础数据处理。
- [fandongwei/pylamost](https://github.com/fandongwei/pylamost)：参考其 LAMOST 数据访问与查询接口设计。
- [serkiser/Spectrum_Analyzer](https://github.com/serkiser/Spectrum_Analyzer)：参考其用 Python 处理 LAMOST 光谱的基础结构。
- [LuxLinho/gaia-lamost-galactic-archaeology](https://github.com/LuxLinho/gaia-lamost-galactic-archaeology)：参考其可复现天文科研项目的仓库目录与文档规范。

## 3. 项目推进计划（Roadmap）
- [x] **Step 1**：建立仓库并完善数据来源、参考文献与项目规划说明
- [ ] **Step 2**：使用 `astropy.io.fits` 读取单条 LAMOST LRS FITS 光谱，解析头文件参数并绘制原始光谱图
- [ ] **Step 3**：基于 `IVAR` / Mask 进行坏像素清洗、红移改正（转换至静止系波长）与常见特征谱线标注（如 Hα、Hβ、Ca II K/H、Na I D）
- [ ] **Step 4**：将核心处理逻辑函数化，支持批量读取目录内 FITS 文件并导出汇总参数表（CSV）

## 4. 计划使用的环境依赖
- Python 3.10+
- `astropy`, `numpy`, `matplotlib`, `pandas`