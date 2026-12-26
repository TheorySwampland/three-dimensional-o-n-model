# 真实正场下的逐边响应与纵横亏损

研究推导，待复核。有限铁磁单位球面图，$N\ge3$。齐向场 $\sum h_i X_i$，$h_i\ge0$。取另外两根轴 $Y,Z$，置 $z=Y+\mathrm iZ$。以下用非负窗下标作线性组合，记
$$
 M_w=\langle X_w\rangle,\quad L_w=\langle |s_w|^2\rangle,\quad
 K=K_{wu}=\langle Y_wY_u\rangle,\quad
 P=P_{wu}=\operatorname{Cov}(X_w,X_u),\quad
 T=\tfrac12\operatorname{Cov}(|s_w|^2,X_u).
$$
$w,u$ 可重叠。若 $w=e_i+e_j$ 是两个单位点窗之和，则 $T=\partial_{J_{ij}}M_u$ 是一条真实标量边的导数。

## 结论

有
$$
 \boxed{\begin{aligned}
       |T-KM_w|^2&\le 2 K L_w(K-P)
                             \le 2 K L_w M_w M_u,\\
       |T-PM_w|^2&\le (L_w-M_w^2)(K^2-P^2).
 \end{aligned}}                                                     \tag{1}
$$
第二式也即控制中心化之后 $|s_w-\langle s_w\rangle|^2$ 与 $X_u$ 的协方差。在三维齐次偶周期图上，$h_i=h>0$，$M=M(\beta,h)$，$S=M/h$，$M'=\partial_h M$，$g=\langle s_0\cdot s_{e_1}\rangle$，则
$$
        \boxed{\qquad
           |\partial_\beta M-12 M M'|
                 \le 6\sqrt{(2+2g-4M^2)(S^2-M'^2)} .
              \qquad}                                               \tag{2}
$$
这是中心化后的改键响应界。$N=3,4$ 另有[倾斜投影](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#一均匀场)对场磁化率倒数的比较。

## 允许实平移

[双窗矩阵 (1)](twin.md#结论)仍适用于下列情形。

* 原先的视角平面取 $Y,Z$，保留任意垂直于该平面的实向量场。
* 在 $s_w,s_u$ 上各加一个任意常向量，也垂直于该平面。相应地，平方模、均值与协方差都用平移后的向量计算。$z_w,z_u$ 不变。

确实，在[两个二次因子的构造](twin.md#另加两个二次因子)中，旧点的垂直实场作为其余轴的实均值，取原场的一半。新点的垂直均值正好取所加常向量。它们都不改变两荷开管。高斯分部放回旧点自旋后，旧点得实际实场，新点的条件均值就作上述平移。仍有绕 $Y,Z$ 平面转动的对称性和单轴反射。由此 (4)–(5) 的二次式分解照旧。这时 $G_{wu}=2K$，给定正交补后，平面内是零场铁磁圆周图，故对非负窗仍有 $G\ge0$ 且同号四点矩非负。

## 用场表作一次有符号测试

在 (1) 所用的齐向场图中，令 $\mathcal A$ 为两个同时作用于全部点的转动导数的复组合，使
$$
             \mathcal A X=-z,\qquad
             \mathcal A z=0,\qquad
             \mathcal A\bar z=2X .
$$
由整体转动，$\langle z_h H\rangle=\langle\mathcal A H\rangle$。于是
$$
 \begin{aligned}
    G_{wh}&=2 M_w,\\
    \langle z_w z_u\bar z_h^2\rangle
       &=8(\langle X_w X_u\rangle-K),\\
    \operatorname{Cov}(|s_w|^2,z_u\bar z_h)&=4T,\qquad
    \operatorname{Cov}(X_w,z_u\bar z_h)=2(P-K).
 \end{aligned}
$$
第二行由对 $\bar z_w\bar z_u$ 作两次转动并用共轭得到。第三行第一式用平方模转动不变。故双窗式在 $f=h$ 的亏损为 $D(h)=8(K-P)$，同时 $0\le K-P\le M_w M_u$。

令 $\delta=K-P$。只将 $s_w$ 换成 $s_w+t e_X$，$t\in\mathbb R$。双窗交叉项变为 $4(K M_w-T+t\delta)$。由其二阶子式得
$$
          (K M_w-T+t\delta)^2\le
                    2K\delta (L_w+2t M_w+t^2).                    \tag{3}
$$
$t=0$ 即 (1) 第一行。将 $t+M_w$ 作新变量。若 $\delta>0$，要求右边减左边的二次式在全轴非负，得
$(P M_w-T)^2\le(L_w-M_w^2)\delta(2K-\delta)$。这包括二次项为零时对一次项的约束。若 $\delta=0$ 则 $T=K M_w$。因此 (1) 的第二行也成立。

## 求和

在任意图上取 $w=e_i+e_j,u=e_x$，则 $L_w\le4$，$K=K_{ix}+K_{jx}$。从 (1) 得
$$
 \left|\partial_{J_{ij}}M_x-(M_i+M_j)(K_{ix}+K_{jx})\right|
   \le 2\sqrt2\sqrt{(K_{ix}+K_{jx})(M_i+M_j) M_x}.
                                                                    \tag{4}
$$
这里横向核在根号内。此前一版将其移到了根号外，应撤去由此推出的全分量 $h/M$ 一致斜率界。

齐次周期图上改用 (1) 第二行。按无向边求和时，$\sum_{ij}(K_{ix}+K_{jx})=6S$ 由 $G_{xh}=2M$ 得到，$\sum_{ij}(P_{ix}+P_{jx})=6M'$ 由实场微分得到。由 (3) 或空轴比较知 $K\pm P\ge0$。于是
$$
    \sum_{ij}|\partial_{J_{ij}}M_x-2M(P_{ix}+P_{jx})|
       \le \sqrt{2+2g-4M^2}\,
                  \sqrt{6(S+M')\,6(S-M')},
$$
用的是对两因子平方根的 Cauchy。由此即得 (2)。
