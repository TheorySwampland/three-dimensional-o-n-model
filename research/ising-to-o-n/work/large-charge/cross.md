# 中层零角密度与纪录判据的对数损失

沿用[平板证明](slab.md)和[纪录判据](record.md)。在同一温度上再读一个实边界条件，可以把纪录判据中第二个对数换成中层密度亏损相对于中性压强损失的对数。若两种损失相当，就只损失一次对数。下面的插值允许二者不同阶。

## 读数与结论

取三维最近邻铁磁 XY、自由方横截面 $B_R$、面积 $M$，端层横向边各计半权。全零端至全 $\varphi$ 端的长度 $n$ 配分记为 $Z_n(\varphi)$，正传递算子的最大本征值与正单位首向量为 $\lambda_0,\psi_0$。固定 $n$ 先送 $R\to\infty$，写
$$
 s_n=\lim_R-M^{-1}(\log Z_n)''(0),\quad
 d_n=\lim_R M^{-1}\log\frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2},
 \qquad a_n=ns_n,\quad x_n=n^2s_n .
$$
取长度 $2n$ 的柱，左、右端分别固定为 $-\varphi,\varphi$，中层全零点相对于乘积 Haar 概率的密度为
$$
 p_{n,\varphi}(\mathbf0)=\frac{Z_n(\varphi)^2}{Z_{2n}(2\varphi)} .
$$
同一截面的双向无限长柱在此点的单层密度为 $\psi_0(\mathbf0)^2$。只记录中层低于该平稳值的部分，
$$
 v_n=\frac1{s_n}\sup_{|\varphi|\le1/8}
 \left[\lim_R\frac1M\log\frac{\psi_0(\mathbf0)^2}{p_{n,\varphi}(\mathbf0)}\right]_+ .
$$
对二进长度 $n\ge32$ 令
$$
 e_n=\frac{d_{n/16}-d_n}{s_n},\qquad
 L(u)=1+\log_+(1/u),\qquad
 W(u,v)=uL(u)\big[1+\log(1+v/u)\big],\qquad W(0,v)=0.
$$

**命题。** 假定 $\rho=\lim a_n=0$。若 $x_n$ 无界，则在 $x_n$ 的严格二进纪录上必有
$$
 \boxed{\displaystyle\sum_{n\ {\rm 为严格纪录}}W(e_n,v_n)=\infty.}       \tag{1}
$$
纪录约定与[原判据](record.md)相同。这里 $v_n\le C$，所以 (1) 蕴含原判据。举例说，若对某两个固定常数 $C_0,C_1$，所有充分大的纪录满足
$$
 v_n\le C_0 e_n L(e_n)^{C_1}\quad(e_n>0),
$$
则只要对某个 $\epsilon>0$ 有
$$
 e_n\le \frac{C}{\log x_n\,(\log\log x_n)^{2+\epsilon}}                 \tag{2}
$$
就足以推出刚度一致有界。例中只在 $x_n$ 足够大时要求这些界。此前不读中层密度时，对应指数为 $3+\epsilon$。

## 实扭角给出第二条区间

设 $F_n(z)=\lim_R M^{-1}\log[Z_n(-\mathrm i z)/Z_n(0)]$。由[平板证明中的相对角乘积](slab.md)，在 $|z|\le1$ 有解析延拓和 $|F_n(z)|\le C s_n|z|^2$。这也给出上面定义 $v_n$ 时的极限。令
$$
 Q_n(t)=\frac{2F_n(\sqrt t)-F_{2n}(2\sqrt t)}{s_n t} .
$$
偶性消去根号分支，$Q_n$ 在 $|t|\le1/4$ 解析且一致有界，零点值为 $1-a_{2n}/a_n$。置 $r=1/64$。在 $0<t\le r$，由[纪录判据 (4)](record.md)有
$$
 0\le Q_n(t)\le\frac{x_{n/2}}{x_n}Q_{n/2}(t/4)+2e_n/t.                   \tag{3}
$$
在 $t=-\varphi^2\in[-r,0)$ 有精确公式
$$
 s_n|t| Q_n(t)=2d_n-d_{2n}
       +\lim_R M^{-1}\log[\psi_0(\mathbf0)^2/p_{n,\varphi}(\mathbf0)] .
$$
其左侧非负。确实，给固定端实相位柱的中层另加零角场，并把强度送至无穷。由[实相位增边比较](../ising-ii/annulus/twist.md)，相位代价不减，故
$-F_{2n}(2\mathrm i\varphi)\le-2F_n(\mathrm i\varphi)$。具体看场强导数，每项是全对齐系统的余弦均值减去有相位系统的同一均值。由 $0\le d_{2n}\le d_n$ 与解析上界得 $v_n\le C$，并有
$$
 0\le Q_n(t)\le b_n/|t|,\qquad b_n=v_n+2d_n/s_n\le C.                    \tag{4}
$$
$Q_n$ 的两个半区间分别来自虚偏移与实扭角。

## 不对称插值

写 $U_n=\sup_{0\le t\le r}Q_n(t)$。下面证明，若 $x_n/x_{n/2}\ge8/5$ 且 $e=e_n$ 充分小，则
$$
 U_n\le \tfrac34 U_{n/2}+C W(e,b_n).                                     \tag{5}
$$
$e=0$ 时用 (3) 及连续性。设 $0<e<1/2$，记 $U=U_n$，$V=\sup_{|t|\le r,\ t\in\mathbb R}Q_n(t)$，
$$
 l=\lceil C_2 L(e)\rceil,\qquad \Lambda=1+\log(1+b_n/e) .
