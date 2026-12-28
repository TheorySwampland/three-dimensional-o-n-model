# 临界 XY 的固定应力模板

研究推导，待复核。取三维零场最近邻铁磁 XY 的 $\beta_\chi$ 全格自由态，假定[磁场全格距唯一性 W](../xy-cft/uniqueness.md#结论)。磁场按实分量二点系数一归一。沿用[Ising III 一圈模板](../ising-iii/transfer.md#固定模板)和[XY 的固定基准](../xy-cft/stress/ratio.md)。

## 结果清单

| 编号 | 结论 | 依赖 |
| --- | --- | --- |
| S1 | [原格应力在固定正距的基准替换 (3)–(4)](unit.md#把换网误差投到同一枚基准)。每型有有界乘积 $c_R w(R)$，换网的加权误差可和 | W、[单盒定理](../xy-cft/stress/singlebox.md)、[一致消元](../xy-cft/stress/moving.md)、[有号泛函](../xy-cft/stress/dual.md)、[真格无迹应力](../xy-cft/copy/stress.md) |
| S2 | **[两个基准的慢变单位分别趋于有限正常数](unit.md)**。固定基准按常数定标后与真格无迹应力的正距预测差有显式可和上界 | S1、[无散 Ward 式](../xy-cft/copy/ward.md)、[标准三点及 Ward](../xy-cft/stress/diagonal.md)、[基准极限](../xy-cft/stress/ratio.md) |
| S3 | [两种星形探针](star.md)。在平移不变投影后分别给出一圈的半个系数。每型只须将一端固定为一枚充分大的磁对差，在一列无界轴距上检验 (3) 或 (4) | S2、[有号泛函的平移不变性](../xy-cft/stress/dual.md)、[远处定号](../xy-cft/stress/sign.md) |
| S4 | [双镜对称的有限铁磁图](obstruction.md)可使星形与同向对角差的 Gibbs 配对为负。[直接计数](contraction.py)给首项的整数因子 $-128$ | 独立的单点圆周矩和三条路径 |
| S5 | [等耦合立方格边子图](corridor.md)上两种几何均可有此负号，允许缺边。排除普遍的子图换路比较 | S4、单链角谐波 |
| S6 | [一格错位的整面读数](plane.md)。把两类一圈系数写成两组非负方向偏差平方之差的尺度极限 | S2、磁点差分、平面 Ward 通量、Ginibre 平方展开 |
| S7 | [半空间的条件导数](derivative.md)。耦合导数的反对称配对除以整层平移的平方距离，极限为 $L_X/2$ | S6、有限图分层及反射 |
| S8 | [均匀各向异性的线性响应](bulk.md)。固定扰动后先微分，再扩大扰动区域。远距二点的对数响应趋于 $2\Delta L_X\,\widehat u^tA\widehat u$，方向一致 | S2、逐层截断、任意块的反射幂、标准 Ward 式 |
| S9 | [保留任意宽的完整直柱](tube.md)。在 $\beta_\chi$ 的双镜对称**顶点诱导子图**上，两类实际一圈与长对角差的混合符号仍可任选，允许非凸外形及随耗尽变动的点距 | S4、S5 的接线、临界二点下界、有限柱的正转移 |

对同型固定读数 $X$，应力系数是 $L_X=l_\tau\lambda_X$。已得到固定有号定标。指定的一圈还须证明 $\lambda_J,\lambda_{F_{12}}>0$。[远处的逐方向正号](../xy-cft/stress/sign.md)和[固定距离的真空平方严格正](../ising-iii/transfer.md#平面自相关严格正)各自不蕴含这两个不等式。
