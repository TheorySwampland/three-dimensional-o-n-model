# 增大正场时指数质量的变化与远端路径的集中

三维最近邻 XY 取 $\beta=\beta_\chi$，全格读数先取自由极限。采用[两长度比较](length.md)的正场量
$$
 M=M(h),\quad \chi=M/h,\quad m=m_T(h),\quad
 \xi^2=\frac1{2\chi}\sum_x x_1^2 K_h(x),\quad
 \rho=hM\xi^2,\quad w=1/(m\xi).
$$
距离取最大模。下文给出一种去掉尺寸对数的充分条件，只涉及一条开路上不同位置的访问。尚未证明该条件在临界点成立。

## 无条件估计

固定 $B>1$，$0<h\le1/B$。有
$$
 \boxed{\quad
 0\le m_T(Bh)-m_T(h)\le C_B\chi M^2 m_T(h).
 \quad}                                                               \tag{1}
$$
还可保留每次削弱所处位置与当时实际磁化。为此从原点运行[正场吸收过程](absorption.md)，给定终点 $Z$ 满足 $E_t=\{Z_1\ge t\}$。每次到达 $z_n$，包括终止时刻，先读取削弱参数 $p^n$，再取本步的标记。令
$$
 \ell_n=m_{p^n,h}(z_n)/M,\qquad
 r_n=p^n_{z_n}-p^{n+1}_{z_n},\qquad
 D=\sum_n r_n\ell_n .
$$
$p$ 图的边为 $\beta p_i p_j$，实场为 $hp_i$，$m_{p,h}$ 是纵向磁化。终止时也保留最后标记。每个位置处的 $r_n$ 之和至多一。

路径律在大有限自由盒中定义。先固定 $h,t$，取盒充分大，再令 $t\to\infty$。以下条件概率趋一指取此顺序的下极限。存在只依赖模型的 $C_0$，使以趋一的条件概率有
$$
 \#\{n\}\le C_0\chi m t,\qquad
 D\ge \frac{(m_T(Bh)-m)t}{C_B M^2}.                                  \tag{2}
$$

另定义只用实际场曲线的一臂读数
$$
 d_s=\min\left\{1,\inf_{0<u\le1}
    \left[\frac{M(uh)}{M(h)}+\frac{\xi^2}{u s^2}\right]\right\},
 \qquad s\in\mathbb N.
$$
给 $0<\varepsilon\le1$，称 $\ell_n\ge\varepsilon$ 的时刻为高磁化时刻。存在绝对模型常数 $C_1$，若 $b=\log(\varepsilon/(C_1d_s))>0$，则以趋一的条件概率有
$$
 \boxed{\quad
 \{z_n:\ell_n\ge\varepsilon\}\ \text{可被至多} 1+3mt/b\ \text{个半径}\ 12s\ \text{的盒覆盖。}
 \quad}                                                               \tag{3}
$$
盒心可直接选为按路径顺序发现的高磁化位置。事实上若在发现一处后，只在首次遇见距它超过 $12s$ 的高磁化位置才重新选中心，所需中心数也满足 (3)。同一个盒可以在两次记录中重复出现。

## 比较整条路径的两个场

按[单点删减](deletion.md)的标记权，固定图及全部记录，路径概率密度从场 $h$ 改成 $Bh$ 时的比是
$$
 \frac{B m_{\mathbf1,h}(0)}{m_{\mathbf1,Bh}(0)}
 \exp\{P(p^{\rm end})-P(\mathbf1)\},\qquad
 P(p)=\log Z_p(Bh)-\log Z_p(h).
$$
这里只改变终止项的显式场因子与配分比，逐步配分比连乘抵消。预因子由 Ward 及横向核随场下降至少为一。

$P$ 对每个 $p_i$ 不减，且按[正场逐步削弱 (3)](../lee/transverse.md)先把低场降至零，
$$
 0\le\partial_{p_i}P(p)
 \le m_{p,Bh}(i)\left[Bh+\beta\sum_{j\sim i}p_j m_{p,Bh}(j)\right].
$$
事实上分子与分母的普通边点积增量至多是高场相对于零场的点积增量，后者由纵向截断及横向响应比较控制在两端高场磁化乘积之下。对第 $n$ 步的整个插值区间，$i=z_n$，有
$m_{p,Bh}(i)\le B m_{p,h}(i)\le B M\ell_n$，其它磁化至多 $BM$。由 $h\le C M$，积分得到
$$
 P(\mathbf1)-P(p^{\rm end})\le C_B M^2 D .
$$
因而
$$
 \Pr_{Bh}(E_t)\ge
 \Pr_h(E_t)\,\mathbb E_h[\exp(-C_B M^2D)\mid E_t].                   \tag{4}
$$

固定正场 $a$ 时，自由穷竭给 $\Pr_a(E_t)\to \chi(a)^{-1}\sum_{x_1\ge t}K_a(x)$，用[吸收概率界](absorption.md)的一致尾即可。后者按平面正谱的指数率恰为 $m_T(a)$。故在 $\Delta=m_T(Bh)-m>0$ 时，(4) 给
$$
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 \Pr_h\left(D<\Delta t/(2C_BM^2)\mid E_t\right)
 \le e^{-\Delta t/2+o(t)} .
$$
$\Delta\ge0$ 由横向核随场下降，等于零时不需估计。每次立即停止的条件概率至少 $c/\chi$，故总访问次数过 $C_0\chi mt$ 的无条件概率至多 $e^{-3mt}$，只需 $C_0$ 足够大及 $t$ 大。除以 $\Pr_h(E_t)$ 就得到 (2)。又 $D$ 不超过总访问次数，故有 (1)。

## 用有限实场控制离开后再遇高磁化的概率

