# 中段两头共用一枚磁窗的四荷估计

**研究推导，待复核。** 取[首达密度比](middle.md)的三维零场最近邻单位球面，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度的周期极限。固定有限整数 $N\ge3$。以下不要求 W。[中段的七次插值](seventh.md)用两头分别向外的角荷。本页让两头仍取异号，先把两个外窗放在同一个场上，再在余图叠加三份同向偶极。

## 有限图上的判据

有限零场铁磁图，度与键强有固定上界。原图平方半径一，$z=X+\mathrm iY$ 为实际自旋的前两轴。对 $i\ne j$、平方半径表 $q$ 及非负磁窗 $f$ 写
$$
  C_l(q;f)=\langle z_i^l\bar z_j^l e^{2X_f}\rangle_q,\qquad
  k_l=C_l(\mathbf1;0),\qquad
  \vartheta=
     \begin{cases}
          1/5,&N=3,4,\\
          5/27,&N\ge5 .
     \end{cases}
$$
窗 $w,W$ 非负，$f=w+W$ 的逐点上界固定。取质量 $\langle z_w\bar z_W\rangle$ 的普通桥 $\mu_{wW}$，$I_t$ 为位置，$\zeta$ 为寿命。两次实际时间 $0<t<s<\zeta$ 的中段扣完以后，$q_{t,s}=\mathbf1-T_{[t,s]}$，记
$$
    D_{q}(i,j)=\frac{C_2(q;0)}{q_i^2 q_j^2}.
$$
有
$$
 \boxed{\quad
   \int d\mu_{wW}\int_{0<t<s<\zeta}
        \mathbf1_{\{I_t=i,\ I_s=j\}} D_{q_{t,s}}(i,j)\,dt\,ds
       \ \lesssim\ k_3^{1-\vartheta}
                       C_4(\mathbf1;9f)^\vartheta .
       \quad}                                                       \tag{1}
