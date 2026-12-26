# 用磁质量唯一选取热侧温度

**研究推导，待复核。** 三维最近邻、零场、全格自由 XY。此页 $0<\beta<\beta_\chi$，$G_\beta(x)=\langle s_0\cdot s_x\rangle_\beta$ 是点积，$m=m(\beta)$ 是[轴向磁质量](threshold.md)，$\chi=\sum_x G_\beta(x)$。设 $\Pi_n=\{x\in\mathbb Z^3:x_t=n\}$，记
$$
 H_n=\sum_{x\in\Pi_n}G_\beta(x),\qquad
 a=a(\beta)=\lim_{n\to\infty} e^{mn} H_n .
$$
则 $a$ 存在，且
$$
 \boxed{\quad
 1\le a\le \chi\tanh(m/2),\qquad
 (\cosh m-\operatorname{sech}m)a\le -m'(\beta)
                   \le (2+\cosh m)a \quad\text{几乎处处} .
 \quad} \tag{1}
$$
第一对界在每个温度成立。$m$ 在 $(0,\beta_\chi)$ 局部双 Lipschitz，连续严格递减，值域 $(0,\infty)$。因此每个 $R,\mu>0$ 唯一决定
$$
            \boxed{\ \beta_R(\mu)=m^{-1}(\mu/R)\ .\ }              \tag{2}
$$
$R\to\infty$ 时 $\beta_R(\mu)\uparrow\beta_\chi$，在正 $\mu$ 紧区间一致。不需要热臂指数、临界场的唯一性或磁化起点的识别。

## 整层谱的原子

按[自由态的层谱](../../../ising-to-o-n/work/infrared/scale.md#频率比较)，$H_n=\int_{[0,1]}v^{|n|}\,d\rho_\beta(v)$，$0^0=1$。因 $G_\beta(ne_t)\le H_n$ 且 $G_\beta(x)\le e^{-m|x|_\infty}$，有 $H_n\le C_\beta(1+n)^2 e^{-mn}$，故支撑上端正是 $e^{-m}$。于是 $e^{mn}H_n\downarrow a=\rho_\beta(\{e^{-m}\})$。将 $H_n\ge a e^{-m|n|}$ 求和得 (1) 的 $a$ 上界。

取一份有源流及一份真空流，应用[双流一访 (1)](../../../ising-to-o-n/work/switch/background.md#定理)的零背景版本。从 $0$ 到 $y\in\Pi_{n+k}$ 的开迹必经 $\Pi_n$，对该层求访问并集界给
$$
 G_\beta(y)\le\sum_{x\in\Pi_n}G_\beta(x)G_\beta(y-x),
 \qquad H_{n+k}\le H_n H_k\qquad(n,k\ge1).
$$
先在有限自由盒使用，再由增边单调及全格可和性传递。重复取 $n$ 的整数倍，再取指数率得 $H_n\ge e^{-mn}$，从而 $a\ge1$。这里出现的是**零横动量的层谱原子**，未证明它与更高谱有正间隙。与[正场高阶矩提取谱原子](../../../ising-to-o-n/work/large-charge/atom.md)相比，零场下可直接取整层和的远距极限。

## 温度导数的两侧

格点名也用作相应位置的一单位荷，$C(p)=\langle e^{i p\cdot\theta}\rangle_\beta$。对任意两点 $u,v$ 和无向边 $ij$ 置
$$
 Z=C(i+j-u-v),\qquad P=G_\beta(i-u)G_\beta(j-v),\qquad
 Q=G_\beta(i-v)G_\beta(j-u).
$$
由[四腿行列式 (3)](../../../ising-to-o-n/work/large-charge/disorder.md#零场四腿)、[能量比较 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)和[带电配对](../../../ising-to-o-n/work/loop/overlap.md)，有
$$
 \frac{(P-Q)^2}{2Z}
   \le \operatorname{Cov}_\beta(s_u\cdot s_v,s_i\cdot s_j)
   \le Z/2\le (P+Q)/2.                                               \tag{3}
$$
在全格图 $Z>0$。在固定 $\beta$ 紧区间 $I\subset(0,\beta_\chi)$ 内，有限自由盒的各项协方差均由 $\beta=\max I$ 的全格 $(P+Q)/2$ 支配。故有限图对 $\beta$ 积分再穷竭，可将 $H_n'$ 写成逐键协方差和，等式按局部绝对连续及几乎处处导数理解。对有界层号 $n$，对 $y\in\Pi_n$ 和所有边的求和都由此支配，实际上总量至多 $3\chi(\max I)^2$。

令 $i=te_t$，$j=i+e_d$，对 $u\in\Pi_0,\ v\in\Pi_n$ 求和记
$$
 Z_d(t,n)=\sum_{u,v}C(i+j-u-v),\qquad
 P_d(t,n)=H_t H_{n-t-\mathbf1_{d=t_{\rm ax}}},\qquad
 Q_d(t,n)=H_{t+\mathbf1_{d=t_{\rm ax}}} H_{n-t}.
$$
这里 $t_{\rm ax}$ 表示时间方向，$t$ 单独作变量时是整层编号。用横向平移把固定端 $u=0$、整层 $v$ 和整层边的求和化为上述固定边和两整层端点。$P_d,Q_d$ 即 (3) 的 $P,Q$ 的层和。利用 Cauchy–Schwarz 保留行列式的有向差，
$$
 \sum_{t=0}^{n-1} \frac{(H_tH_{n-t-1}-H_{t+1}H_{n-t})^2}
                              {2Z_{t_{\rm ax}}(t,n)}
 \le H'_n\le \tfrac12\sum_{t\in\mathbb Z,d} Z_d(t,n)
 \le \tfrac12\sum_{t\in\mathbb Z} H_t
             \left(4H_{n-t}+H_{n-t-1}+H_{n-t+1}\right).             \tag{4}
$$
左端只用了法向键。$Z_{t_{\rm ax}}$ 可先放大为 $P_{t_{\rm ax}}+Q_{t_{\rm ax}}$。

## 先积分再取指数率

固定 $\beta$。当 $t,n-t$ 同时趋于无穷，$P_{t_{\rm ax}}/H_n\to ae^m$，$Q_{t_{\rm ax}}/H_n\to ae^{-m}$，其余两方向两项均趋 $a$。因为 $H_n\ge e^{-mn}$、$H_t\le H_0 e^{-m|t|}$，所有层比在 $0\le t\le n$ 一致有界，两端外有可和的几何尾，常数在 $I$ 上可统一。故 (4) 除以 $n H_n$ 后，放大分母的下界和最右上界分别趋于
$$
 \frac{a(e^m-e^{-m})^2}{2(e^m+e^{-m})},
 \qquad \frac a2(4+e^m+e^{-m}).
$$
对任意 $b<c$ 属于 $I$，在 $[b,c]$ 上积分后用支配收敛，夹住的是 $m(b)-m(c)$。两侧界在 $I$ 上分别有正下界和有限上界，故 $m$ 局部双 Lipschitz，并得 (1)。

$\beta\downarrow0$ 时[逐步展开 (5)](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)给 $G_\beta(ne_t)\le(3\beta)^n/(1-3\beta)$，故 $m\to\infty$。$\beta\uparrow\beta_\chi$ 时，若 $m$ 有正下界，则 $G_\beta(x)\le e^{-m|x|_\infty}$ 与逐点左连续性将给临界可和，矛盾。结合 (1) 证明 (2)。
