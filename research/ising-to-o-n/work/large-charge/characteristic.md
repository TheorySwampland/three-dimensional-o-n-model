# 增压分离能维持到多强的场

沿用[倾斜磁化](detachment.md)的全格记号，写
$$
 D(\mu,h)=F(\mu,h)-P(h),\qquad p(h)=h M(h),\qquad
 Q(h)^2=\rho(h)^3/p(h).
$$
对 $h>0$ 取自由时间长方体，先送时间长度到无穷，再扩大自由方截面。$D(\mu,h)\ge g(\mu)$，$D(\mu,h)$ 随 $h$ 不减，且对 $\mu$ 凸。以下估计不要求热力学压强处处可微。

## 沿特征线传递

对任意 $0<H\le h$、$\mu>0$、$s\ge1$ 令
$$
 a=(h/H)^{2/s}.
$$
则有
$$
 \boxed{\quad
 D(\mu,h)\le D(a\mu,H)
        +\frac{(\cosh s-1)(a^2-1)}{2s}\,\mu^2\rho(h).
 \quad}                                                                \tag{1}
$$
事实上，在[开路证明](detachment.md)的有限自由长方体中就有
$$
 t\,\partial_t D_\Lambda(v,t)-
      \frac{2v}{s}\partial_v D_\Lambda(v,t)
 \le \frac{2(\cosh s-1)}{s^2}v^2\rho(t).
$$
取 $v=v(t)=\mu(h/t)^{2/s}$。左端恰是沿该曲线对 $\log t$ 的全导数。用 $\rho(t)\le\rho(h)$，再对 $H\le t\le h$ 积分，由
$\int_H^h v(t)^2\,dt/t=\tfrac14 s\mu^2(a^2-1)$ 得 (1) 的有限体积式。取上述两个极限即可。

## 大于零场增压的场窗口

在 $\beta_\chi$ 处，假定零场化学势增压 $g(\mu)/\mu^3$ 无界。可取趋于零的正数序列 $\mu$，使
$$
 G=g(\mu),\qquad T=G/\mu^3\longrightarrow\infty,\qquad
 g(b\mu)\le b^3 G\quad(1\le b\le1/\mu).
$$
具体地可在 $[u,1]$ 上按此比值取最大值点，再令 $u\downarrow0$。令 $p(H)=G$。因 $G\le C\mu^2$，$H\to0$。

固定 $A,\delta>0$。对沿序列的场 $h$，只要求
$$
 H\le h\le H T^A,\qquad
 \mu^2\rho(h)\le G T^{-\delta}.                                         \tag{2}
$$
则充分远处一致有
$$
 \boxed{\begin{aligned}
  G&\le D(\mu,h)\le C_{A,\delta} G,\\
  0&\le h[\partial_h^+ F(\mu,h)-M(h)]
                 \le C_{A,\delta}\,G/\log T.
 \end{aligned}}                                                        \tag{3}
$$
且当 $Q(H)=o(T)$ 时，包括 $h=H$ 的如下更定量版本成立。令 $L=1+\tfrac23\log_+(T/Q(H))$，则
$$
 D(\mu,h)-G\le C_{A,\delta} G
       \left[\frac{1+\log L}{L}+\frac{\log(h/H)}{\log T}\right].          \tag{4}
$$

证明中取 $s=\delta\log T$，此时 $a\le e^{2A/\delta}$。式 (1) 的余项至多 $C_{A,\delta}G(a^2-1)/\log T$，同样适用于 $2\mu$，只多一个常数因子。对 $1\le b\le 2e^{2A/\delta}$，由[联合凸性](../continuity/pressure.md)，
$$
 D(b\mu,H)\le\tfrac12[g(2b\mu)+P(2H)]\le C_{A,\delta}G
$$
对充分小的 $\mu$ 成立。故得 (3) 首行且 $D(2\mu,h)\le C_{A,\delta}G$。于是 $\mu\partial_\mu^+ F(\mu,h)\le D(2\mu,h)-D(\mu,h)\le C_{A,\delta}G$，代回[倾斜磁化 (1)](detachment.md) 就得第二行。注意这里不支付 $P(h)$。

由凸性还有
$$
 D(a\mu,H)-D(\mu,H)
 \le (a-1)[D((a+1)\mu,H)-D(\mu,H)]
 \le C_{A,\delta} G\frac{\log(h/H)}{\log T}.
$$
将此式和[原场的分离估计 (5)](detachment.md)代回 (1) 即得 (4)。条件 (2) 自动蕴含 $Q(H)\le T^{1-3\delta/2}$。

## 二阶矩体积有界时

若额外有 $\sup_{0<h\le1}Q(h)<\infty$，则对任意固定 $0<\varepsilon<2$，(3)–(4) 适用于
$$
 \boxed{\qquad G\le hM(h)\le G\,T^{2-\varepsilon}.\qquad}               \tag{5}
$$
确实 $G T^{2-\varepsilon}\le C T^{-\varepsilon}$，故此窗口中 $h\to0$。由 $M$ 单调，$h/H\le p(h)/p(H)\le T^2$。又 $\mu^2\rho(h)\le C\mu^2p(h)^{1/3}\le C G T^{-\varepsilon/3}$，可取 $A=2,\delta=\varepsilon/4$。场压强最高达到 $G T^{2-\varepsilon}$ 的量级，仍只需对化学势增压付 $O(G)$ 的代价。若 $hM(h)/G=T^{o(1)}$，则 (4) 给 $D(\mu,h)/G\to1$。

在整个 (5) 中按[开路公式 (4)](detachment.md)，至多 $O_\varepsilon(G/\log T)$ 的净流读数 $\mu\partial_\mu F_\Lambda$ 来自轴向端点差不超过 $\varepsilon\log T/(4\mu)$ 的开路。其余长路对源数密度的贡献也至多为 $O_\varepsilon(G/\log T)$。第一式用短路上界 $\mu^2\rho(h)\sinh(s)/s$，第二式用 $4\mu\partial_\mu F_\Lambda/s$ 控制，并取上极限，此时向前差商受 $D(2\mu,h)-D(\mu,h)$ 控制。净流读数的下极限至少为 $G$。因此长路所占比例从原场的 $O(1/\log T)$ 上界，进一步压低至窗口上沿的 $O_\varepsilon(T^{-2+\varepsilon}/\log T)$，但它们仍携带 $1-O_\varepsilon(1/\log T)$ 的净流。这里缺少排除极少数长路贡献的严格估计，尚不能单由二阶矩体积有界推出三次增压。
