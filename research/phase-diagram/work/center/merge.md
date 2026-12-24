# 固定中心异常时合并几组坐标仍保留几乎全部相对熵

**研究推导，待复核。** 取三维最近邻单位球面铁磁、整数 $N\ge5$、固定 $\beta>0$，假设 $m_*=0$。下文只比较两张真实零场自由图在同一条带上的边缘。用[给定其余坐标后的幅度比较](quadrant.md)说明，若普通自由立方盒固定中心有异常，则在大多数带宽上，隐去每组至多四个坐标的相对长度，损失的相对熵占比必须趋零。五分量时同一份相对熵几乎全由任意单轴的绝对值记录保留。这比[保留一组长度后的强分离](../../../ising-to-o-n/work/center-kernel/block.md)给出更多的量值信息，尚未排除这种现象。

## 记号与结论

取一列整数 $L\to\infty$，使半边长 $L$ 的普通自由立方盒在原点附近局部极限不同于唯一平移不变 Gibbs 态。令 $i=\lfloor L/4\rfloor$。在横截面 $\Lambda=[-L,L]^2$ 上，比较两根同心自由柱，竖直半长分别为 $L-i,L+i$。两份概率记为 $P,Q$，也允许对调。令
$$
      S_r=\Lambda\times[-r,r],\qquad
      I_L=[L/8,L/4]\cap\mathbb Z .
$$
给定 $\{1,\ldots,N\}$ 的一个分划 $\mathcal A$，每个组 $A\in\mathcal A$ 大小至多四。在每点读取
$$
          U_{\mathcal A}(s_x)
              =\left(\sum_{a\in A}s_{xa}^2\right)_{A\in\mathcal A}.
$$
只在 $S_r$ 读取这份记录。以 $D_{\mathcal A}(r)$ 表示 $P$ 相对于 $Q$ 在这份记录上的相对熵。单元素分划记为 $\mathcal I$，写 $D(r)=D_{\mathcal I}(r)$。

有 $c,C>0$，使充分大的 $L$ 上
$$
 \boxed{\begin{gathered}
      c L\log L\le D(r)\le C L^2\qquad (r\in I_L),\\
       \frac1{|I_L|}\sum_{r\in I_L}
          \max_{\mathcal A}
           \left(1-\frac{D_{\mathcal A}(r)}{D(r)}\right)
                       \le \frac C{\sqrt{\log L}} .
 \end{gathered}}                                                     \tag{1}
$$
上式可以同时对两种次序取最大值。还可以将相对熵换成任意给定阶 $\alpha\in[1/2,\infty]$ 的 Rényi 散度，包括最大对数密度比，常数在这些阶上一致。若取有限多个阶，也可以在第二行取这些阶的最大值并将常数乘阶数的个数。这里的最大值可容许任意正交基，因为在两根柱上记录的分布都与基无关。

## 合并两组时的确定带宽损失

