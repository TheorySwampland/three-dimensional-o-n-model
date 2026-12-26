# 正场环检验与未标记的真实路

三维最近邻自由 XY 在磁化率端点 $\beta_\chi$ 的研究推导，均待复核。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)，U 指[有限自由环的固定剂量正场检验 (1)](../winding/replace.md)。除特别说明外，假设 W、H。

## 等价判据

* S1 [逐层加场 (2)、(3)](layer.md#条件和结论)给 $T\le C\exp[-cR/(r\Lambda_L(r))]$。由此 $\sup_r\Lambda_L(r)<\infty$ 与 U 等价。正向只用[场路保护](../wire/field.md)、[带场横向核下降](../wire/dose.md)、[正背景压强](../risk/background.md)，反向用[同号替换](../winding/replace.md)和[双腿压到二荷](../fractal/diagonal.md)。命中常数只在保护后的普通零场图上使用。
* S2 [一张无中间场自由环的时间 (1)](time.md#一份没有中间场的路)只需在硬端贯穿的未归一真实时间中排除零原子。反向还给任意弱端本图、本场下的[相对伸展指数下尾 (4)](time.md#反向的相对时间估计)。依赖 S1、[带内 Ward 求和](../axis/transit.md)、[删圈保护](../fractal/protect.md)、[双弱端截断矩](../wire/pair.md)。
* S3 [单根硬端 (2)、(3)](single.md#单根条件)给 $\sup M_1<\infty\iff\mathrm U$。一张实色 FK 表足以将单腿条件转为屏蔽长度。上游为 S1、[强轴外图](../erasure/entrance.md)、[横簇命中转体积](../erasure/contact.md)、[开盒内撤场](../arm/chamber.md)、[正交端](../arm/annular.md)。另见[两路换端](../pruning/transfer.md)的幂次比较。
* S4 [中心根的半盒判据 (2)](half.md#一张图和一个比值)把反例限制到一张自由盒，只在严格负半盒内削弱 $o(\Gamma_r)$ 个点，且覆盖指数小于二。上游为 S3、[强轴访问](../report/orthant.md)、[真实一访](../wire/field.md)、[首入重拼](../erasure/entrance.md)、[有孔壳](../report/cut.md)。

## 一荷反例的结构

* S5 [随机首入面 (1)–(3)](face.md#一个同时成立的结论)同时给贴面层的点数与覆盖、余图的一行响应以及多级窗口损伤。依赖 S4、[场路保护](../wire/field.md)、[双窗亏损](../wire/loss.md)。
* S6 [硬壳增长 (1)](growth.md)给同一前缀上 $M_l/M\lesssim_\epsilon(s/l)^{2-\Delta+\epsilon}$。固定平面时用 $2-\gamma$ 的积分版本。上游为 S4、S5、[原场换端](../report/orthant.md)、[有孔壳](../report/cut.md)。
* S7 [命中后保留两荷 (3)、(4)](charge.md#在命中的小盒留下两枚正荷)在小盒缩成自由角 $b$ 后用 $2b-x$ 计费。与[单路稀疏列](../marked/layers.md)、[末次首入](../report/route.md)、[一枚活动腿](../report/gate.md)合用，得到对有限盒全正单窗的高荷必要条件。
* S8 [全格零场磁矩 (1)](neutral.md#结论)用 S5–S7 及[首入后重设硬壳](../aperture/charge.md)保留带号辅助配偶，代价指数为二。下述 S11 不再重设硬壳，改善该指数。

## 多路和覆盖

* S9 [任意多根的共同命中 (1)、(2)](multiple.md#结论)给 $k$ 条指定真实路在**同一图**同时进入小盒的任意 $\sigma<\lambda_{2k}$ 上界。只需 H。另有 W 时可保留净 $j$ 荷磁团，改付 $\lambda_{j+2k}$ 以下任意幂。依赖 S7 的缩点反向、[同路多盒访问](../report/route.md)、[共同转角](../wire.md)。
* S10 [独立平移后拼接 (1)](translate.md#结论)只用 H。在完整盒内的实路访问后，预定尺度的三半覆盖下尾一致消失，以外根全正响应为单位。依赖 S9、[接线高阶增长](../smoothing/ladder.md)、[多盒访问](../report/route.md)、[自由角接线保护](../stress/hole.md)。三半仍小于真时间指数 $3-D_2$。
* S11 [三半覆盖和两荷 (1)](area.md#结论)由 S4、S8–S10 得到 U 失效时全格磁矩 $P_j(K)\le C_{j,\sigma}K^{3/2-\sigma}$，$\sigma<\lambda_{j+2}$。另见[按同一行加权](../aperture/cover.md)的其它阶数增量。

还未从 W、H 单独推出任何一项等价判据。特别，S9 不能将独立路的单独命中直接相乘。S10 在内部互离时完成这一步，损失只依赖固定的接缝几何。若独立样本的近碰无法排除，现有拼接不再给同图的乘积下界。
