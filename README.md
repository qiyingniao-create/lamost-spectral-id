# lamost-spectral-id

基于 Python 的 LAMOST 光谱数据处理、可视化与特征谱线证认学习项目。

## 数据来源
- **LAMOST DR12 (v2.0)** 公开巡天光谱数据（最新公开版本）：https://www.lamost.org/dr12/v2.0
- 参考文档：LAMOST DR12 官方低分辨率光谱数据说明（Documents -> Low Resolution Data Description）

## 参考项目与核心工具
- [astropy/astropy](https://github.com/astropy/astropy)：用于读取和处理天文 FITS 文件
- [astropy-learn/astropy-tutorials](https://github.com/astropy-learn/astropy-tutorials)：Astropy 官方实践教程
- [fandongwei/pylamost](https://github.com/fandongwei/pylamost)：LAMOST 数据的 Python 查询与下载接口

## 当前计划（TODO）
- [x] 建立仓库并整理数据来源与参考资料
- [ ] 从 LAMOST DR12 下载测试样本（`.fits`），用 `astropy` 读取并画出基础光谱图
- [ ] 学习并实现坏像素过滤、红移改正与常见特征谱线（如 Hα、Hβ 等）标注
- [ ] 整理成可复用的批量处理脚本并记录分析结果
