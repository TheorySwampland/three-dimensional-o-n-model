# 平方泡图有限时的温度响应及四维 XY 的锐性

以下是有待复核的研究推导。采用最近邻、铁磁、单位圆自旋和零外场。磁化率与二点函数取自由态，$m^+$ 取盒外角全为零的极限，$\beta_m=\inf\{\beta:m^+>0\}$，$\beta_\chi=\inf\{\beta:\chi_\beta=\infty\}$。结论有两部分。

* 若在某个 $b>0$ 有 $\sum_x G_b(x)^2<\infty$，则在 $0<\beta\le b$ 的任意有限自由子图、任意 $f\ge0$ 上，$G=G_{\beta,\Lambda}$ 满足
  $$
  \boxed{\quad
  \frac{d}{d\beta}\big(\beta f^{\mathsf T}G f\big)
  \ge c_b f^{\mathsf T}G^2 f .
  \quad}                                                                  \tag{1}
  $$
  右侧是矩阵平方的二次型。特别地，$\chi_a\le C_b/(b-a)$ 对 $b/2\le a<b$ 成立。常数可依赖于 $G_b^2$ 的空间尾。
* 在 $\mathbb Z^d$，$d\ge4$，有 $\beta_\chi=\beta_m$，且其下方二点函数指数衰减。四维使用[内壳温度估计](../../os/temperature.md)来得到平方泡图有限。该内壳估计与[镜面折叠估计](../../sector/fold.md)也有另一种组合，见末节。本文不主张三维已有这些结论。

