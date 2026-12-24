# 在整张横向表上使用弱轴的二次输运

取[上一页](cross.md)的最近邻球面模型、$N\ge3$，$\beta$ 在任意正紧区间 $J$。这里同时处理任意 $1\le k\le N-2$ 根横轴，记在其张成空间上的投影为 $z_i$。保留相互正交的 $X,W$ 两轴，均与 $z$ 正交。$\nu=\nu_{\beta,0}$ 为零场沿 $X$ 的选向纯态，$y_*=\nu Y_0^2$ 为任一单位横轴的二阶矩。研究推导，待复核。

## 整盒

$Q$ 为边长 $L\ge4$ 的偶周期盒，$V=L^3$，$\mu_0$ 为零场周期律。对任意盒内自旋律 $\lambda$ 定义
$$
       e=L^{-1}+V^{-1}D(\lambda\Vert\mu_0),\qquad
       d=\left(V^{-1}\lambda\sum_i|z_i|^2-k y_*\right)_+ .
$$
有 $\lambda$ 与 $\nu|_Q$ 的一份耦合使
$$
 \boxed{\qquad
      \frac1V\sum_i\mathbb E|z_i-z'_i|^2
                   \le C(e^{1/46}+d)^{1/3}.
       \qquad}                                                       \tag{1}
