# 三访与留在末图的一对二荷的精确等式

**研究推导，待复核。** 在[一对余图二荷](vacuum.md)的 $N=3,4$ 条件下，从 $w$ 出发。记 $m(y,x,z)$ 为 $W^{-1}\mu_{wf}$ 上的三枚**有序**时间标记，顺序为 $y,x,z$，取其联合聚点。以下只用互离位置，设 $p=Gf$，$C(y;x,z)$ 用所引页的记号，令
$$
         R(y;x,z)=\lambda(y)p(y)K(x-z)-C(y;x,z).
$$
则各项都有位置密度，并且
$$
 \boxed{\begin{aligned}
      m(y,x,z)+m(z,x,y)
         ={}& \alpha^2G(x-y)G(x-z)
                         [\lambda(y)p(z)+\lambda(z)p(y)]\\
             &+\tfrac14[R(y;x,z)+R(z;x,y)] .
 \end{aligned}}                                                     \tag{1}
$$
特别在 $N=4$ 时第二行非负，且每个 $R$ 的上界就是定义中的第一项。该结论在 $N=3$ 也有等式，但未要求两份 $R$ 的符号。几何上第一行是[前两次访问](pair.md)按同一规律再走一次的值。第二行精确留下有一份弱桥时间时余图二荷的亏损。

## 在唯一正二荷的表中把弱腿取正

将 $x,y_1,\ldots,y_n$ 分别放正二荷和 $n$ 枚负二荷。零场图上再放 $s\zeta_f+t\bar\zeta_f$ 为源，$\Re s,\Re t>0$。设
$$
       P=t p(x),\quad p_i=p(y_i),\quad q_i=s p_i,\quad
       c_i=G(x-y_i),\quad K_i=K(x-y_i).
