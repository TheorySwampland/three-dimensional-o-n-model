# 一枚外腿、局部应力与镜奇预测

三维零场自由 XY，固定 $\beta_\chi$。以下为研究推导，待复核。**尚缺外腿跨零的解析性或等效格点估计，四磁腿应力系数的严格正性也未证明。**

## 共形判据

* [平衡荷表](charge.md)从[非高斯复返场](../../non-gaussianity/recurrence/strict.md)出发，每个所测偶阶只需一张平衡荷表。对数尺度高斯平均后，一枚欧氏外腿沿双向射线的加权倒半径展开在零处收敛，即得该阶及以下的共形律。无界多个阶即可。若再有[应力系数 $B>0$](../stress/diagonal.md#模板和四磁腿量)，只测四点即够。
* 证明依次用[高斯尺度平移](logarithm.md)、[实时间管域](tube.md)、[两两类空内腿的相位](spacelike.md)与[长环带拼接](annulus.md)。已有伸缩律时不用尺度平均。可从[双向单腿预测](../surface/orbit.md)或[两段射线的交替和](../surface/gap.md)进入。
* [四点共形与非零应力](scalar.md)推出全阶共形及[真实面对角模板](../stress/diagonal.md)的 Ward 等式。[局部应力](six.md)与[穿过凸包](slab.md)先给六点版本。[平面合成向量](four.md)、[转动通量](rotation.md)将剩余输入降到[一个六点数](flux.md)，再由[各向同性](isotropic.md)、[散度平方](gradient.md)和[两条轴的反射](scalar.md)消去。
* 对任意实时间次序，另有[模谱的对数尾](hardy.md)、[稀疏频带](octave.md)、[逐质量初值的辅助空间支撑](shell.md)与[稀疏类空增长](growth.md)。它们给出比类空检验更广的一次投影信息。

## 格点与局部估计

* [有向键](bond.md)、[径向键](radial.md)把共形差写成单步磁矩。[两档磁窗](scale.md)及[连续对数宽度](lag.md)还读出归一化漂移。
* [固定格块](fixed.md)、[两个磁窗](window.md)、[同色完整探针](color.md)与[两组中心化词](pair.md)给出折叠和反射估计。另见[逐点推开](../concentration/point.md)。
* [接缝转移](transfer.md)讨论宽环带紧性下的全外部混合，补充有[稀有事件](rare.md)、[慢衰减范数比](orbit.md)与[密度的对数矩](average.md)。
* [逐阶磁矩方程](gram.md)、[矩形得分](rectangle.md)和[单根逆二点](riesz.md)分别给出有限报告与同阶磁矩的局域充分条件。

## 非零应力

[过面位移](seam.md)把四点共形下的 $B$ 写成相邻两层过面有向位移的远端响应。[近端渐近](contact.md)给正的起始量，仍需在远端保留正比例。[接缝动量](momentum.md)把比值写成逐腿及整层动量的正弦矩，[一荷旋转](twist.md)给相应荷响应的逐点正下界。

## 圆自旋转移

[转移谱与单边流](temperature.md)给出 $\beta_\chi\le\beta_m<12/25$。[角动量和相位位移的平方差](jacobi.md)与[四转子均衡](star.md)在这整个温区给出转移分式的带权 Hilbert–Schmidt 估计。把它用于外点带恒等因子的局部有界算子仍有缺口。

* [半圆输运](circle.md)给定上下邻层后任意实场下的横层指数混合。[单点磁收缩](rapidity.md)、[纯磁闭合式](feedback.md)及[双交换子](lipschitz.md)改用真实有界输入。
* [半层全纯差与积分乘子](symbol.md)给[极分解的角带](polar.md)，进而将[每条横键的对数导数](kinetic.md)分成两点无界项及一致有界余项。[整步复时间](strip.md)在本点大角动量上多取一个逆荷因子。这里的角带衰减尚未换成远距离衰减。

* [定向删边](cut.md)和[高荷切口](barrier.md)控制全能带中割边有大荷端点时的量子传播。[半层占用](occupied.md)给固定低能带上非零角动量簇的指数尾，未断言未占用点直接阻断量子传播。
* [孤立点的慢竖核](hole.md)使[两处真删柱的对数混合差](puncture.md)在物理能带有可和的空间二矩。不需要改变过的格图有原图的压强估计。

## 改动有限或稀疏的整根柱

* [端点标记](marked.md)保留删柱混合差的二阶空间矩。[磁窗上的作用](moments.md)只留零阶和一阶两项，平移定标仍缺。
* [长段双副本](column.md)、[两份低能空间](identification.md)与[远磁插入](pulse.md)先处理固定有限个改动。[一份真空酉](transport.md)和[同一酉下的磁窗](magnetic.md)允许改变强度总和 $M=o(R^\eta)$，其中 $1+\eta$ 是原格二点严格上幂。真空精确搬动，热时间及归一磁矩误差为 $O(M R^{-\eta})$。
* [分段插值](ramp.md)、[整段移动](slide.md)给出[真实方窗内的酉实现](local.md)。[逐步改动](incremental.md)与[配分代价](cost.md)将其适用范围提至 $M=O(R^\theta)$，任意 $\theta<\eta$。[同层相遇](contact-band.md)与[生成元外部交换](derivative.md)不需要改动幅度小，后者只在原图求导。
* [一道真实交界面](interface.md)给真空酉在原低带上的标量重叠和复时间交织。每步变化量绝对和 $M$ 有界时，[单切口围道](join.md)将改动后整份量子外部的变化控制在 $C M R^{-\eta}$，局部酉误差取其平方根。
* [小重叠的相对交织](relative.md)与[导数的圆周平均](growing.md)去掉总变化量有界的限制。任意多改弱柱下，整份量子外部变化至多 $C_u M R^{-\eta}$，对 $M=o(R^\eta)$ 的全部范围给局部酉及低能热时间对应。
* [改动背景上的同层估计](interior.md)让新图自身的低能小量原样传给整份量子外部，允许 $M=O(R^\theta)$，固定 $\theta<\eta$。
* [改动段中的量子切口](quantum.md)与[四元谱多项式](passage.md)给出改动背景的实时间传播。[两端多项式滤波](filter.md)固定传播速度，对 $M=o(R^\eta)$ 和任一物理能带有 $e^{-cR^\alpha}$ 误差，任意 $\alpha<1/2$。
