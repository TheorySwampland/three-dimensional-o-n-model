# 从荷二的一个纪录传到全部固定倍率

**研究稿，待复核。** 三维最近邻铁磁 XY，先取零场自由盒的热力学极限，$\beta=\beta_\chi$。记 $z_x=e^{\mathrm i\theta_x}$，$|x|=|x|_\infty$，$Q_r=\{|x|\le r\}$，
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{uv}=\langle z_0^2\bar z_u\bar z_v\rangle,\\
 g(r)=G(re_1),\quad b(r)=\sqrt{K(re_1)},\quad q(r)=b(r)/g(r),\quad
 X_r=\sum_{Q_r}G,\quad a_r=X_r/r^3 .
 \end{gathered}
$$
W 表示每个方差归一磁场子列极限的四点都满足 Wick 分解。本文只在反设 W 下讨论必要的二点性质。已有的[远端传递 (2)](../../large-charge/outerleg.md)由普通二点的全尺度下增长得到轴值在指数上的结论。[单向荷二比较 (2)](../../large-charge/ratiolock.md)从更强的荷二假设得到任意区间的比值界。这里证明在 W 下，这两个假设等价，并把正向的传递局部化到一个起点。

## 只在起点作假设

固定 $\kappa>0,\ C_0\ge1,\ 0<\lambda<3$。考虑满足
$$
       g(R)\ge\kappa a_R,\qquad
       b(l)\le C_0(R/l)^\lambda b(R)\quad (1\le l\le R)              \tag{1}
$$
的整数半径。在 W 下存在 $c>0$，使对每个固定 $t\ge1$ 及满足 (1) 的充分大 $R$，
$$
             \boxed{\qquad q(\lfloor tR\rfloor)\ge c q(R).\qquad}      \tag{2}
$$
$c$ 不依赖 $t$，半径的门槛可依赖 $t$。不用对更小的半径两两作比较，也不用假设 $\lfloor tR\rfloor$ 处的普通二点与盒平均可比。这个量词允许沿尺度极限把 $t$ 送到任意大。

### 近处的两腿

以下常数可依赖模型和 (1) 的参数。写 $a=a_R,\ b=b(R)$。对每个固定 $0<d<D<\infty$，在 $dR\le |x|\le DR$ 有
$$
               G(x)\asymp_{d,D} a,\qquad K(x)\asymp_{d,D} b^2 .
$$
上界用[位置和固定倍率比较](../../infrared/scale.md)及 (1)，向外的下界用两种轴值的对数凸性，先比较 $R/2$ 与 $R$，再延长割线。特别对任意 $s\ge R$ 及固定 $C$，
$$
                      g(s+CR)\gtrsim_C g(s),                        \tag{3}
$$
其中距离可向上取整。右移同样长度的损失只会减小。

存在与 $R$ 无关的 $d,D,c_1>0$，取 $S=\{u:dR\le |u|\le DR\}$，有
$$
         \sum_{u,w\in S} H_{uw}\ge c_1 R^6 a b .                     \tag{4}
