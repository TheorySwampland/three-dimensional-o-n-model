# 普通盒和严格超过三半次幂时三荷达到边界的全部半径

**研究推导，待复核。** 三维最近邻临界自由 XY。记 $G$ 为普通点积二点，$X_R=\sum_{Q_R}G,\ g_r=G(re_1)$，
$$
 k_m(r)=\langle e^{\mathrm i m(\theta_0-\theta_{r e_1})}\rangle,\qquad
 Y_R=\sum_{v\in Q_R}\langle e^{2\mathrm i(\theta_0-\theta_v)}\rangle .
$$
取[普通臂](../ratio/arm.md)的一访概率 $P$。若
$$
           X_R=R^{p+o(1)},\qquad p>3/2,\qquad Y_R=R^{o(1)},          \tag{1}
$$
则在所有整数 $R\to\infty$ 上有
$$
 \boxed{\quad
           g_R=R^{p-3+o(1)},\quad P(Re_1)=R^{-3/2+o(1)},\quad
           k_2(R)=R^{-3+o(1)},\quad k_3(R)=R^{-3-p+o(1)} .
 \quad}                                                             \tag{2}
$$
特别 $k_3(R)g_R=k_2(R)^2R^{o(1)}$。这是[三荷边界幂 (1)](../../embedding/association/third-boundary.md#结论)在已有普通幂次且严格超过三半时的加强，使用[平面三腿](../../embedding/association/third-peak.md)的局部论证。不用任何 Wick 条件。[复返场](strict.md)上的二点指数不保证 (1) 所需的原格点全列指数。

## 纪录的间距与普通臂

记 $x_j=\log_2 X_{2^j}$。对任意固定 $\sigma<p$，$x_j-\sigma j$ 的历史纪录无穷，相邻纪录 $n<n'$ 有 $n'-n=o(n')$。确实
$$
                 x_{n'}-x_n\le \sigma(n'-n)+O(1)
$$
只在最后一步用固定倍增，代入 (1) 即得。以下用 $\sigma=5/4$。每个这样的纪录有 $g_{2^n}\asymp X_{2^n}/2^{3n}$，由外端普通增长及轴向对数凸性。逐点单调插入中间半径，得 (2) 第一式。

写 $t_R=P(Re_1)/g_R$。对 $5/4$ 纪录 $n$ 用[任意跨度的跨壳比较 (1)](../../embedding/association/transit.md#结论)，内端取固定指标。该文的 $B_{i,n}=2^{o(n)}$，由 $Y$ 及[单臂平方和比较](../../xy-threshold/dormant/residence.md#盒和与检测)，超出 $n$ 的项带固定几何折扣。又
$$
           \max_{0\le i\le n}(x_i-3i/2)=(p-3/2)n+o(n).
$$
故 $\log_2 t_{2^n}\ge -(p-3/2)n-o(n)$。反向由单臂平方和比较及位置单调性有 $P(Re_1)\lesssim R^{-3/2}\sqrt{Y_R}$。因而 (2) 第二式成立于全部纪录，再由单调性及纪录间距得到全列结论。于是
$$
                   \log_2 t_{2^j}=-(p-3/2)j+o(j).                  \tag{3}
$$

## 在指定半径的稍外侧迫使一次下降

固定充分小的 $\delta>0$。任给充分大的 $n$，取 $5/4$ 纪录 $s$ 和 $t$ 满足
$$
       s=(1+\delta)n+o(n),\qquad t=(1+\delta+\delta^2)n+o(n).
$$
这由间距结论保证。由 (3)，$t_{2^t}/t_{2^s}\to0$。因此可用[平面上的窗口 (5)](../../embedding/association/third-peak.md#平面上的窗口)，继而用该文[窄带以外的三荷下界 (7)](../../embedding/association/third-peak.md#在窄带以外隔离三荷)。这里说明这两步的量词。该文全篇的主命题还假设全尺度 Wick，但 (5) 用的是两端磁纪录和普通臂比的实际下降。(7) 只在 (5) 之外要求
$$
 B=1+\sup_{j\ge0}2^{-q\,{\rm dist}(j,[s,t])}\,2^{3j/2}P(2^je_1)<\infty ,
 \quad m=\lceil C_0(1+t-s+\log_2 B)\rceil,\quad s\ge2m,
$$
$0<q<1/4$ 和 $C_0$ 固定。由此前全列估计，$\log_2 B=o(n)$。因此 $m=C_0\delta^2 n+o(n)$，先取 $\delta$ 充分小，便有 $s-2m\ge n$。在 $j=s-m$ 得
$$
           2^{3j}\sqrt{k_3(2^j) g_{2^j}}\ge2^{-Cm}.
$$
由轴向单调性，
$$
      \liminf_{n\to\infty}\frac1n
           \log_2\big(2^{3n}\sqrt{k_3(2^n)g_{2^n}}\big)
                       \ge-3\delta-CC_0\delta^2 .
$$
送 $\delta\downarrow0$。相反方向对每个整数半径均有
$$
                R^3\sqrt{k_3(R)g_R}\le R^3 k_2(R)\lesssim Y_R
$$
由[反向核乘积界](../../switch/background.md#定理)及位置比较即可。最后以单调性插入二进半径之间的整数，就有 (2) 余下两式。
