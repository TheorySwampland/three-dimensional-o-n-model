# 广义高斯极限的同号碰撞与带荷开迹的二访

三维最近邻零场铁磁 XY，取 $\beta=\beta_\chi$ 的自由盒热力学极限。距离为最大范数，记
$$
 \begin{gathered}
 z_x=e^{\mathrm i\theta_x},\quad
 G(u)=\langle z_u\bar z_0\rangle,\quad K(u)=\langle z_u^2\bar z_0^2\rangle,
 \quad H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\quad k(r)=K(re_1),\\
 Q_r=[-r,r]^3\cap\mathbb Z^3,\qquad X_r=\sum_{Q_r}G,\qquad a_r=X_r/r^3 .
 \end{gathered}
$$
给定 $0<\delta<D<\infty$，定义
$$
 A_r=\{u\in\mathbb Z^3:\delta r\le |u|\le Dr\},\qquad
 L_r=\frac1{r^6 a_r^2}\sum_{u,v\in A_r} H_{uv}(0).
$$
$L_r$ 衡量两个同号磁腿向荷二的融合，下文的 $\delta,D$ 固定，$A_r$ 不要求两条腿彼此分离。

## 结论

取任意 $R=2^j\to\infty$ 的序列和正数 $b_R$。假设每个固定 $0<c<C<\infty$ 下
$$
 G(u)\asymp_{c,C} a_R\quad (cR\le |u|\le CR),\qquad
 k(\lfloor cR\rfloor)\le C_c b_R^2,\qquad
 L_R\ge c_* b_R/a_R                                                 \tag{1}
$$
对全列成立，其中 $c_*>0$ 固定。若沿此列磁场
$$
 Z_R(f)=\frac1{R^3\sqrt{a_R}}\sum_p f(p/R)z_p
$$
收敛到中心圆对称复高斯场，则
$$
 \boxed{\qquad
 \sup_{m\ge0}\ \limsup_{j\to\infty}\ \frac{L_{2^{-m}R}}{b_R/a_R}<\infty .
 \qquad}                                                           \tag{2}
$$
这里 $m$ 为整数。只需二、四点测试矩的收敛与 Wick 分解，允许普通协方差为任意广义自由场的协方差。事实上，若沿此列每个收敛子列都高斯，(2) 仍成立。小半径 $r=2^{-m}R$ 无须满足 (1)，先固定 $m$ 再取大尺度极限。

证明分两步。第一，反射把两个同号磁腿的碰撞变成高斯二粒子空间中的光滑问题，交换三角式迫使某处的连续对角严格正。第二，利用从 $x$ 到 $y$、背景荷 $x-y$ 的开迹。在 $y$ 附近对二访求和，用刚得到的对角正性控制小半径上的 $L_r$。这里完全不需要假设格点的同点值等于连续对角的极限。

## 两条格点比较

下标为点对时写 $G_{uv}=G(u-v)$，$K_{uv}=K(u-v)$。由[开迹交换 (3)](dipole.md)，
$$
 H_{uv}(x)G_{xp}\le H_{up}(x)G_{xv}+H_{pv}(x)G_{xu}.                \tag{3}
$$
确实两份源为 $2x-u-v,x-p$，差方向从 $x$ 出发只能到 $u$ 或 $v$，同点也保留标签。因此 $H_{uv}(x)/(G_{xu}G_{xv})$ 本身满足三角不等式。此处关键是无需开平方。

固定 $x,y$ 和有限集 $A$，设
$$
 U_z=H_{yz}(x),\qquad W_z=H_{xz}(y),\qquad
 F_{zw}=\langle z_x\bar z_y z_z\bar z_w\rangle .
$$
则
$$
 \boxed{\qquad
 \left(\sum_{z\in A}U_z W_z\right)^2
 \le 4 K_{xy} \sum_{z,w\in A} U_z F_{zw} W_w .
 \qquad}                                                           \tag{4}
$$
证明先在有限自由盒中进行。在[带荷开迹 (1)](../switch/background.md)取背景 $x-y$，其有向核 $D_{ij}=F_{ij}/G_{xy}$ 满足
$$
 D_{xy}=K_{xy}/G_{xy},\qquad D_{xz}=U_z/G_{xy},\qquad D_{zy}=W_z/G_{xy}.
$$
开迹测度的总质量为 $D_{xy}$，访问 $z$ 的质量为 $D_{xz}D_{zy}$，同时访问 $z,w$ 的质量至多 $2(D_{xz}D_{zw}D_{wy}+D_{xw}D_{wz}D_{zy})$。对访问 $A$ 的不同点数用 Cauchy–Schwarz，代入并消去分母即得 (4)。这两式都先固定全部位置与集合再过自由极限。

