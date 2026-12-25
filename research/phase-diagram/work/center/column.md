# 在第二端点接一根 Ising 源，可以同时估计整列

**研究推导，待复核。** 对给定稀疏记录的铁磁角平面，写 $H_{ij}=\langle X_i W_i W_j\rangle$。此前的 $H_{ij}\le m_j/2$ 在第二端磁化很小时可能与 $H_{ij}\le 2m_i K_{ij}$ 同阶。但对同时遇到一个第二端点的许多第一端点，以下会在前一项右边多得到这些点的平均自旋均方根。这一步可用于[仅余的一类有序对](sensitive.md#场较大的一段只剩特定第二端点)。

## 结论

在[易平面图](weaker.md#真实路径与额外标签)中给定任意一份 $Y$ 的稀疏高斯记录，取
$$
     m_i=\langle X_i\rangle,\quad
     K_{ij}=\langle W_i W_j\rangle,\quad
     H_{ij}=\langle X_i W_i W_j\rangle,\qquad X_c=\sum_i c_iX_i .
$$
对每个 $j$ 以及任意非负实表 $c$ 有
$$
 \boxed{\qquad
    \sum_i c_i H_{ij}
       \le C m_j\log^{3/2}(2/m_j)
                    \sqrt{\langle X_c^2\rangle}
       \le C m_j\log^{3/2}(2/m_j)
                    \sqrt{(c^{\mathsf T}m)^2+c^{\mathsf T} K c}.
      \qquad}                                                       \tag{1}
$$
在零均值时右端按连续延拓理解。$c$ 可在看到记录后选。第二步由实场的协方差比较；第一步只需非负场和最后一节用到的一元零点性质。在第一步之前的 Ising 计算还不需任何零点。

## 条件于振幅的两份电流

先给定整个强平面 $X,W$ 外的数据，余下是条件圆周图，以横线记其读数。再给定各点的 $r_i=|X_i|$，则 $X$ 符号与 $W$ 符号条件独立。把 $X$ 场接到一个鬼点 $o$，用 $G_{ij},G_{ijkl}$ 表示此时的 $X$ 符号零场图上的二点与四点，写
$$
          p_i=r_i G_{io},\qquad g_{ij}=r_i r_j G_{ij}.
$$
此处 $p_i$ 只在本页此节表示给定振幅的有符号均值。用 $\mathbb E_r$ 只平均这些振幅。有
$$
        0\le\bar H_{ij}\le\bar m_i\bar K_{ij}
                 \le \mathbb E_r p_i\,\mathbb E_r g_{ij}
                 \le \mathbb E_r(p_i g_{ij}).
                                                                     \tag{2}
$$
第一步为[给定其余坐标的圆周式 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/rotation.md#一条件圆周的三个读数)。具体地说，振幅律满足 FKG，$p_i$ 与给定振幅的 $W_i W_j$ 均值反向单调。第二步用圆周同号荷非负，$\bar K_{ij}\le\overline{\langle X_i X_j\rangle}=\mathbb E_r g_{ij}$。最后一步用 $p_i,g_{ij}$ 同为递增。三个比较只在这一个给定半径的圆周图中使用。

固定上述振幅，若 $p_j>0$，在 $X$ 符号图上取两份独立 Ising 电流，一份源为 $j,o$，另一份无源。并图连通用 $\leftrightarrow$ 表示，其概率为 $\mathbf P$。有
$$
 \begin{aligned}
     p_j r_i^2\,\mathbf P(i\leftrightarrow j)
           &=g_{ji}p_i,\\
     p_j r_i^2 r_k^2\,\mathbf P(i\leftrightarrow k)
           &=g_{ik}\, r_i r_k r_j G_{ikjo}\\
           &\le g_{ik}(g_{ik}p_j+g_{ij}p_k+g_{kj}p_i).
 \end{aligned}                                                       \tag{3}
$$
给出电流核对。用高温指数展开，每条边的重数为非负整数，乘 $J_e^{n_e}/n_e!$，给定源处的次数奇、其它点偶。固定两份电流的带编号总边表，指派给第二份的子边集的奇点是 $i,k$ 的方案数，等于无奇点方案数乘 $i,k$ 连通的指标。连通时只须沿一条固定路径交换归属，不连通时不可能。另一份的源按对称差改变。对 $i,j$ 和 $i,k$ 分别使用即得等式。四点上界对四源和空源的并图按 $j$ 必连到其余三个标签中的至少一个，再对每个事件作同一次交换得到。重合标签也成立，可直接约去成对标号。

对 $p_i$ 在同一个区间 $(v,2v]$ 的子集 $I$，从 (3) 有
$$
   p_j r_i^2 r_k^2\,\mathbf P(i\leftrightarrow k)\le5 p_j g_{ik}
                 \qquad(i,k\in I).
$$
因为 $g_{ij}p_k\le 2g_{ij}p_i\le2p_j$，另一项同理。两点都连到 $j$ 时它们彼此相连。于是
$$
       \left(\sum_{i\in I} c_i p_i g_{ij}\right)^2
            \le p_j^2\mathbf E
                     \left(\sum_{i\in I} c_i r_i^2
                                  \mathbf1_{\{i\leftrightarrow j\}}\right)^2
            \le 5 p_j^2\,c^{\mathsf T}g c .
$$
从 $p_j$ 开始二进分档到一，合计至多 $C\log(2/p_j)$ 档。$p_i\le p_j$ 的全部项一起用 $\sum_i c_i g_{ij}\le\sqrt{c^{\mathsf T}g c}$，因为 $g\succeq0,\ g_{jj}\le1$。故
$$
             \sum_i c_i p_i g_{ij}
                   \le C p_j\log(2/p_j)\sqrt{c^{\mathsf T}g c}.       \tag{4}
$$
$p_j=0$ 时 $p_i g_{ij}=0$，可用 (3) 未除以有源配分前的等式直接看出。

## 取回平均

在原来的给定记录图上，$X_c$ 的矩满足
$$
           \langle X_c^{2l}\rangle
                 \le (C l)^l\,\langle X_c^2\rangle^l
                                      \qquad(l\ge1).                 \tag{5}
$$
事实上由[强平面非负荷的多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$\langle e^{z X_c}\rangle$ 可由常数项一的实系数多项式 $P_n(z)$ 逼近，所有根都在闭左半平面。这里 $c\ge0$，强平面中的同号和异号荷变量同时加 $z c_i/2$，原齐向场非负，其余轴只有任意实场及负半定二次权。用正实部稳定性，零系数用特化，定阶导数在零点收敛。将实根和成对共轭根分组，$P_n$ 是 $1+a z+b z^2$ 的乘积，各 $a,b\ge0$。对 $z\ge0$ 有
$$
             P_n(z)\le \exp\left(P_n'(0) z+P_n''(0) z^2/2\right).
$$
取极限，令 $z=\sqrt{l/\langle X_c^2\rangle}$，保留指数矩的 $2l$ 项。所有矩非负，也可由同一多项式逼近得到。用 $\langle X_c\rangle\le\sqrt{\langle X_c^2\rangle}$ 即得 (5)。

以 $\mathbb E$ 表示给定记录后先后所加条件的平均。由条件 Jensen 与 (5)，
$$
       \mathbb E (c^{\mathsf T} g c)^l\le (C l)^l\langle X_c^2\rangle^l .
$$
又 $\mathbb E p_j=m_j$，$0\le p_j\le1$。在 $p_j\ge m_j^2/4$ 时，上界 (4) 中的对数至多 $C\log(2/m_j)$，另一侧的 $p_j\log(2/p_j)$ 一起估为 $C m_j^2\log(2/m_j)$。对前一侧用 Hölder，
$$
       \mathbb E\left[p_j\sqrt{c^{\mathsf T}g c}\right]
       \le C m_j^{1-1/(2l)}\sqrt{l\langle X_c^2\rangle}.
$$
取 $l=\lceil\log(2/m_j)\rceil$，结合 (2)、(4) 即得 (1)。


## 大磁化段的结果

沿用[只剩特定第二端点 (7)](sensitive.md#场较大的一段只剩特定第二端点)的全部假设和记号。则
$$
        \boxed{\qquad
           \frac{h M}V\operatorname{Var}_\mu\sum_iY_i^2
                         \le C u^{8+10^{-6}}+o_V(1).
                  \qquad}                                         \tag{6}
$$
以下只需处理该处 $\mathcal P$ 中的有序对。仍以 $D$ 为大谱，$K=L+D$，$d_i=D_{ii}$，$V^{-1}\sum_i\mathbb E d_i^2\le C p\ell^2+o_V(1)$，$\|L\|\le C/p$。取
$$
                           v_*=M^2\delta^{-2048}.
$$
第一端 $d_i>v_*$ 的部分，用[该文 (8)](sensitive.md#其余的对)第二式及其随后的行和，每行按 $hM$ 计价至多为 $C\delta^{-16-256-512}M^2$。乘以这类第一端的平均比例 $C p\ell^2/v_*^2+o_V(1)$，已在 (6) 的右侧内。

对每个 $j$，令 $I_j$ 为其余配对的第一端集合，取 $c_i=h\mathbf1_{\{i\in I_j\}}$。非空时 $a=\sum c_i$ 满足
$$
       a\le\frac{m_j}{M^2\delta^{64}}\le M\delta^{-320},\qquad
       c^{\mathsf T}m\le a M/\kappa,\qquad
       c^{\mathsf T}Kc\le C t a+v_* a^2 .
$$
最后一步对 $L$ 用算子范数，对 $D$ 用 $|D_{ik}|\le\sqrt{d_i d_k}$。代入 (1)，因 $t=M u^8\delta$，
$$
                h\sum_{i\in I_j} H_{ij}
                       \le C\ell^{3/2}m_j M^2\delta^{-1344}.          \tag{7}
$$
条件化之后才选择 $I_j$，无需它与记录独立。

用[抽样上尾 (8) 的证明](../anisotropy/modulus.md#两个抽样上尾)有 $H^*_{ij}\le C H_{ij}+C t K_{ij}(\ell+\delta_{ij})$，其中 $hV^{-1}\sum_{ij}\mathbb E K_{ij}\delta_{ij}\le C h^{10}$。所以 (7) 改成 $H^*$ 后，除这项可积尾，只多 $C t\ell m_j$。在 $\mathcal P$ 上，$M_{ij}^{a_{ij}}\ge c m_i^3 m_j$，$H^*_{ij}\le C m_i K_{ij}$，故
$$
              M R_{ij}^{a_{ij}}
                    \le C \delta^{-528}\frac{M}{m_j}\,H^*_{ij}.
$$
每一非空列 $j$ 按 $h$ 加总，除可积尾至多 $C\ell^{3/2}M^3\delta^{-1872}$。因 $m_j\le M^3\delta^{-256}\ll M$，列的平均比例至多 $C p M^{-4}\ell+o_V(1)$，故每体积总费用至多
$$
       C u^9\ell^{5/2}\delta^{-1875}
            + C\delta^{-784}M^{-2}t h^{10}+o_V(1).
$$
这也在 (6) 所需的范围内，证毕。

这个结果覆盖 $u\delta\le M\le 2u$。若要在固定 $hM$ 路径上从低磁化端推出易平面增压，还须控制到 $M$ 只有 $u^2$ 的段落。