$$
这里用[四个分离盒 (4)–(5)](../../large-charge/ratiolock.md#只在四个分离盒比较)。说明其单尺度用法。该证明用的普通轴值比较和荷二下界都在固定倍率环带，因而刚才的比较已够。仅有同一条链在每个小盒里的 $m$ 次矩涉及更小的距离。取整数 $m>2$ 使 $m(3-\lambda)>3$。在[多标记比较 (3) 及分格 (5)](../../large-charge/onefar.md)中用
$$
                 B(l)=b\,\max(1,R/l)^\lambda \qquad(l\ge1)
$$
作双荷的上界单位。对互距至少 $l$ 的标记，辅助偶极长度 $h\asymp_m l$ 只要求 $b(\lfloor h/8\rfloor)\lesssim_m B(l)$，由 (1) 和轴向单调性成立。求得 $g(h)\ge L g(\lfloor l/2\rfloor)$ 只用[单点预测 (6)](../../continuity/prediction.md#逐点的尺度比较)。两个原始普通端与各中心分离至少固定倍数的 $R$，故它们各付 $C\sqrt a$，包括到各辅助点的比较。有界 $l$ 时 $B(l)\gtrsim_m1$，可直接用普通标签的 Wick 上界。这样在文中以 $g(R)$ 归一的链测度上，分离的 $m$ 个接合份额之积的积分至多为 $C_m B(l)^m$。分格只需 $B(l)\le (s/l)^\lambda B(s)$ 对 $l\le s$ 以及 $B(1)\gtrsim1$，故每个小盒内的份额和的 $m$ 次矩至多为 $C_m(R^3b)^m$。

具体地，若 $I=(R^6ab)^{-1}\sum_{u,w\in S} H_{uw}$，该四盒证明的六点下界给出反对称差的平均至少为 $ab^2(c-CI-o(1))$，有序二访与上述 $m$ 次矩给绝对值平均至多为 $C ab^2 I^{(m-2)/(m-1)}$。这里 $o(1)$ 来自 W 及 $a\asymp g(R)$。这证明 (4)，没有在其它尺度调用该四盒下界。

### 对每根外腿都有正比例的好点

置 $h_y(u)=H_{uy}/(G(u)G(y))$。由[同号三角式 (3)](../../large-charge/collisionlimit.md)及[逐腿反射 (1)](../../large-charge/pointmirror.md)，对 $u,w\in S$ 和任意 $y$，
$$
       |h_y(u)-h_y(w)|\le h_u(w)\le C q(R),\qquad
                       h_y(u)+h_y(w)\ge h_u(w).
$$
由 (4) 及 $G(u)\asymp a$ 得 $|S|^{-1}\sum_S h_y(u)\gtrsim q(R)$。因此存在固定 $c_2>0$，使
$$
       \#\{u\in S:h_y(u)\ge c_2 q(R)\}\ge c_2 R^3                     \tag{5}
$$
对每个 $y$ 成立。事实上若最小值低于均值下界的一半，则最大值至多为 $C' q(R)$，可直接用平均。这样不需要先将 $y$ 送至无穷，也不用估计每个 $y$ 的三点绝对上界。

### 外盒的宽度取内半径

置 $s=\lfloor tR\rfloor$，取固定整数 $M>D+3$，
$$
                B=(s+MR)e_1+Q_{\lfloor R/8\rfloor}.
$$
对 $y,v\in B$ 及 $u\in S$，$G(y),G(v),G(y-u),G(v-u)$ 都与 $g(s)$ 可比。每个位移的最大范数至少为 $s$，一范数至多为 $s+C R$，故由 (3) 费用与 $t$ 无关。

固定 $y\in B$，用背景 $0-y$ 的[有向二点核](../../switch/background.md)
$$
 D^y_{uv}=\langle z_0 z_u\bar z_y\bar z_v\rangle/G(y),
 \qquad D^y_{0v}=H_{yv}/G(y).
$$
由 W，除去 $o_t(R^9)$ 个 $(u,y,v)\in S\times B\times B$ 外，
$$
                         D^y_{uv}\ge c_3 g(s) .                       \tag{6}
$$
确实，将四点平移 $x\in Q_R$ 并求和，取非负光滑磁窗覆盖含全部平移后位置的固定倍率大盒。由[复 Wick 上界](../../sector/matching.md)逐项亏损非负，W 使全部上述亏损和为 $o_t(R^{12}a^2)$。平移平均去掉 $R^3$，而对固定 $t$ 有 $g(s)\gtrsim_t a$。仅保留配对 $G(y)G(v-u)$ 即得 (6)，其中 $c_3$ 仍与 $t$ 无关。

于是可取一对 $y,v\in B$，使 (5) 的好点中至少一半也满足 (6)，记交集为 $E$。在 $E$ 上 $D^y_{0u}\ge c b$，且对每个 $w\in E$，
$$
     \sum_{u\in E}D^y_{uw}
      \le\sum_{u\in E}\left(G(u-w)+G(w)\frac{G(y-u)}{G(y)}\right)
      \le C X_R .
$$
在[窗口二访 (3)](../../switch/window.md)中取权 $\mathbf1_E(u)/D^y_{0u}$，缩写 $D'=D^y$。得到
$$
 \left(\sum_{u\in E}D'_{uv}\right)^2
 \le 4 D'_{0v}
       \sum_{w\in E}\frac{D'_{wv}}{D'_{0w}}\sum_{u\in E} D'_{uw}
 \le C D'_{0v}(X_R/b)\sum_{w\in E}D'_{wv}.
$$
这些格点比较可先在有限自由盒进行，固定位置及尺度后过自由极限。约去一次相同求和，按 (6) 从下估计，得 $H_{yv}\ge c q(R) g(s)^2$。

最后在 $x_1=s/2$ 反射，左侧 $z_0^2$ 的反射范数为 $b(s)$，右侧 $z_y z_v$ 的反射范数至多 $\sqrt2 g(s)$，因两种跨面 Wick 配对中的各距离都至少为 $s$。这里需要允许半整数反射且要保留距离 $s$ 本身。两者相乘给出了 (2)。

## 普通二点与荷二的区间比较

在 W 下，以下两条等价。

* 存在 $\rho>0,\ C<\infty$ 使 $X_r/X_R\le C(r/R)^\rho$ 对 $1\le r\le R$ 成立。
* 存在 $0<\lambda<3,\ C<\infty$ 使 $b(r)/b(R)\le C(R/r)^\lambda$ 对 $1\le r\le R$ 成立。

第一条等价于没有纯接触协方差子列，见[二点与接触质量](../../os/field.md)。第二条推出第一条已由[单向荷二比较 (2)](../../large-charge/ratiolock.md)得到 $g(R)\asymp a_R$，再在 $Q_{2R}\setminus Q_R$ 用 $G(x)\ge g(6R)\gtrsim a_{6R}$ 即可。

反过来，假定第一条。由[远端传递 (2)、(4)](../../large-charge/outerleg.md)，有 $g(R)\asymp a_R$ 且 $b(R)=R^{-3/2+o(1)}$。任取
$$
            \max(3/2,3-\rho)<\lambda<3 .
$$
在二进半径中取 $R^\lambda b(R)$ 的历史最大值，包含取等。纪录无穷，且满足 (1)，一般整数 $l$ 由向下取二次幂得到。对任意固定正整数 $m$，由 (2) 和第一条，充分大纪录 $R$ 均有
$$
                \frac{(2^mR)^\lambda b(2^mR)}{R^\lambda b(R)}
                         \ge c' 2^{(\lambda+\rho-3)m} .
$$
$c'$ 与 $m$ 无关，故可先取 $m$ 使右边超过一。这样相邻纪录的指标差一致有界。对 $r\le R$ 取 $r$ 以前的末纪录和 $R$ 以后的首纪录，用 $b$ 不增和这两个纪录的比较即得第二条，且可用上述任一个 $\lambda$。

因此在没有纯接触列时，W 迫使
$$
           C_\epsilon^{-1}(r/R)^\epsilon q(r)
                    \le q(R)\le C q(r)\qquad(1\le r\le R)              \tag{7}
$$
对每个 $\epsilon>0$ 成立，这时可直接使用[单向荷二比较 (2)](../../large-charge/ratiolock.md)。特别是任一收敛的磁二点标度列上，荷二轴值归一后可再取子列，极限满足
$$
       \lim_R K(\lfloor tR\rfloor e_1)/K(Re_1)
            \asymp \left(\lim_R g(\lfloor tR\rfloor)/g(R)\right)^2
                        \qquad(0<t<\infty),                           \tag{8}
$$
可比常数对全部 $t$ 一致。这里使用 (2) 分别以大、小半径为起点。向内时可先用固定二次幂跨过所需倍率，再用 (7) 的上界。轴值在固定倍率内可比，且不增凸，故离零的局部一致抽取成立。(8) 是分离点的比较，不要求荷二随机分布在这个定标下紧。仍须排除两条区间假设同时失败，或同时成立而普通二点只达到 $R^{-3/2+o(1)}$ 的情形。
