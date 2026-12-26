# 擦去另一色后，任意同轴外场的横簇命中转体积

**条件推导，待复核。** 对照 Ising II 的 [Charge](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Charge.lean)、[Record](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Record.lean)、[Buffer](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Buffer.lean) 和 [Contact](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean)。在 XY 的一份物理角表上，分区换成连续振幅，删去一色只删它的符号。闭出口的代价可以完全移到另一色的正二次权。此处的接收团是横分量 FK 团，未把两个向量后验的交换号当成铁磁 Ising 号。

## 结论

取有限铁磁 XY 图，有一座半径 $b s$ 的完整三维 $\beta_\chi$ 格盒 $Q_{bs}$，只经最外层接出。在开盒内没有线性场。盒外和最外层可有任意实同轴场 $\sum h_i X_i$，无需同号。写 $X=\sin\theta,\ Y=\cos\theta,\ r=|Y|$，给定振幅后给 $Y$ 号取零场 FK 表。对 $x$ 在 $Q_{bs}$ 外、$J\subset Q_s$ 记

$$
  H_J=\{C_x\cap J\ne\varnothing\},\qquad
  I=\{i\in Q_{10s}:\ i\in(2\mathbb Z)^3\},
  \qquad v_s=s^3a_s .
$$

$C_x$ 用全部开边。假设[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体) H 和[单盒正场输入 (2)](positive.md#余图)。有固定 $b,C$ 使

$$
 \boxed{\qquad
   \Pr(H_J\mid\mathscr E)
       \le \frac{C L(s)}{v_s}
          \mathbb E\!\left[\sum_{i\in I\cap C_x} r_i
                         \,\middle|\,\mathscr E\right].
        \qquad}                                                      \tag{1}
$$

$\mathscr E$ 可读盒外和最外层的全部 $X$ 真值及该区内 $Y$ 的全部 FK 开闭，不给 $Y$ 号。此时 $x,J$ 可依记录选择。一并允许外部另有任意同色 $Y$ 号的合并。特别，不给记录时可同乘 $r_x$ 再平均，得到

$$
      \mathbb E[r_x\mathbf1_{H_J}]
       \le \frac{C L(s)}{v_s}
                     \sum_{i\in I}\langle Y_xY_i\rangle .
  \tag{2}
$$

非零全格距磁极限 W 加 H 时由[中间场的对数长度 (2)](../arm/annular.md)，可用 $L(s)=(\log(2+s))^{3-\Delta+\eta}$，$\eta>0$ 任取。另有[固定剂量正场检验](../winding/replace.md)时 $L=1$。证明只在各向同性完整格盒上用压强输入，余图与 $x$ 之间可以只有极弱的通路。

在 W 和 H 下，也可不取正场输入，直接用[普通桥的命中常数](entrance.md#结论) $L(s)=\Lambda_{\le s}$。下文只需把保护盒 $K$ 由 $Q_{11s}$ 扩大为 $Q_{13s}$，相应增大 $b$，并在最后的单轴余图上用该文 (1)。此时已有的 $Q_{12s}$ 完整，接收窗 $I$ 仍取 $Q_{10s}$ 中全偶点。

## 先固定外表

给出 $\mathscr E$ 后，将已开外簇各收为一枚公平的 $Y$ 号。内部点集记为 $U=Q_{bs-1}$，内部的 $Y$ 符号另受通向外号的非负耦合。$X$ 只受外层已给数值在其内邻点产生的实场 $g_i$，满足

$$
      |g_i|\le g_i^*:=\sum_{j\in\partial Q_{bs}} J_{ij}.
$$

原来的 $h_i$ 已在记录中固定。内部写 $a_i'=|X_i|=\sqrt{1-r_i^2}$，$X_i=a'_i\sigma_i$。另生成一张 $X$ 号的 FK 表。每个 $g_i\ne0$ 处加通往已钉号 $\operatorname{sgn}g_i$ 的边，强度 $|g_i|a_i'$，以下称这种边为场边。允许两种号的钉扎同时存在。就 $X$ 的条件配分而言，普通边强度为 $J_{ij}a_i'a_j'$，$Y$ 的条件配分另算。两份开边在给定 $r,\mathscr E$ 后独立。

比较律取最外层全钉 $X=1$，全部 $Y$ 外接删去，$X$ 场为 $g^*$。其 $r$ 满足[振幅格条件](../../os/cluster.md#分量不等式)，正场可用固定号点实现。实际 $r$ 对此比较律的密度逐坐标递增。确实，

* 对 $X$，实际 Ising 符号矩的绝对值不超过将所有场换成 $g^*$ 后的相应矩，见[单色符号比较](../risk/half.md)。所以两份 $X$ 配分之比随各 $a'_i$ 递减，对内边和场边分别求对数导数即得。
* 对 $Y$，多出的外号及非负边只使内边的对数配分导数变大，外接边另给非负项，由 Griffiths。不论有多少合并，都是同一比较。

再乘任何给定 $r$ 后均值非负且递增的 $Y$ 测试 $D$，归一后的 $r$ 仍从上支配比较律。可以取 $D=\mathbf1_{H_J}$，因为固定振幅下的 FK 连通随边强递增。这里没有对有号实场下的实际振幅律主张正关联。

## 有偏取样下的保护

记 $R$ 为 $X$ 图中通过开的场边与任一钉号相接的全部内点。取 $K=Q_{11s}$。当 $b$ 固定充分大时，

$$
       \mathbb E[D\,\mathbf1_{\{R\cap K\ne\varnothing\}}
                        \mid\mathscr E]\le \tfrac12
                         \mathbb E[D\mid\mathscr E].
  \tag{3}
$$

先固定 $r$。把两种外部钉号在计簇数时全部接线，所有接到任一种钉号的分量没有自由号，另要求不能有一条真实开路把两个相反钉号接通。后一条件是减事件。故由 FK 格条件，取消限制后向上支配原开边。再把场边强度改成 $g_i^*a_i'$ 只增加相接概率。所得上界随 $r$ 递减。上一节的有偏振幅比较把它送回最外层全钉 $X=1$ 的律。

在该律下，临时合并 $K$ 上的 $X$ 号只增大到外端的连接率。固定振幅时用 FK 接线单调性，振幅重权为要求这些号相等的概率，按偶数符号词展开后随 $a'$ 递增。再将 $K$ 上 $a'$ 升到一，也只提升连接率。此步可先条件于这些振幅，利用合并后其余振幅的格条件和配分比单调性。到此两端各为一个号，外端已钉正，内端号的均值正是接线概率。其值为

$$
       \frac{Z(0)-Z(\pi)}{Z(0)+Z(\pi)},
$$

$Z(\phi)$ 为两端全钉、相对角 $\phi$ 的配分。由非负 Fourier 级数，$Z(\phi)/Z(0)$ 是对称整数的特征函数，方差为两端角曲率 $T$，故 $1-Z(\pi)/Z(0)\le2T$。按[小接线](../smoothing/pin.md)有 $T\lesssim(11/b)^{1/2+\delta}$，取 $b$ 大即得 (3)。

## 闭出口的单点权

现在给出 $R$、其中的 $X$ 真值、其中的 $X$ 开边以及全部已读场边记录。每条从 $R$ 通向 $U\setminus R$ 的 $X$ 边必闭，余点的场边也必闭。强度 $k$ 的 Ising 边的联合权写成

$$
     e^{k\sigma_i\sigma_j}=e^{-k}
                       +2\sinh(k)\mathbf1_{\sigma_i=\sigma_j}.
$$

因此给定这种记录，$R$ 外留下自由的 $X$ 号，余点 $i$ 只多出单点因子

$$
      e^{-d_i|X_i|},\qquad d_i=|g_i|+\sum_{j\in R}J_{ij}|X_j|.
  \tag{4}
$$

$R$ 中所有 $Y$ 号和边仍保留，振幅已定，可将其写为纯符号点，振幅吸入其相接的 $Y$ 耦合。其余 $Y$ 表照旧。这里不必对给定 $R$ 后的振幅作正关联假设。

对每个 $d>0$ 用正混合

$$
 e^{-d|X|}=\int_0^\infty e^{-t X^2}
            \frac{d}{2\sqrt\pi}\,t^{-3/2} e^{-d^2/(4t)}\,dt,
 \qquad e^{-t X^2}=e^{-t}e^{t Y^2}.
 \tag{5}
$$

首式由高斯积分，例如代换 $u=d/(2\sqrt t)$ 后对 $d|X|$ 微分一次并在所得积分内反演 $u$ 即可。$d=0$ 用 $t=0$ 的点质量。每点独立放入这些积分，在未归一权上操作，给定 $t$ 后正是[单轴正二次余图 (1)](positive.md)。归一化时混合权须乘相应配分。保留 $e^{-t}$ 后总积分有限。

在保护记录 $R\cap K=\varnothing$ 上，$Q_{10s}$ 上的 $d_i$ 全为零，本盒及其内部边全保留。只在这些记录上分别给定全部 $t$。图外的 $x$ 已被收成某一枚自由号 $\tau$。对 $J$ 的命中率受将 $Q_s$ 中全部 $Y$ 号合并并将 $r$ 升到一后的连接率上控。理由同 (3) 中的合并，但改用 $Y$ 号，余图的单点二次权不改变格条件。所得上界恰为 $m_{Q_s}(\tau)$。由[余图换端 (3)](positive.md)和公平簇号，

$$
  m_{Q_s}(\tau)
     \le \frac{C L(s)}{v_s}\sum_{i\in I}\langle \tau Y_i\rangle
     =\frac{C L(s)}{v_s}\,
            \mathbb E\sum_{i\in I\cap C_x}r_i .
$$

逐份返回混合，右边可撤去保护记录。左边由 (3) 只损因子二，即得 (1)。最后取 $r_x$ 权，用原图的公平横簇号得 (2)。

本页只要求在完整盒内有沿同一轴的一色擦除。若两色的外部号都逐个固定，不再有自由的横色端，(1) 不直接适用。若仅给外表的一部分，可把同一个非负外表函数乘到 (1) 两边再平均。
