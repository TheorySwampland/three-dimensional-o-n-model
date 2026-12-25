# 一谐波字母的双层精确消边

[高斯切口](cut.md)可以替换成[一谐波字母](../channel/cut.md)的泊松次独立读取。只在跨边两端读取，每个点使用的字母数期望有界。每次揭露的能量只含揭露前的条件一阶磁化，无需对尚未揭露的外场取最坏值。以下为研究推导，待复核。

## 只保留相同字母

在有限图取两侧之间的完全割，跨边作用为 $\sum_{ij}J_{ij}s_i\cdot s_j$，$s_i\in S^{N-1}$，$J_{ij}\ge0$。两侧允许各自的任意相互作用及先前给定的本侧报告。固定 $0<\alpha<1$。每次在单点读一个字母
$$
    \Pr(e\mid s_i)=\frac{1+\alpha e\cdot s_i}{2N},
        \qquad e\in\mathcal E=\{\pm e_1,\ldots,\pm e_N\}.
$$
在每条跨边 $ij$ 独立抽
$$
              M_{ij}\sim\mathrm{Pois}(2N^2J_{ij}/\alpha^2).
$$
在该边两端各读 $M_{ij}$ 枚字母，按序配成对。给定自旋和计数后所有字母独立。**完整报告** $U$ 含计数及全部字母。

从 $U$ 只保留两个位置字母相同的对，按边与字母分别计数，得 $Z=(Z_{ij,e})$。不保留总尝试次数、未匹配结果或成功位置。给定自旋，泊松分拆给出独立计数
$$
      Z_{ij,e}\sim\mathrm{Pois}\left(
             \frac{J_{ij}}{2\alpha^2}
                  (1+\alpha e\cdot s_i)(1+\alpha e\cdot s_j)\right).
$$
同边各强度之和为 $NJ_{ij}/\alpha^2+J_{ij}s_i\cdot s_j$。故似然的指数项精确消掉跨边相互作用，而计数幂次只产生两侧各自的权重。给定 $Z$ 后两侧独立。给定 $U$ 后一般仍有原来全部跨边，只多出逐点因子。若用正负耦合，可在负边上只保留相反字母，并将计数参数中的耦合改为绝对值。

这也解释了为什么读数顺序可以与保留匹配的规则分开。生成 $U$ 时不必每次连续读取同边两端，甚至可先读完某一侧。只要读数计划在给定全部 $M_{ij}$ 后不使用尚未读取的字母，在终点恢复配对即可。

## 逐次揭露的能量

取[有号屏蔽](../pressure/kernel.md)的 XY 及极限标度律前提，$A,B$ 为内外两端，$Y_t$ 为中间壳原始高斯报告。任取中间一对相邻分隔层作上述切口。先揭露计数，以 $\mathcal F_k$ 表示 $Y_t$、计数及已揭露的前 $k$ 枚字母，$i_k$ 为下一枚位置，$K=2\sum M_{ij}$。记
$$
  m_k=\mathbb E(s_{i_k}\mid\mathcal F_k),\qquad
  m_k^A=\mathbb E(s_{i_k}\mid\mathcal F_k,A),\qquad
  V=\alpha^2\sum_{k<K}|m_k^A-m_k|^2 .
$$
有常数只依赖于 $N$ 及 $\alpha$ 的一个严格小于一的上界，使
$$
  c\,\mathbb E[1\wedge V]
     \le d:=\mathbb E\|\mathcal L(A\mid Y_t,U)
                                -\mathcal L(A\mid Y_t)\|_{\rm TV}
     \le C\sqrt{\mathbb E[1\wedge V]}.                                \tag{1}
$$
由消边与[高斯切口的比较 (3)](cut.md#原格判据)相同的条件平均，
$$
 \mathbb E\|\mathcal L(A,B\mid Y_t)
       -\mathcal L(A\mid Y_t)\otimes\mathcal L(B\mid Y_t)\|_{\rm TV}
                 \le d\le R_a(Y_t).
$$
故 (S) 等价于对全部半径组有
$$
        \lim_{t\to\infty}\limsup_{a\downarrow0}\mathbb E[1\wedge V]=0. \tag{2}
$$
左右两层和读取顺序可以各自选择。取 $N=2$、固定 $\alpha$ 时，待查的是 $O(L^2)$ 枚四字母读数，数量级按期望计。若担心单次非线性，$\alpha$ 也可随格距任意趋零，平均字母数相应增加为 $O(L^2/\alpha^2)$，(1) 的常数不变。

## 跳跃的截断

令 $P$ 为 $A,Y_t,U$ 的真联合律，$Q$ 为先照真律取 $Y_t,U$ 再只按 $Y_t$ 重抽 $A$。在 $\mathcal F_k\vee\sigma(A)$ 上的似然比 $R_k=dP_k/dQ_k$ 从一开始，下一字母为 $e$ 时
$$
      R_{k+1}/R_k=\frac{1+\alpha e\cdot m_k^A}{1+\alpha e\cdot m_k}.
$$
各比值在同一紧正区间。记 $v_k=\alpha^2|m_k^A-m_k|^2$。用 $x\log x-x+1\asymp(x-1)^2$ 及 $\sum_e(e\cdot z)^2=2|z|^2$，增量的真条件平均对数在 $cv_k,Cv_k$ 之间。因此任意不超过 $K$ 的停时 $\tau$ 都有
$$
                D(P_\tau\Vert Q_\tau)\asymp
                          \mathbb E_P\sum_{k<\tau}v_k .               \tag{3}
$$
$K$ 一开始已知且均值有限，故可按 $K$ 条件化。

上界取 $\tau$ 为累计能量首次达到一的时间，未到取 $K$。单次越过量至多四，故 (3) 右边至多为 $5\mathbb E[1\wedge V]$。对停止资料用 Pinsker，再继续最优耦合，剩下损失至多 $P(V\ge1)$。

下界取 $\tau$ 为似然比首次退出 $(1/2,2)$ 的时间，未退出取 $K$。跳幅有界，停止时比值在固定紧正区间，故
$$
      D(P_\tau\Vert Q_\tau)
               \le C\mathbb E_Q|R_\tau-1|\le 2C d .
$$
退出概率按 $P$ 计至多 $2\mathbb E_Q|R_\tau-1|\le4d$。未退出时所有能量都计入 (3)，退出时截断后只需再付一。得 (1)。尚未证明 (2) 中的格点能量一致趋零。
