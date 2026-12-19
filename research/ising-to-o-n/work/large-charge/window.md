# 用扭转代价把全格磁化率传到自由盒

在三维最近邻零场铁磁 XY 模型，令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$G_D(u,v)$ 为自由盒 $D$ 的点积二点函数，$G_\infty(x)$ 是全格自由穷竭的读数。写
$$
 X_r^\infty=\sum_{y\in Q_r}G_\infty(y),\qquad
 Y_R=\sum_{y\in Q_R,\ y_1=0}G_{Q_{C_0 R}}(0,y).
$$
$C_0$ 是充分大的固定整数。$\mathcal T_R$ 是原题自由侧壁、两端固定角的柱体曲率，长度 $2R+2$。以下传递式对每个固定 $0<\beta<\infty$ 成立。常数与 $R,r$ 一致。

**命题。** 对 $1\le r\le R$，
$$
 \boxed{\displaystyle
 X_r^\infty\le C r Y_R
        \big[1+\mathcal T_R (r/R)^2\big].}                              \tag{1}
$$
在 $\beta=\beta_\chi$，令
$$
 D_R=1+\sum_{j=1}^{R}\frac{\sqrt{1+\mathcal T_j}}j .
$$
则在原题的自由截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$ 有
$$
 \boxed{\displaystyle
 E_q(R)\ge\frac{c|q|}{R^{3/2}\sqrt{D_R\log(2R)}}.}                       \tag{2}
$$
令 $\mathcal T_R^*=\max_{1\le j\le R}\mathcal T_j$，则 $D_R\le C\sqrt{1+\mathcal T_R^*}\log(2R)$，特别得到
$$
 E_q(R)\ge\frac{c|q|}{R^{3/2}(1+\mathcal T_R^*)^{1/4}\log(2R)} .
$$
在刚度纪录上可用 $\mathcal T_R$ 代替 $\mathcal T_R^*$。若 $0<\gamma<2/3$ 且 $1+\mathcal T_j\le A j^\gamma$ 对 $1\le j\le R$ 成立，则 (2) 的右侧至少为 $c_\gamma A^{-1/4}|q|/[R^{3/2+\gamma/4}\sqrt{\log(2R)}]$。这在低刚度读数时改进[自选尺度下界](scale.md)。一般情形可取两个下界的较大者。

## 同时读取一组小盒

取 $P=Q_{4R+1}$，记录 $Q_R$ 上的全部自旋。全格自由态与 $P$ 上自由律在该记录上的密度分别记为 $p_\infty,p_P$。有
$$
 \log\sup\frac{p_\infty}{p_P}\le C\mathcal T_R.                          \tag{3}
$$
先在任意更大的自由盒用[删边比较 (9)](../ising-ii/annulus/twist.md)，删去 $P$ 的全部外连边，分隔面取 $\partial P$。代价至多是在 $Q_R$ 和 $\partial P$ 上分别取零角和直角的扭转对数比。由[端角乘积](../lee/phase/angle.md)该比的对数至多是相应曲率乘 $2\log 2$。由[六面压缩 (3)](../os/vector/twist.md)，曲率至多 $6\mathcal T_R$。穷竭时只需把该上界用于固定记录的非负连续函数积分。

在 $Q_R$ 内放 $N\asymp(R/r)^3$ 个不交的边长 $r$ 格点小盒 $D_i$。写
$$
 S_i=\sum_{x\in D_i}s_x^1,\quad W=\sum_{i=1}^N S_i^2,\quad
 K_{ij}=\langle S_i S_j\rangle_P .
$$
全格有 $\langle W\rangle_\infty\ge c N r^3 X_r^\infty$。确实，最大模至多 $\lfloor r/2\rfloor$ 的每个位移在一个小盒内有至少 $c r^3$ 个有序点对，而全格逐坐标压缩及有界重数给 $X_r^\infty\le C X_{\lfloor r/2\rfloor}^\infty$。

在自由盒中则有
$$
 \operatorname{Tr}K\le C N r^4 Y_R,\qquad \|K\|\le C r^3 R Y_R.         \tag{4}
$$
对任意 $x\in Q_R$、$1\le l\le2R$，
$$
 \sum_{y\in Q_R,\ |y-x|_\infty\le l}G_P(x,y)\le C l Y_R .
$$
将 $x$ 平移到原点，按[有限图反射比较](slide.md)把第一坐标压到零，其余坐标至多以二倍的比例压回 $[-R,R]$，每个平面点最多收到 $C l$ 项。只作固定次数的平移、反射和增边，故 $C_0$ 可固定。取 $l=r$ 求对角元，取 $l=2R$ 求非负矩阵最大行和，得到 (4)。

