# 升温热律在红外的第二次放大

三维临界自由 XY，工作稿均为条件研究推导，待复核。取一份临界聚点及同列的固定正剂量热律。此处的红外聚点是先送格距，再在该热律上按实际点积二点定标的极限。不同红外聚点可以有不同磁维数、单态能量和磁矩。

| 节点 | 结果 | 依赖 |
|---|---|---|
| Ir1 | [二进纪录给全部倍率紧性及任意固定倍率的归一](scale.md) | [同列热律输入](../heated/shell.md)、[He5 的实际三半次下盖](../heated/lower.md#结论)、任意已存在的非零红外聚点伸缩不动且磁维数至多 $3/4$ |
| Ir2 | **[磁单态首层为正标量线，包含 $\Delta=3/4$](pair.md)**。两副本对应近腿仅付一份异号二点 | Ir1、[复 Wick](../../loop/overlap.md)、[T41 交叉界](../../../../particle-vortex-duality/work/crossover/crossing.md)、[T43 压缩](../../../../particle-vortex-duality/work/crossover/floor.md)。每个红外聚点取共形磁径向输入 |
| Ir3 | [首单态能量连续且谱隙和偶极耦合有共同下界](band.md) | Ir1–2、[完整径向展开](../pairball/radial.md)、[单镜传递](../screen/crossbox.md)在本次放大的版本。隐谱条件和单镜传递由 Ir6 给出 |
| Ir4 | **[沿移动的首单态线递推，一个固定内磁偶极的远端协方差至少为 $c S^{-11/4-\epsilon}$](line.md)** | Ir1–3、[T42 的单步结构](../../../../particle-vortex-duality/work/crossover/second.md)。权按相邻步相乘 |
| Ir5 | **[可变红外聚点与无质量矛盾](conflict.md)**，也处理全部红外磁维数等于 $3/4$ 且隐藏谱底至少三的情形 | Ir4、[He3 单侧预算](../heated/budget.md)、[He4 局部磁响应](../heated/local.md#结论) |
| Ir6 | **[同温单镜传递和隐藏物理荷下界 $d_{\rm hid}\ge4\Delta$](wall.md)**，只用两组锁角的有界壁预测及两色截尾 | [临界柱界](../cofinal/bound.md)、[两色接线](../screen/pairflag.md)、[量子切口](../twoleg/slit.md)、二次放大的完整物理网、角正锥及[厚插入公式](../pairball/radial.md)。独立于 Ir1–5，无须全倍率真实二荷、$U$ 或 [Fl11](../flux/fourth.md) |
| Ir7 | [临界物理荷比较红外磁四荷，$4\Delta(P)\le 2L_2(P)\le L_4(P)\le d_\chi(Q)$](fourth.md) | [热环下盖](../temperature/window.md#单荷给出的统一下界)、[热单位](../temperature/unit.md)、[磁荷凸性](../convex.md)、Ir6 的磁支撑或 Ir8 (3)。独立于 Ir8 的质量矛盾 |
| Ir8 | **[仅用共形磁场及有界真壁恢复即得 $M_Q>0$](magnetic.md)**。二次放大中无需完整物理网、单镜传递或额外荷判别 | [实际质量](../dose/mass.md)、[Rh4](../reheat/length.md)、[磁恢复](../reheat/field.md#磁记录及一荷远端)、[两色改接](../screen/pairflag.md#改接外图)、[双切](../charge/fourth.md)、Ir6 的原格 (5)–(6)、Ir2、Ir3–5 的磁部和迭代、[He4](../heated/local.md#结论)。红外聚点共形用[同一份场的轨道判别](../reheat/orbit.md) |

## 使用次序

* 首选 Ir8。先用 Rh4 在 $N m_{\rm ax}\to0$ 的双对角上代替 Ir1 的下盖，再用磁盒与两色改接。Ir8 (8)–(12) 代替 Ir3–4 所用的物理展开和单镜传递。在反设无质量时，原热律本身属于变温聚点族，故同一份场的轨道判别适用。Ir8 的正缩放质量可接入 [Te8](../temperature/mass.md#结论)。
* 若已有完整物理径向展开，也可按 Ir6、Ir1–5 的次序，允许红外磁维数等于 $3/4$。Ir7 则是直接比较两份场的补充。
