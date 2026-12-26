# 镜奇投影

三维最近邻自由 XY，零场磁化率端点。以下均为研究推导，待复核。W 表示非零磁场全格距极限。不假定柱曲率或单盒恢复。

| 编号 | 结果 | 依赖 | 范围 |
| --- | --- | --- | --- |
| F1 | [位置对 Hessian 比较 (1)](pair.md#任意矩阵的比较)允许任意非负对称上盖 | [条件符号](../../embedding/gram.md)、[簇的二次差分](../concentration/hessian.md) | 有限零场铁磁图 |
| F2 | [两枚外腿的行和及双端比较](pair.md#两条外腿的行和)，可用维数大于 $D_2$ 的非负权 | [两团比较](../pole/history.md)、[二荷正规变化](../pole/harmonic.md)、[严格指数](../endpoint/coincidence.md) | W |
| F3 | [任意偶读数的普通投影及刚性平移差](pair.md#普通偶读数和刚性平移差)，分别有 $D_2$ 和 $D_2+1$ 次，光滑重叠探针的平移差多付一个对数 | F1、F2、[谱锥](../../ward/flux/cone.md) | W，按实际二阶导数计费。任意强度高斯报告可用 |
| F4 | [正系数单色读数的相对镜奇投影](positive.md#结论)按原均值计费。次数或实源剂量 $T$ 在 $T(r/R)^\Delta\le1$ 时只付 $O(T^2)$，镜奇幂为 $D_2+1$ | F2、[开链抽取](../../large-charge/fieldpair.md)、[平行镜面](../concentration/point.md)、[谱锥](../mirror/window.md) | W，小端要求折叠奇部系数非负。大端可用任意半空间或覆盖探针 |

F3 未给任意偶读数的空间镜奇幂。F4 尚未覆盖[真实矩形](../concentration/rectangle.md)的有号得分，尤其不能在[给定绝对值后的正场](../concentration/gaussian.md)中改用平均配分。
