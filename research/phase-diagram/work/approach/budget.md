# 正场下两枚被动标记的位移与一个带幂次的宽度

研究推导，待复核。沿用[零场宽度及正场缺口](prefix.md)的两种比较图。$N=3$ 在单强图上用 $s=2q$，$N=4$ 在原易面图用 $s=q$。令 $M=M_0=h S$ 为各向同性正场磁化，$L_*$ 为该处平均步数。以下 $0<h\le1$。在三维偶周期和热力学极限分别有
$$
 \boxed{\qquad
       Q_L,\ Q_h(\kappa)\ \gtrsim\
           \min\left(\frac1{\sqrt{S L_*}},
                     \frac{(h M)^{-1/3}}{S L_*}\right).
       \qquad}                                                      \tag{1}
$$
在自己的体积上读各向同性参数。若 $h M (S L_*)^{3/2}$ 有界，即得到零场的几何平均宽度。若 $h M L_*^3\to0,\ S/L_*\to\infty$，相对 $1/S$ 有发散增益。前提写成幂次是因为此处仍需和[无条件对数宽度](splitwidth.md)取大。在 $hM L_*^3$ 大时，本页 (1) 本身不给改进。

## 任意两次切口之间的位移表

令 $z=\kappa/(\kappa+s)$，比较图强轴的实际开路为 $v_0,\ldots,v_D$，以 $\mathbf E$ 表两端全图的归一。固定任意 $0\le f(x)\le1$ 的位移表。有
$$
 \boxed{\quad
       \mathbf E\sum_{0\le i<j<D} z^j f(v_{i+1}-v_j)
                  \ \le C S L_*\left(1+h M\sum_x f(x)\right).
       \quad}                                                       \tag{2}
$$
确实在[带弱段的 (3)](prefix.md#在被动段内再切)末式的 $P_l$ 中，把 $v\to w$ 作为从 $W_l$ 至被动场的方向，乘上 $f(v-l)$。当活动路正向读时，$l=v_j$，$v=v_{i+1}$。在保留 $f$ 时仍可移动 $Z_w$ 到 $v$。写 $\zeta=Z+\mathrm i W$，于 $G_l$ 用
$$
       \frac1h\langle W_l W_v Z_v\rangle
                     \le (4h)^{-1}\langle\zeta_v^2\bar\zeta_l\rangle .
$$
右边是递增于被动平方的角荷，故与 $F_0$ 反向关联。把两者分开后 $E F_0=\chi$ 消去归一，被动荷按表序至多其各向同性正场读数。于是左边至多
$$
           C h^{-1}\sum_v f(v-l) E_0[\zeta_v^2\bar\zeta_l] .
$$
余下整图已经是各向同性，先拆回
$$
        E_0[\zeta_v^2\bar\zeta_l]
                  =4 E_0[W_l W_v Z_v]+E_0[\zeta_v^2\zeta_l].
$$
第一项非负，求和除以 $h$ 为 $4 E_0[\zeta_0^2]/h^2$。确实可以平移 $v$ 到零后对 $l$ 作 Ward 求和。第二项至多 $M E_0[\zeta_0^2]$，由[同号稳定偏导](../anisotropy/harmonic.md#改变场强的两个界)可先后在第 $v$ 点对同号源求导两次，第 $l$ 点同号对数导数不增。用[单点与近邻二荷的比较](../disorder/duration.md#确定一次矩)
$$
                  E_0[\zeta_0^2]\asymp h^2 S L_*
$$
就证得 (2)。成本中的 $hM$ 来自第三枚同号荷，不按最坏角振幅取值。

## 在终点以前反复使用同一半径

令 $R\ge1$，取 $f$ 为半径 $R$ 的最大范数球指示。对每个 $j<D$，至少有 $\min(j,\lfloor R\rfloor)$ 个 $i<j$ 会落在该表中，故 (2) 给
$$
      \mathbf E\sum_{j<D} \min(j,\lfloor R\rfloor) z^j
                       \le C S L_*(1+h M R^3).                       \tag{3}
$$
在比较图 $\chi\ge 2S$ 时，
$\mathbf E(1-z^D)=1-\sigma/\chi\ge1/2$。故 $D\ge c/s$ 的路有固定正概率。对 $s$ 充分小，从 $j$ 为 $c/(4s)$ 到 $c/(2s)$ 求和，左端至少是 $c' s^{-1}\min(s^{-1},R)$。取 $R=(h M)^{-1/3}$ 即得 (1)。$s$ 有固定正底时 (1) 用 $S,L_*\gtrsim1$ 即可。两活动轴在 $q$ 首次倍增时三分量的单强图在 $s=2q$ 已达到门槛，按[温度边界](splitwidth.md#单强轴的带衰减一次矩)的体积步骤得另一式。

若 $s\to0,\ \chi\ge2S$ 而 $s^2 S L_*\to0$，(2) 有一个不依赖路长与位移关系的结论。在 $D\ge c/s$ 的事件上，从 $[0,c/(2s)]$ 内均匀选两枚不同整数，按顺序记作 $i<j$。则对任意位置集 $U$，
$$
       \Pr(v_{i+1}-v_j\in U\mid D\ge c/s)
                      \le C s^2 S L_*(1+hM|U|).
$$
因为这些 $j$ 上 $z^j$ 有固定正底。特别要保留这批位移的一半，至少需要 $c'/(s^2 S L_* h M)$ 个不同位置。这里用实际最近邻步序。未证明所需位移量在全部温区都不可能。
