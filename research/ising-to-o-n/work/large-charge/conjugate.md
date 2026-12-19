# 热力学化学势的凸共轭与周期扇区

在零场、三维最近邻铁磁 XY 模型中固定 $0<\beta<\infty$。使用[自由横截面化学势增压](../lee/potential.md) $g_\beta(\mu)$，定义
$$
 I(x)=\sup_{\mu\in\mathbb R}\{x\mu-g_\beta(\mu)\}.
$$
比较对象为周期横截面 $B=(\mathbb Z/b\mathbb Z)\times(\mathbb Z/c\mathbb Z)$，$b,c\ge4$，面积 $M=bc$，相应电荷能量记作 $E_q^{\rm per}(B)$。记 $p_{a,b,c}$ 为三个方向均周期的每点对数配分函数，$p_{\infty,b,c}=\lim_{a\to\infty}p_{a,b,c}$，$p_\infty$ 为全格体压强。均为零偏移值。对每个 $a\ge4$，以 $W$ 记沿第一方向的净绕数。

## 逐荷估计

有
$$
 \boxed{\displaystyle
 E_q^{\rm per}(B)\le M(p_{\infty,b,c}-p_\infty)+M I(q/M),}                 \tag{1}
$$
以及逐个原子的不等式
$$
 \boxed{\displaystyle
 e^{aM(p_{a,b,c}-p_\infty)}\Pr_{a,b,c}(W=q)
       \ge \exp[-aM I(q/M)] \qquad(q\in\mathbb Z).}                      \tag{2}
$$
这里先以固定横截面的无限时间极限读 $E_q^{\rm per}$，(2) 再回到有限时间。贴回周期边会同时改变两扇区的绝对能量，本文不将周期能量上界当成题设自由侧壁的能量上界。

**证明。** 在时间键上加相同的纯虚角偏移 $-\mathrm i\mu$，令时间长度先趋于无穷。该周期截面的每点带偏移压强恰为
$$
 p_{\infty,b,c}+h_B(\mu),\qquad
 h_B(\mu)=M^{-1}\sup_{q\in\mathbb Z}(\mu q-E_q^{\rm per}(B)).
$$
这是[时间传递谱分解](../lee/potential.md)在有横向周期边时的同一计算，每个荷块乘 $e^{\mu q}$。由[同号纯虚双盖](../embedding/cover.md)，在任一横向上将周期长度加倍只使这个总压强不增。先在固定有限时间长度比较，随后取得上述时间极限即可。

将两横向都加倍 $j$ 次，零偏移压强趋于 $p_\infty$，由有界边权的切盒比较成立。带偏移的增压下极限至少为 $g_\beta(\mu)$。确实，将任意固定自由方截面柱平铺至加倍后的截面，余位先孤立，先在时间周期固定时用[纯虚增压单调性](../lee/potential.md)加回缺少的边，再送时间周期至无穷，所得增压不小于固定自由柱的增压乘以铺满的面积比例。令 $j\to\infty$ 再对固定自由柱取上确界，即有
$$
 g_\beta(\mu)\le p_{\infty,b,c}-p_\infty+h_B(\mu).                         \tag{3}
$$

按[传递谱的整数凸性](../lee/spectrum.md)，$E_q^{\rm per}$ 在全体整数荷上凸。其证明只要求截面有限连通且铁磁。故
$$
 E_q^{\rm per}(B)=\sup_\mu\{\mu q-Mh_B(\mu)\}.
$$
具体取 $\mu$ 在 $E_q^{\rm per}-E_{q-1}^{\rm per}$ 与 $E_{q+1}^{\rm per}-E_q^{\rm per}$ 之间，$h_B$ 的上确界就在 $q$ 处达到。对 (3) 取凸共轭即得 (1)。

未归一化的 $W=q$ 的权为对应荷块的 $a$ 次幂迹。只保留首态，该权至少为 $\exp(a M p_{\infty,b,c}-aE_q^{\rm per})$。代入 (1)，恰消去横向压强差，除以周期配分函数即得 (2)。证毕。

## 一个温度、一个子列的判据

设 $A_n=n^3(p_{n,n,n}-p_\infty)$，$\rho=\lim_{\mu\to0}2g_\beta(\mu)/\mu^2$，详见[平板极限](slab.md)。由 (2)
$$
 \boxed{\displaystyle
 e^{A_n}\ge\sum_{q\in\mathbb Z}e^{-n^3 I(q/n^2)} .}                       \tag{4}
