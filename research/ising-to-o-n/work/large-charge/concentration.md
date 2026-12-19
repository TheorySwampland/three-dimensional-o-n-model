# 按样本选择横向窗口后的反集中

在三维临界最近邻 XY 模型的自由方柱，按[两层反转](spread.md)取刚度纪录 $T=\mathcal T_R\ge2$、整数 $p=\lfloor T\rfloor$ 和两份荷 $p,0$ 的平稳流。对于 $S\subset B_R$，记 $V_t(S)$ 为差方向的 $p$ 条贯穿迹中，在时间层 $t$ 至少一次访问 $S$ 的条数。每条迹计一次，包含折返后的访问。

给定有限非空的确定集合族 $\mathscr F$，允许看到**全部流和配对后**才选成员。令
$$
 a=\max_{S\in\mathscr F}|S|\ge1,\qquad
 Z_t=\frac1p\max_{S\in\mathscr F}V_t(S).
$$

## 结论

若 $T\to\infty$ 沿一列纪录半径成立，且
$$
 a+p=o(R),\qquad
 \log|\mathscr F|=o\!\left(p\log\frac R{a+p}\right),
                                                                        \tag{1}
$$
则 $\mathbb E Z_0\to0$。特别是任意固定 $\epsilon>0,A<\infty$，可以同时在 $R^A$ 个大小至多 $R^{1-\epsilon}$ 的候选窗口中取最大值，**不要求 $p$ 比 $\log R$ 增长得快**。例子是任意平移的边长不超过 $R^{(1-\epsilon)/2}$ 的方块。由 Markov 不等式，同样有依概率收敛。这是对[确定集合的比例界](fraction.md)的补充，不能只把该页 (1) 乘候选数。

若另假设[正场二阶矩体积有界](volume.md)，则对于任意固定 $A,C<\infty$，可取 $|\mathscr F|\le R^A$、$a\le C R$，只须再有 $p\log(2+p)/\log R\to\infty$。例如这时即使观察流后挑选整条横贯直缝，两侧紧邻格点的到访比例也趋零。

## 对同一批迹用两次不同的窗口

固定 $0<\delta<1/2$，对 $h\in[\delta R,R]\cap\mathbb Z$，给定 $S,U\in\mathscr F$，令 $J_h(S,U)$ 为既到访 $(0,S)$、又到访 $(h,U)$ 的不同迹数。取整数 $1\le k\le p$。由[两层反转 (5)](spread.md)，两层用不同集合时，对每种访问次序的计数 $J_h^\pm$ 仍有
$$
 \mathbb E\binom{J_h^\pm(S,U)}k
 \le \exp(C p)
   \left[C\left(\frac{a+k}{k}\right)^2 W_{r-2}^4\right]^k,
 \qquad r=\lfloor h/3\rfloor .                                       \tag{2}
$$
确实，两次切口的候选重集数改成 $\binom{|S|+k-1}k\binom{|U|+k-1}k$，其余逐个反转和逆像计数完全相同。这里用了 $E_p\le Cp/R,\ d_p\le C/R$，故两种次序的指数因子至多 $e^{Cp}$。$W_j$ 是立方盒 $[-j,j]^3$ 外全固定时的中心磁化。

令 $0<\eta<1$ 固定，$k=\lceil\eta p/2\rceil$。因 $J_h\le J_h^++J_h^-$，某对窗口有公共迹数至少 $\eta p$ 的概率至多
$$
 2|\mathscr F|^2 e^{Cp}
   \left[C_\eta\left(\frac{a+p}{p}\right)^2 W_{r-2}^4\right]^k.          \tag{3}
$$
由[一臂纪录估计 (5)](fraction.md)，$W_{r-2}^2\le C_\delta p/R$。代入后 (3) 的对数至多
$$
 \log2+2\log|\mathscr F|+C_{\eta,\delta}p
                      -\eta p\log(R/(a+p)).
$$
在 (1) 下此式趋于负无穷。附加二阶矩体积有界时，改用同页 $W_{r-2}^2\le C_\delta p^{1/3}/(R\log^{2/3}(2+p))$。在 $a\le C R$ 时，方括号至多为 $C_{\eta,\delta,C}(p\log(2+p))^{-4/3}$，故第二种情形同样得到概率趋零。所有估计对所取 $h$ 一致。

## 由两层交集回到单层最优选择

在 $0,\ldots,R$ 每一层各自选取使 $Z_t$ 达到最大的一个集合，可按固定序号破除平局。令 $l_i$ 为第 $i$ 条贯穿迹进入这些选定窗口的层数。求和不依赖贯穿迹的编号。由平稳性及两次 Cauchy 不等式，
$$
 (\mathbb E Z_0)^2
 \le\frac1{p(R+1)^2}\mathbb E\sum_{i=1}^p l_i^2
 \le 2\delta+\frac{3}{R+1}+\eta+
 \sup_{\delta R\le h\le R}
 \Pr\!\left(\max_{S,U\in\mathscr F}J_h(S,U)\ge\eta p\right).
$$
最后一步将平方展开为有序层对，近层直接用 $p$，远层按是否超过阈值分开。没有对全部时间层作联合并界。先固定截面和电荷取平稳柱，再固定 $\eta,\delta$ 沿纪录取上极限，最后送两者至零即可。

第一种情形的多项式窗口例子用[临界零剩余刚度](../continuity/onset.md)与[主文 (7)](proof.md)的 $p=o(R)$。若 $p\le R^{1-\epsilon}$，则 $\log(R/(a+p))\ge\epsilon\log R-\log2$。若 $p>R^{1-\epsilon}$，可先把 $\epsilon$ 缩小到至多 $1/2$，此时 $p\ge R^{1/2}$ 且 $R/(a+p)\to\infty$。两种情形都满足 (1)。

该反集中不排除各条迹在不同区块分别穿越，或以极低频率相遇。尚缺能将空间分散转成电荷能量增益的格点估计。
