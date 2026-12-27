# 准许小倍率时按整表相对熵支付超额

研究推导，待复核。沿用[两端倾斜](turn.md)的真实零场边缘 $\lambda$，$N=3,4$、两块方向维数至多二且 $m_*(\beta)=0$。取任意两份概率 $\nu_1,\nu_2$，记
$$
       D=D(\nu_1\Vert\lambda)+D(\nu_2\Vert\lambda),\quad
       n=|S|,\qquad L_\delta=1+\log(1/\delta).
$$
当 $0<D<\infty$，对每个 $0<\delta\le1$ 有耦合使
$$
 \boxed{\quad
  \mathbb E\sum_{i\in S}
    (u_i(a^{(1)})-u_i(a^{(2)})-\delta)_+
      \le C D\exp\left(C\sqrt{L_\delta\log(e+n/D)}\right).
        \quad}                                                        \tag{1}
$$
$D=0$ 时可取两份相等。费用有方向，允许调换 $\nu_1,\nu_2$ 重新耦合。固定 $\delta$ 后系数为 $n/D$ 的次幂以下。若将 $u_i$ 换成 $\log a_i$，同一计划仍成立。

确实 $\lambda$ 满足格条件，每一处的单点条件密度与固定 Beta 先验一致可比。有限偶周期上用两块角配分，取有限集边缘保留格条件，极限由固定点集的局部有界作用及连续性传递。具体相对于先验的有限点集密度可以通过给定其补集的全自旋再混合得到，这族密度一致有界且等度连续。取 $L=C_1\log(e+n/D)$ 和 $t=\exp(-C_2\sqrt{L_\delta L})$。从 $\nu_1$ 到 $\lambda_t$ 及从 $\lambda_{-t}$ 到 $\nu_2$ 用[对数坐标的熵界 (1)](entropy.md)，从 $\lambda_t$ 到 $\lambda_{-t}$ 用[转动 (1)](turn.md)。将三个计划依公共边缘粘合。令 $C_1,C_2$ 足够大，两处含 $n$ 的误差都至多为 $D$。吸收前面的 $L$ 即得 (1)。

## 隔开两个事件

设 $A,B$ 均有正概率，$r_i=\sqrt{a_i}$。若每一对 $a\in A,\ b\in B$ 都有
$$
        \sum_i(\log r_i(a)-\log r_i(b)-\delta)_+\ge R,\qquad R>0,
$$
则
$$
     \boxed{\quad
       \lambda(A)\lambda(B)
       \le\exp\left[-c R\exp\left\{-C L_\delta
                    -C\sqrt{L_\delta\log(e+n/R)}\right\}\right].
          \quad}                                                       \tag{2}
$$
在 (1) 中取两个事件条件律。此时 $D=-\log(\lambda(A)\lambda(B))$，而左边费用至少为 $R$。若 $D<R$，令 $w=\log(R/D)$，得到
$$
       w\le C+C\sqrt{L_\delta\log(e+n/R)}+C\sqrt{L_\delta w}.
$$
吸收最后一项即是 (2)。如 $R\ge Cn$，也可直接用有界单点密度比及负对数的指数矩得到线性指数。下文使用的是 $R$ 较小时的区域。
