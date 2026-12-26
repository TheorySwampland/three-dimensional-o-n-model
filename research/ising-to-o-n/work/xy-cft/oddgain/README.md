# 三维自由 XY 原格镜奇与内部流

取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。以下均为研究推导，待复核。没有使用非零全格距磁极限 W。$a_s^2,b_s^2$ 为一荷、二荷轴向二点。

| 编号 | 结论 | 上游和范围 |
|---|---|---|
| O1 | [单镜及自由盒闭壳](mirror.md)给两色内部反射各自偶、空间坐标镜奇读数的 $\frac rR\frac{b_R}{b_r}$ 增益。输入用小自由盒六阶矩 | [两阶幂](../aperture/kernel.md)、[强磁分箱](../aperture/cube.md)、[反向一致可积](../smoothing/box.md)、[推开](../mirror/window.md)、[六臂传递](../screen/crossbox.md)。中心反演奇可用闭壳结论 |
| O2 | [一张真角表](table.md)给整份有界测试的后验上确界、位置任意阶差分及任意固定阶矩 | O1、[密度逼近](../aperture/cube.md)、[位置差分](../channel/spacing.md)和[平均的矩](../channel/power.md) |
| O3 | [同时反号奇](magnetic.md)给 $\frac rR\frac{a_R}{a_r}$ 的原格对应界 | O1–2 的纪录、[奇词折叠](../atlas/odd.md)。输入用小自由盒三阶矩 |
| O4 | [远端与双热隙](heat.md)把两种尺度估计送到任意磁聚点的完整外部及两端反射空间 | O1–3、[自由盒到任意态](../stress/sandwich.md)。两项均可用于有界磁读数 |
| O5 | [逐聚点真角流](current.md)由同一磁场律确定全部角流和磁场的混合源，含接触项、互离核和各阶差商 | [单盒及有隙多盒](../aperture/local.md)、[原格混合核](../channel/mixed.md)及[角流的两份代表比较](../hitting/ward.md)。保留不同尺度场律间的关系 |
| O6 | [逐聚点极向量重数](flux.md)给有局部代表的内部行列式守恒极向量在 $2+\alpha$ 以下只有真角流的倍数 | O5、[真实一荷主项](../aperture/principal.md)、[薄层测试](../hitting/unique.md)。仍要求分离守恒 |
| O7 | [全部尺度的四次幂与横向谱](spectrum.md)给 $K_{11}(ne_1)\asymp n^{-4}$、$\widehat K(p)\asymp \lvert p\rvert\Pi_{\xi^\perp}$。每份磁聚点决定一份质量测度 | O5、[正质量表示](../kelvin/flux.md)。未证四次幂前系数的全列极限 |
| O8 | [长波净荷的联合高斯分解](normal.md)给正场两号端表全部局部函数平均以外的独立方差 $\rho_*=\lim_{p\uparrow1}\rho(p)$ 和漏率 $w/R^2$ 时的预测上界 | [半空间界](../operator/activity.md)、[净荷能量](../operator/dipole.md)、[变分值](../operator/prediction.md)。未定 $\rho_*$ 是否为零 |
| O9 | [单镜行列式扇区的二次幂](determinant.md)给两色内部各奇、空间一坐标镜奇的真盒 $t_h+m_h\lesssim (r/h)^2\lVert F\rVert_6$ | O1 的纪录、[整壳磁预测](../aperture/kernel.md)、[穿面正性](../../ising-iii/current.md)、[流预测](../mirror/ordered.md)。一般不能再加正幂 |
