# 一枚外腿的复延拓

固定三维最近邻零场自由 XY 在 $\beta_\chi$。W 表示同一自由态在一套正磁场单位下有非零全格距弱极限。各项均为研究推导，待复核。尚未证明 [W](../normalization.md) 或 W 下的[倒半径贯穿零点](../mirror/charge.md)。

| 编号 | 结果 | 依赖 | 附加条件 |
| --- | --- | --- | --- |
| A1 | [奇数枚混色磁腿的原格镜奇估计](odd.md)。小端相对普通跨边多取一次尺度比及对数损失。外端可取真半空间上的任意二次可积函数 | [折叠](../mirror/fixed.md)、[双副本](../concentration/parity.md)、[位置平均](../kelvin/multicolor.md)、[格点插值](../coboundary/shear.md) | 无 |
| A2 | [单腿复转与真实反演响应](circle.md)。内外半径比为 $T^{-1}$ 时，特殊共形响应的对径偶部至多对数幂。外腿沿坐标圆周走一周，除第 $0,\pm1,\pm2$ 频率外的全部响应趋零 | A1、[二点真格复旋转](../coboundary/vertical.md)、[低能谱锥](../kelvin/cylinder.md) | 偶部界无附加条件。频率尾要求 $T\le R^\epsilon$ 及两端之间普通历史有超一次幂，W 足够 |
| A3 | [真格球谐的半次幂增益](sphere.md)。任意方向上用真实球平均及一次球谐读数给出整枚反演响应，偶部余量 $O(N^2 T^{-1}\sqrt{X_r/X_R})$，奇部余量 $O(\sqrt{X_r/X_R})$ | A2、[任意磁阶定量旋转](../coboundary/vertical.md)、[二项式自旋](../coboundary/binomial.md) | 仅 $T\le R^\epsilon$，无需增长历史。此处 $N=1+\log T$ |
| A4 | [割线两侧的复单腿](slit.md)。正负根各自延伸越过纯虚半径，去掉共同首项后两侧差的球平均至多 $L^{-\alpha}$ 乘对数幂，一次项至多 $L^{-1}$ 乘对数幂，高阶余项 $O(L^{-2+\Delta-1/2})$ | A1、[正热隙余幂](../surface/power.md)、[复内表](../surface/sector.md)、[自旋衰减](../coboundary/binomial.md) | W。两侧是否相等仍未知 |
| A5 | [真实四点响应的单割线积分](ray.md)。三枚内点在各自小弧上独立平均，近零端误差 $O(\epsilon^{1-3\kappa})$，无穷端误差 $O(M^{-1+\kappa/2})$，其中 $\kappa=\Delta-1/2$。整条割线都是同一个类时相位，毋须混合因果次序 | A4、[排列谱锥](../mirror/spacelike.md)、[外接球](../coboundary/circumcenter.md) | W。尚缺有限段内的消去 |
| A6 | [类空内点的独立虚位移](tube.md)。小位移下容许各腿逼近不同的零方向。用分开的圆周小弧和纯时间余隙，得到锥边余量一次的解析半径 | [后缀锥](../mirror/spacelike.md)、局域性 | 管域版只用 Wightman。类时实边的线性半径另用伸缩律 |
| A7 | [三个光锥同时到达时的绝对积分](absolute.md)。割线误差在三方向的 $L^2$ 与尺度的某个 $L^p$ 中可积，$p>4/3$，可作锐截断 | A5、A6、[配对上盖](../../os/cluster.md) | W。仍缺有限段的抵消 |
| A8 | [真格截断](lattice.md)。同一时间零层的实际四点逐腿响应等于正负两段谱读数之和加格距正幂。高能及两端截断有统一的幂代价 | [真谱锥](../kelvin/cylinder.md)、A5 的几何、A7 的弧估计 | 原格只须普通历史的指数严格超过三半。W 时正轴读数趋零，负轴的有限段仍待估计 |
| A9 | [真格 Lorentz 变换和类空交换](boost.md)。固定磁阶上各测试可有格距对数的小幂细度，实时间积分的误差比任意对数负幂小，允许每次换序选不同推进 | [高阶复转角](../coboundary/vertical.md)、[真方窗短时传播](../action/unit.md) | 无。真空矩阵元，要求逐腿涂抹 |