记 $Q_s=[-s,s]^3$。令 $F_{5s}$ 是仅在 $Q_{5s}$ 外施加齐次场 $h$ 时，原点的全格磁化。对任意 $0<u\le1$，
$$
 F_{5s}\le M(uh)+ C\rho/(uh s^2).                                    \tag{5}
$$
确实，令 $a=uh\mathbf1_{Q_s}$，$v=h\mathbf1_{Q_{4s}^c}$，都先限制在大自由盒内。在极限中，对 $y\in Q_s$，保留 $y+Q_{5s}$ 以外的场即得 $m_{a+v}(y)\ge F_{5s}$。另一方面 $(K_{a+v}a)_y\le m_a(y)\le M(uh)$，故按 Ward，
$$
 uh |Q_s| [F_{5s}-M(uh)]\le a^{\mathsf T}K_{a+v}v.
$$
右侧是两标签角曲率。取标签速度在 $Q_s$ 为一、$Q_{4s}^c$ 为零，使用支撑在 $Q_{3s}$、Lipschitz 常数至多 $1/s$ 的插值。按[相位二次型单调性](../lee/phase/rayleigh.md)补满齐次场 $h$，对每个位置用所选速度，再送全格极限，得到上界
$$
 \frac{h^2}{2}\sum_{x,z}K_h(z)(f(x+z)-f(x))^2\le C s \rho .
$$
这里对每个 $z$ 至多 $C s^3$ 个差非零，核具有统一指数尾。此即 (5)，从而 $F_{5s}/M\le C d_s$。

在任一实际到达时刻 $n$，当前位置为 $x$，给定当时信息 $\mathcal F_n$。条件终点律给
$$
 \Pr_h(|Z-x|>5s\mid\mathcal F_n)
   \le F_{5s}/(M\ell_n).
$$
这是因为将条件终点律在远处求和，再从横向核中去掉内盒的场，所得分子按 Ward 正是当前削弱图上仅留远端场的磁化。增边增场至全格后用 (5)。在高磁化时刻它至多为 $\theta=C d_s/\varepsilon$。

设 $\sigma$ 是高磁化时刻的一个停时，$\sigma'$ 是其后第一次遇见距 $z_\sigma$ 超过 $12s$ 的高磁化位置。若 $\sigma'$ 有限，则按 $\mathcal F_{\sigma'}$ 的条件概率至少 $1-\theta$，终点在 $z_{\sigma'}+Q_{5s}$，故在 $z_\sigma+Q_{5s}$ 外。因此
$$
 \Pr(\sigma'<\infty\mid\mathcal F_\sigma)\le\theta/(1-\theta).
$$
增大 $C_1$ 使 $b>0$ 时右侧至多 $e^{-b}$。从第一次高磁化时刻起递推，在未给定 $E_t$ 的律上，若需多于 $1+3mt/b$ 个中心，其概率至多 $e^{-3mt}$。除以远端概率即得 (3)。

## 端点幂律下的必要条件

只在本节加上未证的两个条件
$$
 Q=h M\xi^3\le C,\qquad G(x)\le C(1+|x|)^{-3/2}.                       \tag{6}
$$
若目标刚度无界，则存在一列趋零的固定场 $h$，有 $w\to\infty$，且下述现象在每一个充分小的列内场出现。取 $s=\lceil\sqrt w\,\xi\rceil$，以趋一的远端条件概率，可以用至多 $1+Cmt/\log w$ 个半径 $12s$ 的盒覆盖至少 $c\chi m t$ 个**不同的**高磁化访问点。并且其中至少 $c'\chi m t$ 个不同点来自各自含有至少 $c''\chi\log w$ 个不同高磁化点的盒。这里 $\varepsilon>0$ 是固定常数，盒在轴向的投影总长度至多
$$
 C s+ C t/(\sqrt w\log w).
$$
这个长度在先送 $t\to\infty$、再沿场列取极限时占比趋零。

为证，由[首达前远端磁化](farfield.md)在 (6) 下的预备估计，$M\asymp h^{1/3}$，$\xi\asymp h^{-4/9}$，$\chi M^2\asymp1$。于是 $s\ge\xi$ 时在 (5) 中取 $u=(\xi/s)^{3/2}$，得 $d_s\le C\sqrt{\xi/s}$。由[长度与纪录的比较 (2)](length.md)，无界刚度迫使 $w$ 无界。按正场连续性，对 $h_j\downarrow0$，在各紧区间 $[h_j,h_0]$ 取 $w$ 最大点 $h$，可使这些点趋零、$w\to\infty$。固定 $B$ 足够大，有
$$
 \frac{m_T(Bh)}{m_T(h)}
  =\frac{w(h)\xi(h)}{w(Bh)\xi(Bh)}\ge c B^{4/9}\ge2 .
$$
先取这样的 $B$，再由 (2) 取小常数 $\varepsilon$，得
$$
 \sum_{\ell_n\ge\varepsilon} r_n
 \ge D-\varepsilon \#\{n\}\ge c\chi mt .
$$
同点权和至多一，故不同点数也至少如此。现在 $b\ge c\log w$，(3) 给所需盒数。每个点只分配给一个包含它的盒。删除分得的点少于 $c''\chi\log w$ 的盒，取 $c''$ 足够小，先定场后送 $t$ 趋于无穷，至多损失一半点。投影长度界由 $ms\le C/\sqrt w$ 得到。

(1)–(5) 无须 (6)，也适用于其它固定正逆温度。临界性用于最后一节的磁化与长度尺度及纪录归约。即使接受 (6)，这里只证明快速质量增长迫使高磁化访问集中，仍需排除在宏观投影占比很小的盒族里出现如此多不同访问点。