把 (3) 的中心取为 $y$，中间点取为 $x$，对两条腿在 $y+A_r$ 求和。由 $X_{\lceil Dr\rceil}\le C_D X_r$ 得
$$
 \sum_{z\in y+A_r} H_{xz}(y)\ge c r^3 G_{xy} a_r L_r .               \tag{5}
$$
这里与以下固定倍率比较用[自由态位置与两尺度估计](../infrared/scale.md)。

## 混合三点的非零极限

取 $x=0$，写 $p_R(u)=\lfloor Ru\rfloor$，并取
$$
 g_R(u)=G(p_R(u))/a_R,\qquad
 h_R(u,v)=H_{p_R(u),p_R(v)}(0)/(a_R b_R),\qquad
 \Omega=\mathbb R^3\setminus\{0\}.
$$
由 (1) 和[逐腿反射 (1)](pointmirror.md)，$h_R$ 在 $\Omega^2$ 上局部一致有界。最后一条下界迫使任意局部弱星子列极限 $h$ 在 $\Omega^2$ 上非零，格胞与固定环带边界的误差趋零。下文固定这样一个子列。

按[欧氏场与重构](../os/field.md)，磁场矩收敛，极限协方差在分离点有实解析密度 $g(u-v)$。这里用到临界磁场输入，未对荷二场假设紧性。由 $G$ 在每个正交象限逐坐标单调，$g_R$ 局部 $L^1$ 收敛到 $g$。一种直接验证是，$g_R$ 在远离原点的盒内沿每个坐标的平移差有一致的一阶 $L^1$ 界，按格胞数望远镜即可，故有局部 $L^1$ 紧性。用两个分离小盒的磁二点测试识别每个极限，格点差与两格胞坐标差产生的至多一格误差同样消失。特别地 $g$ 在 $\Omega$ 上处处正。

## 反射给出连续对角与局部强收敛

在 $\Omega$ 内任取小开方盒 $E$，闭包与原点被一坐标平面严格分隔。以 $\vartheta$ 记此反射，$\vartheta_R$ 取其最近格点面版本。对 $s=(u,v)\in E^2$，在反射内积中取向量
$$
 \xi_R(s)=a_R^{-1}z_{p_R(u)}z_{p_R(v)},\qquad
 \zeta_R=b_R^{-1}z_{\vartheta_R 0}^2 .
$$
有 $\|\zeta_R\|\le C_E$ 且 $h_R(s)=\langle\xi_R(s),\zeta_R\rangle_{\rm ref}$。下证在 $E^2\times E^2$ 上有 $L^1$ 收敛
$$
 \begin{aligned}
 J_R(s,t)&=\langle\xi_R(s),\xi_R(t)\rangle_{\rm ref}
       \ \longrightarrow\ J(s,t),\\
 J((u,v),(u',v'))&=g(u-\vartheta u')g(v-\vartheta v')
                        +g(u-\vartheta v')g(v-\vartheta u').
 \end{aligned}                                                      \tag{6}
$$
格点 Wick 上界为同一右式以相应格点二点替代。它一致有界并在 $L^1$ 收敛，因为两组的距离有正下界，且前述二点收敛与格胞误差估计可逐对使用。格点上界减去 $J_R$ 逐项非负，积分趋零。确实，可用支撑略大且仍与镜像分离的非负光滑窗覆盖 $E$，亏损的加权积分由磁场矩收敛及高斯 Wick 分解趋零。格点反射面移动在光滑窗上只引入 $O(1/R)$ 的一致误差，使用有界的反射四点核即可。这就证明 (6)。即使 $u,v$ 趋于同一点，两个同号标签之间也没有 Wick 收缩。

极限核 $J$ 正半定且光滑。取 Gram 向量 $\xi(s)$，其内积核为 $J$。这些向量在 $E^2$ 内是二次连续可微的。例如先用连续核得到范数连续，再以混合差商的内积等于核在两组变量上的相应混合差商，得到一次、二次差商在范数下的 Cauchy 性及极限的连续性。对有界测试 $f$ 用反射 Cauchy–Schwarz 和 (6)，得
$$
 \left|\int_{E^2} f h\right|\le C_E\left\|\int_{E^2} f(s)\xi(s)\,ds\right\|.
$$
因此 $h$ 在 $E^2$ 上有 $C^2$ 版本，等于 $\xi(s)$ 与一个固定向量的内积。这些版本在重叠处相同，均对称且非负。

还需要比弱星更强的结论，
$$
 \|h_R-h\|_{L^1(E^2)}\longrightarrow0 .                              \tag{7}
$$
将 $E^2$ 等分成有限个小格，以 $\Pi$ 表示逐格平均。对 $|f|\le1$，由反射 Cauchy–Schwarz，
$$
 \left|\int f(h_R-\Pi h_R)\right|^2
 \le C_E^2 \|(1-\Pi_s)(1-\Pi_t)J_R\|_1 .
