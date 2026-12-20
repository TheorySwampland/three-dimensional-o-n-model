# 平移通量与磁对自旋二

本目录有两条路线。一条在格点转移上直接构造单轴平移通量，另一条在给定共形磁场后寻找维数三的自旋二。两条路线的输入不同。尤其各向异性模型的进展不自动解决各向同性临界 XY。

## 格点结论

* **三维临界 XY 的各向异性分支。** 取竖向耦合 $v\ge21/20$，沿两横向共同耦合 $b$ 的参数线，可选自由磁化率临界 $b_\chi(v)$ 或压力自发磁化临界 $b_m(v)$。[axis](axis.md) 给出 $0<b_\chi\le b_m\le\min\{13/40,0.79/v\}$，未使用端点相等。[rotor](rotor.md) 从两个切面的对数变分证明竖向转移在半层上具有非有界单点动能与指数局域的有界横键能量分解。[energy](energy.md) 构造带动量幂的能量及横向流，给精确连续性和接触。[contact-axis](contact-axis.md) 在自由磁配对中证明对任意分离闭面和两两分离的光滑磁窗，包括同层标记，
  $$
  a^{-1}\left\langle\mathcal F(\partial D_a)\prod_j\Phi_a(f_j)\right\rangle
   =-\sum_{i\in I}\left\langle\Phi_a(\partial_3 f_i)
                     \prod_{j\ne i}\Phi_a(f_j)\right\rangle+o(1),
  $$
  其中 $I$ 为面内磁窗。该式不预设磁场极限。如有相应磁窗矩收敛，它给该子列的一个平移作用。没有取得另外两个轴的闭合、应力点场或各向同性结论。
* **转子估计的一般范围。** [rotor](rotor.md) 的充分条件是 $4b\log(I_0(v)/I_1(v))<1$。角度变化用单位弦长，动量平移用 Bessel 对数的二阶差。圆盘正边值原理确定了 Fourier 常数的精确值。定理在各向同性强度约 $0.45$ 处不适用。
* **返回 Ising。** [flow](flow.md) 对任意 $\beta>0$ 的各向同性立方格 Ising，给普通算子范数下的指数局域、逐键对数导数的跨体积稳定及局部能量加和。这用到与转子论证共用的横键微分恒等式和一个保留入边强度的递推。已有覆盖临界点的不同证明见 [Ising CFT 第 17 章](https://hexagonmath.org/pdf/2612.02399v2#page=103)。
* [modular](modular.md) 是一般有限单点维度的归一化 Hilbert–Schmidt 版。[gate](gate.md) 用单点散射改善 Ising 常数。[sharpen](sharpen.md) 通过 [channel](../../ward/flux/channel.md) 的正谱余量给出另一算子范数判据。它们不作为 [flow](flow.md) 的额外假设。

## 连续场条件判据

* [criterion](criterion.md) 以平移对易子和刚性速度族检测非零自旋二，消去标量及其后裔。[screen](screen.md) 讨论强单壳输入。[raw](raw.md) 给原始磁信号加白噪声的版本。[scale](scale.md) 将所需的快速裁剪改成同尺度的定性 Fisher 差条件及无穷远拼接条件。
* [fisher](fisher.md) 在磁矩、同步运动、分隔及先验输入下给局部运动得分。[filter](filter.md) 说明单壳真实端点的平均后验总变差趋零足以放大为任意幂。[gradient](gradient.md) 把局部半密度得分的裁剪交给一阶磁预测。[packing](packing.md) 由先验比例及局部熵证明一阶预测与得分均有严格正的衰减幂。该幂尚不足以证明磁对自旋二非零。
* [information](information.md)、[precision](precision.md) 给出精度响应公式。[pressure](pressure.md) 运用球面共形变换计算后验协方差的零次、一次球谐与压力主项。[rate](rate.md) 将局部预测幂传至非均匀精度的压力收敛率和分离附加观测。[gaussian](gaussian.md) 在局域与分数高斯例子上检验判据。

这里的连续场论证要求各文件列出的输入。没有证明三维 XY 的后验强屏蔽、单壳真实端点条件或同尺度 Fisher 差消失。弱附加观测间的互信息估计不能代替这些条件。

## 精确中心的条件估计

* [半层亲和度与双点矩](overlap-cut.md)证明对真实一步插入，全转移的任意阶对数对易子除以阶乘后，普通算子范数至多为常数乘 $2^j$，无横层体积损失。配对时仍有左右端重叠的损失。文中给出删去局部高斯坐标后的亲和度比、短端双点乘积矩以及只测局部条件协方差的判据。
* [自由横板的逐次镜像](board-cut.md)把任意半层算子的支撑代价从面积改为一根横向的宽度乘压强斜率差。结合单横向的传播估计可得垂直轴的精确中心判据。尚未在一般分量的三维各向同性临界自由柱上验证所需条件。
