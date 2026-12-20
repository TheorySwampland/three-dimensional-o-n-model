# 两条独立的普通单端链至少有对数泡图量级的平均交点

**研究稿，待复核。** 在三维零场最近邻铁磁 XY 的自由磁化率阈值 $\beta_\chi$，用[混合泡图](mixedbubble.md)的记号。$G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$z_x=e^{\mathrm i\theta_x}$，$g(r)=G(re_1)$。令 $Q_R=\{x:|x|_\infty\le R\}$，$X_R,\mathcal B_R,\mathcal K_R$ 依次为 $G,G^2,K$ 在 $Q_R$ 的和。两条独立链 $\gamma,\gamma'$ 各用一份普通物理流，从原点出发，逐点均匀配对。先固定远端取自由热力学极限，再送远端至无穷。两条链都用[任意方向的单端律](densityfree.md)，不加辅助真空。

## 结论

写 $P(x)=\Pr(x\in\gamma)$，则
$$
 \boxed{\quad
 c\log(2+\mathcal B_R)\le
 \mathcal P_R:=\sum_{Q_R}P(x)^2=\mathbb E|\gamma\cap\gamma'\cap Q_R|
             \le C\mathcal K_R .
 \quad}                                                            \tag{1}
$$
没有荷二比或四点假设。上界见[混合泡图 (1)](mixedbubble.md)。下界把[三标记 (1)](threemark.md)中的荷二二点和换成了真实的普通单端交点均值。证明将有限桥的首尾分别换成普通单端访问，在泡图增长的一段中选桥长，使桥外成本也在同一个 $R$ 内得到控制。

## 用无穷单端访问控制有限桥

置 $H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$。普通链从 $0$ 到 $b$ 的访问概率记作 $p_b(x)=H_{0b}(x)/G(b)$。有
$$
 \begin{aligned}
 p_b(x)&\le
       \frac{P(x)G(x-b)+G(x)P(x-b)}{G(b)},\\
 \frac{K(b)}{G(b)^2}&\le 2\frac{P(b)}{G(b)} .
 \end{aligned}                                                     \tag{2}
$$
确实，按[同号三角式 (3)](collisionlimit.md)，在 $H_{0b}(x)$ 中插一个远点 $v$，再用 $H_{uv}(x)/G(v-x)\to P(x-u)$。后者来自普通单访恒等式、[固定平移比](densityfree.md)与[有限球截断](inversevisit.md)。第二式把两条普通腿都放在 $0$，双荷点放在 $b$。另有 $p_b(x)\le G(x)G(x-b)/G(b)$。以下还用[两条独立单流开迹合并 (1)](twotrail.md)
$$
             \log\frac{2G(b)^2}{K(b)}
                          \le C\sum_x p_b(x)^2 .                     \tag{3}
$$

用 $r=2^i,\ d_i=r^3g(r)^2,\ B_i=\sum_{j=0}^i d_j$。由[位置比较及滑动红外界](../infrared/scale.md)，$B_i\asymp\mathcal B_r$。称 $i$ 合格若 $X_r\le C_0 r^3g(r)$，其中 $C_0$ 是下文固定的充分大常数。对合格尺度，$g(r/2)\le C g(r)$，轴向对数凸性给 $g(6r)\ge c g(r)$。因而 $G(b)\asymp g(r)$ 一致成立于 $S_r=\{r\le |b|_\infty<2r\}$。此外 $g(l)\le C(r/l)g(r)$ 对 $l\ge r$ 成立。写
$$
                   U_i=\sum_{r/2\le |x|_\infty\le 3r}P(x)^2 .
$$

设 $R=2^n\ge16r$。在 $S_r$ 上等权平均，均值记为 $\operatorname{av}_b$。则
$$
 \operatorname{av}_b\sum_x p_b(x)^2
       \le C\left(\mathcal P_R+\frac{B_i}{d_i} U_i
                                      + d_i\,r/R\right) .           \tag{4}
