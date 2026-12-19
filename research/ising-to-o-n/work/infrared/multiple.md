# 多荷温度行列式与倍荷指数

考虑[荷二点态下界](harmonic.md)的三维零场 XY 自由态。对整数 $m\ge1$ 写

$$
 G_m(x)=\langle z_0^m \bar z_x^m\rangle,\qquad
 g_m(n)=G_m(n e_1),\qquad
 p_m=\lim_{n\to\infty}\frac{-\log g_m(n)}{\log n}
$$

最后一个记号只在极限存在时使用。以下为温度带上的必要条件。存在一个满测度集 $S\subseteq[\beta_\chi,\beta_m]$，同时对所有 $m\ge1$ 成立如下结论。若 $\beta\in S$，且该温度处 $p_m,p_1$ 存在，则

$$
 \boxed{\qquad
 \limsup_{n\to\infty}\frac{-\log g_{2m}(n)}{\log n}
 \ \le\ 5p_m-m p_1-2 .
 \qquad}                                                                  \tag{1}
$$

这条界在 $m=1$ 时是 $4p_1-2$。与直接的倍荷界 $4p_m$ 相比，(1) 在 $p_m<m p_1+2$ 时较强。若两阈值相等，满测度断言在这个单点区间不给结论。本文没有证明指数存在。

## 转动 $m$ 个端头

用 $C(P)=\langle e^{iP\cdot\theta}\rangle$ 表示归一化荷积分。先在有限连通正边图上工作。对 $h=m(x-y)$ 和 $e=uv$，令

$$
 H_e=\operatorname{Cov}(\cos(h\cdot\theta),s_u\cdot s_v),\qquad
 V_l(a)=C(ma-(m-l)u-lv),\quad 0\le l\le m .
$$

则在 $J_e$ 有统一正下、上界时，

$$
 \big(V_0(x)V_m(y)-V_m(x)V_0(y)\big)^2
 \le C_m H_e\, C(mx+my-2mu).                                                \tag{2}
$$

