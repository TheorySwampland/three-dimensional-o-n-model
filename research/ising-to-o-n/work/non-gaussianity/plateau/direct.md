# 保留两枚真根时的指定三角方向

**研究推导，待复核。** 用[三角配对](triangle.md#结论)的有限零场铁磁球面，固定有限 $N\ge3$，$\phi=\sqrt2\,s,\ z=s^1+\mathrm i s^2,\ Y=\phi^3$。沿用 $V,S,\Pi$，$\Pi$ 的每一对均用质量 $V$ 的普通桥。这里两枚外端取非负窗，不要求它们到内端的二点响应小。近处两窗各自的配对方向也可以指定。

## 任意固定数目的普通腿

给非负窗 $P,U,h$，假设
$$
 \begin{aligned}
      V(P,U)+V(P,h)+V(U,h)+V(h,h)&\le C_0,\\
       S_h(h,h)+S_h(U,U)+S(P,h;U,U)&\le\gamma,\qquad 0<\gamma\le1 .
 \end{aligned}                                                       \tag{1}
$$
不要求 $V(P,P)$ 或 $V(U,U)$ 有界。取偶数 $m\ge2$ 和磁腿 $Z_1,\ldots,Z_m$，每枚为 $\bar z_U$ 或一枚实际普通窗色 $a_i\cdot\phi_{f_i}$，$0\le f_i\le h,\ a_i\in\mathbb C^N,\ |a_i|\le1$。以 $\operatorname{Wick}$ 表相应各二点积按完全配对求和，空表取一。则
$$
  \boxed{\quad
    \left\langle z_P^2\prod_{i=1}^m Z_i\right\rangle
       =\sum_{i<j}\langle z_P^2 Z_i Z_j\rangle
                  \operatorname{Wick}\big((Z_l)_{l\ne i,j}\big)
                                   +O_{m,C_0,N}(\sqrt\gamma).
       \quad}                                                       \tag{2}
$$
两枚 $P$ 可以是真点或微小窗；保留它们到指定两根腿的完整四点，不将该四点替成高斯配对。

为证，所有含 $k$ 枚 $z_P$、其它为上列标签的 $2l$ 阶累积量在 $l\ge2,\ 0\le k\le2$ 时都满足
$$
               |\operatorname{cum}_{2l}|\lesssim_{l,C_0,N}
                                            \gamma^{(l-k)/2}.       \tag{3}
$$
沿用[正交轴场的读数 (5)](triangle.md#正交轴上的磁场不会在二阶多出大量正值)，这次把该处的 $\phi_q^1+\mathrm i\xi Y_q$ 换成
$$
          H=\phi_h^1+\sum_j y_j\,u_j\cdot\phi_{f_j},
           \qquad
           u_j\in\{e_1,\mathrm i e_2,\ldots,\mathrm i e_N\},
                  \qquad |y_j|\le 1/(8l).
$$
求和只用拟抽取的普通标签，至多 $2l$ 枚。因 $f_j\le h$，$H$ 在实锥内。对
$\sqrt\gamma\,b z_P+c\bar z_U+H$、$0\le b,c\le1$ 使用该处四阶计算。普通腿可以不同，仍有 $-\operatorname{cum}_4\lesssim\gamma$。具体地，将普通腿按 [四腿型的三种分拆](../summable/average.md#两对变量的正性)逐项用 $h$ 上控。两枚 $P$ 一定分别接到其余两腿，系数有界。一枚 $P$ 和两枚 $U$ 只用 $S(P,h;U,U)\le\gamma$，一枚 $P$ 和至多一枚 $U$ 的三种分拆都只付 $O(\sqrt\gamma)$，再乘 $P$ 自身的 $\sqrt\gamma$。无 $P$ 时两枚 $U$ 不会互接，故只须用 $S_h(U,U),S_h(h,U),S_h(h,h)$；多于两枚 $U$ 时四阶为零。锥方向的根乘积给 $2l$ 阶至多 $C_l\gamma^{l/2}$。按多项式系数取每个 $y_j$ 恰一次及 $b^k$ 和所需的 $c$ 次数，除去 $\gamma^{k/2}$ 即得 (3)。一般复色由线性组合恢复。

普通二点中 $z_P$ 与自身、$\bar z_U$ 与自身均不能接，其余全部有界。由 (3)，联合矩的累积量分拆中只需留二点和含两枚 $P$ 的四阶块。前者两枚 $P$ 必各自接一枚标签，后者还要选同一块中另两枚标签。按这对标签合并就得到 (2)。

## 只取一份首段交换

任取 $0\le q,g\le h$。有
$$
   \boxed{\quad
       \Pi(P,U;\ P,q;\ g,U)=
             V(g,U)\,\frac{\langle z_P^2\bar z_q\bar z_U\rangle}2
                                           +O(\sqrt\gamma).
              \quad}                                                \tag{4}
$$
此处 $P$ 接的是 $q$，而 $g$ 接 $U$，没有交换 $q,g$ 后取平均。把
$$
           C=\langle z_P^2\bar z_U^2 z_g\bar z_q\rangle,\qquad
           K=\langle z_P^2\bar z_U^2 Y_gY_q\rangle
$$
按 (2) 展开。$C$ 中可以保留两枚 $U$，贡献 $V(g,q)\langle z_P^2\bar z_U^2\rangle$，也可以保留一枚 $U$ 及 $q$，有两种，贡献 $2V(g,U)\langle z_P^2\bar z_U\bar z_q\rangle$。$K$ 只有第一种。按[普通桥的配对](../traceaxis/active.md#普通链的绝对时间)，$K$ 的两个第三色标签必互接，恰对应 $C$ 中 $g,q$ 互接的全部双射。剩下四种双射各给 (4) 左侧，故 $C-K$ 除以四即得所求。

当 $U$ 换为 $U_1+U_2$ 且 (1) 仍成立，取两枚不同外端的对称和可按二次式极化。这个操作保持近窗的指定方向。

## 两个有号外端的反对称部分

在[三角配对的几何](triangle.md#结论)中，(1) 第二行用 $U+W$ 代 $U$，再要求 $V(P,D)^2+V(h,D)^2\le\gamma$，并对 $q,g$ 各要求 $V(q,D)^2,V(g,D)^2\le\gamma$。设
$$
             J(q,g)=\Pi(P,D;\ P,q;\ g,D),\qquad X=S_P(D,D).
$$
则
$$
       \boxed{\qquad
          |J(q,g)-J(g,q)|\lesssim\gamma+\sqrt{\gamma X}.
               \qquad}                                             \tag{5}
$$
事实上 $4(J(q,g)-J(g,q))$ 恰是上文 $C$ 换成有号端 $D$ 后在 $q,g$ 两种次序下的差，因 $K$ 对称。[两枚近窗留在同一平面 (7)](triangle.md#两枚近窗留在同一平面)的证明不需要正、负两枚近窗相同。六阶项用 $\partial_g T_P(D,D,q)$ 及 $S(P,g;D,D)\lesssim\gamma$，其余分拆中各一阶响应按所列假设。两份 $V(g,q)\langle z_P^2\bar z_D^2\rangle$ 相消，得到 (5)。这一步未将对称部分的单侧下界改为绝对值界。

所有结论在固定各窗后都可传到热力学极限。对三维周期磁化率端点 $\beta_*$，在[多尺度参考根](../reconnect/move.md#多尺度参考根)的几何下，取 $T$ 为内端的普通窗尺度，令 $P$ 由原内根概率乘 $\sqrt T$，$h$ 为高度 $O(T^{-5/2})$ 的非负体积磁窗，$U$ 为原非负外壳除以 $\sqrt T$。在 $P$ 的支撑按该页要求足够小的条件下，该页对 (2) 的证明给 (1) 第二行取该段预算的固定倍数。若普通窗支撑需扩大固定倍数，可将其起始尺度移后固定步数，常数按此调整。上式 (4) 不要求 $\gamma$ 是这个特定预算。