设 $\mathcal A'$ 是将 $\mathcal A$ 中大小分别至多二的两组合并。对 $r+d\le L/3$、$d\ge1$，有
$$
      D_{\mathcal A}(r)\le D_{\mathcal A'}(r+d)+C_\beta L^2/d .       \tag{2}
$$
证明时对两图同样地先读取 $S_{r+d}$ 上 $\mathcal A'$ 的记录。条件于此记录，合并后这一组在每点的总长度已经固定。可以再给定其余组各点的方向、两图各自外面的全部组长度，合并组在外面则分别固定原先两组的长度。剩下的两套方向作用只涉及各自组内的点积。在 $S_{r+d}$ 内，这两组的合成方向仍是球面方向，在外部则为两套独立的方向系统。因而 $S_r$ 上这一组的分割比例在两图间的条件密度比在 $e^{-C_\beta L^2/d},e^{C_\beta L^2/d}$ 之间，由[各含至多两根轴的块](quadrant.md#两个各含至多两根轴的分量块)，对两个高度方向分别用宽度 $d$ 的线性变化。条件中追加的各项可以各自积分掉，界不变。总长度为零的点在此处为零测事件。

同时读大带合并后的记录和小带的分割比例，就已确定小带合并前的记录。用相对熵链式及数据处理即得 (2)。对于 Rényi 散度，若条件密度比 $b$ 满足 $e^{-u}\le b\le e^u$，则其 $\alpha$ 次幂在条件参考律中的积分在 $e^{-|\alpha-1|u},e^{|\alpha-1|u}$ 之间，只须先提出一次幂归一。代入两组记录的联合密度即可，$\alpha=\infty$ 直接用乘积上界。

每个目标分划都可从单元素分划出发，由有限次这样的合并得到，大小四的组先合成两个大小二的组即可。因此对 $r-d\ge0,\ r\le L/3$ 及 $d\ge N$，
$$
                D_{\mathcal A}(r)\ge D(r-d)-C_{N,\beta}L^2/d .       \tag{3}
$$
可把 $d$ 分给各次合并，每次至少给 $\lfloor d/N\rfloor$ 层，最后用记录增加不减散度。

## 比例损失的求和

原柱若有异常，由[长短柱在中心整面的亲和度上界](../../../ising-to-o-n/work/center-kernel/overlap.md#三长短柱的同一张中心面)，中心整面的亲和度至多 $e^{-c_0 L\log L}$。把分量数拆成若干个二和至多一个三，对应分划记为 $\mathcal B$。由[块长度比较 (1)](../../../ising-to-o-n/work/center-kernel/block.md#一同时隐去方向)，$S_r$ 上 $U_{\mathcal B}$ 的亲和度至多 $e^{C L^2/r-c_0L\log L}$。故 $r\in I_L$ 时，$D(r)$ 至少有 (1) 的量级。确实 $\alpha=1/2$ 阶为负二倍对数亲和度，所有所列阶都不小于它。上界可直接在 $S_r$ 的两端删掉与外面之间的边，两图在 $S_r$ 的内部作用完全相同，两次改动代价均至多 $C L^2$，给出最大对数密度比上界。

记
$$
      E(r)=\max_{\mathcal A}\frac{D(r)-D_{\mathcal A}(r)}{D(r)},
           \qquad a_j=2^j c L\log L\quad(j\ge0).
$$
把 $I_L$ 按 $a_j\le D(r)<2a_j$ 分成区间，非空区间长度记为 $l_j$。由数据处理 $D(r)$ 不减，非空区间个数至多 $C\log L$。在第 $j$ 段上取
$$
        d_j=\max\{N,\lceil\sqrt{l_j L^2/a_j}\rceil\}.
$$
若 $d_j\ge l_j$，直接用 $0\le E\le1$。否则，前 $d_j$ 项仍用一，余下由 (3) 有
$$
          E(r)\le
       \frac{D(r)-D(r-d_j)}{a_j}+\frac{C_{N,\beta}L^2}{a_j d_j}.
$$
第一项在此段求和至多 $2d_j$，因为每个增量只出现至多 $d_j$ 次。故两种情形下段内总和都至多
$$
        C_{N,\beta}\big(1+\sqrt{l_j L^2/a_j}\big).
$$
对各段求和，用 $\sum l_j=|I_L|$、$\sum_j a_j^{-1}=O((L\log L)^{-1})$ 及 Cauchy，得到 (1)。

## 尚待解决的单图估计

例如，若在这些真实长短柱上，对于大小至多四的分组，能使
$$
     \sqrt{\log L}\ \frac1{|I_L|}\sum_{r\in I_L}
        \max_{\mathcal A}\frac{D(r)-D_{\mathcal A}(r)}{D(r)}
                  \longrightarrow\infty
$$
在 $D(r)\ge c L\log L$ 的异常候选列成立，即可排除该列。可以只用一个固定阶和一种次序。对于相对熵本身，分子等于在给定各组总长度后，组内分割的条件相对熵的 $P$ 平均。一个更强的充分条件是这些组内条件相对熵之和总能控制 $D(r)$ 的一个固定正比例。仅有一组分量投影上的 Poincaré 不等式不能直接提供这个比例。
