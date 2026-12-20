# 扣除全部早期尺度后的混合泡图

**研究稿，待复核。** 在三维最近邻零场铁磁 XY 的自由磁化率阈值 $\beta_\chi$，取[混合下界](mixedbubble.md)和[单端桥比较](ordinarybubble.md)中的三个核。写 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$P(x)$ 是普通单份物理流从原点到无穷的配对链访问 $x$ 的概率。先取自由盒穷竭，再送远端至无穷。$|x|$ 用最大范数。令 $g(r)=G(re_1)$，$k(r)=K(re_1)$，$X_r=\sum_{|x|\le r}G(x)$，
$$
 B=\sum_{R^\alpha<|x|\le R}G(x)^2,\qquad
 J=\sum_{R^\alpha<|x|\le R}K(x),\qquad
 I=\sum_{R^\alpha<|x|\le R}P(x)^2 .
$$
三个量均依赖 $R,\alpha$。$I$ 是两条独立普通单端链在此环带的平均交点数。

## 定理

沿所有整数半径，有
$$
 \boxed{\qquad
         \frac{B^3\min\{I,J\}}{(\log R)^4}\longrightarrow\infty
                \qquad (0<\alpha<3/7).
 \qquad}                                                            \tag{1}
$$
更一般地，若 $\limsup\log X_R/\log R\le3/2+\sigma$，$0\le\sigma\le1/2$，则可以取
$$
             0<\alpha<\frac1{4/3+2\sigma}.                          \tag{2}
$$
所以若按方差归一的每个磁场标度极限四点都满足 Wick 分解，由[行列式定理](conedrop.md)可取任意 $\alpha<3/5$。若 $\sigma=0$，下面还将 (2) 扩大到全部 $0<\alpha<1$。这些是上界指数的推论，(1) 本身只用自由态红外上界给出的 $\sigma=1/2$。

式 (1) 比整球结论多要求两个因子都不计早期尺度。为处理 $J$，必须避免直接用[近腿上界](nearleg.md)引入内层全部荷二质量。下面把终点放回一个有限的格点，在足够多的尺度分别使用真实的荷二轴值。

## 选有界倍比的尺度

以下证明对 $D=I$ 与 $D=J$ 各做一次。写 $R\in[2^n,2^{n+1})$，$m=\lceil\alpha\log_2 R\rceil+12$。给定 (2)，取
$$
            (4/3+2\sigma)\alpha<\beta_0<1 .
$$
反设在无穷列上 $B^3D\le C n^4$。有
$$
      B/n\to\infty,\quad D/B\to0,\quad
      D\ge 2^{-\alpha n-o(n)},\quad B\le 2^{\alpha n/3+o(n)}.         \tag{3}
