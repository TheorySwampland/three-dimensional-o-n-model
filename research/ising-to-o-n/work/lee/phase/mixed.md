# 独立转角的同号二次扰动

[两窗独立性](pair.md)使用实部、虚部各自反号的对称。若每个二次扰动采用自己的角度，该对称可能消失。为处理这种情形，把正荷和负荷的权分别作为独立复参数，先在全部权均为正实数的区域运用[易轴传播](../easy.md)。中间的倾斜通常是复值权，所需的符号来自匹配多项式。

## 结论

取[两窗定理](pair.md#结论)的常数窗条件，仍记 $b=\|G\|_{\rm HS}$，$f_i=(\sum_{jk}G_{jk})^{-1/2}\asymp (nb)^{-1/2}$，假定 $M=\sum f_i z_i$ 趋于标准复圆高斯。取固定有限个复对称矩阵 $R_j$，各满足 $\max_i\sum_l |(R_j)_{il}|\le C/b$，以及固定有限个磁窗 $M_a=\sum_i a_i z_i$，各满足 $|a_i|\le C f_i$。写 $Q_j=z^{\mathsf T}R_j z$。

**定理。** 在任一共同子列极限中，用
$$
 \exp\left\{\sum_j\operatorname{Re}(u_j Q_j)\right\},
 \qquad u_j\in\mathbb C ,
$$
作归一化倾斜。存在固定的原点邻域，使得其中任意 $u$ 下，全部磁窗的实部与虚部构成一个联合中心高斯向量。不同 $u_j$ 可以取不同的辐角。一般情形不要求两组向量独立。

更精确地，对 $m\ge3$ 及 $k\ge0$，
$$
 \lim \kappa(L_1,\ldots,L_m,P_1,\ldots,P_k)=0,                         \tag{1}
$$
这里 $L_i$ 可各自任选一个磁窗或其共轭，$P_i$ 可各自任选一个 $Q_j$ 或其共轭，允许重复。

## 非负荷系数的形式倾斜

只需处理非负实矩阵和非负实磁窗。一般情形可按实部虚部及正负部分解，取包含所有这些读数的共同极限。固定逐项非负实对称矩阵 $R,S$，行和分别为 $O(1/b)$。在有限图上令
$$
 P=z^{\mathsf T} R z+\bar z^{\mathsf T} S\bar z,\qquad
 \langle H\rangle_t=\frac{\mathbb E H e^{tP}}{\mathbb E e^{tP}},\qquad t\ge0 .
$$
荷单项式的期望非负，分母实且至少为一。累积量由磁源的对数母函数在原点的导数定义。取两个非负实窗 $a,c$，在所有窗内点满足
$$
 c_* f_i\le a_i,c_i\le C_* f_i,\qquad
 F=\sum_i(a_i z_i+c_i\bar z_i),\qquad D(t)=-\kappa_t(F,F,F,F).
$$
我们将证对某个统一 $t_0>0$ 和 $C'<\infty$，
$$
 0\le D(t)\le e^{C't}D(0),\qquad 0\le t\le t_0.                       \tag{2}
$$

## 两种单荷探针

取 $Z$ 为 $z_i$、$z_i+z_j$，或其中任一个的共轭，令
$$
 V=\langle F^2\rangle_t,\quad
 p_Z=\langle F Z\rangle_t,\quad
 q_Z=\langle Z^2\rangle_t,\quad
 d_Z=-\kappa_t(F,F,F,Z).
$$
所有奇次磁矩由整体反号消失。如[实对称表示](../easy.md#两源的实对称表示)所用，有限匹配截断中
$$
 \langle e^{\mathrm i x F+\mathrm i y Z}\rangle_t
 \quad\text{对应于}\quad
 \frac{\det(H+xI+yL)}{\det H},
 \qquad H=H^{\mathsf T}\text{ 可逆},\quad L=L^{\mathsf T}\succeq0.
$$
这里正、负克隆允许不同的权。同号边的两组权分别由 $t R,t S$ 给出，均非负。正、负单体的 $x$ 系数分别正比于 $a_i,c_i$，并不要求相等。先把所有单体的 $x$ 系数取严格正，最后令窗外的系数趋零。固定实 $y$ 时，$\operatorname{Im}x<0$ 使两种单体的实部均严格正。匹配多项式的右半平面稳定性及总单体数为偶数给出实系数与全实根，最高次仍是全部线性单体的乘积。按原证明齐次化并用 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，$y$ 的各系数非负使 $L\succeq0$。此步未使用复权下的概率正性。

置 $A=H^{-1}$。对截断的对数母函数求偏导仍给
$$
 V=\operatorname{tr}A^2,\quad D=6\operatorname{tr}A^4,\quad
 p_Z=\operatorname{tr}(LA^2),\quad d_Z=6\operatorname{tr}(LA^4),\quad
 q_Z=\operatorname{tr}(LALA).
$$
故上述各数非负。同时有
$$
 |\kappa_t(F,F,F,F,Z,Z)|
 \le (8\sqrt{q_Z V}+12p_Z)d_Z,\quad
 |\kappa_t(F^{[2r]})|\le(2r-1)!(D/6)^{r/2}\quad(r\ge2).              \tag{3}
$$
这里 $F^{[2r]}$ 表示 $2r$ 个单独的 $F$ 腿。第一式完全由[两探针的迹估计](../easy.md#两源的实对称表示)式 (3)、(3a) 给出，第二式用 $\operatorname{tr}A^{2r}\le(\operatorname{tr}A^4)^{r/2}$。在固定图去掉截断及辅助正系数，绝对收敛与分母正性使不等式传递。

## 两种权的共同上界

令 $W=R+S$，$K=G^{1/2}W G^{1/2}$，$H_0=G/b$。对充分小 $t\ge0$，有
$$
 V\le C',\qquad p_Z\le C'\sqrt{b/n},\qquad
 q_Z\le C't b/n .                                                     \tag{4}
$$
确实，对这三个未归一化分子，逐项按荷单项式展开，$P$ 可由 $z^{\mathsf T}Wz+\bar z^{\mathsf T}W\bar z$ 放大。$F$ 在相应分子中也可换成 $C_*\sum_i f_i(z_i+\bar z_i)$。由[复 Wick 比较](../../loop/overlap.md#极点以内)再代入协方差为 $G$ 的复圆高斯。形式倾斜本身的分母只需下界一。高斯上界的归一化因子为 $\det(I-4t^2 K^2)^{-1/2}$，因 $\operatorname{tr} K^2\le\|W\|_{\rm op}^2 b^2=O(1)$ 而一致有界。

写 $g=G^{1/2}e_i$ 或 $G^{1/2}(e_i+e_j)$，$p=G^{1/2}f$。有 $\|p\|=1$，$|p^{\mathsf T}g|\le C\sqrt{b/n}$，且
$$
 K=H_0^{1/2}(bW)H_0^{1/2},\qquad
 g^{\mathsf T}H_0g\le C b/n,\quad
 \|Kg\|\le C\sqrt{b/n},\quad |g^{\mathsf T}K g|\le C b/n .
$$
这些界来自 $G$ 的行平方和及 $\|H_0\|\le1$。两个同号探针的高斯读数为 $2t g^{\mathsf T}K(I-4t^2 K^2)^{-1}g$，将 $K$ 首项和 $4t^2K^3(I-4t^2 K^2)^{-1}$ 分开即得 (4) 最后一项。其余两项只需读 $p^{\mathsf T}(I-2tK)^{-1}p$ 和 $p^{\mathsf T}(I-2tK)^{-1}g$ 的固定倍数。这里只对探针使用同一荷号，没有把 $\langle z_i\bar z_j\rangle_t$ 估成 $O(b/n)$。

## 传播与联合高斯

分别对 $Z_i=z_i$ 和 $Z_i=\bar z_i$ 使用
$$
 \kappa_t(F,F,F,F,Z_iZ_j)
 =\kappa_t(F,F,F,F,Z_i,Z_j)
     -4(p_{Z_i}d_{Z_j}+p_{Z_j}d_{Z_i}) .
$$
这是把带磁源的 $\langle Z_i Z_j\rangle$ 分为二次累积量和两均值之积后求四次导数。对六腿项在 $Z_i+Z_j,Z_i,Z_j$ 上用 (3) 极化，$d_Z,p_Z$ 均线性，故
$$
 |\kappa_t(F,F,F,F,Z_iZ_j)|
 \le C\sqrt{b/n}\,(d_{Z_i}+d_{Z_j}).
$$
两组同号腿按 $R,S$ 各自求和，得到
$$
 |D'(t)|\le\frac C{\sqrt{nb}}\sum_i(d_{z_i}+d_{\bar z_i})
 \le C'\sum_i(a_i d_{z_i}+c_i d_{\bar z_i})=C'D(t).
$$
积分给 (2)。有限支撑的自由极限按局部收敛传递。零倾斜时，$D(0)$ 只含两正两负的荷项，每项去掉窗权后的亏损均非负，由复 Wick 即得。因此 $D(0)\le C D_{\operatorname{Re}M}(0)\to0$，矩收敛来自同一 Wick 比较。对每个固定 $r\ge2$，由 (3) 传播全部高阶磁累积量趋零。

现在对任意有限个非负实矩阵分别引入正荷及负荷参数。它们在一个小正开立方体内时，沿原点发出的射线统一使用上面的估计。磁源系数 $a,c$ 可分别取 $f$ 加所需各窗的小正线性组合，也可将各自 $f$ 的系数独立地取在 $(1,2)$。在每个总阶，累积量是这些系数的多项式，故所有磁腿的混合高阶累积量都在共同极限中消失。

由[两窗定理中的指数矩估计](pair.md#非负荷系数排除混合)，有限多个二次扰动的绝对值与磁窗模平方之和有一致的小指数矩。极限中的磁累积量关于各扰动的独立复参数在原点邻域解析，分母在某个更小的共同邻域内非零。分别对各参数使用解析唯一性，将正实开立方体上的恒等式延拓。代回 $u_j/2$ 和 $\bar u_j/2$，合并矩阵的实虚正负分部，得到实际概率倾斜下的联合中心高斯结论。对独立参数在零点求导即得 (1)。所有共同子列极限都有同一消失结论，故 (1) 对全序列成立。

本证明没有要求两轴上原有同一条铁磁边。若改为一般 $z_i\bar z_j$ 型插入，(4) 中第二个探针的方差估计会涉及零倾斜时的 $G_{ij}$，上述传播并未自动涵盖该情形。