$$
取 $Q_n$ 的 $l$ 次 Taylor 多项式 $P$。由固定复盘界，$C_2$ 取绝对大常数，可使 $P-Q_n$ 及其一阶导在 $|t|\le 2r$ 内都至多为 $e$。在复盘 $|t|\le r/2$ 有
$$
 |P(t)|\le(V+e)e^{C l|\Im t|},\qquad
 \sup_{-r/4\le t\le r/4}|Q_n'(t)|\le C l(V+e).
$$
第一式将三角多项式 $P(r\cos z)$ 乘以 $e^{\pm\mathrm i l z}$，分别在上下半平面用单位圆最大模原理，再用 $\arccos(t/r)$ 在该盘的有界导数。第二式在实点取半径 $c/l$ 的 Cauchy 圆。对小的绝对常数 $\eta>0$，负区间 $t\le-\eta/l$ 用 (4)，更靠近零的负区间用导数界比较到 $Q_n(0)\le U$，吸收 $C\eta V$ 后得到
$$
 V\le C(U+e+l b_n).                                                       \tag{6}
$$

若 $U\le le$，(5) 已成立。否则 $V+e\le C U(1+b_n/e)$。因 $b_n\le C$，有 $1\le\Lambda\le C l$。取 $R_0=c_0\Lambda/l\le r/4$，$c_0>0$ 为小的绝对常数。于是
$$
 |P(t)|\le 2U e^{C\Lambda}\quad(|t|\le R_0),\qquad
 |P(t)|\le 2U\quad(0\le t\le R_0).
$$
在右半单位圆盘考察 $t=-R_0 w^2$。直径对应第二个上界，半圆弧对应第一个上界。函数 $H(w)=(4/\pi)\Re\arctan w$ 在开直径为零、开圆弧为一，且在半盘内介于零和一。给 $\log(|P(-R_0w^2)|/(2U))$ 用次调和最大值原理，得到上界 $C\Lambda H(w)$。两个端点不影响比较，例如可在上界加 $-\delta\log(|1+w^2|/2)$ 后送 $\delta\downarrow0$。在 $|w|\le1/2$，$H(w)\le C|w|$。因此在整个 $|t|\le c/(l\Lambda)$ 圆盘上有 $|P(t)|\le C U$，其中 $c>0$ 绝对。再用一次 Cauchy 估计和余项界，
$$
 |Q_n'(t)|\le C l\Lambda U\qquad(0\le t\le c/(2l\Lambda)).                \tag{7}
$$

在 (3) 取 $t\ge h=\delta/(l\Lambda)$，得到 $Q_n(t)\le(5/8) U_{n/2}+2e/h$。在 $[0,h]$ 用 (7) 比较到 $Q_n(h)$，额外代价至多 $C\delta U$。把 $\delta$ 固定到足够小后吸收这一项即得 (5)。当负半轴仅知常数界时，$\Lambda$ 可与 $l$ 同阶，而负半轴损失与 $e$ 同阶时，(7) 只付出 $l$。

## 消去额外的中性项

假设 $x_n$ 无界而 (1) 左侧有限。因 $W(e,v)\ge e$，沿纪录 $e_n\to0$。由[纪录判据 (3)](record.md)，从某个纪录起每个二进长度都是纪录，且 $x_{2n}/x_n\ge8/5$。于是 (5) 在尾段适用。令 $u_n=d_n/s_n$。由于 $a_{2n}\le a_n$ 及 $d_n\to0$，
$$
 u_n=\sum_{i\ge1}\frac{d_{2^{i-1}n}-d_{2^i n}}{s_n}
 \le\sum_{i\ge1}2^{-i} e_{2^i n}.
$$
故 $u_n\to0$，且 $\sum_n u_n L(u_n)<\infty$，在零处按连续性定义乘积。确实，$zL(z)$ 在小区间递增且次可加，将各项分别放大到 $2^{-i}e_{2^i n}[L(e_{2^i n})+i\log2]$ 后交换二进求和即可。又对充分小的 $e,u$，
$$
 e L(e)\log(1+2u/e)\le C[e L(e)+u L(u)] .
$$
$u\le e$ 时直接成立，$u>e$ 时写 $y=\log(u/e)$，用 $(1+y)^2 e^{-y}\le C$。所以 $b_n=v_n+2u_n$ 时 $\sum_n W(e_n,b_n)<\infty$。由 (5) 几何求和，
$$
 \sum_n (1-a_{2n}/a_n)\le\sum_n U_n<\infty .
$$
正数 $a_n$ 的二进比值的无穷乘积为正，与 $\rho=0$ 矛盾，证毕。对于例 (2)，连续纪录上 $\log x_{2^j}\asymp j$，故级数尾项至多 $C(1+\log\log j)/[j(\log j)^{1+\epsilon}]$，确实可和。

在 $\beta=\beta_\chi$，$\rho=0$ 引用[临界零刚度研究稿](../continuity/onset.md)，而 $\sup_n x_n<\infty$ 与原题等价见[自由柱比较](force.md)。以上只证明了必要级数和相应的充分条件。扭角取实数时中层密度可能低于平稳值，实相位增边比较只给出该密度不超过两端对齐时的中层密度。这里没有得到 $v_n$ 对 $e_n$ 的多对数倍控制，也没有证明 (2)。
