# 用一次访问控制端点链的每一行

**研究推导，待复核。** 有限零场铁磁球面图，整数 $N\ge2$，允许各点有确定的非负半径。给同号四点取同一非负窗作两枚负源，所得矩阵同时控制普通二点的**每一行**。作为应用，[角图到余图的密度传递](../continuation/link/density.md)不需要对数损失，三分之一次幂可改成二分之一次幂。这里不假设窗口亏损趋零。

## 两个非负窗

以 $z_i=s_i^1+\mathrm i s_i^2$ 表示含实际半径的读数。窗下标表示线性延拓。记
$$
 G(a,b)=\langle z_a\bar z_b\rangle,\qquad
 B_w(a,b)=\tfrac12\langle z_a z_b\bar z_w^2\rangle .
$$
对任意非负 $a,v,w$ 且 $v\le w$ 逐点成立，有
$$
 \boxed{\qquad
   G(a,w)G(v,v)+G(a,v)G(v,w)\le 28 B_w(a,v).
 \qquad}                                                          \tag{1}
$$
只要求 $v$ 受 $w$ 控制，$a$ 可在它们的支集以外。

确实，对任意非负 $h,f,g$ 有
$$
 2G(g,h) B_h(f,g)\ge G(f,h) B_h(g,g).                              \tag{2}
$$
这是[一访的矩阵](../traceaxis/active.md#一访的矩阵)把反号源换为窗 $h$ 的形式。具体地，$G(\cdot,h)G(\cdot,h)^{\mathsf T}-B_h\succeq0$，因为[单侧荷源](../../phase-diagram/charge.md)允许任意非负反号源。取向量 $G(g,h) f-G(f,h)g$，再舍去非负的 $B_h(f,f)$ 项，得到 (2)。零分母情形可先补小正耦合、正半径和正窗，再取极限。

由所有平衡矩非负、共轭对称、(2) 及 Jensen 不等式，
$$
 B_w(v,v)\ge B_v(v,w)
     \ge \frac{G(v,w)}{2G(v,v)}B_v(v,v)
     \ge \tfrac14 G(v,w) G(v,v).
$$
再按 (2) 取 $h=w,f=a,g=v$，得 $G(a,w)G(v,v)\le 8B_w(a,v)$。对正源 $a,v$ 及负源 $v,w$ 用[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)，得
$$
 G(a,v)G(v,w)
   \le 2G(a,w)G(v,v)+2\langle z_a z_v\bar z_v\bar z_w\rangle
   \le 20B_w(a,v).
$$
第一步可在每个位置四元组上用，再逐项求和。第二步用了 $v\le w$ 及非负性。这就证明 (1)。

## 一行内的任意点集

固定 $w$，令
$$
 W_{ij}=w_iw_jG(i,j),\quad h_i=\sum_jW_{ij},\quad V=\sum_i h_i>0,
 \quad Q_{ij}=w_iw_j B_w(i,j),\quad r_i=h_i/V.
$$
只读 $h_i>0$ 的行。记
$$
 q_i(j)=W_{ij}/h_i,\qquad
 \kappa(i,j)=q_i(j)/r_j,\qquad \delta_{ij}=Q_{ij}/(h_i h_j).
$$
零边缘的列可略去。对任意点集 $S$，取 $a=i,v=w\mathbf1_S$。由 (1) 第二项，
$$
 \boxed{\qquad
 q_i(S)r(S)\le 20\sum_{j\in S} r_j\delta_{ij}.
 \qquad}                                                         \tag{3}
$$
特别地 $q_i\{\delta_{ij}\le t\}\le20t$，故对 $0<\xi<1$ 有
$\sup_i\sum_j q_i(j)\delta_{ij}^{-\xi}\le1+20\xi/(1-\xi)$。这些结论对每张图单独成立。任意点对事件 $D$ 不必对称。以 $\gamma=W/V$ 并记 $D_i=\{j:(i,j)\in D\}$，(3) 给
$$
 \sum_i r_i q_i(D_i) r(D_i)\le 20 Q(D)/V^2 .
$$
在每行内改用 $D_i\cap\{\kappa(i,j)\le L\}$，该集的 $q_i$ 质量至多为其 $r$ 质量乘 $L$，故
$$
 \boxed{\quad
 \gamma(D\cap\{\kappa\le L\})\le\sqrt{20L Q(D)/V^2}.
 \quad}                                                          \tag{4}
$$
同一估计也允许行阈值 $L_i$，此时根号内的 $L$ 换成 $\sum_i r_i L_i$，只需在最后一步用带权 Cauchy。又在 $\{\kappa>L\}$ 上直接用 (3)，得
$$
  \gamma\{\kappa>L\}\le
   \sum_i r_i\min\left(1,20\frac{\sum_{j:\kappa(i,j)>L}r_j\delta_{ij}}
                                      {\sum_{j:\kappa(i,j)>L}r_j}\right)
$$
且空行的商取零。这仍未从单一退火二点估计推出密度紧性。

## 随机角图的应用

沿用[同时耦合二点和同号四点 (8)](../continuation/link/density.md#同时耦合二点和同号四点)中的 $N=3,4$、$\mathcal B_s,\nu,a,p,\tau$ 及该页假设。对任意 $M,L\ge1$ 有
$$
 \mathbb E_{\mathcal B_s}\gamma^a\{\kappa^a>M\}
 \lesssim \sqrt\tau+
      \mathbb E_\nu[V^p\gamma^p\{\kappa^p>L\}]
       +\sqrt{L(M^{-1}+\tau)} .                                    \tag{5}
$$
事实上取 $D=\{\kappa^a>M\}$，由耦合有
$\mathbb E Q^p(D)\lesssim M^{-1}+\tau$。逐张角图用 (4) 乘 $V^p$，再用 Jensen，即得 (5) 的末项。其余部分直接付第二项，用耦合中 $W^p$ 的条件均值误差和 $\mathbb E|V^a-1|\lesssim\sqrt\tau$ 收尾。

例如在初图角图的取对概率下 $\sqrt\tau\,\kappa^p\to0$，即得余图取对概率下 $\sqrt\tau\,\kappa^a\to0$，无需再付对数。取 $M=c/\sqrt\tau$、$L=\epsilon/\sqrt\tau$，先过子列再送 $\epsilon\downarrow0$。若在 $\nu$ 下取图，(5) 第二项由角图方差的二阶矩及 Cauchy 控制。若在 $V^p d\nu$ 下取图，该项就是相应尾概率。这里仅传递给定的密度估计，未对一般临界极限断定它成立。