$$
若 $\rho>0$，超二次下界 $g_\beta(\mu)\ge \rho\mu^2/2$ 给 $I(x)\le x^2/(2\rho)$。故
$$
 e^{A_n}\ge\sum_{q\in\mathbb Z}e^{-q^2/(2\rho n)}
            \ge\sqrt{2\pi\rho n}.                                       \tag{5}
$$
最后一步可将 $e^{-t^2/(2\rho n)}$ 周期化到周期一，其第 $k$ 个 Fourier 系数为 $\sqrt{2\pi\rho n}\,e^{-2\pi^2\rho n k^2}$，在零点只留常数项。因而对任意温度下的任意 $n\ge4$，均有 $\rho\le e^{2A_n}/(2\pi n)$。

据此，对每个固定温度都有
$$
 \boxed{\displaystyle
 \sup_R\mathcal T_R<\infty
 \quad\Longleftrightarrow\quad
 \sup_{n\ge2}n^3\Pi_n<\infty
 \quad\text{且}\quad
 \liminf_{n\to\infty}\left(A_n-\tfrac12\log n\right)=-\infty .}           \tag{6}
$$
充分性来自 (5) 和[单温度判据](slab.md)的式 (2)。必要性再用[周期压强等价定理](../embedding/cover.md)给出的 $A_n=O(1)$。子列条件只要求相对 $\tfrac12\log n$ 少一个无界量。即使这个量沿极稀的尺度任意缓慢增长也可以。这与对全部二进长度要求 $A_n$ 一致有界不同。代价是仍需同温度的中性剩余力上界。

## 压强偏差的定量转移

另一个不需要中性剩余力的推论是，对任意 $\alpha,\gamma\ge0$，
$$
 \begin{aligned}
 A_n&\le C+\alpha\log n+\gamma\log\log(2n)
             \quad(n\ge4\ \text{二进})\\
 &\Longrightarrow\quad
 g_\beta(u)=O\!\left(
 |u|^{3/(1+\alpha)}
   \log^{3\gamma/(1+\alpha)}(2/|u|)
 \right)\qquad(u\to0).                                                  \tag{7}
 \end{aligned}
$$
非平凡范围主要是 $\alpha<1/2$。例如任何小于 $1/2$ 的对数系数上界，均推出 $\mathcal T_R=O(R^{3\alpha/(1+\alpha)}\log^{3\gamma/(1+\alpha)}(2R))$。此处由[主文 (7)](proof.md)代入，指数尾可由 $g_\beta(u)\le\beta(\cosh u-1)$ 在有界区间控制。若 $\alpha=0$ 且 $\gamma=0$ 即是原有的三次上界。

为证 (7)，固定小的 $u>0$ 使 $g_\beta(u)>0$。对 $\mu\ge u$ 取 $j$ 使 $2^j u\le\mu<2^{j+1}u$，用单调性及[超二次不等式](../continuity/cumulant.md)得到
$$
 g_\beta(\mu)\ge\frac{\mu^2}{4u^2}g_\beta(u).
$$
对 $0\le\mu\le u$ 只用非负性，于是 $I(x)\le\max\{u|x|,u^2 x^2/g_\beta(u)\}$。取最小的二进 $n\ge4$ 满足 $n^3g_\beta(u)\ge1$。当 $u\to0$ 时 $g_\beta(u)\to0$，故 $n\to\infty$ 且 $n^3g_\beta(u)<8$。对全部 $|q|\le1/(nu)$ 有 $n^3 I(q/n^2)\le1$，所以 (4) 给 $e^{A_n}\ge e^{-1}/(nu)$。代入假设可得
$$
 n^{1+\alpha}\log^\gamma(2n)\ge c/u .
$$
若 $n\ge1/u$，$g_\beta(u)<8u^3$ 已足够。其余情形直接以 $\log(2/u)$ 放大对数，解出 $n$ 的下界再用 $g_\beta(u)<8/n^3$，即得 (7)。零压点与负 $u$ 由非负性和偶性处理。

(1)–(7) 没有利用临界指数，且没有证明在 $\beta_\chi$ 的周期压强偏差或中性剩余力上界。特别地 (5) 在有序相允许对数增长，不能据此排除临界点也有同一量级。