$$
右边超过一时可直接调常数。零磁化点自动有 $d\le Ce^{1/46}$，由[单轴压强的应用](cross.md#压强和相对熵)对未读的每根轴取下界即可。正磁化点并未要求知道纵向磁化，只用这些轴的**总**平方均值。

## 附加二次势后的输运

先令 $k=N-2$，用每点指数 $H X_i-u|z_i|^2$ 加到原模型中，$H,u>0$，记可见表边缘为 $\rho_{H,u}$。对任意投影律 $\sigma$，有
$$
    W_2^2(\sigma,\rho_{H,u})\le
                C H^{-2/3}u^{-1/3} D(\sigma\Vert\rho_{H,u}) .          \tag{2}
$$
代价是未除体积的 $\sum_i|z_i-z'_i|^2$。结论的常数可取绝对，允许任意有限铁磁图。

给出在[二次输运证明](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)中要作的改动。给定 $z$ 后，$m_i=\langle X_i\rangle$，$M_{ij}=\langle X_i X_j-W_iW_j\rangle$，记 $D_0=mm^{\mathsf T}-M$。均取条件量。按[平面投影 (4)、(7)](../../../ising-to-o-n/work/center-kernel/projection.md)，$D_0\succeq0$，$0\le M_{ij}\le m_i m_j$，又有 $M_{ii}\ge m_i^4$。令 $a=H^{2/3}u^{1/3}$，有
$$
           H m_i+2u M_{ii}\ge a m_i^2.
$$
这是 $m_i^3\le H/u$ 与其余情形分开的直接估计。以 $y_i=\sqrt a\, z_i$ 为变量，再给边缘增加光滑对数权 $B(y)$，$\|\nabla_y^2 B\|_{\rm op}\le1/4$。在投影平方恒等式中多出的 Hessian 项是
$$
       -a\sum_{ij} M_{ij} w_i^{\mathsf T}
                     (\partial_{y_i}\partial_{y_j}B)w_j .
$$
这由[原输运文 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)相同的两次分部直接得到。分别用 $mm^{\mathsf T}$ 和 $D_0$ 作 Gram 矩阵，该项绝对值不超过 $\tfrac a2\sum_i m_i^2|w_i|^2$。故保留的质量足以得到
$$
             \operatorname{Var}_{\rho_B}F(y)
                        \le 2\rho_B |\nabla_y F|^2 .
$$
像稠密性的球面截断仅改变光滑正密度因子。于是沿用[倾斜积分和最优耦合测试](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#二一个沿倾斜曲线的估计)，即得 (2)。

$k<N-2$ 时，在指数 $H X_i-u|z_i|^2$ 下，直接用原图的全投影平方公式，把扰动限在所选的 $k$ 根轴上。上述质量下界只需用于这 $k$ 根轴，其余轴没有扰动也没有测试导数，故它们的非负质量直接舍去。这样 (2) 对这 $k$ 根轴的**无条件**边缘成立。

## 熵代价

记 $\mu_{H,u}$ 为新全图律。用 Hölder 把压低的 $k$ 根轴分开，在[单轴压强 (1)](axis.md#结论)中以 $ku$ 为单轴系数，另用有限盒每点压强误差 $O(L^{-1})$ 及 $|X_i|\le1$。于是
$$
   V^{-1}D(\lambda\Vert\mu_{H,u})
             \le C(e+H+u^{1+1/45}+ud).
$$
$u\le1$ 已足够，固定倍数超过一的部分可调常数。$\nu|_Q$ 相对于 $\mu_0$ 的相对熵至多 $CL^2$，因为给定外界的指数与周期指数只差边界键，且其 $d=0$。将两份律分别投影，任一相对熵都不增加。两次应用 (2) 及三角不等式，取 $u=e^{45/46}$、$H=e+ud$，就得到 (1)。投影耦合按条件核补回未读坐标。

## 两种真实比较

在以下各式中，可取一份全格平移不变的耦合，对任意 $k\le N-2$ 根预选横轴，同时处理整张表。记 $Y$ 为其中任一根。对实际齐次场 $0<h\le1$，$M=M_\beta(h)$，有
$$
 \boxed{\begin{aligned}
    \nu_{\beta,h},\ \nu_{\beta,0}\qquad&
     \mathbb E|z_0-z'_0|^2 \le C (h M)^{1/138},\\
    \nu_{\beta',0},\ \nu_{\beta,0}\qquad&
     \mathbb E|z_0-z'_0|^2 \le C |\beta'-\beta|^{1/115}.
 \end{aligned}}                                                    \tag{3}
$$

第一种的熵密度上极限至多 $h M$，由不同指数的 Gibbs 变分式，也可直接条件于盒外后比较。由[横向平方的估计 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)，$d\le C h^{1/36}M^{19/36}\le C(hM)^{1/46}$。第二种的熵密度上极限至多 $C|\beta'-\beta|^{6/5}$，因为[原图能量的温度界 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)给出零场压强一阶展开的该阶余项。由[横向定窗的温度界 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)，$d\le C |\beta'-\beta|^{1/30}$。代入 (1) 即得两种指数。取盒耦合、按原条件核补为全格，再按整个盒内平移平均取子列极限，边界比例趋零给平移不变性。

特别是任何两点距离、任何固定点数，逐点 Lipschitz 的横向读数均可直接比较。例如
$$
  \sup_b |\nu_{\beta',0}(Y_0 Y_b)-\nu_{\beta,0}(Y_0Y_b)|
                             \le C |\beta'-\beta|^{1/230}.
$$
(3) 是对[任意距离的投影读数 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/power.md#一可见投影的定量比较)的加强。所选 $k$ 维子空间固定，未得到对全部 $N-1$ 根横轴同时成立的这组指数。

## 第三张圆周图的横向读数

作为 (1) 的应用，仍在原 $N\ge3$ 模型上，取[两场的半径耦合 (2)](radius.md#一次输运)，$0<l<h\le1$，用 $r^0,r^1$ 表示 $XW$ 平面在两真实场下的半径，取逐点最大 $r^+$。按 $r^+,h$ 抽角度 $\theta$，记 $Z_i^+=r_i^+\sin\theta_i$。可在给定该读数的前提下补出一张 $\nu$ 的横向坐标表 $W_i'$，使
$$
    \limsup_{L\to\infty} V^{-1}\sum_i\mathbb E|Z_i^+-W_i'|^2
                                         \le C h^{1/(46\cdot138)}.   \tag{4}
$$
这里 $W'$ 只需有正确的边缘律，不要求给定两张半径表后保持原律。与 (3) 比较，第三张图的误差指数更小。

证明记 $\epsilon=h^{1/46}$。保留低场全图的平面外坐标，平面内换成半径 $r^0$ 和新角度 $\theta$，此试验律为 $\lambda$。给定各表后只比较角 Gibbs 指数。两律相对熵每点至多为
$$
           C\left(h+V^{-1}\sum_i\big((r_i^+)^2-(r_i^0)^2\big)\right).
$$
这里可直接用两张角图的压强差及高图能量差上界。角耦合的显式改变包含 $r_i^+-r_i^0$，需要避免开平方损失。具体地高图单点给定其余角后的角向量均值模至多 $C r_i^+$，故每个高图期望乘角差余弦时有同样的界。把每条边改动分成两端，每端的 $r_i^+-r_i^0$ 都可乘回一个 $r_i^+$。压强差本身由[角压强的导数 (4)](radius.md#第三张角图的能量)控制。按熵的凸性和链式法则平均，再和零场比较，$e$ 的上极限为 $O(\epsilon)$。

该试验律还有
$$
      \lambda W_i^2=\mathbb E\big[(r_i^0)^2
                       \langle\sin^2\theta_i\rangle_{+,h}\big]
                              \le \mu_l W_i^2 .
$$
确实 $\sin^2\theta_i=(1-\cos2\theta_i)/2$，二次谐波随全部角强度非降。故 $d$ 在只读 $W$ 时上极限为 $O(h^{1/36})$。将 (1) 用于这一个横轴，再用 $(r_i^+-r_i^0)^2\le (r_i^+)^2-(r_i^0)^2$，即得 (4)。同一论证可保留若干未改的平面外坐标，只要总读数不超过 $N-2$。

(4) 控制了第三张图的任意距离横向二点。仅代入[双倍电荷的块比较](two.md)，指数还小于[全分量的磁化场界](probe.md#结论)。
