# 遍历态单点球谐的正性

取三维最近邻单位球面零场铁磁，$N\ge3$，$0<\beta<\infty$。设 $\nu$ 是平移不变、平移遍历的 Gibbs 态，$M=\nu(s_0)=m e$，$m>0$，$|e|=1$。无需假设有限图逼近。对任意正整数 $l$，任意一对内部正交单位向量 $u,v$，有
$$
 \boxed{\qquad
 \nu\big((u\cdot s_0+\mathrm i v\cdot s_0)^l\big)
 =a_l( u\cdot e+\mathrm i v\cdot e)^l,\qquad a_l\ge m^{l^2}>0 .
 \qquad}                                                       \tag{1}
$$
常数 $a_l$ 可依赖态。特别地，固定 $X,Y,Z$ 三个正交分量，若 $M$ 落在 $XY$ 平面且 $m_X>0$，则 $\nu((X+\mathrm i Z)^l)=a_l(m_X/m)^l>0$。结论与选出该零场态时是否曾用另外的单点权无关。

## 给定正交补的方向律

固定一个二维平面 $P$，以同一字母表示投影。写 $U_i=(I-P)s_i$，$r_i=(1-|U_i|^2)^{1/2}$，$Ps_i=r_i z_i$，在此平面取复坐标。单点条件律关于球面先验绝对连续，故 $r_i>0$ 几乎处处。若 $PM\ne0$，令实轴沿 $PM$。

**引理。** 给定全部 $U$，角 $z$ 的条件律恰为耦合 $\beta r_i r_j$ 的零角齐向边界 XY 极限 $\rho_U^+$。若 $PM=0$，它还等于自由态且无关齐向角。这个结果只使用一个条件圆周，适用于任意 $N\ge3$。

