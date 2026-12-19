# 用三维小盒的磁化平方比较中心自由律

沿用[中心二点差](plan2.md)的矩形截面、普通自由端配分、$q_l(B),D_r,A_r$ 和 $Q_r=[-r,r]^3\cap\mathbb Z^3$。三维最近邻零场 XY，$\beta=\beta_\chi$，全格为自由穷竭极限。以下常数与各整数尺度一致。设
$$
 X_d^\infty=\sum_{x\in Q_d}G_\infty(x),\quad H_d=X_d^\infty/d^2,
 \qquad M_d=\frac1{|Q_d|}\sum_{x\in Q_d}s_x .
$$
对 $r\ge 64,1\le d\le r/64$，有相对比较
$$
 \boxed{\quad
 0\le 1-\frac{\langle|M_d|^2\rangle_{Q_r}}
               {\langle|M_d|^2\rangle_\infty}
 \le C\left[\frac{d A_r}r\sqrt{1+\log(r/d)}
              +\frac{d^2 A_r^2}{r^2}\right].
 \quad}                                                               \tag{1}
$$
令 $W_r=A_r\sqrt{1+\log(2+A_r)}$。对固定充分大的整数 $C_0$，记
$Y_r=\sum_{x\in Q_r,\ x_1=0}G_{Q_{C_0r}}(0,x)$，则
$$
 \boxed{\quad Y_r\ge c H_r r/W_r,\qquad
    kG_\infty(k e_1)\le C W_r Y_r/r\qquad (k\ge r).\quad}              \tag{2}
$$
与[中心二点差 (2)](plan2.md)相比，长距读数只出现一次幂，对数只作用在端部配分量上。若 $D_r$ 一致有界，则 (1) 对 $d/r\to0$ 给出相对误差趋零，(2) 给出 $Y_r\ge c X_r^\infty/r$。没有证明该有界性。已知 $D_r\le Cr$ 本身还不能改进[软截断](transfer.md)的一般幂次。

## 等宽延长的相对熵

这里可对整段记录一次移动两端。矩形横截面固定，$P,b,Z_j$ 如[中心二点差](plan2.md)，写 $v_j=P^j b$。保留从 $-d$ 到 $d$ 的所有自旋，左右各另有 $n$ 层自由延伸，记所得记录的律为 $\mu_n$。设 $w=2d$，则
$$
 \boxed{\quad
 D(\mu_n\Vert\mu_{n+w})
 \le q_{2n+3w}+2q_{2n}-3q_{2n+w}
 =:J_n.\quad}                                                           \tag{3}
$$
这里 $D(\cdot\Vert\cdot)$ 指相对熵。确实，两律之比为
$$
 \frac{Z_{2n+3w}}{Z_{2n+w}}\,
 \frac{v_n(\omega_{-d})}{v_{n+w}(\omega_{-d})}
 \frac{v_n(\omega_d)}{v_{n+w}(\omega_d)} .
$$
在 $\mu_n$ 下，任一端的边缘均为 $v_n v_{n+w}/Z_{2n+w}$ 乘层参考测度。故两个分式各自的期望均为 $Z_{2n}/Z_{2n+w}$。分别对其对数用 Jensen 即得 (3)，没有对两端作独立性假设。

从 $n_0=\lfloor r/2\rfloor$ 起按 $w$ 递增，第一次达到或超过 $3r$ 后停。在所有延长步上有
$$
 \sum_n J_n\le CwD_r/r,\qquad
 \sum_n\sqrt{J_n}\le C\sqrt{D_r}.                                      \tag{4}
