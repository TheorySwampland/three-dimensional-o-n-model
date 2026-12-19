# 全空间双层增压与单层磁化

取三维最近邻铁磁 XY，自由态，零场单分量二点函数 $C$，点积 $G=2C$。记
$$
X_R=\sum_{|x|_\infty\le R}G(x),\quad
B_R^{(1)}=\sum_{|x|_\infty\le R} C(x)^2,\quad n=R^3.
$$
以下的平方和使用单分量。取与[有限窗扣除公式](subtraction.md)相同的半径列，要求
$$
X_s\le C_0 (s/R)^\eta X_R\qquad (1\le s\le R),\qquad \eta>3/4 .
\tag{1}
$$
只需[两尺度估计](../infrared/scale.md)中的二点上界和 (1)。不预设平方泡图界。

有限自由盒 $\Lambda$ 的两份自旋施加全盒竖直铁磁耦合 $\epsilon$。写
$$
P(\epsilon)=\lim_{\Lambda\uparrow\mathbb Z^3}
\frac1{|\Lambda|}\log\mathbb E
\exp\left(\epsilon\sum_{i\in\Lambda}s_i\cdot s'_i\right),\qquad
p(h)=\lim_{\Lambda\uparrow\mathbb Z^3}
\frac1{|\Lambda|}\log\mathbb E e^{h\sum_{i\in\Lambda} X_i}.
$$
这里 $X_i$ 为单点第一分量，带半径下标的 $X_R$ 始终表示上面的点积和。$M(h)$ 表示无限体积单层沿第一分量的齐次正场磁化。采用立方体穷竭。两种压强存在可由平铺小盒及增删键的边界代价得到。有限盒的磁化由 Ginibre 从下方趋于全空间值，内点可用其周围一小盒比较，故 $p(h)=\int_0^h M(s)\,ds$。

## 压强比较

**定理。** 固定任意 $q>0$，令 $\epsilon=q/X_R$。有只依赖 $q$ 和尺度常数的 $A$，使对任意满足 $\epsilon M(h)/h\le1/2$ 的 $h>0$，
$$
\boxed{
\sup_{u\ge0}\left(2p(u)-\frac{2u^2}{\epsilon}\right)-\frac A n
\ \le\ P(\epsilon)-\epsilon^2 B_R^{(1)}
\ \le\ 4\epsilon M(h)^2+\frac A n .}
\tag{2}
$$
下界对 Ising 也成立，只需把扣除项改为 $\epsilon^2 B_R^{(1)}/2$，$G=C$。上界的证明在 XY 上利用横向坐标。

若 (1) 对**所有充分大的半径**成立，则对任意一个固定 $q>0$，下列条件等价，
$$
\begin{aligned}
&\sup_R R^3\left(P(q/X_R)-\frac{q^2}{X_R^2} B_R^{(1)}\right)<\infty ,\\
&M\big((R^3X_R)^{-1/2}\big)\lesssim\sqrt{X_R/R^3}.
\end{aligned}                                                       \tag{3}
$$
其中第一条若对一个 $q$ 成立，便对一切固定 $q>0$ 成立，常数可依赖 $q$。从第一条到第二条只需在所选列上有 (1)。

## 下界的高斯测试

在有限盒上取 $L=\lfloor\delta R\rfloor$，$\delta>0$ 固定充分小。小半径用调整常数处理。定义
$$
w(x)=\prod_{k=1}^3 (1-|x_k|/L)_+,
\qquad H_{ij}=\epsilon C(i-j)w(i-j),\quad i,j\in\Lambda.
$$
$w$ 是立方体指示函数与自身反射的归一化卷积，故 $H\succeq0$ 由 Schur 乘积定理成立。(1) 给出 $\|H\|_{\rm op}\le1/2$。此外[四次卷积估计](subtraction.md#矩阵条件)给
$$
\operatorname{tr} H^4\le C_q |\Lambda|/n .
$$

在[指数内积测试](subtraction.md#指数内积的测试)式 (8) 中，真实向量为 $\sqrt\epsilon\,s$，测试为各分量独立、空间协方差 $H$、均值 $a=(u/\sqrt\epsilon)e_1$ 的高斯场。分子开方后为
$$
\mathbb E\exp\left(u\sum_i X_i+\frac\epsilon2\sum_{ij}H_{ij}s_i\cdot s_j\right).
$$
用 $u$ 场下的 Jensen 及 Ginibre，保留的二次项均值至少为 $N\epsilon\sum H_{ij} C^\Lambda_{ij}/2$，其中 $N=2$，$C^\Lambda$ 为有限盒零场单分量协方差。分母精确为
$$
\det(I-H^2)^{-N/2}\exp\left(\frac{u^2}{\epsilon}
\mathbf1^{\mathsf T}(I-H)^{-1}\mathbf1\right).
$$
取对数，用算子范数及四次迹上界，得分母的对数至多
$$
\tfrac N2 \operatorname{tr} H^2+2|\Lambda|u^2/\epsilon+C_q|\Lambda|/n .
$$
在固定 $R$ 后令 $\Lambda$ 趋于全格。位移平均下 $C^\Lambda$ 收敛到 $C$，由有限范围和内点的自由盒下界即得。于是二次项净贡献为
$$
\frac{N\epsilon^2}2
\sum_{|x|_\infty\le R} C(x)^2\big(1-(1-w(x))^2\big).
$$
对半径 $s$ 的二进壳，$C^2$ 之和至多 $C_* X_s^2/s^3$，且 $1-w(x)\le C_\delta s/R$。由 (1) 与 $\eta>1/2$，求和给 $\epsilon^2\sum_{|x|\le R} C(x)^2(1-w(x))^2=O_q(1/n)$，此处距离仍用最大范数。代回得 (2) 左侧。对 Ising 取 $N=1$，同一证明用 Griffiths 代替 Ginibre。

## 横向开路的整段估计

以下只用 XY，$Y_i$ 为第二分量。在两个有限盒副本上都加齐次正场 $h$，竖边耦合为 $t\in[0,\epsilon]$。以 $T$ 表示此图的横向二点函数。另允许每点有一个 $p_i\in[0,1]$，将各耦合 $J_{ij}$、场 $h_i$ 改成 $p_i p_j J_{ij}$、$p_i h_i$，初始时所有 $p_i=1$。这里两层的点指标分开。

[横向逐步削弱](../lee/transverse.md#有限图证明)的公式 (4) 展开 $T_p(a,b)$，得到一条从 $a$ 到 $b$ 的有向游走，每次出发都削弱该点，重复访问允许。单步式对任意有限的 $h>0$ 有效，那里对 $h$ 的截断只用于统一常数。对给定 $p$，只取从当前点 $x$ 到同层点 $y$ 且途中不跨竖边的项，将其权重和记作 $S_p(x,y)$。有
$$
S_p(x,y)\le T^{\rm single}_{p}(x,y)\le C(x-y),\qquad
\sum_y p_y S_p(x,y)\le M(h)/h=:\chi .
\tag{4}
$$
确实，每条完整水平段的配分比为 $Z_{p'}/Z_p$，其中 $p'\le p$。将所有竖边耦合从零添到 $t$ 时，该比值因 Ginibre 逐步减小，因此可将这一段控制在仅有单层时。第二个逐项界先用正场横向比较去掉外场，再由零场耦合单调性去掉 $p$。行和界用缩弱单层的 Ward 关系 $h\sum_y p_y T^{\rm single}_{p}(x,y)=m^{\rm single}_{p}(x)$，再用磁化随边和非负场递增。

每段若在 $y$ 继续经竖边到 $y'$，该段相对于吸收于 $y$ 的权重多出因子 $t p_y p_{y'}$，随后从这一段结束时的进一步削弱环境继续。此处 $p$ 是该段**开始时**的值。为核对此式，水平段每次从 $y$ 提前出发都带有一次目标坐标的削弱因子，最后停在 $y$ 时的积分对应将竖边作为最后一步。因此下一次使用的竖边始端权恰是原 $p_y$ 乘所有提前出发的因子，末端 $p_{y'}$ 在此段中未改变。也可由逐步削弱公式中 $u^{\mathbf1_{i=j}/2}$ 直接核对。于是每段加下一竖边的总行和至多 $t\chi\le1/2$，不论先前路径如何。

对整个双层场的磁化，仍用 Ward 从出发点求所有终点的横向二点和并乘 $h$。在有 $m$ 条竖边的项中，最后一段的目标若在早先已被削弱，端点权含此前积累的 $p_y$，因此末段之和至多 $M(h)$。由 (4) 反向逐段求和，
$$
m_{\rm pair}(x)\le\sum_{m\ge0}(t\chi)^m M(h)\le2M(h).
\tag{5}
$$

## 闭圈与长段

需估计 $|\Lambda|^{-1}\sum_i T(i,i')$，其中 $i'$ 是另一层中对应的点。每条开路的竖边数为奇数 $2k-1$，有 $2k$ 段水平路，允许零长度。以距离指该段两端的最大范数位移，不限制中间绕行。

先控制有距离大于 $R$ 的段的开路。可将其中任何一个指定段当成最后一段，只付出至多 $2k$ 的选择数。这里的平均必须对整个盒的起点求和。具体给开路补上有方向的末竖边 $i'\to i$，并把开路权乘 $t$。对固定带根闭合游走，所得权重正好是
$$
\prod_{e\ {\rm 按步计重}}\frac{J_e}{2}\ \int \frac{Z_p(h)}{Z_{\bf1}(h)}
             \prod_x d\lambda_{k_x}(p_x^2),\qquad
d\lambda_l(u)=\frac{(1-u)^{l-1}}{(l-1)!}\mathbf1_{[0,1]}(u)\,du\quad(l\ge1),
\tag{6}
$$
$\lambda_0$ 为点质量 $\delta_1$，$k_x$ 是闭路从该点出发的次数。此式由[带标记游走公式](../lee/screen.md#任意源的不等式)直接补末边得到，原开路最后一次目标访问正成为闭路的一次出发。故权重与选择哪条竖边为末边无关。将第 $l$ 个水平段之后的竖边改成末边是固定数目的循环移位，必要时交换两层以保持根在第一层。该操作为双射，对周期性重复的游走也可用相反移位复原。去掉补边和 $t$，即得上述长段估计的重根步骤。$t=0$ 时跨层量为零。

最后一段若长，由 (4) 及二点函数逐坐标单调性，权重不超过 $C_* X_R/n$。其余 $2k-1$ 段各用行和界。因此这部分对每点平均的贡献不超过
$$
\frac{C_*X_R}{n}\sum_{k\ge1} 2k (t\chi)^{2k-1}\lesssim X_R/n .             \tag{7}
$$

若全部段都短，写 $C_R(x)=C(x)\mathbf1_{|x|_\infty\le R}$。$k=1$ 时由逐段的点态界，贡献至多 $t B_R^{(1)}$。$k\ge2$ 时末四段及其间三条竖边给出至多
$$
t^3\|C_R*C_R*C_R*C_R\|_\infty\le C t^3 X_R^4/n
$$
的核上界，理由与有限窗四次卷积相同。此前 $2k-4$ 段再用行和界，几何求和得到 $O_q(X_R/n)$。整个推导没有要求已削弱图的横向核随边单调。

## 合并与尺度判据

竖边点积均值随非负外场增加，由 Ginibre 得到。正场下将它写成两点磁化的乘积、纵向中心化协方差及横向核之和。由[正场响应](../lee/response.md)，纵向项不超过横向。故对原本无场的有限盒双层增压，按体积除后的 $t$ 导数有上界
$$
4 M(h)^2+2 t B_R^{(1)}+C_q X_R/n .
$$
从 $0$ 积分到 $\epsilon$，再取热力学极限即证 (2)。

最后 $M(s)/s$ 递减，由有限体积单源 Lee–Yang 公式或横向 Ward 关系得到；因而 $p(s)\ge s M(s)/2$。在 (2) 下界取 $u=(nX_R)^{-1/2}$ 即从 (3) 第一条推出第二条。反过来，假定全尺度的磁化上界。取 $r=\lfloor\delta R\rfloor$、$h=(r^3 X_r)^{-1/2}$，则 $M(h)/h\lesssim X_r$。由 (1) 可选足够小且固定的 $\delta$ 满足 $\epsilon M(h)/h\le1/2$。此时 $\epsilon M(h)^2\lesssim_q 1/n$，由 (2) 上界得证。

若 (3) 第二条成立，正场单点比较可直接给出宏观四阶亏损下界。对固定放大倍数的场，可像上一段一样缩小半径，用全尺度上界及 $X_R/X_r\lesssim(R/r)^2$，使磁化的上界随放大倍数次线性增长。更明确地，对半径 $R$ 的整盒归一化均匀探针，物理场为 $t/\sqrt{\operatorname{Var}(\sum_{D_R}X_i)}\asymp t/\sqrt{nX_R}$。取 $r=\lfloor c_0 t^{-2/3} R\rfloor$，$t\ge1$ 固定且 $c_0$ 足够小，即保证该物理场不超过 $(r^3 X_r)^{-1/2}$。由 (1) 得到归一化磁化均值至多 $C t^{1-\eta/3}$。选充分大的固定 $t$，套[单方向亏损检验](../lee/response.md#直接下界)即可。尚未证明在三维临界上 (3) 的任一侧成立。