$$
第一式用[扣除内壳 (2)–(3)](strictreflection.md)，因为 $\alpha<1/(1+2\sigma)$。第二式随即得到。对于 $I$，每条无穷链都要穿过 $2R^\alpha\le |x|\le 4R^\alpha$ 的每层，在该环上 $\sum P(x)\gtrsim R^\alpha$，用 Cauchy–Schwarz 得 $I\gtrsim R^{-\alpha}$。对于 $J$，同一环上采用[荷二下界 (11)](../infrared/sector.md#全部荷的逐点下界) $k(l)\ge l^{-4-o(1)}$ 及[位置比较](../switch/visit/macro.md) $K(x)\ge k(|x|_1)$ 即可。最后用反设。

在 $\beta_0 n\le i\le n$ 中至少有 $c_{\beta_0} n$ 个指标满足
$$
         g(2^{i-20})\le C_{\beta_0} g(2^i).                          \tag{4}
$$
因为 $\log g(0)-\log g(2^n)=O(n)$ 由[临界反射](../os/reflection.md)成立，所有二十步对数差之和至多是它的二十倍。以下仅用 (4) 的指标，称为可用。写
$$
     r=2^i,\qquad a_j=2^{3j/2}g(2^j),\qquad
     v_j=2^{3j/2}\sqrt{k(2^j)},\qquad
     U_j^2=\sum_{2^j<|x|\le 2^{j+1}}P(x)^2 .
$$
对 $m-8\le j\le n$ 的 $a_j^2,v_j^2$ 分别求和至多为 $C B,C J$，用互不相交的一范数壳从下比较即可。$U_j^2$ 求和只取到 $n-1$，上界为 $I$。下文固定的指标平移均留在这些范围内。

## 首停的两种计费

取 $s$ 在 $[r/256,r/128]$ 的整数中均匀分布。在 $Q_s$ 的六个面各取三份独立折叠，运行[访问负矩文 (2)–(4)](inversevisit.md)的首次失败试验。对 $D=I$，普通链的端点 $b$ 送到无穷。对 $D=J$，取 $b=r e_1$。分别记两种情况下的一访概率为
$$
             p(x)=P(x)\quad\text{或}\quad
             p(x)=\langle z_x^2\bar z_0\bar z_b\rangle/G(b).
$$
两种情形在 $Q_{r/32}$ 均有 $p(x)\le C G(x)$。对有限桥，这是因为 $G(x-b)\le C G(b)$ 由 (4) 成立。对无穷链，所有首停估计先在有限远端进行，固定 $r$ 作自由极限后再送端点至无穷。

距致停面深度按 $d\le\mathrm{depth}<2d$ 分组，$d=2^j\le 2^{i-16}$，面上并入 $d=1$。其余深度均大于固定正常数倍的 $r$。在上述浅组中，失败概率至多为
$$
              C\varepsilon_j\, 2^{-(i-j)/2}a_i a_j,\qquad
                         \varepsilon_j\to0 .                         \tag{5}
$$
确切地说，[负矩文 (4)](inversevisit.md)在固定 $s$ 给 $C\varepsilon_j s g(\lfloor s/8\rfloor)d^2 g(d)$，然后用 (4)。说明有限桥的适用性。所引证明中 $|b|$ 至少为折叠尺度 $4s$ 的十倍，在此成立。对 $G(b-x)/G(b)$ 的上界二只用作乘法常数，可换成 (4) 给出的常数。小荷二比分支的[一臂生存 (7)](shallowtriangle.md)只在固定辅助位移下用远端收敛，$|b-x|\to\infty$ 一致成立。另一分支的[重复命中](rootunconditional.md)仅要求后段端距至少为深度的两倍。故两种试验能用同一趋零上界。

另一方面，丢掉先前的生存条件。浅组的逐点触面概率至多 $C g(d)$，可能致停的 $x$ 满足 $2^{i-9}<|x|\le 2^{i-7}$，且每个点只适合 $O(d)$ 个 $s$。故失败概率还至多
$$
 C (d/r) g(d)\sum_{2^{i-9}<|x|\le 2^{i-7}}p(x)
             \le C 2^{(i-j)/2} a_j W_i,\qquad
 W_i=\begin{cases}
 U_{i-9}+U_{i-8},&D=I,\\
 v_{i-12},&D=J .
 \end{cases}                                                       \tag{6}
$$
第一支用 Cauchy–Schwarz。第二支用[逐腿反射 (1)](pointmirror.md)及 (4) 得 $p(x)\le C\sqrt{k(2^{i-12})}$。所以 $\sum_i W_i^2\le C D$。

## 深部和早期尺度

每个可用 $i$ 的深部概率至多
$$
                    C g(r)\sum_{|x|\le r/128} p(x).
$$
先处理 $|x|\le 2^m$，又把 (5) 中 $j<m$ 的浅组全部加上。写 $Y_l=1+\sum_{d\le l}d g(d)$，两者合计至多
$$
 Cg(r) X_{2^m} + C r g(r)Y_{2^m}
   \le C\sqrt B\, 2^{-i/2}Y_{2^m}
   \le 2^{(\alpha/6-\beta_0/2+(1/2+\sigma)\alpha)n+o(n)}=o(1).
                                                                    \tag{7}
$$
这里用 $X_l\le C lY_l$，$a_i\le C\sqrt B$，以及 $g(t)\lesssim X_t/t^3$ 给出的 $Y_{2^m}\le 2^{(1/2+\sigma)m+o(m)}$。负指数正来自 $\beta_0$ 的选择。

其余深部用 $2^j<|x|\le2^{j+1}$，$m\le j\le i-8$。在 $D=I$ 时各壳至多付 $C2^{-3(i-j)/2}a_i U_j$。在 $D=J$ 时用
$$
 p(x)\le C\sqrt{k(2^{j-3})G(x)/g(r)},
$$
这仍是逐腿反射，此时保留两条腿各自的距离。各壳至多付
$$
            C 2^{-3(i-j)/4}\sqrt{a_i a_j}\, v_{j-3} .
$$
两种情形在 $i,j$ 上求和都至多为 $C\sqrt{BD}$。第二种先固定 $i-j$，用 $\sqrt{a_i a_j}\le (a_i+a_j)/2$ 和 Cauchy–Schwarz，再求几何和。

## 汇总浅组

令 $\epsilon_m=\sup_{j\ge m}\varepsilon_j\to0$。在 $j\ge m$ 时取 (5)、(6) 较小者。固定 $h=i-j$ 后，分别用 Cauchy–Schwarz 对可用 $i$ 求和，得到
$$
 C\min\big\{\epsilon_m2^{-h/2}B,\ 2^{h/2}\sqrt{BD}\big\}.
$$
对 $h$ 求和时，在两项相等处切成两个几何级数，至多付 $C\sqrt{\epsilon_m}B^{3/4}D^{1/4}$，交点不在所用范围时可先扩大到所有整数。每个可用 $i$ 最迟在面上必停，于是
$$
          c_{\beta_0}n
          \le o(n)+C\sqrt{BD}
                    +C\sqrt{\epsilon_m} B^{3/4}D^{1/4}=o(n).
$$
末步用反设、(3) 及 $\sqrt{BD}=B^{3/4}D^{1/4}(D/B)^{1/4}$。矛盾，故 (1)–(2) 成立。

最后若 $\sigma=0$，由[反射停止 (1)](foldcharge.md)得 $k(l)=l^{-3+o(1)}$。由[有限桥与无穷链 (2)](ordinarybubble.md)，$P(x)\ge K(x)/(2G(x))$。因此在 $2R^\alpha\le |x|\le4R^\alpha$ 上 $P(x)\ge R^{-3\alpha/2-o(1)}$，两种 $D$ 均至少为 $2^{-o(n)}$。反设下 (3) 中 $B\le 2^{o(n)}$，此时 (7) 只要求 $\beta_0>\alpha$。又 $B/n\to\infty$ 对所有 $\alpha<1$ 成立，余证完全相同。

临界性用于滑动红外比较、首停严格增益、端点极限和荷二逐点下界。这里排除了早期尺度独自提供混合下界的情形，但相对半径区间仍在变宽。尚未在固定倍率外环得到足以令普通泡图按幂增长的估计。