与 [Graham，定理 1](https://hexagonmath.org/pdf/2612.03136v1) 的高维游走比较不同，(1) 无需泡图具有特定小常数，也没有提供其高维定理中的显式常数。在一般图上，下文只要求边强度为 $\beta$ 乘一个固定非负权、权重行和有界，且给定 $b$ 后有限图二点平方和一致有界并满足下文的尾条件。

## 闭迹损耗

先在有限连通正边图上证明，非连通情形逐分量相加。设 $J_{xy}=\beta K_{xy}$，无自环，$K$ 对称，$\sup_x\sum_y b K_{xy}\le D$。记

$$
z_f=\sum_x f_x e^{i\theta_x},\quad
V=\langle |z_f|^2\rangle=f^{\mathsf T}Gf,\qquad u=G f,
$$

$$
b_w=f_w u_w+\tfrac12\sum_{v\sim w}J_{wv}\operatorname{Cov}(|z_f|^2,\cos(\theta_w-\theta_v)).
$$

由 Ginibre，$b_w\ge0$，并有 $\sum_w b_w=V+\beta\partial_\beta V$。对每个根 $j$ 取[双副本闭迹](compensation.md)的剩余参数 $t_w\in[0,1]$，记 $r_w=\sqrt{t_w}$，$\ell_w=1-t_w$，$L=\sum_w\ell_w$，$J^r_{xy}=J_{xy}r_xr_y$，以及 $V_r=\langle|z_{rf}|^2\rangle_{J^r}$。只需其中 (1)、(5) 的两条结论

$$
\mathbb E_j \ell_w=\tfrac12 G_{jw}^2,\qquad
\tfrac12 u_j^2\le \mathbb E_j[V-V_r].                                        \tag{2}
$$

两式均在当前有限图成立。

对任意确定的 $r$ 有

$$
0\le V-V_r
\le 2e^{2DL}\sum_w\ell_w b_w,\qquad
V-V_r\le\sum_w\ell_w c_w,\qquad
\sum_w c_w\le(2+D)\sum_w u_w^2,                                             \tag{3}
$$

其中 $c_w=2 f_w u_w+\sum_v J_{wv}u_wu_v$。证明时沿 $r$ 的直线插值，从全一降到指定参数。对中间值 $s$，

$$
\partial_{s_w} V_s
=2 f_w (G_{J^s}(s f))_w
 +\sum_v J_{wv}s_v\operatorname{Cov}_{J^s}
   (|z_{sf}|^2,\cos(\theta_w-\theta_v)).
$$

第一项至多 $2f_w u_w$。第二项的协方差乘 $Z_{J^s}^2$ 后是各耦合的非负系数幂级数，见[有限降耦合的证明](extension.md#有限降耦合下的相等传递)。外腿系数亦非负。由于

$$
\log(Z_J/Z_{J^s})\le\sum_{\{x,y\}}J_{xy}(1-s_xs_y)\le D L,
$$

导数至多 $2 e^{2DL} b_w$。另一方面，无论 $L$ 多大，[同号荷上界与能量协方差公式](../../embedding/energy.md#精确比较)给第二项中的协方差至多 $u_w u_v$。该上界也可直接将两种中性荷的四点函数各按两个配对放大，原配对恰好与乘积项抵消。因 $1-r_w\le\ell_w$，积分给 (3) 的前两条。最后一条用 $f_w\le u_w$，以及 $2u_wu_v\le u_w^2+u_v^2$ 与行和界。

## 对大局部时间的一致截断

假定图族对当前温度一致满足

$$
\sup_w\sum_jG_{jw}^2\le B,\qquad
\forall\epsilon>0\quad\exists m<\infty\quad
\forall w\quad\exists S_w,\quad |S_w|\le m,\quad \sum_{j\notin S_w}G_{jw}^2\le\epsilon.   \tag{4}
$$

最近邻自由子图在 $\beta\le b$ 时只需 $\sum_x G_b(x)^2<\infty$，因为 $G_{jw}\le G_b(j-w)$。对任意 $M>0$，按 (2) 对 $j\notin S_w$ 直接求和，对其余 $j$ 用 $\ell_w\le1$ 及 $\mathbb E_j L\le B/2$，得

$$
\sup_w\sum_j\mathbb E_j[\ell_w\mathbf1_{L>M}]
\le \epsilon/2 + mB/(2M).
$$

固定 $\epsilon$ 足够小，再固定 $M$ 足够大，使右端乘 $2+D$ 至多为 $1/4$。对 (2) 的损耗按 $j$ 求和。在 $L\le M$ 上用 (3) 的第一界，其余用第二界，得

$$
\tfrac12\sum_j u_j^2
\le B e^{2DM}\sum_w b_w+\tfrac14\sum_w u_w^2 .
$$

这就是 (1)，$c_b=(4B e^{2DM})^{-1}$。关键是先在每个固定 $w$ 上对所有根求和，避免假定闭迹总局部时间有有限的二阶矩。

## 积分及磁化率

设 $f\ge0$ 非零，$v=V/\|f\|_2^2$。Cauchy–Schwarz 及 (1) 给 $\partial_\beta(\beta v)\ge c_b v^2$。对倒数从 $a$ 到 $b$ 积分得到

$$
v(a)\le \frac{b}{c_b(b-a)}.
$$

对任意固定测试先取自由极限，再令 $f$ 为越来越大立方体的指示函数，归一化重叠比例逐点趋一。Fatou 和 $G_a\ge0$ 给出所述磁化率上界。在任意维数，还推出

$$
\beta>\beta_\chi\quad\Longrightarrow\quad\sum_xG_\beta(x)^2=\infty.
$$

这里不排除 $\beta=\beta_\chi$ 时平方泡图有限。

## 四维及以上

给出需要的维数依赖。固定 $d>2$。对 $\beta<\beta_m$，自由二点趋零，由[磁化阈值下的谱测度推导](extension.md#去掉绝对可和性条件)得 $G_\beta(x)\le C_d(1+|x|_\infty)^{2-d}$，常数与 $\beta$ 无关。具体地，逐坐标作条件 Poisson 核的分解，逐一投影到其余坐标即得密度。对任意两坐标作偶子格反射，其余 $d-2$ 坐标不动。合并 $d-1$ 次得到 $F(|p|_1)\le 2^{d-1}\widehat G(p)$（$|p|_1<\pi/2$），$\widehat G(p)\le F(|p|_\infty)$，其中 $F$ 是向坐标轴靠近的极限。$F$ 递减且 $s^2F(s)$ 递增。取固定 $s_0\in(0,\pi/2)$，在 $|p|_1\le s_0$ 积分并用总质量一，得 $F(s_0)\le C_d$，于是 $\widehat G(p)\lesssim_d |p|_\infty^{-2}$。把边长 $2n$ 的立方块指示函数的 Fourier 模平方除以块体积，所得核总质量一、上界 $C_dn^d$。在 $|p|_\infty\le n^{-1}$ 上直接积分该奇性，在外部用 $C_dn^2$，得 $\sum_{x\in Q_n} G_\beta(x)\lesssim_d n^2$，因为半径 $n$ 内的块重叠比例有正下界。最后用[同侧反射比较](../scale.md#自由态与两个方向的反射)，得上述点态界。

若 $d\ge5$，此界已使平方泡图有限。若 $d=4$，写 $g(r)=G_\beta(re_1)$。[内壳温度微分](../../os/temperature.md)的四维形式给

$$
\sum_{k\ge1}2^{2k}g(2^k)<\infty,\qquad \beta<\beta_m .                          \tag{5}
$$

为明确这一处，取 $y=2^k e_1$。该文 (4) 的单边界在任意维数成立。在四维取每个横坐标绝对值至多 $r/3$，三维横坐标的 $\ell^1$ 范数便不超过 $r$。有至少 $c r^3$ 条内锥直线，沿每条用 Cauchy–Schwarz，产生 $r^2(\sqrt{g(2r)}-\sqrt{g(4r)})^2$ 因子。在该文 (6) 取 $b_j^2=2^{2j}g(2^j)$，$c=1/2$，用刚证的 $b_k^2\le C$。对 $k$ 加权求和得同一个 (7) 型二次微分下界，积分到任意 $\beta<\gamma<\beta_m$ 即得 (5)。这只用零场有限自由盒微分后取正项极限。分壳求和给

$$
\sum_x G_\beta(x)^2\lesssim 1+\sum_{k\ge1}(2^{2k}g(2^k))^2<\infty.
$$

任取 $a<b<\beta_m$，上面的积分结论给 $\chi_a<\infty$，故 $\beta_\chi\ge\beta_m$。反方向可用[可微点的两边界比较](extension.md#在压强可微点比较最近邻)，在任意 $\beta>\beta_m$ 下方先选一个已有正磁化的压强可微点，自由态的块平均平方有正下界，故磁化率无穷。该论证在 $d\ge2$ 的方格上相同，压强导数中的因子 $3$ 换成 $d$。有限磁化率到指数衰减用[首次越界比较](../scale.md)，只需把盒面数换成 $2d$。由此证得结论。

另一路四维论证是使用[镜面折叠估计 (10)](../../sector/fold.md#二点函数与平方泡图的直接推论)。在四维，(1) 的 $12,6$ 换成 $16,8$，近镜面每层的点数至多 $C n^3$，故假如 $\beta_\chi<\beta<\beta_m$，应有

$$
1\le C_\beta g(\lfloor n/4\rfloor)
\left(\sum_{x\in Q_n}G_\beta(x)+n^2\sum_{k=1}^n k g(k)\right).
$$

括号由 (5) 及块估计控制在 $O_\beta(n^2)$，而 (5) 与轴向单调性给 $g(\lfloor n/4\rfloor)=o(n^{-2})$，矛盾。此路只用空间反射与温度微分。(1) 的路径论证则还给出非平移不变图上的有限体积响应。