$$
如[中心二点差](plan2.md)，$q_j$ 非负、递减、凸，$\delta_j=q_j-2q_{j+1}+q_{j+2}\ge0$。表达式 $J_n$ 是 $q$ 在步长 $w$ 下从 $2n$ 和 $2n+w$ 起的两项二阶差分分别乘二和一再相加。故 $J_n\le 3w\sum_{j=2n}^{2n+3w}\delta_j$。这些区间重数有界，尾和 $\sum_{j\ge2n_0}\delta_j=q_{2n_0}-q_{2n_0+1}\le CD_r/r$，最后用凸性。对 $O(r/w)$ 步用 Cauchy–Schwarz 得第二式。这里截面始终在 $[-4r,4r]^2$ 内。

## 小盒平均的协方差

在某一坐标为时间时，取
$$
 S=([-\lfloor r/32\rfloor,\lfloor r/32\rfloor]\cap\mathbb Z)^2,
 \quad M_{d,z}=\frac1{|Q_d|}\sum_{x\in Q_d+(0,z)} s_x,
 \qquad F=\frac1{|S|}\sum_{z\in S}|M_{d,z}|^2 .
$$
只在横截面能容纳这些小盒时使用该式。以 $U$ 表示从单点到各小盒的均匀平均矩阵，$G$ 取 $\mu_{n+w}$ 下的点积矩阵。令 $K=UGU^{\mathsf T}$，则
$$
 K_{zz'}\le \frac{C H_d}{d+|z-z'|_\infty}.
$$
若距离不超过 $4d$，每一行的小盒内求和用增边和 $X_{6d}^\infty\le C X_d^\infty$。若距离更大，则用[全格两尺度红外估计 (1)](../infrared/scale.md)。该估计是临界性进入本证明之处。与点对平均相比，三维小盒内先作平均保留了 $H_d$。

$F$ 的权矩阵为 $U^{\mathsf T}U/|S|$，各项非负。[中心二次型 (3)](plan2.md) 的 $L$ 与 $K/|S|$ 有相同非零特征值。分别对行和及平方和求和，有
$$
 \|L\|\le C H_d/r,\qquad
 \operatorname{Tr} L^2\le C H_d^2(1+\log(r/d))/r^2 .
$$
对 $0<t\le c r/H_d$，用 (3) 和参考律 $\mu_{n+w}$ 下的负向指数矩，
$$
 0\le \mu_{n+w}(F)-\mu_n(F)
 \le J_n/t+C t H_d^2(1+\log(r/d))/r^2 .
$$
下界由增边。优化 $t$ 后，右侧至多为
$C H_d[\sqrt{J_n(1+\log(r/d))}+J_n]/r$，$J_n=0$ 时直接取极限。代入 (4)，总差至多
$$
 C H_d\left[\frac{\sqrt{D_r(1+\log(r/d))}}r+
                    \frac{dD_r}{r^2}\right].                            \tag{5}
$$

从 $Q_{2r}$ 开始，依次把三个坐标区间缩到 $[-n_0-d,n_0+d]$，每步将另两区间各向两端扩大 $2\lfloor r/32\rfloor$，终盒含于 $Q_r$。在各步以原横截面各向两端扩大 $\lfloor r/32\rfloor$ 作 (5) 的截面。该步原盒平移任一 $(0,z)$ 后均含于大柱，而小柱平移 $-(0,z)$ 后均含于该步终盒。由增边，三次 (5) 的和支配 $Q_{2r}$ 到 $Q_r$ 的 $\langle |M_d|^2\rangle$ 之差。固定 $d$，按 $2^jr$ 作望远镜求和，用 $1+\log(2^j r/d)\le C(1+j)(1+\log(r/d))$。最后
$$
 \langle|M_d|^2\rangle_\infty\asymp X_d^\infty/d^3=H_d/d ,
$$
因为 $Q_d$ 与其平移 $x\in Q_d$ 的重叠体积至少为 $c d^3$，且 $X_{2d}^\infty\le C X_d^\infty$。相除得 (1)。