$$
证明如下。在 $Q_{R/2}$ 上用 (2) 后平方拆成两项。第一项是 $P(x)^2G(x-b)^2/G(b)^2$。当 $|x-b|_\infty\ge r/2$ 时直接付 $C\mathcal P_R$。否则 $x$ 落在 $U_i$ 的环带，固定 $x$ 对 $b$ 平均，另一个因子至多 $C\mathcal B_r/(r^3g(r)^2)$。第二项改用 $x-b$ 作变量并将 $b$ 变号，可将新变量范围放大到 $Q_R$，同样估计。对 $|x|_\infty>R/2$ 则用普通二点乘积，$p_b(x)\le C g(r)(r/|x|_\infty)^2$，平方求和即为末项。特别是无需假设单端交点和在 $R$ 外的增长。

在 (3) 先平均再用 Jensen，结合 (2) 第二式及 Cauchy–Schwarz，得到
$$
      \frac12\log\frac{c d_i}{U_i}
        \le C\left(\mathcal P_R+\frac{B_i}{d_i} U_i+d_i2^{i-n}\right).
                                                                    \tag{5}
$$
这里 $\operatorname{av}_b P(b)/G(b)\le C\sqrt{U_i/d_i}$。可见要选壳使 $U_i$ 小于 $d_i$，还需控制外尾。

## 在泡图中段选壳

写 $B=B_n$。因 $\mathcal P_R\ge1$，可设 $B$ 充分大。只在下列区间中选择，
$$
                 B^{1/6}\le B_i\le B^{1/3}.                         \tag{6}
$$
由滑动红外，对 $j\ge i$，
$$
 d_j\le C 2^{j-i} X_{2^i}^2/2^{3i}\le C' 2^{j-i} B_i .
$$
故 $B\le C2^{n-i}B_i$，在 (6) 中自动有 $2^n\ge16r$ 且 $d_i2^{i-n}\le C B_i^2/B\le C$。这一步把无限桥尾的费用压到常数。

令 $\lambda_i=d_i/B_i$。因 $d_i\le 8 d_{i-1}$，$i\ge1$ 时有
$$
               \lambda_i\le\log(B_i/B_{i-1})\le 9\lambda_i .
$$
(6) 两端跨过门槛的步长在对数上至多为常数，故其中 $\lambda_i$ 的总和至少 $c\log B$。可同时限制为合格指标。确实按壳求和再用 Cauchy–Schwarz，
$$
          \frac{X_{2^i}^2}{2^{3i}}
             \le C\sum_{j=0}^i 2^{-3(i-j)/2}d_j .
$$
除以 $B_i$ 后对 $i\le n$ 求和，用 $B_i\ge B_j$ 得到 $C\log B$ 上界。不合格指标的 $\lambda_i$ 至多为对应左侧除以 $C_0^2 B_i$，选定 $C_0$ 充分大即可。

所选环带重数有界且包含于 $Q_R$。所以在合格指标中有一个满足 (6) 且
$$
                      U_i/\lambda_i\le C\mathcal P_R/\log B .
$$
在 (5) 中使用这一点，得到
$$
          \log\left(\frac{c B^{1/6}\log B}{\mathcal P_R}\right)
                    \le C\mathcal P_R .
$$
用 $\log\mathcal P_R\le\mathcal P_R$ 即证 (1)。一般半径取下方相邻二进半径，利用 $B_{n+1}\le9 B_n$。各常数只依赖固定模型。

特别是 $\mathcal P_R\to\infty$，因为[全尺度普通泡图 (1)](strictreflection.md)给出 $\mathcal B_R/\log R\to\infty$。临界性还用于端点唯一性和滑动红外估计。这里只得期望发散，未由此断言两条普通链几乎必然有无穷多个共同点。若荷二比上极限为正，后一结论另见[普通探针相遇](densityfree.md)末段。