由[逐颜色 Wick 上界 (2)](../os/cluster.md)，$W$ 的每个整数矩都不超过协方差为 $K$ 的中心高斯向量的平方范数的相应矩。这里每个窗口的权非负，允许不同窗口及重复使用格点。于是当 $t>0$、$2t\|K\|\le1/2$，
$$
 \log\langle e^{tW}\rangle_P\le -\tfrac12\log\det(1-2tK)
           \le 2t\operatorname{Tr}K .
$$
在 (3) 中读出 $e^{tW}$ 并用 Jensen 不等式，得
$$
 c N r^3 X_r^\infty
 \le \langle W\rangle_\infty
 \le 2\operatorname{Tr}K+C\mathcal T_R/t .
$$
取 $t=c_1/(r^3 R Y_R)$，$c_1$ 足够小，代入 (4) 即得 (1)。一次比较同时覆盖 $N$ 个观测窗，因而只付一次外层扭转代价。

## 侧壁深度与一荷首投影

以下取 $\beta=\beta_\chi$。令 $m=E_1(R)$。若 $m>1/(10R)$ 则 (2) 的一荷估计显然。其余情形令 $k=\lfloor1/m\rfloor$，$H=kG_\infty(k e_1)$。由[全格滑动红外估计](../infrared/scale.md)，$H\le C$ 且 $X_r^\infty\ge c H r^2$ 对 $1\le r\le R$ 成立。取 $1\le j\le R$，在 (1) 用 $j$ 代替 $R$ 并取 $r=\max(1,\lfloor j/\sqrt{1+\mathcal T_j}\rfloor)$。因均摊角差给 $\mathcal T_j\le Cj$，有
$$
 Y_j\ge c H j/\sqrt{1+\mathcal T_j}.                                    \tag{5}
$$

记 $G$ 为 $B_R$ 上的无限长自由柱点积。令 $d(y)=1+\operatorname{dist}_\infty(y,\partial B_R)$，$b(y)$ 为不超过 $d(y)$ 的最大二进整数。对每个二进数 $b\le4R+1$，设
$$
 I_b=\mathbb Z\cap[b/(8 C_0),b/(4 C_0)] .
$$
当 $b\ge16C_0$，在 $I_b$ 任选使 $1+\mathcal T_j$ 最小的 $j=j_b$，令 $h_b=\sqrt{1+\mathcal T_{j_b}}/b$。较小的 $b$ 取 $h_b=1$。在横截面取
$$
 f_y=\max\{h_b:b/2\le b(y)\le2b,\ b\le4R+1\text{ 为二进数}\}.
$$
于是
$$
 \sum_y f_y\le C R D_R,\qquad
 \min_{i\in B_R}\sum_y f_y G((0,i),(0,y))\ge c H .                       \tag{6}
$$
第一式用每个深度至多 $C R$ 个点，且 $b h_b\le C\sum_{j\in I_b}\sqrt{1+\mathcal T_j}/j$ 对大 $b$ 成立，区间重数有界。第二式在 $b=b(i)$ 较小时取 $y=i$。其余情形以 $(0,i)$ 为中心，放入半径 $C_0 j_b\le b/4$ 的完整自由盒。读到其横向半径 $j_b$ 内的 $y$ 都满足 $b/2\le b(y)\le2b$，故 $f_y\ge h_b$，用增边和 (5) 即得。

最后采用[任意终点权的首达估计 (2)](profile.md)和[自选尺度 (2)](scale.md)。若 $a_x=\langle\psi_1,e^{\mathrm i\omega_x}\psi_0\rangle$ 为真实格点传递算子一荷与零荷单位首向量之间的矩阵元，$a_*=\max a_x$，$S=\sum a_x^2$，则 $S\ge c$ 且 $a_*^2\le C m H$。由 (6) 和首达估计，
$$
 c H\le C a_*\Big(\sum_y a_y f_y\Big) S\log(2R)
      \le C m^2 H^2 R^3 D_R\log(2R).
$$
先在固定 $R$ 上取无限柱谱，再选 $k$ 并用 $H\le C$，得 (2) 的一荷情形。其余整数荷使用[扇区能量凸性](../lee/spectrum.md)。这里未证明刚度纪录满足任何预设的次幂增长，(2) 也仍未达到所需的固定大荷估计。
