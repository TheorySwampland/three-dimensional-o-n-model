# 实际升温之后的局部磁响应

三维最近邻自由 XY，研究推导，待复核。固定任一临界磁聚点 $Q$，原格沿其实现列。记[剂量](../dose/README.md)为每方向 $t$，临界磁维数为 $\Delta$，首单态维数为 $e$，$y=3-e$。临界点积二点定为 $|x|^{-2\Delta}$。以下 $n$ 是单位长度的格步数，$R$ 是先送 $n$ 后取的实际物理距离。依赖列按由上游至下游排列。

| 节点 | 结论 | 依赖 |
|---|---|---|
| He1 | [一份临界聚点上的有限阶热系数](shell.md#临界有限阶向量)。在磁空间对短磁团、单热标、热磁导数、真角流消去有限根 | [Te2](../temperature/unit.md#逐聚点结论)、[Do1–2、Do4](../dose/README.md)、[真角流单重](../oddgain/fixed.md#真角流)、[T49 的壳减除](../../../../particle-vortex-duality/work/crossover/shell.md) |
| He2 | [实际齐次态的四个短距式](transfer.md#结论)。任意有限个外磁腿，外距可无上界。真角流只用两个内磁腿的有号包 | He1、[当温复增量](../dose/repeat.md#结论)、[真实热标](../dose/actual.md#结论)、[原格空环](../screen/crossbox.md#任意幂的传递)、[实际温度的插值](../../../../particle-vortex-duality/work/crossover/buffer.md) |
| He3 | **[任意中性外词的单侧热预算](budget.md#结论)**。仅以所测半径的分母多项式下盖得总预算 $O(R^\eta)$ 和点响应 $O(R^{-3+\eta})$，$\eta>0$ 任意 | [Do5](../dose/whole.md#缩放和临界处的区分)、[真实热标](../dose/actual.md#结论)、[定向数内积](../../../../particle-vortex-duality/work/thermal/splice.md#两个真实偏置的定向数比较)。无质量时全部半径适用由 [Do6](../dose/mass.md#结论) |
| He4 | **[局部中性词](local.md#结论)**。同一分母下 $\operatorname{Cov}_t(A_R,F_X)/U_t(A_R)\le C R^{-3+\epsilon}\prod_i d_i^{-\Delta}$，允许任意固定腿数及 $\min d_i\ge R^{-D}$ | He2–3、[双角正性](../../../../particle-vortex-duality/work/crossover/transfer.md#一个正性条件)、[T40 的局部迭代](../../../../particle-vortex-duality/work/crossover/interior.md) |
| He5 | **[无质量时的三半次幂下盖](lower.md#结论)**。$G_t(R)\ge c R^{-3/2-\epsilon}$，全部大尺度。另给按磁二点幂归一的多端协方差界 | He2、He4、[Do5 的单位荷 Ward](../dose/whole.md#共同极限)、[Do6](../dose/mass.md#结论)、[两偶极不等式](../../../../particle-vortex-duality/work/crossover/half.md#两枚远腿对任一中性局部词的正弦) |

He3–5 取 $t>0$。He4、He5 中 $\epsilon>0$ 任意。He5 描述 $M_Q=0$ 必须满足的界，本目录未据此排除该支。所有结果只比较同一 $Q$ 的尺度和剂量，未等同不同临界聚点。
