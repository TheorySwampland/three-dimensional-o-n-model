# 异常二点比值的带内流量

沿用[三张分隔面](../transfer.md)的有限图、两个幽灵点 $g,k$、幅度律 $\nu_t$、正场符号均值 $M_i$、增广零场二点矩阵 $\Gamma$ 及比例 $d$。这里允许分隔面依赖于整个幅度样本。所得必要条件要求异常比值沿路径穿过多条带，孤立的异常点对无此效力。

固定确定权 $b\ge0$ 不全零，$f_i=b_i r_i$，$\chi_i=(\Gamma f)_i$，$A=f^\mathsf T M$。假定增广图连通，故几乎处处 $\chi_i>0$。取 $L\ge3$ 条两两不交的顶点带 $D_1,\ldots,D_L$，均避开场的支撑，每条带本身都是 $g,k$ 的分隔集。给定 $q>0$，称 $x\in D_l$ **异常**，若存在 $j\ne l$、$y\in D_j$ 使
$$
\Gamma_{xy}>q\chi_x\chi_y.
$$
记异常点集为 $E$。定义顶点容量
$$
c_i=\mathbf1_{i\in E}\,M_i\min\{M_i,2 A/\chi_i\}.
$$
令 $\delta=1/384$。

**命题。** 在事件
$$
d\le1/6,\qquad q A^2\le\delta
\tag{1}
$$
上，除至多两条带之外，每条带 $D_l$ 都满足
$$
\min_{S\subseteq D_l:\ S\text{ 分隔 }g,k}
   \sum_{i\in S} c_i>\delta.
\tag{2}
$$
更强的版本允许将左边每个 $S$ 的代价换成下文的分片覆盖代价。

