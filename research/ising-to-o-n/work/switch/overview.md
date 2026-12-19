# 从格点读数检测非高斯性

本目录采用单位圆自旋和零场点积二点函数 $G$。给定非负测试 $f$，写 $M=\sum f_i z_i$，取 $\mathbb E|M|^2=1$。统一要控制的量是

$$
D=2-\mathbb E|M|^4,\quad u=Gf,\quad
L=\sum_i w_i u_i^2,\quad B=\sum_{ij}w_iw_jG_{ij}^2,
\qquad w\ge0.
$$

一组格点上的 $D$ 有统一正下界会排除该正窗归一化磁化的 Gaussian 极限。更强的有限图目标是 $L^2\lesssim D B$。以下给出不同方向的有限图结果与判据，**没有在三维临界自由态上无条件证明统一间隙**。

## 推导入口

* [双定向分解](identity.md)及[带电背景](background.md)给出四阶亏损的配对表示、任意固定整数背景的实际开迹一访与二访界、多端点矩阵序。[正窗命中](window.md)只需内窗二点比较，不预设 Harnack。一般图的荷二三角积下界有[立方格诱导子图反例](triangle.md)。
* [正场回归](regression.md)和[斜向场](diagonal.md)直接检测 $L/\sqrt B$。如果 $D\to0$ 而 $L/\sqrt B$ 不消失，一个有符号中心化内积必在共享振幅下出现大负偏差，独立样本的同一事件概率至多是 $D$ 的常数倍。尚需证明共享振幅下的尾部上界。
* [Stein 乘法](stein.md)只用正系数多项式的换源。将这个估计沿一个负对角方向稍作延拓，就足以推出 $L/\sqrt B\to0$。[角扩散回归](drift.md)给出不同的充分条件，要求控制一次投影后的三次谐波残差。固定大小独立块可实现这一控制，任意图的投影有界性则被树上例子否定。
* [弱观测](observation.md)从单份振幅 FKG 出发。[后验迭代](visit/iterate.md)和[分块通道](visit/channel.md)把估计归结为荷二两点、投影和分离振幅块的混合。[分离窗口](visit/sparse.md)有全尺度幂式和不预设纯幂律的纪录子列两个条件结论。[与角扩散回归拼合](junction.md)说明何时可去掉独立的投影下界假设。
* [横向交叉检验](visit/transverse.md)在作用于两个读数的后验交叉响应下给出纵横比值退化。[分位间距与运输](visit/diameter.md)只需控制单调 Lipschitz 函数与指定方向的协方差，或横向向量范数的一次绝对矩。[斜轴上的双簇割](visit/diameter.md#斜轴上的双簇割)给出 XY 和双 Ising 的同一运输上界及其短程代价。[方块乘积例子](visit/cloud.md)说明分隔最大相关及协方差算子范数仍允许和指定方向无关的非集中。
* [普通开迹](visit/ordinary.md)、[混合矩](visit/mixed.md)、[混合反射](visit/macro.md)与[高阶标记](visit/mark.md)给出不经过弱观测的荷二路线。短距离双访的平方求和与重接代价仍需控制。[点态障碍](visit/bridge.md)记录两个不够用的强化版本。

## 对照

[回到 Ising](visit/ising.md)用独立两份二值自旋的重叠代替单位圆的单份振幅。二值情形的局部投影直接是 $u_i^2$，相隔两块的混合还可用接线关联的平方控制。XY 对应的单份投影是 $\mathbb E M^2\bar z_i^2$，可能比 $u_i^2$ 小。两份 XY 重叠的 FKG 格条件本身有[反例](../embedding/association/overlap.md)。

树上的[广播计算](visit/broadcast.md)、[静态向量障碍](visit/branch.md)与[边缘化](visit/transport.md)区分了强静态方差界和只要求加噪后可预测性小的条件。[区域递推](visit/region.md)保留分隔状态，是[分块通道](visit/channel.md)之外的另一个接口。