证明沿用[条件平面的识别](biplane.md#固定一个平面)。$U$ 的平稳律与给定 $U$ 后的角 Gibbs 核满足[平稳环境定理](../continuity/environment.md#结论)的全部假设，所以 $O(2)$ 不变的角读数已经由 $\rho_U^+$ 给出。写
$$
 A_R=|B_R|^{-1}\sum_{i\in B_R}r_i z_i,\qquad B_R=[-R,R]^3 .
$$
原态下 $A_R\to |PM|$ 于 $L^2$，故在 $PM=0$ 的情形直接用该环境定理的第三项。现设 $|PM|>0$，把条件角律替换为 $\rho_U^+$ 得到联合律 $\widetilde\nu$。由[齐向角的极大性](../continuity/order.md#正边界的极端性与四单位电荷)，$\widetilde\nu(A_R)\ge |PM|$。另一方面 $|A_R|^2$ 的期望不变。因此新律下仍有 $A_R\to|PM|$ 于 $L^2$。对总荷 $q\ge0$ 的有限 Fourier 词 $F$，在两种联合律下比较 $\operatorname{Re}(F\overline A_R^{\,q})$ 的条件读数，乘以任意有界环境函数积分，送 $R\to\infty$ 并除以 $|PM|^q$，得到 $\operatorname{Re}F$ 的条件读数与齐向值相同。任意角 Gibbs 态中 $F$ 期望的模不超过这个非负实值，故其虚部也为零。负荷取共轭，再用可数个 Fourier 词识别条件律，证毕。

## 整数电荷的二次幂下界

在任意有限 XY 铁磁图上，允许零角固定点和任意齐向非负场。给定自由点上的整数电荷 $q$，记
$$
 C_k=\mathbb E\exp(\mathrm i k q\cdot\theta).
$$
则
$$
 \boxed{\qquad C_k\ge C_1^{k^2},\qquad k\ge1.\qquad}              \tag{2}
$$
为证此，反射对称性和正系数 Fourier 展开给 $C_k\in[0,1]$。取独立双角 $\theta=\alpha+\delta$、$\theta'=\alpha-\delta$，在自由点上 Haar 测度的推前是乘积 Haar 测度。两份原指数之和给每条边 $2J_b\cos\nabla_b\alpha\cos\nabla_b\delta$，场也可看成接固定点的边。展开指数，令
$$
 A_j(n)=\int e^{\mathrm i j q\cdot\alpha}
               \prod_b(\cos\nabla_b\alpha)^{n_b}\,d\alpha,
 \qquad w_n=Z^{-2}\prod_b (2J_b)^{n_b}/n_b! .
$$
积分取归一化 Haar 测度，$A_j(n)$ 实。对同奇偶的整数 $a,b$，
$$
 \sum_n w_n A_a(n)A_b(n)=C_{(a+b)/2}C_{(a-b)/2}.
$$
确实原来两份整数荷的和与差恰为 $a q,b q$，不需要定义半整数荷。这也是[双角 Gram 行列式](../infrared/sharpness/charge.md#有限图的行列式界)的一个取法。代入 $a=k,b=k-2$，用 Cauchy–Schwarz 得
$$
 C_{k-1}^2 C_1^2\le C_k C_{k-2},\qquad k\ge2.
$$
当 $C_1>0$ 时这先给出所有 $C_k>0$，继而给出数列 $\log C_k-k^2\log C_1$ 的离散凸性。该列在零和一处为零，故对其余正整数非负。当 $C_1=0$ 时 (2) 直接成立。有限图极限保留 (2)。

取前节含 $e$ 的平面，实轴沿 $e$。令 $C_k(U)=\rho_U^+(z_0^k)$，在条件齐向角盒对原点单荷用 (2)。则
$$
 a_l:=\nu((r_0 z_0)^l)
 =\mathbb E r_0^l C_l(U)
 \ge \mathbb E(r_0 C_1(U))^{l^2}
 \ge m^{l^2}.
$$
第一步用 $r_0\in[0,1]$，第二步用 Jensen。对 $N\ge3$ 和 $l>1$，$r_0<1$ 几乎处处，$C_1(U)>0$ 在正概率集合上成立，故第一步严格。整个推导不需要随环境选择搬运电荷的路径。

最后，任一 $l$ 次齐次调和多项式 $H$ 在保持 $e$ 的正交群上平均，由其在 $e$ 的值唯一确定。将平均式写成 $\sum_j c_j(e\cdot s)^{l-2j}|s-(e\cdot s)e|^{2j}$，Laplace 方程由 $c_0$ 递推其余系数。由 $\nu$ 的[稳定子群不变性](../continuity/face.md#条件圆周)，$\nu(H)=a_l H(e)$，比例用实轴沿 $e$ 的 $(r_0 z_0)^l$ 确定。由于 $(u+\mathrm i v)\cdot(u+\mathrm i v)=0$，(1) 左边对应的多项式即为调和多项式。

## 多点与零磁化态

同一论证适用于任意固定二维平面，实轴沿投影磁化方向，零投影时任取。对有限支撑整数向量 $q$，定义
$$
 M_q=\nu\left(\prod_i r_i^{|q_i|} z_i^{q_i}\right).
$$
则 $M_q\ge0$，且 $M_{kq}\ge M_q^{k^2}$。在 (2) 中保留整个电荷向量，原点的半径换成 $\prod r_i^{|q_i|}$ 即得。该结论也适用于 $m=0$ 的平移遍历态，因条件圆周引理在这种情形对每个平面都适用。零投影且总电荷非零时两边都为零。

特别地，在内部正交不变的遍历态中，记 $P_l(t)$ 为归一化带状球谐，$P_l(1)=1$。令 $g_l(i,j)=\nu(P_l(s_i\cdot s_j))$。则
$$
 g_l(i,j)\ \ge\ \frac{(2/N)^{l^2}}{c_{N,l}} g_1(i,j)^{l^2},
 \qquad
 c_{N,l}=\frac{l!}{(N/2)(N/2+1)\cdots(N/2+l-1)}.
$$
确实，条件于 $s_i$ 和两点的内积，$s_j$ 在相应纬球上均匀。将 $Z_j^l=(r_j z_j)^l$ 在保持 $s_i$ 的正交群上平均，得到 $Z_i^l P_l(s_i\cdot s_j)$。而 $s_i$ 的均匀方向与内积独立，$r_i^2$ 的分布是 $\mathrm{Beta}(1,(N-2)/2)$，故 $\nu(\bar Z_i^l Z_j^l)=c_{N,l} g_l(i,j)$。代入多点式即得。