**证明。** 假设三带各可选出代价不超过 $\delta$ 的分隔集 $S_l$。对每张选中的面取[最优权](../transfer.md#三张分隔面的交叉项) $a^l$。在其正支撑有 $(\Gamma a^l)_i=M_i$。全图有 $\Gamma a^l\le2M$，且 $(a^l)^\mathsf T\chi\le2A$。因为 $\Gamma_{ii}=1$ 且各项非负，
$$
0\le a_i^l\le \min\{M_i,2A/\chi_i\},\qquad
\sum_{i\in E}a_i^l M_i\le\delta.
$$
任一对不同面上的交叉项可先对异常端点求和，再对余下端点使用二点比值限制，得到
$$
\begin{aligned}
(a^l)^\mathsf T\Gamma a^j
&\le \sum_{i\in E}a_i^l(\Gamma a^j)_i
   +\sum_{i\in E}a_i^j(\Gamma a^l)_i
   +q\,((a^l)^\mathsf T\chi)((a^j)^\mathsf T\chi)\\
&\le4\delta+4qA^2\le8\delta<1/24.
\end{aligned}
$$
这与三张面中至少一个交叉项不小于 $1/24$ 矛盾。事实上比值超标的点对必有两个异常端点，故上界的前两项只保留其中一项也成立。

## 路径和第一矩

把 $D_l$ 外部顶点与边容量均设为 1，带内顶点容量取 $c_i$。将顶点拆成进、出两个节点，以容量边连接，再将原边换成两个方向。由最大流最小割定理，式 (2) 推出可从 $g$ 向 $k$ 传送至少 $\delta$ 的流。任一正流量路径在该带内的所有顶点均为异常点。允许路径在带外通过其他带。若 $D_l$ 是两层之间的完整柱体横带，则至少有一段连续异常路径从该带的一侧到另一侧。

若每条 $g,k$ 路径在 $D_l$ 至少使用 $h_l$ 个不同顶点，流量分解还给出
$$
\sum_{i\in D_l\cap E} M_i^2
\ \ge\ \sum_{i\in D_l}c_i\ \ge\ \delta h_l
$$
对所有满足 (2) 的带成立。记 $\mathcal F_q$ 为至少 $L-2$ 条带支持上述流量的事件。由[幅度平均恒等式](../transfer.md#旋转一端)和 Markov 不等式，
$$
\boxed{\quad
\nu_t(\mathcal F_q)\ge1-6e^{-2t^2T}
   -\sqrt{384q}\,t\,b^\mathsf T m .
\quad}
\tag{3}
$$
右侧只用原 XY 纵向第一矩 $m$。例如若 $q(b^\mathsf T m)^2$ 一致有界，$T\to\infty$，取 $t\downarrow0$ 而 $t^2T\to\infty$，则 $\nu_t(\mathcal F_q)\to1$。在临界格点上排除这种现象仍是待证问题。

## 分片覆盖代价

对任意点集 $P\subset S\cap E$，定义
$$
C(P)=\sup_{x\ge0,\ \operatorname{supp}x\subset P}
   \{2x^\mathsf TM-x^\mathsf T\Gamma x\}.
$$
取 $x$ 为该面最优权 $a$ 在 $P$ 上的限制，利用 $\Gamma x\le\Gamma a$ 及正支撑上的等式，得到
$$
\sum_{i\in P}a_i M_i\le C(P).
$$
同一左边还不大于 $2A\max_{i\in P}(M_i/\chi_i)$。所以对于任意非负分片权 $\lambda_P$，只要对所有 $i\in S\cap E$ 有 $\sum_{P\ni i}\lambda_P\ge1$，就有
$$
\sum_{i\in S\cap E}a_i M_i
\le\sum_{\varnothing\ne P\subset S\cap E}\lambda_P
\min\left\{C(P),\ 2A\max_{i\in P}\frac{M_i}{\chi_i}\right\}.
$$
取右边的下确界可替代 (2) 中每个 $S$ 的代价。单点分片恢复原顶点容量；对大分片还可以使用
$C(P)\le(\max_{i\in P}M_i)^2/\min_{i,j\in P}\Gamma_{ij}$，这是把二次型按 $\|x\|_1$ 放缩所得。分片版本只对割的代价作比较，未假设一般分片代价有相同的最大流对偶。

## 一个调和平均检验

式 (3) 还可只保留低易感性的障碍。令 $D=\bigcup_l D_l$，$h_*=\min_l h_l>0$。在 $\mathcal F_q$ 上，按容量第二项有
$$
\delta (L-2) h_*\le 2 A\sum_{i\in D} M_i/\chi_i .
$$
先取平方根，再取期望。$M_i$ 随幅度递增，而 $1/\chi_i$ 递减，因为增广图的全部耦合随幅度递增。$\nu_t$ 满足幅度 FKG，两组条件 Ising 都只带非负场，故
$$
\mathbb E(M_i/\chi_i)\le(\mathbb E M_i)\mathbb E(1/\chi_i)
\le\frac{t m_i}{\mathbb E r_i}\mathbb E(1/\chi_i).
$$
无穷期望按截断极限理解。Cauchy–Schwarz 给出
$$
\nu_t(\mathcal F_q)^2\le
\frac{2 t^2(b^\mathsf T m)}{\delta (L-2)h_*}
\sum_{i\in D}\frac{m_i}{\mathbb E r_i}\mathbb E(1/\chi_i).
$$
若选择观测权使 $\chi_i$ 随 $r_i\downarrow0$ 线性趋零，倒数期望可能发散。保持原始的 $\min\{M_i,2A/\chi_i\}$ 截断避免了该问题。因此这项检验是补充，不能据此声称已有一致常数。

一个无奇性的选择是直接在确定性容量论证中取 $f_i=b_i$，让 $b$ 在 $D$ 上处处为正。此时 $\chi_i\ge b_i$，且 $\mathbb E A\le t\sum_i b_i m_i/\mathbb E r_i$，故式 (3) 和调和平均检验中的 $b^\mathsf T m$ 同时换成 $\sum_i b_i m_i/\mathbb E r_i$ 即可。若 $b$ 避开两个外场支撑且各点入射耦合和不超过 $J_*$，则这些分母均至少为 $2e^{-2J_*}/\pi$，由单点条件密度与均匀圆周密度比较得到。
