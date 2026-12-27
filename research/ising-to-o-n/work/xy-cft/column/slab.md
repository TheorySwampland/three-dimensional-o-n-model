# 用薄环放宽两色共同费用的检验

**原格条件推导，待复核。** 采用[一道真环上的两色共同费用](../multiplication/conflict.md)。利用薄环的数目和分片面积，单侧对数交比容许高到三半次幂。此处的检验用于[祖先格的稀有真角事件](../multiplication/lattice.md#假设)，没有假定两色同时已能逐点作有号比较。

## 环与资料

三维临界最近邻零场自由 XY。$A$ 读 $Q_r$ 内的真角，$B$ 读 $Q_R$ 以外的真角，两者可用独立私有数。记
$$
      p=P(A\cap B)>0,\qquad u=\log(1/p),\qquad
      h=\log(P(A)P(B)/p^2),\qquad \nu=P(\,\cdot\mid A\cap B).
$$
用 $m$ 道闭带
$$
      D_i=Q_{l_i+w_i}\setminus Q_{l_i-1},\qquad
      1\le w_i\le l_i,\quad n_i=l_i/w_i,\quad
      r<l_1,\quad l_i+2w_i\le l_{i+1},\quad l_m+w_m<R .
$$
两色轴在全族固定。给定真角，用各自同号边的独立核开两色 FK 表。取 $V_i$ 为本带全部振幅和两色内边开闭，$k_i$ 为两色截断穿越团总数。记两色穿越团号为 $S_i,T_i$。把这些号视为外给值，其余号全部积分。在内外两侧 $j=-,+$ 分别写
$$
            r_{ij}(x,y)=Z_{ij}(x,y)/Z_{ij}(+,+).
$$
分解见[内外各一份配分 (2)](../multiplication/conflict.md#记录和两侧的配分)，正号要求每枚团均取正。置
$$
 \begin{aligned}
 c_{ij}^X(x)&=-\log r_{ij}(x,+),&
 c_{ij}^Y(y)&=-\log r_{ij}(+,y),\\
 J_{ij}(x,y)&=\log\frac{r_{ij}(x,+)r_{ij}(+,y)}{r_{ij}(x,y)},&
 J_i&=\sum_j J_{ij}(S_i,T_i).
 \end{aligned}
$$
定义 $C_i^X=\sum_j c_{ij}^X(S_i)$，$C_i^Y$ 类同。这些量都非负。取只读 $V_i$ 的 $\Psi_i\ge0$，设有固定 $a>0,C_*<\infty$ 使
$$
                \log E_P e^{a\Psi_i}\le C_* n_i^2.                 \tag{1}
$$
则有
$$
  \boxed{\quad
    \sum_i E_\nu\big[(u-J_i)_+ + C_i^X+C_i^Y
                     + k_i^{3/2}/n_i+\Psi_i\big]
               \le C\left(u+\sum_i n_i^2\right)+m h .
             \quad}                                                 \tag{2}
$$
这里 $C$ 可依赖 $a,C_*$。

## 面积计数

一带上有
$$
                 \log E_P e^{a_0 k_i^{3/2}/n_i}
                         \le C n_i^2                               \tag{3}
$$
对某个固定 $a_0>0$ 成立。只需处理 $w_i$ 足够大，其余用截面点数 $O(n_i^2)$。取 $s=\lfloor w_i/16\rfloor$。用 $O(n_i^2)$ 座 $Q_s(z)$ 覆盖中截面，中心取自间距 $s$ 的格网，$Q_{2s}(z)$ 都在带内。
每枚截断穿越团在经过的某小盒中给出一枚从 $s$ 到 $2s$ 的本色截断穿越团。不同的同色团不能在小带内合并。令 $L_z$ 为小带中两色穿越团总数。由[截断簇尾 (5)](../risk/truncated.md#三维的窄层)和[另一色外记录](../risk/bands.md#对新增资料平均)，给小带外的无号资料后 $E e^{c L_z^{3/2}}\le C$。两色合用只需一次 Hölder。由 $k_i\le\sum_z L_z$ 有
$$
                   k_i^{3/2}/n_i\le C\sum_z L_z^{3/2}.
$$
中心按坐标模五分色，同类小带互不交。逐道给外记录再积分，类间 Hölder，得 (3)。

$D_i$ 与在它之外的所有后续带之间，曲率至多 $C n_i^2$。确实用 $O(n_i^2)$ 枚直径足够小于 $w_i$ 的片覆盖 $D_i$，按[串联与分片](../../lee/series.md#串联与分片)、[柱曲率](history.md)，每片在同尺度的余量内只付常数。若 $w_i$ 有界可对每点用总边强。令
$$
       I(H)=D(\nu_H\Vert P_H),\qquad
       W_i^X=(V_i,S_i),\qquad W_i^Y=(V_i,T_i).
$$
由[单轴双向密度 (1)](../risk/orthogonal.md)，每次把一份 $W_i^X$ 和后续全部同类记录分开，真实联合律不超过相应边缘积的 $\exp(C n_i^2)$ 倍。这里 $X$ 的完整真号可先给再忘掉未用者。
故数据处理及改为乘积参照给
$$
       \sum_i I(V_i)\le\sum_i I(W_i^X)
                  \le u+C\sum_i n_i^2 ,
$$
对 $Y$ 亦然。由熵变分式及 (1)、(3) 可支付 (2) 中 $k_i^{3/2}/n_i$ 和 $\Psi_i$，也能支付 $k_i\le n_i^2+k_i^{3/2}/n_i$。

剩余各项沿用[费用的分解 (4)–(6)](../multiplication/conflict.md#费用的分解)。具体地，给出 $V_i$ 后穿越团号表的实际概率等于两侧相应配分比的积再归一，归一常数位于 $[1,2^{k_i}]$。由分别改号的乘积上界，$C_i^X$ 至多为实际 $S_i$ 条件概率的负对数加 $k_i\log2$。因此
$$
             E_\nu C_i^X\le I(W_i^X)+2(\log2)E_\nu k_i
$$
且 $Y$ 类同。给 $W_i=(V_i,S_i,T_i)$ 后两端条件独立，记各自条件概率为 $a_i,b_i$。则 $d\nu_{W_i}/dP_{W_i}=a_i b_i/p$，由 $E_\nu[1/a_i]\le P(B)/p$ 等得 $E_\nu[-\log(a_i b_i)]\le h$。分解此密度为 $V_i$ 上的密度和号表条件密度即给
$$
 E_\nu(u-J_i)_+\le h+I(V_i)+1/e
             +E_\nu[C_i^X+C_i^Y+k_i\log 2].
$$
相加即得 (2)。

## 一批不同半径的环

设 $u\to\infty$，$h=O(\log u)$。假设 $(r,R)$ 中有至少 $c_1\log u$ 座互不交二倍区间 $[l,2l]$，且各 $l\ge u^{1/3}$。取
$$
                   N=\left\lceil(u/\log u)^{1/3}\right\rceil .
$$
从这些区间选 $\asymp\log u$ 座。在每座中取 $\asymp N$ 道带，宽 $w=\lfloor l/(10N)\rfloor$，相邻间隔至少 $w$，各区间两端也留 $2w$。于是 $n_i\asymp N$、$m\asymp N\log u$，$\sum_i n_i^2=O(u)$。由 (2) 必有某一道及其一侧，在某一份实际记录上
$$
 \boxed{\qquad
        J_{ij}(x,y)\ge u/3,\qquad
        t_i=1+n_i^2+\Psi_i+k_i+c_{ij}^X(x)+c_{ij}^Y(y)
                       \le C(u/\log u)^{2/3}.
              \qquad}                                              \tag{4}
$$
确实可选一道使 (2) 左侧的单环被积量在正概率事件上至多 $C(u/m+h)\le C'N^2$。两侧 $J$ 非负且总和至少为 $u-C'N^2$，取较大者。

因此要排除这种罕见重合，一项充分条件是对这些环存在满足 (1) 的费用且两侧都满足
$$
               J_{ij}(x,y)\le f(t_i),\qquad
                 f(t)=o\big(t^{3/2}\log(2+t)\big)                 \tag{5}
$$
其中 $f$ 非降，所有轴固定的可行号表共用同一上界。特别可以用 $C t^{3/2}$。

若[祖先格的两端上界 (2)](../multiplication/lattice.md#假设)失效，写 $L=2+|\log d|$，沿失效列有 $p\ge L^{-M_1}d^2$、$P(A),P(B)\le L^{C_1}d^2$，故 $u=2L+O(\log L)$，$h=O(\log L)$。可在祖先格宽度单位的 $C L^{2-\alpha}$ 至 $c L^2$ 中取出上述 $\asymp_\alpha\log u$ 座区间。每个祖先格至少一格原格长，故 $l$ 足够大。这核对了 (5) 的应用几何。若只在固定比例的一座大区间内取带，可改用 $N\asymp u^{1/3}$，则 $t_i=O(u^{2/3})$，此时需 $f(t)=o(t^{3/2})$。

[强耦合的合改损失](vortex.md)量级 $t\log t$ 仍在 (5) 的允许范围。这里并未证明任何一侧的 (5)。尤其若另需在未读内图中选成本，只能在将它压成只读 $V_i$ 的 (1) 后照原式代入。
