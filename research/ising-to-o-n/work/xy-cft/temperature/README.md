# 最近邻热方向

三维零场最近邻自由 XY，在 $\beta_\chi$ 和方差磁单位下工作。以下为研究推导，待复核。以 $U$ 表最近邻自旋点积减全格均值，$p_N$ 表两根平行 $U$ 横向相距 $N$ 的相关平方根。每个聚点上用它给出同一正两点归一的首个内部单态 $\varepsilon$。未假定 W，也不另假定单盒恢复；不动场之间的 $e(Q)$ 允许变化。只陈述互离热核时不涉及碰撞接触的存在性。

| 节点 | 结果 | 直接依赖 |
|---|---|---|
| Te1 | **[每个聚点都有 $e<\min(4\Delta,11/4)$，完整物理单态谱的热层上、下有共同间隔](crossing.md#整个物理空间中的第一单态)** | [X1081](../equator/global.md)、[四点整数证书 T41](../../../../particle-vortex-duality/work/crossover/crossing.md)、[首单态](../oddgain/simple.md)、[X1411](../flux/fourth.md)、[极限物理空间](../copy/sector.md) |
| Te2 | **[共同本原热单位 $p_N$ 逐聚点给出真键、互离混合核及位置差商；全轴相对幂上端严格低于 $11/4$](unit.md#逐聚点结论)** | Te1、[X835](../comparison/thermal.md)、[X836](../comparison/bond.md)、[原格有限矩传递](../../../../phase-diagram/work/scalar/transfer.md)。另有相对二条、四条磁腿的幂余量 |
| Te3 | [一根相隔固定大倍率的真热键测试消去任意单态模板的完整物理主项](line.md#统一消去) | Te1–2、[真镜纯化](../pairball/purify.md)、[固定半径的物理展开](../pairball/radial.md)、[单镜到整壳](../screen/crossbox.md)。允许上确界及初始半径随格距变 |
| Te4 | **[全部内部不变中心化模板的真壁预测按 $p_l/p_r$ 传递，减去唯一真热键分量后另有严格幂降](template.md#结论)** | Te2–3。固定倍率开始逐步消元，[多槽替换 (4)](template.md#多槽应用)用固定比例分片删边 |
| Te5 | [按端内相对角条件化，权 $j$ 的归一化 Fourier 系数受接线一次谐波的 $j$ 次幂控制](wire.md#给两端的形状) | [共同转角](../wire.md#两张角表的共同转角)、[任意相位比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)、[相对转角零点](../../lee/phase/angle.md#相对转角的零点) |
| Te6 | [有限封闭热环两侧的带权转移由全格齐次轴向质量控制](belt.md#原端与接线端) | Te5、[柱曲率](../cofinal/bound.md)、[原格接线证书](../../../../particle-vortex-duality/work/mass/certificate.md#原格不等式) |
| Te7 | **[非磁荷底低于 $6\gamma$ 时有限热剂量的实际缩放质量有与剂量无关的上盖，且真磁窗给接线四荷下界](window.md#单荷给出的统一下界)** | Te2、Te6、[磁窗配对](../../os/cluster.md)、[中带删弱 Fl12](../flux/weaken.md)、[单端消失 Do3](../dose/wall.md) |
| Te8 | **[任一份正缩放质量排除该聚点的三次非磁正底，推出 W](mass.md#结论)**。若 W 失败，所有有界热剂量的真实缩放质量在全格距趋零 | Te7、[实际质量 Do6](../dose/mass.md)、[单点选择](../arrival/select.md)。[原格变式](mass.md#不用可见谱识别的变式)只用 Te7、[X1081](../equator/global.md) 与单点选择 |

## 全列推论

| 节点 | 结果 | 直接依赖 |
|---|---|---|
| Te9 | [高温侧相关长度、磁化率、李杨边及临界等温线的正规变化，二阶矩长度比严格介于零一](exponent.md) | [X1462](../uniqueness.md)、Te1–2、[Do5–6](../dose/mass.md)、[Do10](../dose/pressure.md)、[质量谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)。单侧质量导数另用 [Do11](../dose/slope.md) |