$$
与[一正多负的源比](pair.md#一正多负的源比)相同，除去 $e^{st}\prod_i\alpha q_i^2$ 后，无弱腿的表一致趋于
$$
      \mathcal P=\alpha P^2+
          \sum_i\left(\frac{4\alpha c_i P}{q_i}
                                   +\frac{K_i}{\alpha q_i^2}\right)
           +8\alpha\sum_{i<j}\frac{c_ic_j}{q_i q_j}.
$$
令 $\mathcal P_{-i}$ 表删除 $y_i$ 后的同一多项式。加一枚 $\zeta_w/W$，令 $\lambda_i=\lambda(y_i)$，
$$
   E_{ij}=8[m(y_i,x,y_j)+m(y_j,x,y_i)]
                          -2[R(y_i;x,y_j)+R(y_j;x,y_i)].
$$
先把这些式子都理解为测度，不占用的变量乘 Lebesgue 测度。则加入弱腿后的极限为
$$
 \begin{aligned}
 \mathcal Q={}& t\mathcal P
         +\sum_i \frac{2\lambda_i}{\alpha q_i}\mathcal P_{-i}
         +\sum_i \frac{4 P\lambda_i c_i}{q_i^2}
         +\sum_{i<j}\frac{s E_{ij}}{\alpha^2 q_i^2 q_j^2}.
 \end{aligned}                                                       \tag{2}
$$

说明识别 (2) 时对额外桥数的处理。每个固定普通磁阶的原读数，由[平面词再加无标记路 (3)](vacuum.md#弱腿留在平面时也可加无标记路)，可补任意固定 $k$ 对与全部标签正交的 $X_f$。先格距后 $k\to\infty$。在未加 $X_f$ 的原读数中，普通磁阶尾可由[分离估计](bound.md)的倍增界控制。因此只需逐固定阶核对，再按原表求和。

* 正弱腿不经过标记时，接 $t\bar\zeta_f$，按[无标记编号](column.md#不占用平面颜色的普通编号)或先用 $k$ 不变性去掉这些编号，再用[平面词平均恢复](passive.md)，得第一项。
* 只经过 $y_i$ 时，弱桥比原表多因子 $2s$，一访为 $\lambda_i p_i$。余下普通对都用 $f$ 窗，无论其上有无标记。若无真空二荷，按[额外桥全时钟](column.md)及同平面矩阵式，各个带标记的普通链恢复原值。具体地，每条链两端用指明的正负荷向量，矩阵在各个标签位置用相应的复零向量平方，对向量和矩阵极化即可。未指定的普通对也计入余下桥数。

  唯一可能的真空项是 $x,y_j$。在这种项里，余下的其它标记全是负二荷，各自单独接两条普通腿。此时用[一对余图二荷与普通一访](vacuum.md#普通编号还可各带一个标记)，得到 $C(y_i;x,y_j)$ 乘每个其余位置的普通一访。若先按 $\lambda_i p_i K_j$ 收入 $\mathcal P_{-i}$ 就要再减 $R(y_i;x,y_j)$。这给第二项和 $E_{ij}$ 内的两份修正。
* 经过 $y_i,x$ 时，弱桥多因子 $4t$，用[有序二访](pair.md)得 $\alpha\lambda_i c_i p(x)$，余下仅单个负二荷，因此得到第三项。
* 经过 $y_i,x,y_j$ 时，弱桥多因子 $8s$，余下同样只有分开的负二荷。把反序也计入即得 $E_{ij}$ 中的两份实际三访。

普通源的阶乘消去挑选相应端点的方式数，不带标记的各对求和给 $e^{st}$。在有 $C$ 的项中，这些无标记对是在 $k$ 之上增添的固定个数，仍满足先格距后桥数无穷的同一抽取结论。全程没有在普通桥数增加时假定逐份余图的 $K$ 不变。

## 两个极点

由[平面源稳定性](../../tensor/flag.md#按固定标签逐次加一条腿)，$\Re(\mathcal Q/\mathcal P)\ge0$，按[测度版留数](pair.md#先排除二访的奇异部分)取极限。送 $s\to\mathrm i$，只在取留数时从比值中减去 $t+2\sum_i\lambda_i/(\alpha q_i)$，其中和式取纯虚值且 $t$ 在极点处正则。置
$$
        D=\sum_i\lambda_i c_i/p_i^2,\qquad M=2\sum_i c_i/p_i,\qquad
        D_0^2=\sum_i(4c_i^2-K_i/\alpha^2)/p_i^2 .
$$
所剩的比值为
$$
 \frac{4D P+\mathrm i B}{\alpha[(P-\mathrm i M)^2+D_0^2]},\qquad
 B=-2\sum_i\frac{\lambda_i K_i}{\alpha^2p_i^3}
             -16\sum_{i\ne j}\frac{\lambda_i c_i c_j}{p_i^2p_j}
             +\sum_{i<j}\frac{E_{ij}}{\alpha^2p_i^2p_j^2}.
$$
边界简单极点的留数非负，重合时分子要消去一阶，故
$$
                       |B+4D M|\le 4D D_0 .                         \tag{3}
$$
这里 $D_0$ 不含 $\lambda$，而 $D$ 是非负测度。可先在所有有关的局部测度之和下用密度，再在不等式里恢复体积因子。$t$ 项在开半平面有实部，不能直接从正实部函数减去而保其正性。此处它对任一极点没有留数。

取 $n=2$。在 $x$ 和 $y_1,y_2$ 间距有固定正下界时，(3) 给出的 $E_{12}$ 的变差密度上界为 $C(\lambda_1+\lambda_2)$，与 $y_1,y_2$ 互距无关。按定义移回两份 $\lambda_i p_i K_j$ 后，实际三访与 $C$ 都取正号，故各自有密度。此处用到[壳平均 (1)](shell.md)中 $\lambda$ 的绝对连续性。

## 复制负标签

固定几乎处处的 $x$。在 $D$ 中离开 $x$ 的一个紧区，按任意有界概率密度独立取 $y_1,\ldots,y_n$。可先在可数互离小盒上使用 (3)，再覆盖所有互异位置。右侧的积分为 $O(n^{3/2})$，因为 $D_0\lesssim\sqrt n$，而 $D$ 的积分至多为 $C n$。左侧保留双指标之和，单指标的积分至多为 $C n$。故除以 $\binom n2$ 送 $n\to\infty$，得到
$$
   \frac{E_{12}}{\alpha^2 p_1^2p_2^2}
       -8c_1c_2\left(\frac{\lambda_1}{p_1^2p_2}
                           +\frac{\lambda_2}{p_2^2p_1}\right)
$$
对该概率密度的二重积积分为零。该式在 $1,2$ 间对称，对有理小盒密度及两者的混合极化即知逐点几乎处处为零。代回 $E_{12}$ 得 (1)。有序三访没有对角质量，由[最大胞时间](extra.md#一致性与高矩)及总时间高矩即可。本页不把未相减的 $K$ 分别积分到对角上。
