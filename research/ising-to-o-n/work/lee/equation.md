# 有限半径与正场状态方程

在三维自由极限取 $G(x)=\langle s_0\cdot s_x\rangle$，$X_R=\sum_{x\in Q_R}G(x)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。写 $M(h)$ 为齐次实场的磁化，$P(h)=\int_0^h M(t)dt$ 为单位体积压强增量，$W_R=m_R^+$ 为 $Q_R$ 外固定零角时的原点磁化。$\mathcal T_R$ 始终是[标准柱曲率](spectrum.md)。以下各尺度的常数允许依赖固定的 $\beta>0$。

## 两个方向的比较

记 $h_R=(R^3X_R)^{-1/2}$。不需要猜测指数，有

$$
 c\min\{h X_R,\sqrt{X_R/R^3}\}\ \le\ M(h)\ \le\
 W_R+\tfrac h2 X_R,\qquad h>0.\tag{1}
$$

下界取有限集合 $Q_R$ 上的场 $h$，先取其余体积的自由极限。设 $F=\sum_{x\in Q_R}X_x$，此处单格点 $X_x=\cos\theta_x$。平移及非负关联给 $\langle F^2\rangle\ge cR^3 X_R$，因为对每个 $|z|_\infty\le R$ 至少有 $(R+1)^3$ 对点的差为 $z$。Ginibre 单调性、凸性及零场对称性给

$$
 h |Q_R| M(h)\ge \log\langle e^{hF}\rangle
 \ge\log(1+\tfrac{h^2}2\langle F^2\rangle).
$$

