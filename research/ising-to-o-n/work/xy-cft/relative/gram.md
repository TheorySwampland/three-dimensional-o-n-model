# 只在少数候选上检验条件投影之和

**R47，有限表推导和条件判据，待复核。** 接[连续填孔 R46](refill.md)和[星形链的消孔](../sampling/erase.md)。当宏块很大时，填一层可以付固定倍。下面的好记录可以依赖三或四枚活动块的**实际取值**。判据只用候选块彼此的条件相关，不要求任意候选块与每一枚活动块的相关都小。处处假定原有限报告全支撑。

## 用于四循环的条件

取[四次配对](../comparison/star.md#量词和结论)中的 $N,L,s$，每个格块直径至多 $L$，块数 $M$，$p=s/(s-1)$。固定
$$
       2<p_1,\quad p_1>p,\quad t>p_1,\quad 5\le d<M.
$$
在 $d<|S|\le M$ 的每个预定 $S$ 中，选一个子集 $P=P(S)$，$n=|P|$，$E=V\setminus S$。对 $J\subset S$、$|J|=3,4$，按真实边缘给定 $X_{E\cup J}=y$，令
$$
            \Pi_z F=E[F\mid y,X_z]-E[F\mid y] .
$$
它是条件二阶空间上的正交投影。记
$$
       \Lambda(y)=\frac1n\left\|\sum_{z\in P\setminus J}\Pi_z
                                   \right\|_{2\to2}.                \tag{1}
$$
所用空间可以是给定 $y$ 后全部变量的联合空间，也可以只取 $X_{P\setminus J}$，二者的范数相同。

以下是一组充分条件。取只依赖 $t$ 的充分小常数 $\delta>0$、充分大的整数 $n_0$，例如
$$
                  10(n_0^{-1}+\delta^{1/t})\le1/2 .
$$
设 $n\ge n_0$，对每一组 $S,J$ 有
$$
                 \Pr_y\{\Lambda(y)>\delta\}\le e^{-b},\qquad
 \begin{cases}
       (1+d)L=o(N),\\
       M+\log N=o(N/(1+d)),\\
       M+\log N=o(b).
 \end{cases}                                                        \tag{2}
$$
则 $J(H)=0$，即[实际线性漂移系数](../modulus/driftindex.md)为零。此处最后的 $J$ 专指无穷远的维三读数。举例，宏块取 $L\asymp N^{1-\eta}$、$M\asymp N^{3\eta}$，$0<\eta<1/3$，$d$ 取足够大常数，允许 $b=N^{4\eta}$。候选可以只取其中固定个数。

## 条件二阶和

记 $\rho_{zv}(y)$ 为给定 $y$ 后两块的最大相关，取绝对值。给定后任一块为常数时置零。由直和中各单块中心空间到条件联合空间的相加映射 $T$，有 $T T^*=\sum_z\Pi_z$，而 $T^* T$ 的各非对角块是两边的条件预测。因此
$$
          \Lambda(y)\le
          \frac1n\left(1+\max_{z\in P\setminus J}
                            \sum_{v\in P\setminus(J+z)}
                                     \rho_{zv}(y)\right).          \tag{3}
$$
故不要求所有候选对的小量。也可忽略至多 $a$ 枚候选，再用 (3)；上盖只需另加 $a/n$，由 (1) 即知。

对有界 $F$，条件于 $y$，映射
$$
        F\longmapsto (\mathbf 1_{z\in P\setminus J}\Pi_z F)_{z\in P}
$$
目标用 $P$ 上均匀概率乘条件概率。二阶算子范数至多 $\sqrt{\Lambda(y)}$，无穷阶至多二。在 $\Lambda(y)\le\delta$ 的记录上内插得
$$
           \frac1n\sum_{z\in P\setminus J}
                  E[|\Pi_z F|^u\mid y]
                     \le 2^{u-2}\delta E[|F|^u\mid y],
                       \qquad u=p_1,t .                           \tag{4}
$$
该界可以作用在任何函数上，特别是 $F$ 只额外读一枚 $i\in S\setminus J$ 而 $i$ 可以与某些候选相邻。先积分 $y$，再用均值的幂不等式，得到输出的各位置 $L^u$ 范数的平均至多是输入的 $2\delta^{1/u}$ 倍。在坏记录上由支撑、条件收缩及 Hölder，相应 $L^{p_1}$ 输出的平均至多是输入 $L^t$ 的
$$
                     2\epsilon,\qquad
             \epsilon=e^{-b(1/p_1-1/t)}
$$
倍。这里先看到预定 $J$ 的实际数据，再截相应的整批转移，未对 $i,z$ 的字母另作换律。

## 不要求截断与下面交换

在固定 $S$，改取 $h=n^{-1}\sum_{z\in P}h_z$，$D$ 如 R46，设 $j=4,5$。写 $\Delta_j=(Dh+hD)_j$，有
$$
                   1-\Delta_j=Q_j+B_j .
$$
下文所有块按固定 $S$ 的 $m_u$ 计费。依[对角项和移动项 (3)](../sampling/erase.md#候选点与算子)，作以下分解。

* $Q_j$ 保留全部对角项。它们来自已活动的候选，不超过 $j$ 项，每项是恒等与条件期望之差乘 $1/n$。又保留所有移动 $i\to z$ 在好记录上的部分。此处 $J=I\setminus\{i\}$，移动为 $\pm\Pi_z F/n$。
* $B_j$ 只含坏记录上的移动。故由 (4)，
  $$
    \|Q_j\|_{m_u\to m_u}\le 2j(n^{-1}+\delta^{1/u})\le1/2,
    \qquad \|B_j\|_{m_t\to m_{p_1}}\le2j\epsilon .
  $$

取 $G_j=(1-Q_j)^{-1}$，两种指数的范数均至多二。这里不要求 $G_j$ 与 $D$ 交换。由 $D\Delta_5=\Delta_4D$，
$$
  DG_5-G_4D=G_4(B_4D-D B_5)G_5 .
$$
右端 $m_t\to m_{p_1}$ 的范数为 $O(\epsilon)$。又 $\Delta_5G_5=1-B_5G_5$，合得
$$
      (1-Dh G_5)b'=hG_4 D b'+e(b'),\qquad
               m_{p_1}(e(b'))\le C\epsilon m_t(b').               \tag{5}
$$
这个式子仅用了好记录逆和坏记录的降矩，未对最坏 $y$ 求逆。

## 连续传回

从[R46 的 $B^0$](refill.md#逐层降阶) 出发，$l=M,\ldots,d+1$ 逐层在每个 $S$ 取 (5)。把该层的输入记为 $b_l$，原始层为 $b_l^0$。只将 $U h G_5 b_l$ 传给下一层，故
$$
            b_{l-1}=b_{l-1}^0+U h G_5 b_l .
$$
保留 $d$ 层和以下的 $\widetilde B$。用 $\|U\|\le6$，两种指数下 $\widetilde B$ 和所有输入的范数至多 $e^{C M}m_t(B^0)$。写 $r_l=(1-Dh G_5)b_l$，$r_{M+1}=0$。依[R46 (3)、(5)](refill.md#允许在首次失控处截断) 及上式，
$$
         r_l=hG_4 U r_{l+1}+e(b_l),
           \qquad \partial\widetilde B-A=-U r_{d+1}.
$$
这两个代数式只用边界平方为零，$h$ 可依赖 $S$。于是
$$
       m_p(\partial\widetilde B-A)
               \le C e^{C M}\epsilon m_t(B^0).
$$
由 $m_t(B^0)\le M m_t(A)$、$m_t(A)$ 的多项式上界和 (2)，可直接用[有孔表 (2)](../comparison/star.md#量词和结论)。

本页采用每层固定倍的费用，免除候选随 $S$ 改变时 $U$ 与 $h$ 的交换问题。它适用于宏块充分大的情形。若总层数更大，仍可在一部分层上改用 R46 的连续公式。尚未证明真实条件律的 (2)，尤其不能把空环内的无条件投影上界直接代到已读任意 $E$ 的条件空间。
