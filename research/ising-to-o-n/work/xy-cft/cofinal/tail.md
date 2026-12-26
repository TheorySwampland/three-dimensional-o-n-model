# 同一组半径的未来压强尾与两种权

**原格推论，研究推导待复核。** 在[圆盘的共终上界](disk.md)中，固定一个正下自然密度的好指标集 $\mathcal F$。记 $T_i=\mathcal T_{2^i}$、$\Pi_i=\Pi_{2^i}$，后一项在本页下标按二进指标读取。对任意 $\eta>0$，有 $\mathcal J\subseteq\mathcal F$，$\bar d(\mathcal F\setminus\mathcal J)<\eta$，且存在固定 $0<\delta<1$，使
$$
  \boxed{\begin{aligned}
        T_{j+k}+\Pi_{j+k}&\lesssim 2^{(1-\delta)k} &&(k\ge0),\\
        T_{j-k}+\Pi_{j-k}&\lesssim 2^{k/\delta} &&(0\le k\le j-2)
  \end{aligned}
  \qquad (j\in\mathcal J,\ j\ge2).}                                  \tag{1}
$$
尤其取 $1-\delta<\sigma<1$ 及 $\rho>1/\delta$，可再要求 $\sigma$ 大于[原有压强幂](../modular/mean.md#共同的尺度代价) $\gamma$。则
$$
         H'_j=1+\sum_{2\le i<j} 2^{-\rho(j-i)}\Pi_i
                    +\sum_{i\ge\max(2,j)}2^{-\sigma(i-j)}\Pi_i
           \quad\Longrightarrow\quad
         \sup_{j\in\mathcal J}H'_j<\infty .                          \tag{2}
$$
这里未来权仍以小于一的指数衰减，过去权可以快得多。只用本页的密度论证尚不能保留过去同一指数。后续的[全尺度结论](bound.md)已能保留。

## 保留前后密度

只须用自然数指标的一维计数。取 $d>0$ 使 $\#(\mathcal F\cap[0,N])\ge d(N+1)$ 对所有充分大的 $N$ 成立。令 $0<\delta<d/2$。在 $\mathcal F$ 中去掉存在任一以该点为左端或右端的整数区间，区间内 $\mathcal F$ 比例小于 $\delta$ 的指标。只取非负整数区间。

对 $[0,N]$ 内的右端坏点，从最右一个的失败区间开始覆盖，再对该区间左边剩下的最右坏点重复。各区间互不相交，故付出的点数至多 $\delta(N+1)$。对左端坏点从最左开始。若失败区间为 $[j,b]$，$j\le N$，且 $b$ 充分大，则
$$
        d(b+1)\le j+\delta(b+1-j)
                         \le N+\delta(b+1),
$$
从而 $b+1\le 2N/d$。故这一组互不交的失败区间至多付 $2\delta(N+1)/d+O(1)$。选 $\delta$ 充分小，删去两类坏点后的集合 $\mathcal J$ 达到所称密度。每个保留的 $j$ 的前后区间都测得原来的 $\mathcal F$，无须让新集合相对于自身也有同一性质。

## 用柱的串联支付到下一个好指标

对任一 $l\in\mathcal F,\ b\ge l$，由[相位串联与分片 (4)](../../large-charge/partition.md#刚度沿尺度的下界)和[固定倍率曲率](../operator/cylinder.md#结论)，
$$
                         T_b+\Pi_b\lesssim2^{b-l}
                             \qquad(b\ge2).                         \tag{3}
$$
事实上 $b-l\ge5$ 时 $T_b\lesssim2^{b-l}T_l$。该式只把长柱的内部各分割层锁在按距离均分的角，再将每段的左端分片，因而不要求 $b$ 刷新纪录。$\Pi_b\lesssim T_{b-5}$ 由[同一柱的压强](trace.md#只要求一只柱)。所以 $b-l\ge10$ 时可立即合用。$0\le b-l<10$ 时直接用固定倍率界；有限个小指标放大常数处理。若只用一次端面分片的平方损失，则不能得到 (1) 中严格小于一的未来指数。

对 $b=j+k$，区间 $[j,b]$ 内最后一个好指标 $l\in\mathcal F$ 满足 $l-j\ge\delta(k+1)-1$，从 (3) 得第一行。对 $b=j-k$，若 $j+1\ge\lceil(k+1)/\delta\rceil$，在以 $j$ 为右端、具有该长度的区间内至少有 $k+1$ 个好指标。故至少有一个 $l\le b$，且 $b-l\le(k+1)/\delta$。再用 (3) 即可。若 $j+1$ 更小，则用裸上界 $T_b+\Pi_b\lesssim2^b$。这证明第二行。几何级数给 (2)。

## 对前缀和固定平移的影响

令 $H_j$ 是[原双侧费用](../modular/mean.md#共同的尺度代价)，其两个指数均为这里的 $\sigma$。逐项有 $H'_j\le H_j$，且
$$
        H'_{j+k}\le2^{\sigma k} H'_j,\qquad
        H'_j\le2^{\rho k} H'_{j+k} \qquad(k\ge0).
$$
所以仍有固定次平移可比，未来一次卷积 $\sum_{k\ge0}2^{-k}H'_{j+k}$ 至多为 $C H'_j$。又
$$
            \sum_{j=0}^N H'_j\asymp\sum_{j=0}^N H_j .
$$
确实两者的常数项及未来项完全相同，额外的过去项总量至多为 $C_\sigma\sum_{i=2}^N\Pi_i$，已由每个 $H'_i$ 的当阶支付。只用这几种性质的地方均可换用 $H'$。例如原坐标直条带每单位长度的费用满足
$$
                2^j[s_{0,*}-s_0(2^j)]\lesssim H'_j ,
$$
由[两网格](../charge/strip.md#轴向条带和矩形)先对每一次加倍取当阶热迹，再求上述未来卷积即可。这里不对依赖整个前缀的角费用作单点有界的断言。
