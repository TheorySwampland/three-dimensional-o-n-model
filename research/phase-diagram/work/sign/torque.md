# 两向量场的强场端同时趋于硬钉

**研究推导，待复核。** 有限铁磁单位球面图，最大度数及最大加权度有界，$N\ge3$ 固定。取互相正交的 $X,Y,Z$ 轴，场为 $Z(f)+X(g)$，$f,g$ 逐点非负。记 $F_{f,g}(u)$ 为两场夹角余弦改成 $u$ 时的对数配分，
$$
        P(f,g)=F'_{f,g}(0),\qquad I(f,g)=F_{f,g}(1)-F_{f,g}(0).
$$
若 $A$ 上的 $f_i\ge H>0$ 且 $g_i=0$，将 $A$ 各点全钉为 $Z+$，其余场不动。用 $P([A],g)$ 记相应的角导数，转动 $g$ 时 $A$ 保持 $Z+$，其余 $f$ 场保持同向。则
$$
 \boxed{\quad
         e^{-C/H}P(f,g)\le P([A],g)\le e^{C/H}P(f,g).
         \quad}                                                     \tag{1}
$$
常数只读 $N$ 和两个度数上界。交换两组场后同样成立。因此在两组场非零处均至少为 $H$ 且支撑不交时，将两组都硬钉的角代价 $I$ 与原两场角代价在 $C_H$ 倍内，常数与点数、场的上界无关。该比较与[一组同向强场的磁化](limit.md)不同，两组方向允许正交，比较的是角导数。这里只强化原来已有正场的位置。

## 带空轴的局部响应

写 $T_{ij}=\langle Y_iY_j\rangle$。若 $g_i=0$、$t=f_i>0$，任意 $j$ 有
$$
               |\operatorname{Cov}(Z_i,Z_j)|
                              \le C t^{-1}T_{ij}.                  \tag{2}
$$
$t\le1$ 时由[实向量场协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)即得。下取 $t\ge1$。令 $\nu_t$ 为孤立的球面先验乘 $e^{tZ_i}$ 后归一化的概率，$e$ 为 $Z+$ 单位向量。由一维球面坐标积分，
$$
        \nu_t(1-Z_i)^k\le C_k t^{-k}\quad(k=1,2),
          \qquad \nu_t Y_i^2\ge c/t .
$$
有界的入射作用对单点密度只影响固定倍。故 $i=j$ 已成立，以下设 $j\ne i$。

删去 $i$，原有 $d$ 个邻点 $k$。在这些点各加独立实向量场 $w_k$，令 $M(w)$ 为余图中 $Z_j$ 均值，$B(w)$ 为余图配分除以 $w=0$ 时配分。在 $|w_k|\le J_{ik}+2$ 内有
$$
            |\nabla_{w_k}M(w)|\le C T_{jk}.                        \tag{3}
