# 真实变温与有序分支

本目录为研究推导，待复核。主目标仍是[阈值与排除重入](../../ENTRY.md#研究目标)中的一般 $N\ge3$ 情形。已有论证给出有序集内部的光滑性和若干个不用温度积分就能比较的量；尚缺有序分支靠近有限右端时的单侧控制。以下 $D=\partial_\beta$，三维最近邻模型的 $\beta$ 保持在有序集内的任意紧区间，$m=m_*$，$\rho$ 为体刚度。

[一份能量带任意外部动量](../thresholdshell/carrier.md)给出[单条近邻键的局部能量](../thresholdshell/directional.md)在慢变场下的各阶系数。若两枚横向自旋与这条边相隔宏观距离，[三点公式](../thresholdshell/elbow.md)可按位置直接读出两种温度响应。

[零场纵向交矩](../thresholdshell/cusp.md)的首项把三向能量的远点相关化为刚度温导。[有序桥的全格绝对和](../thresholdshell/absolute.md)允许保留任意选出的部分键。

[两份任意动量的能量](../thresholdshell/twin.md)给出[有序内部能量的六次幂衰减](../thresholdshell/specific.md)。[三向和的镜面下界](../thresholdshell/lower.md)在刚度非驻点达到相同的对数衰减指数。

## 实际增键

对 $N=3,4,6$，有两种方法把磁腿放在热列的正交补上。

* [同一起点增温度参数](compression.md)只取一次起点算子表，可以连续增加任意多条真实键。[固定表的损失](column.md)给出条件磁化是温度增量的 Stieltjes 函数。固定表后损失的对数导数在 $[-1,0]$，还须控制表本身的重权。
* [坐标列和热列](vacancy.md)从无边图直接出发，把起点改权也并入同一个 Gram 行列式平方。(6) 是全部平均后的温度导数。(7) 给每个 Lee–Yang 根一张逐行正半定矩阵。按 $y=h^2/4$ 记首根为 $-s$，起点坐标列的留数为 $c_b(s)$。排除重入只须 $\sum_b c_b(s)\ge-C s$，其中 $C$ 可依赖正紧温区间。矩阵正性还只控制各行留数的绝对值，未得到这个和的下界。

## 直接读最近邻

二次幂边长 $L$，严格零场偶周期盒，$V=L^3$，$a_L$ 是任一近邻点积的均值。令 $W$ 为任一内平面沿任何一根格轴的整数绕数。对每个固定 $k\ge1$，
$$
   \lim_{L\to\infty}\frac87 D^k
                  \left(\log Z_L-\tfrac18\log Z_{2L}\right)
        = \frac{N-1}2 D^k\log\rho
        = \frac{N-1}2\lim_{L\to\infty}D^k\log\mathbb E W^2 .
$$
特别 $\lim L^3(a_L-a_{2L})=7(N-1)\rho'/(48\rho)$。若有序分支有有限右端，这个极限对 $\beta$ 的积分在趋向该端时为负无穷。因此只要能把 $L^3(a_{2L}-a_L)$ 的上极限控制在一个局部可积函数下，就排除了有限右端。见[周期能量](excess.md)。

* [立方体压强](casimir.md)给出未求导的常数项，保留全局方向积分。[总角流](sum.md)、[穿过有限尺寸区间](passage.md)和[降回零场](flat.md)允许对周期修正和绕数作任意固定阶温度微分。
* [实际两套欧拉定向](euler.md)把绕数的温度导数写成定向核，整个核的正半定性有反例；所需的线性函数检验仍未知。[两份颜色与匹配](urn.md)记录了实配对的局部反色和一次换接。
* [条件绕数](winding.md)和[记录后验](posterior.md)给出固定内平面外记录的极限分布。固定记录的平面响应有符号，变化记录律的协方差尚待控制。[两层似然](layer.md)给出微小旋转时读取全部两层和只读其平均的关系。

## 终止和继续

* [所有位置一起数](stop.md)与[指定远点](point.md)计算开链终止和继续走步时整图的平均副本数之差。[开链位移](endpoint.md)与[局部读数的单腿公式](reading.md#继续走步的读数)提升到任意固定阶副本数累积量。
* 置 $a=\nu_T(T_0^2-Y_0^2)$，$b=\nu_T(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1})$，$\nu_T$ 沿 $T$ 选向，$Y$ 为横轴。标记终止与标记继续两种图的累计温度响应之差读出 $\log(m/(6\beta b))$ 的导数。有限右端会使该比值趋于无穷。[半径分部](radial.md)和[空间能量](dissipation.md)把温度微分中刚度倒数与另一份非负项分出；留在单点响应中的和没有定号。
* 有限图上的[开链接触](contact.md)、[完整两点密度](density.md)和[指定终点的删根](arrival.md)适用于任意分量数 $N\ge3$。两点密度不要求两个点的弱磁化 与横向二点具有预定比例。

## 有序区的变场和变温

令 $R=h^{-1/2}$，$h$ 为无量纲场，$\lambda=m/\rho$。[光滑性](smoothness.md)给 $m,\rho,m^2/\rho$ 和零场体压强为 $C^\infty$。由[首个修正](correction.md)，连同任意固定阶温度导数，
$$
 \begin{aligned}
      M(\beta,h)&=m+\frac{N-1}{8\pi}\lambda^{3/2}\sqrt h
                                       +O_\epsilon(R^{-5/4+\epsilon}),\\
      \rho(h)&=\rho+\frac{N-2}{4\pi}\sqrt{\lambda h}
                                       +O_\epsilon(R^{-5/4+\epsilon}).
 \end{aligned}
$$
这里 $\rho(h)=\tfrac12 h^2\sum_x x_1^2\mu_h(Y_0Y_x)$。这些估计在每个有序紧区间内成立。

* [均值方向微分](motion.md)是基本传递公式。[平滑频带](packet.md)、[一份真实能量](velocity.md)和[刚度的一阶导数](slope.md)先得温度一阶结论。任意阶变温必须同时微分所有中心化的均值，避免在两枚单腿分属不同组时多付体积平方根。
* [局部全变差光滑性](restriction.md)覆盖任意有界固定窗测试。[两窗密度](pair.md)给出 $|x|\asymp R$ 时的首个交量，系数由纯态旋转导数与刚度决定，误差 $O_\epsilon(R^{-2+\epsilon})$。
* [慢变场的变分式](texture.md)给定小的有限个外部场波，极限由单位方向场的梯度平方能量和纵场作用决定。[短尺度频带](short.md)控制未保留的高频率。[涨落修正](fluctuation.md)给出全部固定阶场波系数的下一项，表示成切向 Hessian 的热核积分。

## 另一份定向图

* [自旋量双射](spinor.md)与[投影](projection.md)给 $N\ge3$ 的有向开迹。只给定开迹所用箭头时，[调和延拓](route.md)恰给终点律。[额外闭圈](diagonal.md)与[近邻调和差](bridge.md)处理固定记录的逆矩阵。
* [余圈表示](laguerre.md)在给定闭圈后求掉对称重数，得到带反对称漂移的有向格林核。[有向树](forest.md)在固定记录下有显式正的温度导数，[三分量收缩](contraction.md)给条件时间的收缩性。[两点时间](target.md)和[活动概率](arrival.md)把根事件与真实自旋读数联系起来。真实温度改变时仍需控制记录律本身。