取 $d=\lfloor c_1 r/W_r\rfloor$。当取整前至少为二，令绝对常数 $c_1$ 充分小，(1) 右端至多为 $1/2$。将小盒中第一点平移至原点并按[有限反射比较](slide.md)把位移第一坐标压回零，允许把图扩大到 $Q_{C_0 r}$，每个平面终点至多计入 $C d$ 个位移，故 $\langle|M_d|^2\rangle_{Q_r}\le C Y_r/d^2$。由 $H_d\ge c H_r$ 得 (2) 第一式。若取整前小于二，用 $Y_r\ge1$ 和 $H_r\le C$。第二式再用全格两尺度估计。

## 换回 Ising

(3) 只需正传递核、自由端和层参考测度，故同样适用于 Ising。(1)–(2) 对三维最近邻临界 Ising 也成立，此时全格两尺度输入同于[滑动红外比较的 Ising 来源](https://arxiv.org/abs/1912.07973)，$D_r,A_r$ 换成 Ising 的相应量。比较式在 $A_r=\infty$ 时按平凡界理解。有限图增边由 GKS 给出，同侧反射比较可在镜像对上取半和、半差，条件于每对哪一个非零，余下符号为两个零场铁磁 Ising，镜像差为半差的二点函数乘二。这里给出所需中心指数矩的独立证明。

取任意有限铁磁 Ising 图，零场，$G_{ij}=\langle\sigma_i\sigma_j\rangle$。对任意实对称权 $C$，置 $B=(|C_{ij}|)_{ij}$，$L=G^{1/2}BG^{1/2}$，$F=\sigma^{\mathsf T}C\sigma$。当 $2|t|\|L\|<1$ 时，
$$
 \log\langle e^{t(F-\langle F\rangle)}\rangle
 \le -\tfrac12\log\det(I-4t^2L^2).                                      \tag{6}
$$
取独立副本 $\sigma'$，令 $u=(\sigma+\sigma')/2,v=(\sigma-\sigma')/2$，$A=\{i:u_i\ne0\}$。给定 $A$ 后 $u_A,v_{A^c}$ 是两个独立 Ising，耦合为原图的两倍，$A$ 的权正比于 $Z_{2J}(A)Z_{2J}(A^c)$，单点归一化相消。此权满足 FKG 格条件。事实上，添加一个点到诱导子图带来的对数配分增量随旧点集增大而增大。可先放一个孤立点，再沿该点的边逐步积分二点函数，直接用 GKS。故 $\log Z_{2J}(A)$ 超模，取补后仍超模。

对任意允许重复的列表 $I,J'$，写 $u_I=\prod_{i\in I}u_i$，$v_{J'}$ 类似。由 GKS，$\mathbb E[u_I\mid A]$ 非负且递增，$\mathbb E[v_{J'}\mid A]$ 非负且递减，缺点时相应量取零。条件独立和 FKG 给
$$
 0\le\mathbb E[u_I v_{J'}]\le\mathbb E[u_I]\,\mathbb E[v_{J'}].
$$
而 $u,v$ 边缘同律，每个都是两独立 Ising 的平均。逐次用 Ising 高斯矩上界，边缘乘积矩均至多为协方差 $G/2$ 的实高斯相应矩。这里的单副本上界可由随机流直接看出。偶数个互异标记在第一流作源，第二流无源，第一标记必连到某个其余标记。对该标记求并集上界，再切换这对源并丢弃连通事件，即得到第一腿与任一其余腿二点函数乘剩余矩的和界。遇到重复标记可优先成对消去，使用 $G_{ii}=1$。递归即得 Wick 上界。

最后 $F-F'=4u^{\mathsf T}Cv$。展开指数、逐项取绝对值，上述比较将矩母函数上界为 $\mathbb E e^{4|t|X^{\mathsf T}BY}$，其中 $X,Y$ 为独立协方差 $G/2$ 的中心实高斯。由 Jensen 和该高斯积分得 (6)，足以原样执行 (5)。XY 证明中把角差正弦换成角和余弦，在这里由互补支撑上的反向单调性替代。
