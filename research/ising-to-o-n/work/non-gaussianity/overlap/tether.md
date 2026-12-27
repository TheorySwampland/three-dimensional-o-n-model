# 将时间下界提升为真首达位置的接近概率

**研究推导，待复核。** 在[相邻两次时间标记](strip.md#半径与结论)的三维最近邻、固定有限 $N\ge3$、偶周期磁化率端点、周期极限、W 及宽二荷纪录上，保留首达报告与可见右点。这里不需要任何功率律来使用两尺度式。下文的增长幂推论适用于[回归纪录](../onset/recurrent.md)的非牛顿分支。

## 同样的半径条件

用该页的 $K,B(r),c_0,d,r$，写 $q_0(d)=d/\sqrt{\Phi(d)}$。在任一未归一桥的共同极限中，$Y$ 是真实首达点，$z=X_\sigma$ 是可见右点。可以把 $K$ 内缩为一个仍有非空相对内部的紧区 $K'$，并取固定 $L<\infty$。只要
$$
 d^3G(d e_1)\ge c_0\Phi(d),\qquad
  d<c_1r,\qquad d^2G(r e_1/16)\le c_2\sqrt{\Phi(d)}
$$
且 $c_1,c_2$ 充分小，就有
$$
 \boxed{\begin{aligned}
 \mathbb M_{w,g}\{Y\in K',\ |z_1|\le Ld,\
                         |z-Y|\le 2r/3\}&\gtrsim q_0(d)^2,\\
                       B(r)&\gtrsim q_0(d)^2.
 \end{aligned}}                                                       \tag{1}
$$
因此原时间下界 $d^2/\Phi(r)$ 中的分母可以改用 $\Phi(d)$。第一行保持实际首达点的限制；[只看接近面](normal.md#结论)时不具备这一项。

## 只用可见右点附近的格胞

照[同盒两次 (6)–(7)](strip.md#同盒两次)，每枚中心 $c$ 配前段和后段时间 $A_c,D_c$，$P=\sum_c\int A_c\gtrsim d^2$。按报告及 $z$ 取 $D_c$ 的条件均值。除了 $C\Phi(d)$ 的上界外，在 $|z-c|\ge Ld$ 时还有
$$
             \frac{\alpha G(b_c p_g)(z)}{p_g(z)}
                                 \le (C/L)\Phi(d).
$$
确实在固定大盒内用 $p_g$ 的正底和
$d^3 G((L-1)d e_1)\lesssim\Phi(d)/L$，这是 $tG(te_1)$ 不增。大盒外用 $O(d^3)$，$L$ 先固定再取 $d$ 足够小。

故可取 $L$ 足够大，使 $|z-c|\ge Ld$ 的项在 (6) 第一行中至多占四分之一。再缩小 $c_2$，使 (7) 的项也至多占四分之一。记
$$
                  E_c=\{|z-c|<Ld,\ |Y-c|_\infty\le r/3\}.
$$
于是有
$$
    \sum_c\int\mathbf1_{E_c} A_c\gtrsim P,\qquad
    \Big(\sum_c\int\mathbf1_{E_c} A_c\Big)^2
                  \lesssim \Phi(d)P\sum_c\mathbb M_{w,g}(E_c).
$$
第二式只用前段二次矩。由 $z$ 的限制，每个样本至多被计 $O(L^2)$ 次。因 $c_1$ 充分小且中心位于 $K$ 的固定内部，得到 (1) 第一行。

## 恢复原半径的终窗

在第一行的事件上，实有
$$
                        (G H_{r,Y})(z)\gtrsim\Phi(r) .             \tag{2}
$$
若 $z_1\ge0$，只用 $z$ 上方半径 $r/4$ 的半球；若 $-Ld\le z_1<0$，用 $z$ 上方距离在 $[2Ld,r/4]$ 内的固定开度圆锥。球积分与 $\Phi$ 可比，且 $\Phi(r/4)\ge\Phi(r)/16$。所以除非 $\Phi(d)\gtrsim_L\Phi(r)$，去掉的内球不影响下界。余下情形用距离在 $[2Ld,4Ld]$ 的圆锥。由 $d^3 G(d e_1)\ge c_0\Phi(d)$、
$G((d/2)e_1)\lesssim\Phi(d)/d^3$ 以及 $tG(te_1)$ 的对数凸性，有 $G(4Ld e_1)\gtrsim_{L,c_0}G(d e_1)$。故 (2) 仍成立。

用支在 $K$ 内、在 $K'$ 为一的连续筛选，在[报告后的势 (4)](creep.md#真接触部分)上只留第一行的事件。该换端对每个固定半径成立，不用有限谱总质量。由 $p_g$ 在紧区有统一上界，(2) 给出 (1) 第二行。按同一公式或[末标记换窗](../replica/witness.md#设置和结论)，$\Phi(r)^{-1}\int\mathbf1_{\{y\in K\}}L(H_{r,y})\,d\mu_{w,g}$ 的下极限也有此界。

## 回归纪录

若 $G(t e_1)=t^{\beta-3+o(1)}$ 于 $t\downarrow0$，$1<\beta<2$，则 $\Phi(t)=t^{\beta+o(1)}$。对任意 $\epsilon>0$，在充分小的所有 $r$ 上有
$$
           \boxed{\quad B(r)\gtrsim_\epsilon
                    r^{2(3-\beta)(2-\beta)/(4-\beta)+\epsilon}.\quad} \tag{3}
$$
若假设的是双边常数幂律，则可去掉 $\epsilon$。

事实上取 $a>2(3-\beta)/(4-\beta)$，它严格大于一，再取 $b>a$，且 $b(2-\beta)$ 小于 (3) 中的指数。在区间 $r^b\le d\le r^a$ 选择首个条件成立的 $d$。说明同一个 $c_0>0$ 可用。写 $I(d)=\int_{B_d}G$，则 $I(d)\asymp\Phi(d)$ 且 $dI'(d)=4\pi d^3 G(d e_1)$。在所给区间上 $\log I$ 对 $\log d$ 的平均斜率趋于 $\beta$，故有一点的斜率至少 $\beta/2$。其余两条件在整个区间都成立，由 $a(2-\beta/2)>3-\beta$。代入 (1) 即得。若核有双边常数幂律，则用[原式 (3) 的半径选择](strip.md#半径与结论)。

例如 $\beta=3/2$ 时，(3) 给出 $3/5+\epsilon$，已有[上界](../continuation/first.md#结论)的指数为 $1/4+o(1)$。两者之间仍有距离。