$$
该式保留指定外臂配法，不把两臂分别换成当前二点。左边可再乘任意 $[0,1]$ 权，包括按整条路选出的切口位于 $(t,s)$ 的指示。$N=3,4$ 时它控制[跨切口密度比 (4)](middle.md#由密度比得到的用途)中的相应项。$N\ge5$ 时这里只估计所写的二荷积分。

## 在同一张余图计费

令 $\Gamma_q$ 是两条指定普通桥 $i\to w,\ j\to W$ 的总质量，使用[共同的扣量](../traceaxis/active.md#普通链的绝对时间)。这里 $q$ 先固定。给定前两轴平方振幅 $a$，以帽表示条件圆周图上的量。定向为 $z_i,\bar z_j,\bar z_w,z_W$，保留这两对配法，故
$$
      \Gamma_q\le \langle z_i\bar z_j |z_f|^2\rangle_q
                    =\mathbb E_{a\mid q} H_a,\qquad
                 H_a=\widehat{\langle z_i\bar z_j |z_f|^2\rangle}.
$$
第一次不等式只放开配法及增大非负的磁腿。加一枚单位公共点，把定向实场 $2X_f$ 写成到该点的铁磁键，统一转角后固定此点。记
$$
       Z_a(u)=\widehat{\langle e^{2u X_f}\rangle},\qquad
       c_l(u)=\widehat{\langle z_i^l\bar z_j^l e^{2u X_f}\rangle}/Z_a(u)
                 \qquad (u\ge0).
$$
保留 $z_f\bar z_f$ 项给 $H_a\le Z_a(1)c_1(1)$。$c_l(u)$ 都随 $u$ 不减，由角度 Ginibre 得到。对整数偶极 $P=i-j$ 用[双角和差](../slow/angle.md#有限图)，先取 $P,P$，再取 $2P,P$，得到
$$
      c_1(u)^4\le c_2(u),\qquad
      c_2(u)^2 c_1(u)\le c_3(u),\qquad
      c_2(u)c_1(u)^5\le c_3(u).
$$
第二式在无半径时先约去一份 $c_1(u)$，为零时显然。恢复半径只会使左边更小。用到的半径都至多一。

若 $N=3,4$，$H_a$ 和 $c_2(0)$ 都是 $a$ 的递增函数。前者只需在零场展开一正一负两枚磁腿，用角度 Ginibre。于是[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)给
$$
 \begin{aligned}
 C_2(q;0)\Gamma_q^5
   &\le\mathbb E_{a\mid q}[c_2(0) H_a^5]
    \le\mathbb E_{a\mid q}[Z_a(1)^5 c_3(1)]
      \le C_3(q;5f).
 \end{aligned}
$$
最后用 $Z_a(1)^5\le Z_a(5)$ 及 $c_3(1)\le c_3(5)$。

全部 $N$ 都有 $c_1(1)^9\le c_3(1)$，另由[同号腿上界](../traceaxis/active.md#一访的矩阵)有 $c_2(0)\le2c_1(0)^2$，故 $c_2(0)^{5/2}\le\sqrt2 c_3(0)$。分别作 Jensen 得
$$
 \Gamma_q^9\le\mathbb E_{a\mid q}[Z_a(1)^9 c_3(1)]
             \le C_3(q;9f),\qquad
 C_2(q;0)^{5/2}\le\sqrt2 C_3(q;0).
$$
前者取 $3/5$ 次幂，后者取 $2/5$ 次幂相乘。合并两个分量范围，利用场指数展开中的非负系数，
$$
      \boxed{\qquad C_2(q;0)\Gamma_q^{1/\vartheta}
                         \lesssim C_3(q;9f) .\qquad}                 \tag{2}
$$
五分量以上用这一式无需假定两块振幅正关联。

## 恢复中段与两处逆幂

令 $\sigma$ 是原图的 $i\to j$ 普通桥，$q=\mathbf1-T(\sigma)$。有
$$
       \int\frac{C_l(q;h)}{q_i^2q_j^2}\,d\mu_{ij}(\sigma)
                   \lesssim C_{l+1}(\mathbf1;h)
           \qquad(l=2,3,\quad h=0,9f).                             \tag{3}
$$
先去掉逆幂。展开所有磁腿，$C_{l+1}$ 中有一对指定的 $z_i,\bar z_j$ 互接的部分即为该积分，读这条指定桥后其余腿留在余图上。

为恢复逆幂，可先在原图取前两轴的振幅，把全部标记留在该平面上。由[同链染色 (2)](../traceaxis/color.md#一份公共的底层测度)，各指定配法的步列、绝对时间和联合权不变。场腿用至单位公共点的箭头表示，公共点处只配平总数，指定桥不走场边。放开该桥的指定后，整图条件角表只有 $i,j$ 的固定外荷。给定箭头及配对，在 $i$ 有 $d$ 个平面接合，其中指定桥用 $d_0$ 个。其余 $l$ 枚同号标签互不相接，所以 $d-d_0\ge l$。若指定桥用去原平面可用平方振幅的比例为 $1-U$，则
$$
           U\sim\operatorname{Beta}(1+d-d_0,d_0),\qquad
                   q_i\ge U .
$$
这是角表的 Dirichlet 时间份额，故 $q_i^{-2}$ 的条件均值至多 $C(1+d)^2$。另一端同理，两个位置的时间分配条件独立。放开指定配法，接合次数由入星总重数和固定外荷上控。两处星各多一条场边，其强度有界。[固定余荷的单边重数](../../switch/visit/mark.md#余荷固定时的边占用矩)给一致四阶矩，不要求公共点度数有界。积分振幅即得 (3)。

按中段先读的次序，两次切口把 (1) 左边写成
$$
       \int \frac{C_2(q;0)}{q_i^2q_j^2}\,\Gamma_q\,d\mu_{ij} .
$$
在带权测度上用 $1/\vartheta$ 次 Hölder，由 (2) 及 (3) 即得 (1)。每一对时刻单独使用它们的实际余图，只在最后求和。

## 在宽纪录上

设 $3/2<\rho<3$，沿用[二荷纪录](../twoplane/regular.md#结论)的
$$
     g_R=\langle z_0\bar z_{R e_1}\rangle,\qquad
     b_d^2=\langle z_0^2\bar z_{d e_1}^2\rangle,\qquad
     B(d)=\max_{1\le l\le d}(l/d)^\rho b_l .
$$
$R$ 为二进半径，$B(R)\lesssim b_R$。$f$ 支在 $Q_{C R}$，高度至多 $C/(R^3\sqrt{g_R})$。令 $i,j\in Q_{C R}$，$d=|i-j|_\infty\wedge R\ge1$，$G_{ij}=\langle z_i\bar z_j\rangle$。则 (1) 左边的热力学上极限有界于 $C B(d)^{3+\vartheta}$。若 $G_{ij}\ge c g_R$，还能用
$$
       \boxed{\qquad
        C B(d)^{3+\vartheta}\,
                \min\{1,B(d)/G_{ij}\}^{1+\vartheta}.
              \qquad}                                             \tag{4}
$$

确实，按[实场的有限阶截断](../offdiagonal/window.md#实场与格距极限)，只需处理
$$
              J_k=\langle z_i^k\bar z_j^k |z_F|^{2l}\rangle
$$
其中 $l$ 取固定有限表，$F\ge 9f$ 可增加一座相同尺度的远窗。说明截断在四荷上也成立。沿场的指数参数从一加至二，由[逐条加腿 (2)](../tensor/flag.md#按固定标签逐次加一条腿)，带八枚固定腿的未归一配分至多放大 $2^8$ 乘无标记配分比。无标记比由次高斯界及 $G(f,f)\lesssim1$ 一致有界。因此超过固定阶的非负尾和不超过原值一半。

取远窗为距原盒 $D R$ 量级、边长 $R$、权 $1/(R^3\sqrt{g_R})$ 的常数窗，$D$ 充分大固定。由[普通增长](../twoplane/regular.md#结论)，$J_0\gtrsim_l1$。由[二荷带普通窗 (1)](../offdiagonal/window.md#结论)，$J_2\lesssim_l B(d)^2$。用[固定背景移动次数 (4)](../slow/quartic.md#在剩余背景上移动次数)，$J_k/(k!)^2$ 对数凹，从 $0,2$ 外推得 $J_k\lesssim_l B(d)^k$，$k=3,4$。

在 $G_{ij}\ge c g_R$ 时同一远窗还给 $J_1\gtrsim_l G_{ij}$。具体只保留远窗作全部普通腿，使用上述[同一背景的三角式](../slow/quartic.md#在剩余背景上移动次数)。其中两处到远窗的响应均至多 $C\sqrt{g_R}/D$，所以对 $0,\ldots,l$ 逐级估计，除以远窗相应偶矩的平方根后，总误差至多 $C_l\sqrt{g_R}/D$。初值为 $\sqrt{G_{ij}}$，取 $D$ 充分大即得。改从 $1,2$ 外推得
$$
                 J_k\lesssim_l B(d)^{2k-2}/G_{ij}^{k-2}.
$$
将 $k=3,4$ 两个估计代入 (1) 得 (4)。

尤其 $|i-j|_\infty\asymp R$ 时用[同尺度两点比较](../onset/pin.md#结论)，合计所有这类点对的费用至多
$$
              C R^6 b_R^{4+2\vartheta}g_R^{-1-\vartheta}.
$$
$N=3,4$ 时这比[七次估计 (1)](seventh.md#结论)多保留 $(b_R/\sqrt{g_R})^{4/35}$，且不再付 $R^\epsilon$。若在此列 $b_R\le R^{p-3+o(1)},\ g_R\ge R^{x-3-o(1)}$，则 $11p<9+3x$ 时是负幂。$p=x=9/8$ 时恰到零幂。本页不控制相距很近的两处访问合计，也未保证跨首达切口的总费用小于任意给定正倍数的 $\log R$。