$$
这里把两个平均算子分别移到 Gram 核的对应变量。先送 $R$ 至无穷，(6) 允许用 $J$ 替代 $J_R$，而固定分格的 $\Pi h_R$ 已收敛到 $\Pi h$。再让格径趋零，连续核的右边趋零。对 $f$ 取上确界即得 (7)。这样能够处理随尺度变化的格点子集。

## 三角式排除处处为零的对角

将 (3) 对三个独立的变量积分取极限。每项的两个因子分别依赖互不相交的变量组，故由弱星收敛和局部有界性可以传递。于是
$$
 d(u,v)=\frac{h(u,v)}{g(u)g(v)}
 \quad\text{满足}\quad d(u,v)\le d(u,p)+d(p,v)
                                                                    \tag{8}
$$
在 $\Omega^3$ 几乎处处成立，并在每个上述 $E^3$ 内按连续版本处处成立。

若 $h(u,u)=0$ 在 $\Omega$ 处处成立，则 $d(u,v)$ 对 $v$ 在 $v=u$ 处取最小值零，一阶导数消失。由 $C^2$ 性，在每个稍小方盒内 $d(u,v)\le C|u-v|^2$。沿线段等分为 $n$ 段使用 (8)，右边至多 $C|u-v|^2/n$，故盒内 $d=0$。任意两点可由有限串此类相互重叠的开盒连接，因为 $\Omega$ 连通。在各相邻交集中对中间点积分并用 Fubini，可将几乎处处的 (8) 沿这串盒迭代。用可数基覆盖得 $h=0$ 几乎处处，与 (1) 矛盾。

因此在某一小方盒 $E_0$ 的闭包上有
$$
 h(u,v)\ge 2c_1>0 \qquad(u,v\in\overline E_0).                      \tag{9}
$$
方盒及常数此时允许依赖所取极限。这里并未用到 $h_R(u,u)$ 的收敛。

## 在正对角附近求和

取 $E_0$ 内同心半边长的小盒 $E_1$。取固定整数 $m_0$ 足够大。对每个固定 $m\ge m_0$，写 $r=2^{-m}R$，令 $y/R\in E_1$，$z,w\in A=y+A_r$，故各点除以 $R$ 后都在 $E_0$ 内。由 (1)、[逐腿反射 (1)](pointmirror.md)及复 Wick 上界，有
$$
 \begin{gathered}
 K_{0y}\le C b_R^2,\qquad G_{0y}\asymp a_R,\qquad
 U_z\le C a_R b_R,\qquad W_z\le C_m a_R b_R,\\
 F_{zw}\le G_{0y}G_{zw}+G_{0w}G_{zy},\qquad
 \sup_{w\in A}\sum_{z\in A} F_{zw}\le C a_R X_r .
 \end{gathered}                                                       \tag{10}
$$
$U,W,F$ 如 (4)，取 $x=0$。只有 $W_z$ 的上界用了 $|z-y|\ge\delta 2^{-m}R$，故允许依赖固定的 $m$。其余常数与 $m$ 一致。

记 $T$ 为 $\sum_{z\in A}W_z$ 对上述所有 $y$ 的均值，$J$ 为 $\sum_{z\in A}U_z W_z$ 的相同均值。对 (4) 作平均，左边用 Jensen，右边先对 $z$ 求和，由 (10) 得
$$
 J^2\le C a_R^2 b_R^3 X_r T .                                      \tag{11}
$$
另一方面，在 $U_z\ge c_1 a_R b_R$ 的点对保留下界，由 (7)、(9)，其余点对至多为 $o(R^6)$ 个。用 (10) 中的 $W_z$ 上界处理余项，得
$$
 J\ge c_1 a_R b_R\big(T-o_m(r^3 a_R b_R)\big).
$$
这里 $o_m$ 表示对固定的 $m$ 先让 $R$ 增大。把两式合并，若 $T$ 不超过误差的两倍则保留误差，否则约去一次 $T$，得到
$$
 T\le C X_r b_R+o_m(r^3 a_R b_R).
$$
由 (5)，$T\ge c X_r a_R L_r$。又 $r^3a_R/X_r=a_R/a_r\le C$，这是[滑动红外比较](../infrared/scale.md)的推论。故
$$
 \limsup_{R\to\infty} L_r/(b_R/a_R)\le C .                           \tag{12}
$$
右端的常数与 $m\ge m_0$ 无关。有限个较小的 $m$ 直接用 (1) 与逐腿反射得到有界性。

## 沿原列的常数

