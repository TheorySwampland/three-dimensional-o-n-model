# 同一批非高斯半径向内向外都有幂次比较

**研究推导，待复核。** 用[正下密度 (1)–(2)](density.md)的临界自由 XY，取该页的 $\epsilon$。存在 $\eta,c>0,\ C<\infty$ 及正下密度的集合 $\mathcal A\subset\{j:d_j\ge\epsilon\}$，使每个 $j\in\mathcal A$、$R=2^j$ 有
$$
 \boxed{\qquad
       c(s/l)^\eta\le X_s/X_l\le C(s/l)^{2-\eta}
                        \qquad (1\le l\le R\le s).
 \qquad}                                                           \tag{1}
$$
两端都在 $R$ 同一侧时不在此式的范围内。可要求每个包含 $j$ 的整数区间都有固定正比例的 $d_i\ge\epsilon$。因此沿这些 $j$ 的任一磁场极限同时非高斯、无接触项、无无质量原子，质量谱的支撑在零及无穷两端都有聚集。取极限还可得到[同一场的双向复返和指数](return.md)。

## 两个单步增量

记 $\mathcal E=\{j:d_j\ge\epsilon\}$。沿用[单步谱降幅](../../large-charge/exponent.md#轴向谱的单步降幅)的正量 $H$，$H(r)\asymp X_r/r^2$，$H$ 不增。存在固定 $\delta>0$，使删去有限个首项后每个 $j\in\mathcal E$ 都有
$$
       X_{2^j}/X_{2^{j-1}}\ge 2^\delta,\qquad
                    H(2^{j+1})/H(2^j)\le 2^{-\delta}.              \tag{2}
$$
第一式否则有比值趋于一的子列，[盒和极限 (7)](../../os/field.md#全尺度非退化的等价条件)会使磁二点在一个开壳上为零。由解析性及[纯接触判别](../../os/field.md#接触质量与连通矩)，极限只能为高斯白噪声。第二式否则[单步平坦极限](../../large-charge/exponent.md#一步几乎不降就见到高斯自由场)给出无质量高斯自由场，可直接见[磁谱与可用尺度 (2)](../../large-charge/magneticpower.md#磁谱与可用尺度)。两者都与 $\mathcal E$ 上任一极限非高斯冲突。

## 同时向两边计数

取 $a>0$ 使所有充分大的 $n$ 都有 $|\mathcal E\cap[1,n]|\ge an$。固定 $\lambda>0$ 足够小。只留 $j\in\mathcal E$，要求 $[i,j]$ 和 $[j,k]$ 内各自至少有 $\lambda$ 比例的 $\mathcal E$，对所有整数 $1\le i\le j\le k$ 同时成立。对 $[1,n]$ 中违反左侧条件的 $\mathcal E$ 指标，从最大者开始选一段违反区间，删除其中全部指标，递归进行。不交区间内 $\mathcal E$ 点总数小于 $\lambda n$。右侧从最小者开始。若 $j\le n$ 且 $k\ge2n/a$，则
$$
                 |\mathcal E\cap[j,k]|\ge ak-n\ge ak/2 .
$$
故取 $\lambda<a/2$ 后所有右侧违反区间止于 $2n/a$ 之前。不交选择删去至多 $2\lambda n/a$ 个 $\mathcal E$ 指标。取 $\lambda$ 使两个上界之和小于 $an/2$，剩余的 $\mathcal A$ 有正下密度。包含 $j$ 的一般区间也有至少 $\lambda/2$ 比例，由左右较长的一半即得。

在二进端点 $2^i,2^k$ 且 $i\le j\le k$ 时，分别将 (2) 沿 $i+1,\ldots,k$ 和 $i,\ldots,k-1$ 相乘，未计数处用单调性。两个区间各有至少 $(\lambda/2)(k-i)-1$ 个可用点，包含 $i=0$ 时只需改变常数。得到 (1)，任意整数半径由固定倍比较补齐。

## 同一极限的谱

取 $j\in\mathcal A$ 趋于无穷的任意磁场聚点。其点积二点位移测度 $C_*$ 满足 $M(t)=C_*(Q_t)=\lim X_{\lfloor tR\rfloor}/X_R$，见[盒和收敛](../../os/field.md#全尺度非退化的等价条件)。于是
$$
       c \min(t^\eta,t^{2-\eta})
             \le M(t)\le C \max(t^\eta,t^{2-\eta})\qquad(t>0).
$$
故 $M(0+)=0$、$M(\infty)=\infty$，$M(t)/t^2$ 在零处趋于无穷、在无穷处趋于零。由[任一磁二点的谱表示 (3)–(4)](../spectrum/rank.md#从格点轴谱到质量谱)，没有接触项，质量平方测度 $\mu$ 无零原子，且 $\int d\mu=\int\lambda^{-1}d\mu(\lambda)=\infty$。因 $\int(1+\lambda)^{-1}d\mu<\infty$，支撑同时有任意小的正点及任意大的点。这也给出该页[任意有限维测试空间](../spectrum/rank.md#任意有限维测试空间)所需的条件 (5)。