对 $h\le h_R$ 得下界第一项，更大场用单调性。上界把外部完全固定为零角，只会增大中心读数。在盒内用[非负场响应次可加性](response.md#正场与分离源)，拆成边界场与内部齐次场。前者给 $W_R$，后者受盒内零场单分量行和乘 $h$ 控制，至多为 $h X_R/2$。

现取 $\beta_\chi\le\beta\le\beta_m$。由[横向削弱](transverse.md) $M(h)\gtrsim h^{1/3}$ 对 $0<h\le1$ 成立。在 (1) 中令 $h=c_0 X_R^{-3/2}$，取 $c_0$ 足够小，得 $W_R\gtrsim X_R^{-1/2}$。合并[柱体的一臂压强比较](../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)及[粗倍增](../infrared/scale.md)，得

$$
 \boxed{\qquad
 \mathcal T_R\,\frac{X_R^2}{R^3}\gtrsim1 .
 \qquad}\tag{2}
$$

具体地，$1/X_{5R}\lesssim W_{5R}^2\lesssim\mathcal T_R X_{2R}/R^3$。这给出任意柱体曲率有界的半径上的 $X_R\gtrsim R^{3/2}$。在 $h=h_R$，直接用 (1) 上界时也可将其中的半径增为 $5R$，因而

$$
 1\lesssim R^3 P(h_R)\asymp \frac{M(h_R)}{h_R X_R}
 \lesssim 1+\sqrt{\mathcal T_R}.\tag{3}
$$

这里 $hM(h)/2\le P(h)\le h M(h)$ 来自 $M(h)/h$ 递减。

## 曲率一致有界的推论

如果 $\sup_R\mathcal T_R<\infty$，则

$$
 M(h_R)\asymp\sqrt{X_R/R^3},\qquad
 P(h_R)\asymp R^{-3},\qquad
 h^{1/3}\lesssim M(h)\lesssim h^{1/5}\quad(0<h\le1).
$$

最后一个上界用 $X_R\lesssim R^2$，在 (1) 的 $5R$ 版本中取 $R=\lceil h^{-2/5}\rceil$。若 $X_R=R^{s+o(1)}$，则 $3/2\le s\le2$，且 $M(h)=h^{1/\delta+o(1)}$，其中

$$
 \delta=\frac{3+s}{3-s}.
$$

由 $h_R$ 递减至零、相邻比值有界及 $M$ 单调，可从 $h_R$ 取值直接延拓指数。反向若状态方程指数 $\delta$ 存在，在 (3) 取对数即得 $s=3(\delta-1)/(\delta+1)$。若其中一个量与对应纯幂双边可比，另一个也可比，不由此断言纯幂振幅收敛。

## 屏蔽与长距离谱重

仍假设曲率一致有界。设 $T_h(x)=\langle Y_0Y_x\rangle_h$，$m=m_T(h)$ 为[横向轴向质量](screen.md#屏蔽判据)。由[化学势压强下界](series.md#化学势压强与横向质量)及[正场压强比较](screen.md#转为体压强)可得

$$
 \boxed{\quad m\lesssim h^2\sum_x x_1^2 T_h(x).\quad}\tag{4}
$$

确实当 $\mu=m/2$ 时，对每个反射谱分量 $r^{|n|}$，加权和 $\sum_n r^{|n|}(\cosh(\mu n)-1)$ 至多是 $C\mu^2\sum_n n^2r^{|n|}$。这是几何级数公式直接给出的，因为 $r\le e^{-m}$，$m\to0$ 且 $2r(\cosh\mu-1)/(1-r)^2\le1/4$。按谱积分并用 $g_\beta(\mu)\gtrsim\mu^3$ 即得。式 (4) 仍是质量上界。

以下给出对纯接触极限的限制。若某列 $R\to\infty$ 满足

$$
 X_{\lfloor aR\rfloor}/X_R\to1 \quad\text{对每个固定 }a>0,
$$

则对任意固定 $t>0$，$h=t h_R$，必有

$$
 \frac{M(h)}{h X_R}\longrightarrow\frac12,\qquad
 R m_T(h)\longrightarrow0 .\tag{5}
$$

证明第一式的上界，在 (1) 取半径 $5\lfloor aR\rfloor$，则 $W_{5\lfloor aR\rfloor}/(h X_R)\lesssim a^{-3/2}/t$ 对每个固定 $a\ge1$ 取上极限成立，最后送 $a\to\infty$。为得下界，令 $D=Q_{\lfloor aR\rfloor}$，$a>0$ 任意固定。按位移数分解，$V_D=\langle(\sum_D X_x)^2\rangle$ 满足 $V_D/(|D|X_R)\to1/2$。事实上 $\ell^\infty$ 位移至多 $\varepsilon aR$ 的点对数至少为 $(1-\varepsilon)^3|D|$，最后令 $\varepsilon\to0$。在仅有 $D$ 受场的体系按幂级数下界分子并用 Lee–Yang 上界分母，

$$
 |D| M(h)\ge
 \frac{\langle F_D e^{h F_D}\rangle}{\langle e^{h F_D}\rangle}
 \ge h V_D \exp(-h^2 V_D/2),\qquad F_D=\sum_{x\in D}X_x.
$$

因 $h^2 V_D\lesssim t^2 a^3$ 在固定 $a$ 下取上极限成立，令 $a\to0$ 即得第一式。

还需正场质量集中在小位移。由正向场受限于 $D$ 的比较，单独的磁化下界不直接给出这一点。改对 $M(h)$ 使用非负场次可加性。将齐次场拆成 $Q_{\lfloor aR\rfloor}$ 内外，得到的外场贡献至多 $W_{\lfloor aR\rfloor}$。在原齐次场 $T_h$ 上，取更大的固定半径 $bR$，外源的直接贡献满足

$$
 h\sum_{|x|_\infty>bR}T_h(x)\le W_{\lfloor bR\rfloor}
 \lesssim b^{-3/2}\sqrt{X_R/R^3}
$$

（对固定 $b\ge5$ 的上极限）。这是因为横向核随非负场逐项下降，去掉内场后的磁化受正边界控制。对任意固定 $0<a<b$，中段之和至多 $(X_{\lfloor bR\rfloor}-X_{\lfloor aR\rfloor})/2=o(X_R)$。令 $b\to\infty$ 得

$$
 \sum_{|x|_\infty>aR} T_h(x)=o(X_R).
$$

若沿某一子列 $Rm\ge c>0$，轴向谱几何级数给 $\sum_{|x_1|>AR}x_1^2 T_h(x)\le C_c R^2 e^{-Ac/2}M(h)/h$ 对 $A\ge1$ 成立。结合上式及小位移 $|x_1|\le aR$ 的平凡上界，先令 $A\to\infty$ 再令 $a\to0$，知 $\sum_x x_1^2 T_h(x)=o(R^2 X_R)$。这与 (4) 及 $h^2 R^2 X_R=t^2/R$ 矛盾。因而 (5) 全部成立。

所以如果有 $m_T(h)\gtrsim(hM(h))^{1/3}$，便由[屏蔽判据](screen.md#屏蔽判据)得曲率一致有界，(5) 随之排除这样的接触平台。这个质量下界仍未证明。