说明如何去掉选取 $h$ 时所用的子列。若 (2) 失败，可选整数 $m_n\to\infty$，对每个 $n$ 选一条子列使 $L_{2^{-m_n}R}/(b_R/a_R)\ge n$。在每条子列上先取得高斯磁极限和三点极限 $h^{(n)}$，记协方差密度为 $g^{(n)}$。再沿 $n$ 抽取子列，二、四点测试和三点的局部弱星极限都是原列上的聚点，这是对可数稠密测试作对角选取的直接结果。紧性来自[磁场输入](../os/field.md)和 (1) 的局部界。故最后的极限仍满足上文的结论，特别有 (9)。

这里 $h^{(n)}$ 在分隔小盒 $E$ 的任意较小闭方盒的平方上一致收敛到最后的极限。事实上 $g^{(n)}$ 保持各象限逐坐标单调，极限在分离处连续，因而在远离原点的紧集上一致收敛。也可利用协方差的旋转不变性，按离原点的半径分割，由壳平均夹出端值。于是 (6) 的极限核 $J^{(n)}$ 在这些闭方盒上一致收敛。反射给出的向量表示中固定向量的范数上界 $C_E$ 由 (1) 对所有 $n$ 一致。用
$$
 |h^{(n)}(s)-h^{(n)}(t)|^2\le C_E^2
 \big(J^{(n)}(s,s)+J^{(n)}(t,t)-2J^{(n)}(s,t)\big)
$$
即有等度连续性，再用弱星极限识别。故 (9) 可以沿所有充分大的 $n$ 使用同一个 $E_0$ 与减半后的正常数。对每个这样的 $n$ 分别固定 $m_n$，沿其子列应用 (12)，得到与 $n$ 无关的上界，矛盾。证明了 (2)。

## 由相遇量检验前提

按[近腿估计](nearleg.md)，设
$$
 \begin{gathered}
 w_j=2^{3j}k(2^j),\qquad V_j=\max_{0\le i\le j} 2^{-\eta(j-i)}\sqrt{w_i},
 \qquad 0<\eta<1/2,\\
 M_l=\frac{\sum_{u\in Q_l}z_u}{\langle|\sum_{u\in Q_l}z_u|^2\rangle^{1/2}},\qquad
 P_l=\sum_{x\in Q_l}\langle z_x^2\bar M_l^2\rangle^2 .
 \end{gathered}
$$
若 $R=2^j$ 满足
$$
 X_l/X_R\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 V_j\le C_0\sqrt{P_{32R}}                                           \tag{13}
$$
其中 $C_0,\rho>0$ 固定，则取 $b_R=(P_{32R}/R^3)^{1/2}$，可用同一对 $\delta,D$ 得 (1)。

第一条比较见[单尺度下界 (3)](localcost.md)中普通二点的证明。第二条由 $V_j$ 的定义及轴向单调性直接得到。对第三条，$Q_{32R}$ 中至少有一点使 $\langle z_x^2\bar M_{32R}^2\rangle\ge c b_R$。用磁窗分母平方 $\asymp R^6 a_R$，将此点平移到原点，再由非负性扩大窗口，得
$$
 \sum_{u,v\in Q_{64R}}H_{uv}(0)\ge c R^6 a_R b_R.
$$
按两条腿到原点的距离分二进壳，把零距并入首壳。近壳、远壳半径分别记为 $s\le d$。由[近腿估计 (1)](nearleg.md)及 $V_{\lfloor\log_2 s\rfloor}\le C(R/s)^\eta V_j$ 于 $s\le64R$，这一对壳的贡献除以 $R^6 a_R b_R$ 后至多
$$
 C\frac{X_d}{X_R}\left(\frac{s}{R}\right)^{3/2-\eta}.
$$
先用 (13) 对 $d$ 求和，故所有 $s<\delta R$ 的贡献至多 $C\delta^{3/2-\eta}$。取足够小的固定 $\delta$ 及 $D=64$ 即得 (1)。同样的转换适用于任何满足 (13) 的小半径，常数一致。

例如，若对所有大半径有 $G(u)\asymp |u|^{-s}$、$K(u)\asymp |u|^{-3}$，其中 $1\le s<3/2$，则存在非高斯重构子列。反设每个磁子列极限都高斯，则等权窗四阶亏损趋零。这里用光滑窗逼近盒指示，误差由可积的二点上界和磁四阶 Wick 上界控制。由[单尺度下界 (2)](localcost.md)有 $P_{32R}\ge c$，又 $V_j\le C$，故对所有大二进半径有 (13)。此时 $L_r\gtrsim r^{s-3/2}$ 且 $b_R/a_R\lesssim R^{s-3/2}$，与 (2) 矛盾。磁场的紧性和重构用[欧氏场与重构](../os/field.md)，四点判别用[高斯判据](../os/gaussian.md)。

(2) 的证明没有假设幂律。它给出了小尺度融合相对于大尺度的必要上界。若普通二点与荷二二点的平方根在所有有关尺度保持可比，该比值本身不再产生矛盾。本文未排除这种情况，也未证明固定端刚度上界。

