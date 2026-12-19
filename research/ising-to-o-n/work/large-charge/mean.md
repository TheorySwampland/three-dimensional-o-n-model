# 在产生刚度纪录的原截面上按平均净荷取谱

固定三维最近邻铁磁 XY 的 $\beta_\chi$。取题设自由侧壁原柱，令 $T=\mathcal T_R=\max_{1\le r\le R}\mathcal T_r$，$N=|B_R|=(8R+1)^2$。以下只讨论 $T$ 充分大时必有的性质。**所有传递能级均在这一截面上**。时间方向按原步长，先在固定 $R$ 上取无限时间。只有用来选择场值的状态方程和用于比较的压强采用全格自由极限。

沿用[谱二阶矩](speed.md)记号，写
$$
 W(v,h)=N F_N(v,h)
 =\log\frac{\|e^{hX/2}e^{vQ_{\rm rot}} K_R e^{hX/2}\|}{\lambda_0(R)} ,
 \quad J(v,h)=\partial_v W(v,h),\quad m(v,h)=m_N(v,h).
$$
这里 $J$ 是时间割面的平均总荷，$m$ 是[完整第二能级](visible.md)与首态的能量差。$E^{\rm lin}$ 记题设零场 $E_q(R)$ 在全部整数之间的线性插值。由荷凸性及固定截面的超线性增长，
$$
 W(v,0)=\sup_{q\in\mathbb Z}\{v q-E_q(R)\},\qquad
 E^{\rm lin}(p)=\sup_{t\in\mathbb R}\{tp-W(t,0)\}.
$$
超线性增长在固定截面可直接用[虚角下界](../lee/spectrum.md)。

## 结论

用全格磁化选 $H>0$ 满足 $H M(H)=T/R^3$。对每个 $0<h\le H/2$ 记 $\epsilon=h/H$。存在只依赖模型的正常数 $a,b,\alpha,C$，使对**所有实数** $p\in I=[\alpha T,2\alpha T]$，方程 $J(v,h)=p$ 有唯一解 $v=v(p)$，并且
$$
 \boxed{\begin{aligned}
 a/R\le v(p)&\le b/R,\\
 0\le E^{\rm lin}(p)+W(v(p),h)-v(p)p
        &\le C\epsilon T/R,\\
 m(v(p),h)^2&\le C\,\frac{\epsilon T}{R}\,v'(p).
 \end{aligned}}                                                       \tag{1}
$$
第二行在整数处直接读出零场荷能量。第三行求平均即给
$$
 \boxed{\quad \frac{1}{|I|}\int_I (R m(v(p),h))^2\,dp
                       \le C\epsilon .\quad}                           \tag{2}
$$
特别取 $h=h_R$ 使 $h_R M(h_R)=R^{-3}$。则 $\epsilon\le T^{-1/2}$。在至少一半长度的平均荷上，$R m(v(p),h_R)\le C T^{-1/4}$。此集合按平均荷取长度，未断言其中含有指定整数。另取 $h=H/T$ 则第二行误差降至 $C/R$，第三行给均方根上界 $C/\sqrt T$（能隙乘过 $R$）。

## 在同一个截面跨越一段荷

先定 $a$。由[主文 (6)](proof.md)，在纪录尺度有 $R(E_q-E_{q-1})\le C_0$ 对 $q-1\le c_0 T$ 成立。取 $q=\lfloor c_0T\rfloor$，$a>C_0+1$，则
$$
 W(a/R,0)\ge c_1 T/R .
$$
记 $D(v)=W(v,h)-W(0,h)$。由[化学势增压的增场单调性](../lee/stiffness.md)，$D(a/R)\ge c_1 T/R$。它还满足 $D(2v)\ge4D(v)$，见[整数流的二倍偏移比较](../continuity/cumulant.md)。

对任意固定 $b_1\ge a$，在 $0\le v\le b_1/R$ 有
$$
 W(v,h)\le \tfrac12 N[g(2b_1/R)+P(2h)]\le C_{b_1} T/R .               \tag{3}
$$
第一步为[联合凸性](../continuity/pressure.md)，第二步用 $P(2h)\le P(H)\le T/R^3$。对 $g$，取 $r=\lfloor R/(2b_1)\rfloor$，由[主文 (7)](proof.md)有 $g(2b_1/R)\le g(1/r)\le C\mathcal T_r/r^3$，再用纪录性。固定 $b_1$ 后只需 $R$ 充分大，由 $T\le C R$ 可保证这点。

按 (3) 取 $b_1=2a$，凸性给 $J(a/R,h)\le C_a' T$。固定 $\alpha>C_a'$，再取 $b=2^k a$，$k$ 固定且足够大。由二倍比较，
$$
 J(b/R,h)\ge D(b/R) R/b\ge 2^k c_1 T/a>2\alpha T.
$$
由[净荷谱 (4)](growth.md)，$\partial_v J>0$，故有所述唯一光滑反函数。再在 (3) 中取 $b_1=2b$ 可给整个区间 $a/R\le v\le b/R$ 上的 $J\le C_b T$。

## 一个场导数控制两项

固定 $v=v(p)$。由联合凸性，对所有实数 $t$，
$$
 W(t,0)\ge W(v,h)+(t-v)p-h\partial_h W(v,h).
$$
因此
$$
 0\le E^{\rm lin}(p)+W(v,h)-vp
 \le h\partial_h W(v,h)
 \le\frac{h}{H-h}\{W(0,H)-W(v,h)+vp\}
 \le C\epsilon T/R.
$$
左侧非负用 $W(v,h)\ge W(v,0)$，这也由 Fourier 非负展开可见。倒数第二步把同一支撑平面用在 $(0,H)$。最后 $W(0,H)\le N H M(H)$。

由[精确 Ward 谱矩](speed.md)，在单个 $v$ 上也有
$$
 \begin{aligned}
 h\partial_h W(v,h)
 &=N\int 4\sinh^2(E/2)\coth(E/2)\,d\nu_v(E)\\
 &\ge m(v,h)^2\,\partial_v J(v,h)
   = m(v,h)^2/v'(p).
 \end{aligned}
$$
这证明 (1)。积分用 $\int_I v'(p)\,dp\le b/R$ 即得 (2)。取 $h_R$ 时，$\epsilon\le T^{-1/2}$ 来自 $M(t)/t$ 不增。以上常数对纪录半径、荷及所选场一致。

相同的场导数还限制穿过这一截面的长路。由[单份流的源端计数](distance.md)，每层的平均源端数不超过 $C\epsilon T/R$，而 $J\ge\alpha T$。因此在 $I$ 的每个平均荷上，都有至少一半净流由两端时间差至少 $cR/\epsilon$ 的开路承担，比例按固定截面自由时间柱极限的下极限解释。

这些是无界纪录的必要条件。要得到原题，足以在 $h_R$ 上排除 (2) 所迫使的慢化，例如证明左侧在大纪录时有正常数下界。带场扇区已互相耦合，不能将 $m(v,h)$ 换成某个 $\gamma_p$。推导依赖的是临界研究稿中也适用于一般正温度的比较部分，尚缺只在临界点成立的反向估计。