$$
事实上所引实向量场上界以标记路核 $K^\circ_{jk}$ 控制左端。即使附加的 $w$ 不再留空轴，每条标记路的值仍是非负常数乘削弱配分除以原配分。可逐路使用[带标号的球面积分](../../../ising-to-o-n/work/continuity/return.md#带标号的球面积分)，在配对后未用的单点腿按该点的剩余半径缩放，场腿也一起缩放。亦可直接对有 $l$ 次标记配对的位置，把余下 $2m$ 条腿的球面矩系数由 $c_m$ 改成
$$
                 c_{m+l}=c_l c_m\,\mathbb E R^{2m},
              \qquad R^2\sim {\rm Beta}(N/2,l)
$$
其中 $c_m=\prod_{k=0}^{m-1}(N+2k)^{-1}$，$l=0$ 时取 $R=1$。故每个配分比在把 $w$ 撤到零时至多变固定倍。$w=0$ 时余图核就是其 $Y$ 二点。保留这些不访 $i$ 的路，把 $i$ 及入射边放回，各比值仍只变固定倍，因为孤立点的强场配分在分子分母抵消。完整图中其它路也非负，便得 (3)。

## 二阶局部变动

以 $w(u)$ 表示 $w_k=J_{ik}u$。设
$$
      L=\sum_{k\sim i}J_{ik}T_{jk},\qquad
      H_e(w)=[M(w)-M(w(e))] B(w) .
$$
在上一节的场范围内，$B$ 有一致正上下界及有界的一二阶导数。对 $|u|\le1$，令
$$
                H_u(w)=[M(w)-M(w(u))]B(w).
$$
记 $D_{w_k}$ 为沿该点任意单位方向的导数。由该点自旋的单位长度，对 $H_u$ 总有 $\Delta_{w_k}H_u=H_u$。固定两邻点 $k,l$。若 $k=l$，只在 $w(u)$ 的单位球内变动这一点的向量场，直接用 $\Delta_{w_k}H_u=H_u$ 的球内估计及 (3) 得到 $|D_{w_k}^2 M(w(u))|\le C T_{jk}$。$k\ne l$ 时只动这两处，$H_u$ 在所取单位球内的上界为 $C(T_{jk}+T_{jl})$，且
$\Delta_{w_k,w_l}H_u=2H_u$。故
$$
       |D_{w_k}D_{w_l} M(w(u))|\le C(T_{jk}+T_{jl}).
$$
所用二阶内部估计可将满足 $\Delta H=aH$ 的实函数乘 $\cos(\sqrt a\,z)$，在多一维成为调和函数，再用单位球的 Poisson 公式。除去 $B$ 时只用有界导数及正下界。现在沿 $w(u)$ 的二阶导数中每项乘 $J_{ik}J_{il}$，由加权度界都能保留 $L$。一次导数直接用 (3)，于是
$$
 |H_e(w(u))-\ell\cdot(u-e)|\le C L |u-e|^2,\qquad |\ell|\le C L.     \tag{4}
$$

## 消去切方向

记 $m_i=\langle Z_i\rangle$。按 $s_i$ 条件化，
$$
 \operatorname{Cov}(Z_i,Z_j)
       =\frac{\nu_t[(Z_i-m_i) H_e(w(s_i))]}{\nu_t B(w(s_i))}.
$$
(4) 中与 $e$ 正交的一次项因 $\nu_t$ 对称而消失。剩下一次项和余项都由 $C L(1-Z_i)$ 控制，且 $1-m_i\le C/t$，所以
$$
                  |\operatorname{Cov}(Z_i,Z_j)|\le C L/t^2.        \tag{5}
$$
另一方面每个邻点都有 $J_{ik}T_{jk}\le Ct T_{ji}$。确实给定 $Y^\perp$ 投影后，$Y$ 符号是零场铁磁 Ising。写 $a_l=|Y_l|$，$G$ 为符号二点。由 Griffiths，
$$
         G(j,i)\ge G(j,k)\tanh(J_{ik}a_i a_k)
                            \ge c J_{ik}a_i a_k G(j,k).
$$
乘 $a_j a_i$，给定其余点投影时，$a_i^2$ 的条件均值至少为 $c/t$，且 $G(j,k)$ 随 $a_i$ 不减。用一维正关联即得。将有限个邻点求和，代入 (5) 完成 (2)。

## 两组场的角导数

在 $X,Y$ 及 $Z,Y$ 平面内分别作共同转动，得
$$
       \langle X_i\rangle=\sum_j T_{ij}g_j,\qquad
       \langle Z_j\rangle=\sum_i T_{ji}f_i.
$$
两场正交时
$$
           P(f,g)=\sum_j g_j\langle Z_j\rangle
                    =\sum_i f_i\langle X_i\rangle .
$$
把 $A$ 上的场同乘 $u\ge1$。用 (2)、$T_{ij}\ge0$ 以及 $f_i(u)\ge uH$，
$$
       |\partial_u P(f(u),g)|
          \le \frac C{u^2 H}\sum_{i\in A} f_i(u)\langle X_i\rangle
          \le \frac C{u^2 H}P(f(u),g).
$$
积分到无穷得 (1)。有限图上取硬钉极限时，第一式的 $g_j\langle Z_j\rangle$ 各项直接收敛。在两组分别趋向无穷时先对有限场用两次比较，再按[单角分解](../interface/spare.md#一条坐标线)的 $I\le P\le 2I$ 取极限即可。直接跨两组的边在硬钉图中也计入。

特别，若 $A,E$ 不交，$S$ 与两者都不交，在[正交增场式 (2)](wedge.md)取 $f=\mathbf 1_A,\ g=\mathbf 1_E,\ h=\mathbf 1_S$，得到
$$
      I(A,E)\le C\left[I(A\cup S,E)
                    +\sqrt{I(A\cup S,E)\,R}\right],
      \qquad R=\left\langle Y(\mathbf1_E)Y(\mathbf1_S)
                        \right\rangle_{Z(\mathbf1_E)+X(\mathbf1_A)}.
$$
左边与右边的 $I$ 这里都已换成真实硬钉的代价，$R$ 仍用有限场。它不受 $S$ 的点数无关界的直接控制。
