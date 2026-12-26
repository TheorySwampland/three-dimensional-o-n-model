# 分窗以后由沿线平均取得接触增益

**原格推导，待复核。** 假设[非零全格距磁极限](../normalization.md)和[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)，三维最近邻自由 XY 在 $\beta_\chi$。用 $a_d^2=g_d$ 表全格零场一色二点轴值。$\Delta$ 是 $a_d$ 的衰减指数，$1/2<\Delta<3/4$。

## 一组局部窗

在[有外记录的局部估计](chamber.md)中取空间长度 $d$，再取 $t<d$，记 $K=d/t$。给定点集 $S$，在 $S$ 外原格完整，$S$ 内可有任意 $p\in[0,1]$ 的振幅削弱。纵场非负，读数、键及外场均用实际振幅。在直径至多 $C_0d$ 的区域中沿同一坐标选取 $n\asymp K$ 个中心 $z_j$，各 $t$ 盒有 $S$ 的连续 $t$ 层投影。具体只需 $S\cap(z_j+Q_{C_0t})$ 有这些投影。$f_j$ 为支于该小盒的非负权，逐点不超过 $t^{-3}$。各中心在所用坐标上每 $t$ 层至多有 $C_0$ 枚。令
$$
             D_j=z_j+Q_{bt},\qquad
             L=\frac1n\sum_{j=1}^n f_j .
$$
$b$ 是[条件窗比较](chamber.md#结论)所需的固定大倍数。只需在每座 $D_j$ 上满足该比较的几何及纵场条件，外面可先减弱。取非负概率 $F$，支撑到各 $D_j$ 的距离至少 $c_0d$。

记 $Y$ 为横色，$r_i=|Y_i|$，抽横色 FK 表，$C_x$ 为根簇。取
$$
       B=\{i:\operatorname{dist}_1(i,S)\le1\}\cap\bigcup_j D_j ,
       \qquad P=\sum_x F_x E[r_x\mathbf1_{\{C_x\cap B\ne\varnothing\}}].
$$
给定 $c_1>0$ 和任意 $\delta>0$，有
$$
 \boxed{\quad
 E[Y_FY_L]\ge c_1 g_d
     \ \Longrightarrow\
 P\ge c_\delta a_d\min\left(1,\frac{K^{1-\Delta-\delta}}{(\log(2+t))^{1+\delta}}\right).
 \quad}                                                             \tag{1}
$$
常数允许依赖上述各固定几何量和 $c_1$。如 $S$ 属于已抽的路径，这给的是抽过路径后普通余图上碰到它或它邻点的均值。可在看到这条路径及余振幅以后选择一组窗。

## 有一枚远端的线矩

写 $L_C=\sum_{y\in C}L_y r_y$。对每个固定奇数 $k\ge3$ 及 $x\in\operatorname{supp}F$，
$$
                    E[r_x L_{C_x}^{\,k}]\le C_k a_d^{k+1} .         \tag{2}
$$
把 $L$ 按所用坐标的真格层分开，每层总权至多 $C/d$。对任意连续 $l$ 层，$1\le l\le d$，仅在这 $l$ 层中对簇以 $dL$ 计权。相应 $k$ 次矩带因子 $r_x$ 后至多
$$
                           C_k g_d\,l^k a_l^{k-1}.
$$
确实用[单簇分格](../channel/line.md#分开的标签与一小段内的聚集)分成 $N$ 小段。在 $k$ 枚标签位于两两不相邻小段的情形，连同 $x$ 全部同簇的权至多为带这 $k+1$ 枚横色的自旋矩。撤场和削弱后 Wick 上盖给 $C_{k,N}g_d a_l^{k-1}$，因根腿始终长至少 $c_0 d$。乘标签总权的 $k$ 次幂，即有同一形式。若一小段质量超过全量的 $1/(6k)$，上界是各小段 $k$ 次矩之和乘 $(6k)^k$。取 $N$ 大时该递归系数在新单位下小于一半，因为 $N^{1-k}(a_{l/N}/a_l)^{k-1}\lesssim N^{-(k-1)(1-\Delta-\eta)}$。可先用 $N$ 的整幂，底层用有界权及 $x$ 的二点上界。一般区间补齐空段，允许固定倍数的长度。取覆盖所有层的区间即得 (2)。

## 保留未接触的输入

把 $E[Y_FY_L]=\sum_x F_x E[r_x L_{C_x}]$ 按 $C_x$ 是否碰 $B$ 拆开。在已碰到的部分用 (2) 及 Hölder，至多为
$$
                      C_k g_d (P/a_d)^{1-1/k}.
$$
若 $P$ 大于 $a_d$ 的一个小常数倍，(1) 已成立。否则未接触部分至少是 $c_1 g_d/2$。

固定 $x,j$，用[给出外记录后的接触 (1)](chamber.md#结论)于 $D_j$。不触及 $B$ 的输入必满足删去 $D_j$ 的开边图中 $x$ 不通 $B$，这是外记录事件。在该事件上作比较，再还原外记录。于是
$$
 E\left[r_x\mathbf1_{\{C_x\cap B=\varnothing\}}
                    \sum_{i\in C_x}f_j(i)r_i\right]
     \le C a_t\log(2+t) E[r_x\mathbf1_{I_j}],
$$
其中 $I_j$ 是 $x$ 在实际表上通 $B\cap D_j$，而删去 $D_j$ 后不通 $B$。这是把输入要求放宽到外记录才使用条件估计，右端允许原先的内边全部重新生成。

对 $j$ 求和。由[多处必经盒 (1)](../report/pivot.md#计数)，任一整数 $m\ge1$ 均有
$$
                        E\left[r_x\sum_j\mathbf1_{I_j}\right]
                                \le C_m a_d K^{1/m}.
$$
左边按 $F$ 平均，得
$$
                 c K g_d\le C_m a_t\log(2+t)\,a_d K^{1/m}
$$
只要上述未接触输入占足够比例。取 $m>2/\delta$ 并用 $a_t/a_d\lesssim_\delta K^{\Delta+\delta/2}$，得到此时必有 $K^{1-\Delta-\delta}\le C_\delta\log(2+t)$。

还需取得 $P/a_d$ 的量。若在必经盒上使用[保留一次命中概率的 Hölder](../report/pivot.md)，对 $F$ 再平均可把最后的 $a_d K^{1/m}$ 换成 $C_m(a_d K)^{1/m} P^{1-1/m}$。于是
$$
             P/a_d\ge c_{m,\eta}
               \left(\frac{K^{1-\Delta-\eta-1/m}}
                                {\log(2+t)}\right)^{m/(m-1)}
$$
对每个 $\eta>0$ 成立。这里 $m>1$ 任意固定。再缩小 $\eta$ 并增大 $m$ 即为 (1)。更精确地，前一段已证明，若 $K^{1-\Delta-\delta}>C_\delta\log(2+t)$，结论直接是 $P\ge c a_d$。
