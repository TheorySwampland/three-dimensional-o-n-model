# 磁点矩校准

**研究推导，待复核。** 在[真实报告与正驻定端的高阶比较](../extended/model.md)附近，磁柱的位置误差可以仅比 $d^\rho$ 大任意小幂，却仍不足以忽略[单枚活动](../gas/slot.md)的平方。以下保留同一真实读数与形式参照在几个相邻倍率的全部快项，把它们消去，同时精确保留慢项的初值。$x^\sharp$ 只读一组固定的原格磁点矩。

| 编号 | 结果 | 依赖与范围 |
| --- | --- | --- |
| Ca1 | [中央留空的单位置转移在移动正驻定端有任意预定高度的谱分解](stationary.md) | [中央留空](../relative/lift.md)、[重选高带](../analytic/highcut.md)。不改原规则 |
| Ca2 | [把一步逆代入并入单位置预测，任意有限阶仍有共同的有限簇](jet.md) | Ca1、[有限阶中心式](../extended/homolog.md)、[多线性预算](../extended/tempered.md) |
| Ca3 | **[移动形式磁点矩的首项及单层标记提取](kernel.md)**。同一首层的标量作用由真实二点单位相除 | Ca2、[分离乘积](../relative/product.md)。构形为固定的 $b$ 进有理表 |
| Ca4 | [点矩在实零层上的 Whitney 相容性及基点满秩](whitney.md) | Ca3、[磁柱的相容性](../extended/whitney.md)、[驻定插入](../leaf/formal.md) |
| Ca5 | **[一份有限采样多项式同时给原格点矩及形式点矩](actual.md)** | Ca3、[有限次移位](../extended/sample.md)、[高带扣除](../extended/small.md) |
| Ca6 | [点矩用移动参照精确校准，误差由另一只更短的窗口估计](chart.md) | Ca4–5、[实际漂移及柱估计](../extended/model.md) |
| Ca7 | **[固定坐标及消去后的速度差](common.md)**。$\ell\mathcal J P_{\rm m}V_i-f(x^\sharp_i)$ 直接由匹配后的磁矩读出 | Ca6、[主化图](../sixshell/divide.md)、[基点导数](../extended/base.md)。尚需由实际局部权估算差值 |
