# 真端与固定端号

三维 $\beta_\chi$ 零场自由 XY。以下为研究推导，待复核。W 表[非零全格距极限](../normalization.md)，未把该前提当作已证。未预设标准柱曲率或单盒磁恢复。

## 结果与依赖

* [端号的共同抽样 (1)–(3)](bit.md)只用分隔层与条件密度。给定报告以后，整层对远内盒的真实预测总变差，与事前抽定的一枚号的后验方差在平均下相差至多四倍。该号读报告处的第一层。
* [端号的磁响应 (4)–(6)](bit.md#真噪声下的端部估计)由上一项及高斯鞅等距推出。全核贴层风险不小时，可在读报告以前固定一枚二值检验，同时用于任意长的精度区间。加 W 及[双抽样转移](../risk/power.md)可用同剂量真号代替高斯。
* [Ising 的整面极值](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandCost.lean)和[单面分歧估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandHit.lean)有不同用途。这里没有把 XY 任意角背景的交比上确界说成由正、负常角实现。尚缺从远处预测差到真实小片磁响应的下界，[有号屏蔽](../pressure/kernel.md)和共形性均保留。
* [有限钉扎表 (1)–(4)](table.md)用 W、[真内盒的高斯熵](../risk/dose.md)及有界预测的鞅等距。可在抽报告前固定一批真内角型并均匀选择一行，同时保留两端号和整条响应路径。两次条件抽行还下控原完整外端的预测差。只在当前自然精度上使用时，[后验行表 (5)](table.md#只在当前精度保留磁响应)只需尺度比的多项式行数，保留端号的磁响应平方和。
