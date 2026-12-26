# 三枚负腿以内，全正边界由本荷的反射二点控制

**条件定理，研究推导待复核。** 取三维最近邻自由 XY，零外场，临界点 $\beta_\chi$。设有[非零全格距磁极限](normalization.md)和[标准柱曲率界](../os/vector/twist.md)。以 $o$ 为原点，$Q_R$ 用最大范数，置
$$
 z_x=e^{\mathrm i\theta_x},\qquad
 k_j(R)=\langle z_o^j\bar z_{R e_1}^j\rangle,\qquad
 g_R=k_1(R),\qquad b_R=\sqrt{k_2(R)} .
$$
令 $m_j(R)$ 为将 $\partial Q_R$ 每点固定为 $1$ 后的 $\langle z_o^j\rangle$，边界取内边界。存在 $c>0$ 和 $C<\infty$ 使
$$
 \boxed{\quad
       \sqrt{k_j(2R)}\le m_j(R)
          \le C\sqrt{k_j(1\vee\lfloor cR\rfloor)}
                       \qquad(1\le j\le3).
       \quad}                                                       \tag{1}
$$
不要求三荷二点有倍增性。由[任意相位与全正比较 (3)](../ising-ii/annulus/twist.md#任意角度与全对齐比较)，同一上界还控制给定 $\partial Q_R$ 任意自旋时的条件均值绝对值，且全正达到最大。下界用两点的中垂整面，给定整面后条件独立。各端再对自己的盒界条件化，取上界 $m_j(R)$ 即可。

上界的关键是只留下至多三片真的场端，再用普通磁腿替换其中的场端，直到只剩一片钉扎需要放到镜面外侧。

## 正场中的实际配对

在有限自由图上取任意非负纵场 $h$，先不送到硬边界。写 $C_h(A)$ 表 $\langle z^A\rangle_h$，$A$ 是正负单位腿的有号和。等价地加一公共点 $*$，用耦合 $h_i$ 把各点接到它，再在 $*$ 补足中性。于是所得矩非负，且随各耦合与非负场逐项不减。有两种展开的用途。

* 在[差向开迹交换](../large-charge/dipole.md)中保留 $*$，把补足的腿也作普通标签。
* 在[真实端点配对](../dimer-hit/chain.md#xy-的单层界)中固定 $z_*=1$，将 $\exp(\sum h_i (z_i+\bar z_i)/2)$ 展开。指定读数的外腿称为明腿，其余为场腿。每根明腿在实际配对中接到异号明腿或场腿。允许场腿的总数任意，未指定场腿间的配对任意。

第二种展开有以下两个上界。

1. 要求某些明腿各自接到场腿，其余明腿组成一个组，不与这些明腿互配。该事件的归一权至多为各指定腿的单点磁化之积乘余组在 $h$ 下的矩。
2. 要求所有与明腿直配的场腿只落在集合 $U$。归一权至多为将 $U$ 外部的场全部撤去后的同一明腿矩。

确实按[真实配对 (4)](../dimer-hit/chain.md#xy-的单层界)的逐组积分，抽走一组明腿所出全部路径，包括选中的直配场腿。场腿的编号选择消去相应的阶乘。抽完后图上的边、剩余明腿和场均按各点因子 $0\le p_i\le1$ 削弱。前一上界逐根先抽指定的明腿，对余图用 Ginibre，再对抽走的一根求和即得。后一上界把全部明腿一次抽走。每项关于外场的依赖，除了各直配的 $h_i/2$，只有
$$
                     Z_p(h)/Z(h)
$$
这一真空因子。其关于 $h_i$ 的对数导数是带幅度的削弱图磁化减原图磁化，故非正。固定直配场腿的选择后撤去其余区域的场，权重只会增大。最后放开直配要求即得。硬钉扎只在这些不等式合并后取极限。

## 一片正场的反射代价

将 $\partial Q_R$ 分成固定数目的小片，直径不超过 $R/100$。对任一小片 $S$，若它与镜像 $S'$ 相距至少 $R/4$，则
$$
       \frac{\langle e^{h X}e^{h' X}\rangle}
        {\langle e^{h X}\rangle\langle e^{h' X}\rangle}\le C ,
                   \qquad hX=\sum_i h_i\Re z_i ,                    \tag{2}
$$
其中非负 $h$ 支在 $S$，$h'$ 是镜像，尖括号不带场。
这是[两组实源的交叉压强与柱比较](../os/vector/twist.md#把三维环带压到一个标准柱体)，先以 $R/50$ 的盒包住 $S$ 即可。同一结论可缩小 $R/4$ 和小片直径，保持二者之比够大。

于是若 $S$ 在离原点 $c_0R$ 以上的格镜面远侧，镜像间距满足 (2)，则
$$
                        \langle z_o\rangle_h\lesssim
                             \sqrt{g_{\lfloor c_1R\rfloor}} .
$$
这是反射 Cauchy，把外场指数全部放在远侧，$c_1>0$ 只依赖几何。对任意给定小片，取它的最大坐标方向上的整面即可。按前节第二个上界，$m_1(R)$ 至多为各片单独钉扎的磁化之和，故已得 (1) 的一荷情形。由正场单调性，若场支距某点 $a$ 至少 $R/4$，则
$$
                  M_h(a):=\langle z_a\rangle_h\le C\sqrt{g_R}.
                                                                       \tag{3}
$$
这里固定倍比较用[磁极限的正规变化](normalization.md)。

## 每次至多留下三片

取 $k=2,3$，假定已经对低于 $k$ 的荷得到 (1)。用实际配对按 $k$ 根正腿所到的场片分类。每一类至多付以这些片为唯一场支的 $k$ 次响应。由片数固定，只须估计任意至多 $k$ 片上的非负场 $h$。

对这些片的代表点选[共同方向](virial/third.md#三枚方向任意的负腿) $D$，即 $(3,2,1)$ 的带号置换。每片 $S$ 都有自己的坐标或面对角法向 $n_S$，满足
$$
             n_S\cdot D\ge1,\qquad
             \min_{z\in S} n_S\cdot z\ge 0.45R .
$$
置 $r=\lfloor\epsilon R\rfloor$，$\epsilon>0$ 小且固定，先考察 $R$ 充分大。取三个不同的普通点
$$
                    \mathcal P=\{rD,2rD,3rD\}.
$$
对任意 $J\subset\mathcal P$，$j=\#J\le k$，置
$$
  U(J)= C_h\Big(k o-\sum_{a\in J} a\Big),\qquad
  M_j=\max_{\#J=j}g_r^{-j/2}U(J),\qquad M=\max_{0\le j\le k}M_j .
$$
在公共点图上 $U(J)$ 在 $*$ 另有 $k-j$ 枚负腿。以下常数一致于小 $\epsilon$，用到
$$
     \eta=\sqrt{g_R/g_r}\longrightarrow\epsilon^{q/2}
                            \quad (R\to\infty),
        \qquad 1<q<3/2 .
$$

先取 $j=k-1,k$。若至少一枚普通负腿接场，指定一枚，按前节第一上界和 (3) 至多付 $C\eta M$，这里已除 $g_r^{j/2}$。
否则所有普通负腿直接配到 $o$ 的明腿，至多一枚正腿接场。再用第二上界，只付无场或一片场 $h_S$ 时的同一矩。关于 $n_S\cdot z=\lfloor r/4\rfloor$ 作反射 $\vartheta$，全部普通负腿和场在远侧。无场时取任一可用的方向。于是
$$
      U_{h_S}(J)^2\le
          k_k(\lfloor c_2 r\rfloor)\,C\,
              C_{h_S+\vartheta h_S}\Big(\sum_{a\in J}(\vartheta a-a)\Big).
$$
用到了 (2) 及[镜像位移的轴比较](../large-charge/pointmirror.md#反射和链)，$c_2>0$ 足够小。末因子至多 $C g_r^j$。事实上各明腿或互配或接场，互配必横过镜面，逐对抽取时只付无场二点 $C g_r$，因为削弱图与原图的配分比随非负场不增。余下接场的逐根付 (3)，所有这些位置到场仍有 $R/4$ 间隙。这就给出
$$
            M_{k-1}+M_k\le C\sqrt{k_k(\lfloor c_2r\rfloor)}+
                                C\eta M .                             \tag{4}
$$

## 用两枚辅助腿消去余项

记 $a_1=\sqrt{g_r},a_2=b_r$。对 $k=2,3$，取 $k-1$ 个不同的辅助点组成 $I\subset\mathcal P$。有
$$
 H_h(I)=C_h\Big((k-1)o-\sum_{a\in I}a\Big)
       \gtrsim a_{k-1}g_r^{(k-1)/2} .                                 \tag{5}
$$
只用 $I=\{rD\}$ 或 $\{rD,2rD\}$。由单调性去掉正场。前者是二点，后者用[有限桥下界](../embedding/association/harmonic-bridge.md)。取与 $r$ 相邻的二进半径，因 $b$ 的正规变化指数 $-D_2\ge-3/2$，该文的历史最大值由任意固定正余量控制。

在 $U(\varnothing),H_h(I)$ 两张带 $*$ 的表间，从差向 $o$ 交换，只能到 $*$。于是
$$
        U(\varnothing)H_h(I)\le
              k\, C_h((k-1)o) U(I).
$$
由已证的低荷上界、场单调性及 $g,b$ 的[固定倍率比较](pole/harmonic.md)，有 $C_h((k-1)o)\lesssim a_{k-1}$，故 $M_0\lesssim M_{k-1}$。当 $k=2$ 时连同 (4) 已可吸收，先完成这一情形。

剩下 $k=3$ 时的 $M_1$。对 $p\in\mathcal P$，刚才 $k=2$ 的 (4) 及吸收已给
$$
                     C_h(2o-p)\lesssim b_r\sqrt{g_r}.
$$
该证明在至多三片上仍可用，只要 $D$ 对各片都可用。这里还用 $b_{\lfloor c_2 r\rfloor}\asymp b_r$，与 $\epsilon$ 的取值无关。

在 $U(\{p\}),H_h(I)$ 间仍从 $o$ 出发。遇 $*$ 有两种选择，遇 $p$ 只有一种。消去共有标签后若 $p\in I$，后一项省去。故
$$
 U(\{p\}) H_h(I)\le
        2 C_h(2o-p) U(I)
         +\mathbf1_{\{p\notin I\}} C_h(2o) U(I\cup\{p\}).
$$
用 (5) 除得 $M_1\lesssim M_2+M_3$。于是由 (4)
$$
                 M\le C\sqrt{k_3(\lfloor c_2r\rfloor)}+C\eta M.
$$
先取 $\epsilon$ 充分小，使两个荷的吸收都成立，随后取 $R$ 充分大。放回各片、令外场趋于硬钉扎即得 (1)。这些估计在固定 $R,h$ 下先由有限盒取自由极限，硬钉扎或指定有限边界角再用有限点的 Gibbs 条件核。
