# 临界 XY 的固定应力模板

研究推导，待复核。取三维零场最近邻铁磁 XY 的 $\beta_\chi$ 全格自由态，假定[磁场全格距唯一性 W](../xy-cft/uniqueness.md#结论)。磁场按实分量二点系数一归一。沿用[Ising III 一圈模板](../ising-iii/transfer.md#固定模板)和[XY 的固定基准](../xy-cft/stress/ratio.md)。

## 结果清单

| 编号 | 结论 | 依赖 |
| --- | --- | --- |
| S1 | [原格应力在固定正距的基准替换 (3)–(4)](unit.md#把换网误差投到同一枚基准)。每型有有界乘积 $c_R w(R)$，换网的加权误差可和 | W、[单盒定理](../xy-cft/stress/singlebox.md)、[一致消元](../xy-cft/stress/moving.md)、[有号泛函](../xy-cft/stress/dual.md)、[真格无迹应力](../xy-cft/copy/stress.md) |
| S2 | **[两个基准的慢变单位分别趋于有限正常数](unit.md)**。固定基准按常数定标后与真格无迹应力的正距预测差有显式可和上界 | S1、[无散 Ward 式](../xy-cft/copy/ward.md)、[标准三点及 Ward](../xy-cft/stress/diagonal.md)、[基准极限](../xy-cft/stress/ratio.md) |

对同型固定读数 $X$，应力系数是 $L_X=l_\tau\lambda_X$。已得到固定有号定标。指定的一圈还须证明 $\lambda_J,\lambda_{F_{12}}>0$。[远处的逐方向正号](../xy-cft/stress/sign.md)和[固定距离的真空平方严格正](../ising-iii/transfer.md#平面自相关严格正)各自不蕴含这两个不等式。