证明在[双副本行列式](sharpness/charge.md#有限图的行列式界)中保留 $h$，取
$P_l=mx+my-(2m-2l-1)u-(2l+1)v$。用 $A_{P_l}$ 和两种 $A_{h\pm(u-v)}$ 的差作 Cauchy–Schwarz，得

$$
 \big(V_l(x)V_{l+1}(y)-V_{l+1}(x)V_l(y)\big)^2\le 2H_e C(P_l).
$$

因 $P_l$ 与 $h\pm(u-v)$ 逐坐标同奇偶，两个内积恰是式中两乘积。由[有界移荷](sharpness/charge.md#移动有限个单位荷)，$C(P_l)\le C_m C(mx+my-2mu)$，各 $V_l(a)$ 也与 $V_0(a)$ 两边可比。对 $V_l(x)/V_l(y)$ 的相邻差相加，乘 $V_0(y)V_m(y)$，即得 (2)。保持固定格点标签送自由极限有效。

## 镜像的多荷拆点

以下 $x=0,y=L e_1$，$u$ 的第二坐标至少为 $2d$，$d\ge1$ 是整数。对 $x_2=d$ 反射，记 $x',y'$ 为 $x,y$ 的镜像。则

$$
 C(mx+my-2mu)^2\le C_m\,g_{2m}(2d)\, g_m(2d)\, g_1(2d)^m .                 \tag{3}
$$

事实上，把重荷 $2mu$ 与两个 $m$ 荷分开，反射 Cauchy–Schwarz 的首因子至多为 $g_{2m}(2d)$，第二因子为 $C(mx+my-mx'-my')$。

按[复 Wick 上界的证明](../loop/overlap.md)，将第二因子的电荷与真空合并。在和向层加全部有标号外腿，均匀配对。选出从 $x$ 的 $m$ 条正腿走出的全部开迹，设其抵达负腿的标签集为 $D$。在和向层反转这些迹及其外腿，差向层不动。固定 $D$ 后可以反转回来。故第二因子至多为

$$
 \sum_{D}\ C(mx-D)\,C(my-D^c).
$$

式中将标签集也当成端点带重数的和。$D$ 遍历 $2m$ 条负腿的所有 $m$ 元子集，$D^c$ 为余集。不需要每组正腿都只通到一个负荷位置。

再对 $x_2=d$ 反射，$C(mx-D)^2$ 至多为 $g_m(2d)$ 乘 $D$ 与其镜像所构成的荷积分。后者由普通复 Wick 上界至多为 $m!g_1(2d)^m$，因为每一对正负腿都相距至少 $2d$。$C(my-D^c)$ 同样。于是得到 (3)。这一做法没有把 $z^m$ 当成自身满足 Wick 上界的基本场。

## 导数与角向窗口

对单个有限 $m$，$g_m$ 沿轴向为正、不增且对数凸，另有

$$
 g_1(n)^{m^2}\le g_m(n)\le m!g_1(n)^m .
$$

下界用[两份独立图上的 Ginibre 比较](charged.md#证明)给出的
$g_{l+1}(n)g_{l-1}(n)\ge g_l(n)^2g_1(n)^2$ 循环，上界为复 Wick。因 $g_1(n)\gtrsim n^{-2}$，所有固定 $m$ 在整个温区上都有多项式下界。如在此区间对 $\log g_m(2^k)$ 的温度微分积分，其总增量至多 $O_m(k)$。因此除了零测集，在每个温度上对所有 $m$ 同时有

$$
 \sum_e H_e \le C_{m,\beta} k^3 g_m(2^k)
 \qquad(x=0,\ y=2^k e_1).
                                                                            \tag{4}
$$

这里先在有限盒微分，所有单边项非负。只取有限组边、送热力学极限、取全部边，再将第 $k$ 个积分除以 $k^3$ 后求和即可。增量估计用自由态的多项式下界，故向无限格过渡先于对 $k$ 的求和。

固定这样的温度。若 $p_m$ 存在，必有 $m\le p_m\le2m^2$。对 $|z|_\infty\le n/10$，$z_1=0$，有

$$
 |G_m(n e_1+z)-g_m(n)|\le C |z|_1 g_m(\lfloor c n\rfloor)/n .              \tag{5}
$$

为验证，先在 $n e_1$ 附近用 $e_1,e_1+e_2,e_1+e_3$ 的沿向一步差。关于坐标面和面对角面的反射内积中，差分对应 $(1-T)T^b$，$T$ 为沿法向平移的正压缩，$b\asymp n$。可先把两侧各向内移 $\lfloor n/100\rfloor$ 步再取中间面反射，移动方向的投影始终为 $n$ 的固定倍数以上。故由 $\|(1-T)T^b\|\le C/n$，每个差受 $C/n$ 乘两个自镜像关联的几何平均控制。自镜像项为距离至少 $c n$ 的荷 $m$ 二点函数，至多为 $g_m(\lfloor c n\rfloor)$，这是再用最大坐标的中垂面反射 Cauchy–Schwarz。最后沿三个整格基方向及其反向走 $O(|z|_1)$ 步即得 (5)。这是[电流正则化](decay.md#空间正则化)中同一反射谱论证，不需要 $G_m$ 自身逐坐标单调。

## 沿走廊求和

固定 $0<\epsilon<1/8$，取 $L=2^k$，$h=\lceil L^{1-\epsilon}\rceil$，$d=\lceil L^{1-2\epsilon}\rceil$，$x=0,y=L e_1$。在每条 $u=t e_1+z$、$2d\le z_2\le3d$、$0\le z_3\le d$、$z_1=0$ 的直线上取 $h\le t\le L-h$，令

$$
 A_t=G_m(u),\quad B_t=G_m(u-y),\quad a_t=A_t/(A_t+B_t).
$$

由 (5)，在整段上一致有 $A_t=(1+o(1))g_m(t)$ 和 $B_t=(1+o(1))g_m(L-t)$，因为 $g_m(\lfloor c t\rfloor)/g_m(t)=t^{o(1)}$。因此 $a_h\to1,a_{L-h}\to0$，且 $A_t+B_t\ge L^{-p_m-o(1)}$。行列式绝对值为
$(A_t+B_t)(A_{t+1}+B_{t+1})|a_t-a_{t+1}|$，沿线求和再用 Cauchy–Schwarz，得其平方和至少为 $L^{-1-4p_m-o(1)}$。共有至少 $d^2$ 条线。

合并 (2)–(4)，

$$
 d^2 L^{-1-4p_m-o(1)}
 \le L^{-p_m+o(1)}\sqrt{g_{2m}(2d)g_m(2d)g_1(2d)^m}.
$$

依次取 $k\to\infty$、$\epsilon\downarrow0$，得到 (1)。在第一步中，每个固定 $\epsilon$ 对应的 $2d$ 是倍率有界的增长列，$g_{2m}$ 沿轴向不增，故可以取全部整数半径的上极限。

## 全温区与全尺度的点态形式

还有一个无需指数存在的结论，利用[所有谐波的同侧比较](reflection.md)。固定 $a>0$，取 $a\le\beta<\gamma\le\beta_m$。写 $g_{m,s}$ 为温度 $s$ 的轴向荷 $m$ 二点，$r\ge1$ 为整数。则

$$
 \boxed{\qquad
 \sqrt{g_{2m,\gamma}(r) g_{1,\gamma}(r)^m}
 \ \ge c_{a,m}(\gamma-\beta)
       \sup_{n\ge128r} n\,g_{m,\beta}(n)^{5/2}.
 \qquad}                                                                   \tag{6}
$$

为证明，采用[荷二点态证明](harmonic.md#将重荷单独放在反射面另一侧)的 $R\ge16r,y=4R e_1,z,d,u,v$，在 $s\in[\beta,\gamma]$ 记 $A_t=G_m(u)$，$B_t=G_m(y-u)$。设

$$
 g_m(8R)\le 2^{-2/5}g_m(4R).
$$

(3) 的拆点证明改在 $x_2=z_2-r/2$ 作反射。重荷的镜像距离是 $r$，其余镜像对距离 $2z_2-r\ge d\ge r$，故

$$
 C(mx+my-2mu)^2
 \le C_m\,g_{2m}(r)g_m(2z_2-r)g_1(2z_2-r)^m
 \le C_m\,g_{2m,\gamma}(r) A_0\,g_{1,\gamma}(r)^m.
$$

由同侧比较，$A_t$ 不增、$B_t$ 不减，$A_0\ge g_m(d)$。由轴向对数凸，$A_{2R}\le 2^{-3/20} A_0$，且 $B_0^2 A_0\ge g_m(4R)^3$，计算与荷二点态证明相同。在 (2) 沿每条线求和，行列式之和至少 $c B_0 A_0$，其平方和至少 $c B_0^2 A_0^2/R$。因此对全部直线和相应的有限边集求和，得几乎处处

$$
 \frac d{ds} g_{m,s}(4R)
 \ge \frac{c_{a,m} R\,g_{m,s}(4R)^{7/2}}
           {\sqrt{g_{2m,\gamma}(r)g_{1,\gamma}(r)^m}} .
$$

这里 $B_0^2 A_0^{3/2}\ge g_m(4R)^{7/2}$，正是保留一个端点镜像因子带来的幂次。令 $M(s)=\max_{R\ge16r} R^{2/5}g_{m,s}(4R)$，由 $g_m\le m!g_1^m$ 与红外界，整个温区只需比较有限项。最大项自动满足所用的尺度条件。代入上式，$M'$ 至少为 $c_{a,m}M^{7/2}$ 除以 (6) 的左侧。对 $-M^{-5/2}$ 积分并取 $R=\lfloor n/4\rfloor$，即得 (6)。特别地，若在一段温度上指数存在，$p_m$ 左连续之处便直接有 (1)。前文独立论证允许在单个满测度集温度上仅假设该点处的指数存在。

## 有预测界时的固定尺度积分

引入[从近反射范数控制远预测](../continuity/prediction.md)后，不必选择最大点，亦可保留对整段温度的积分。对 $a\le\beta<\gamma\le\beta_m$、$R\ge16r$，有

$$
 \begin{aligned}
 g_{1,\beta}(4R)^{-2}-g_{1,\gamma}(4R)^{-2}
   &\ge c_a R\int_\beta^\gamma g_{2,s}(r)^{-1/2}\,ds,\\
 g_{m,\beta}(4R)^{-5/2}-g_{m,\gamma}(4R)^{-5/2}
   &\ge c_{a,m}R\int_\beta^\gamma
       \big[g_{2m,s}(r)g_{1,s}(r)^m\big]^{-1/2}\,ds .
 \end{aligned}                                                             \tag{7}
$$

实际上取单点实观测 $\cos(m\theta_0)$，六个方向的反射平方范数都是 $g_{m,s}(2l)/2$。该预测估计要求全态平移混合，$0<s\le\beta_m$ 时可用[固定内区混合](../ising-ii/mixing.md)，不需要所有温度的混合率一致。由统一的谱锥常数，存在固定偶数 $D>4$，对全部 $m,s,R$ 均有 $g_{m,s}(DR)\le g_{m,s}(4R)/2$。轴向对数凸给

$$
 g_{m,s}(2R)\le 2^{-3/(2(D-4))} g_{m,s}(R/2).
$$

这一固定倍率的差正好替代 (6) 证明中的尺度假设。保持当前温度 $s$ 的分母，得该证明末尾的微分界；$m=1$ 另可用[单荷的直线估计](harmonic.md#将重荷单独放在反射面另一侧)得到较强的第一式。最后对两个负倒数幂积分，单调性允许保留奇异增量。

特别在 $m=1$，$a\le\beta<\gamma\le\beta_m$，$D>0$ 固定，温度集的长度满足

$$
 \left|\left\{s\in[\beta,\gamma]:
      g_{2,s}(r)\le D^2 R^2 g_{1,\beta}(4R)^4\right\}\right|
 \le C_a D .
$$

这个估计追踪同一外距 $4R$ 在一整个温区内的荷二分母，(6) 则只取了上端点。两种估计的尺度常数与温度无关。
