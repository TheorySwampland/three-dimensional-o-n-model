# 标号的混合量与正向吸收

在[正向活动图](advance.md) $B$ 上考虑从 $p$ 个源到 $p$ 个汇的吸收矩阵 $H$ 和 $G=(\operatorname{diag}(d^B)-A^B)^{-1}$。写 $x_i,y_j$ 为源和汇的内邻点。直达段可以先细分，给新点的权取零。令
$$
 a_i(z)=G_{x_i z},\qquad b_j(z)=G_{z y_j}.
$$
$z$ 是图中任一内点。由[边占据公式](absorption.md#路由矩阵与边占据)，$a(z),b(z)$ 分别是该点出边的源标号分布、入边的汇标号分布，各自的和为一。给任意非负点权 $w_z$，置
$$
 \begin{aligned}
 D&=p-\sum_{i,j}H_{ij}^2,\qquad
 c_z=1-a(z)^\mathsf T H b(z),\\
 M&=\sum_z w_z d_z^B c_z,\qquad
 K=\sum_{z,v}w_z w_v d_z^B d_v^B G_{zv}.
 \end{aligned}
$$
$M$ 衡量两侧分别追到的端点标号与实际端点配对之间的不吻合。

## 有向桥估计

有逐图界
$$
 \boxed{\quad M^2\le 2D K.\quad}                                        \tag{1}
$$
证明每个源取一条有向游走，均匀选出边走至吸收。对源 $i$ 的游走记吸收汇为 $J$，令 $X$ 为沿途访问的总点权。把这些游走的概率测度求和，并乘非负权 $1-H_{iJ}$。总质量为 $D$。一次访问计数给 $X$ 的非归一化均值 $M$，因为从 $x_i$ 起到 $z$ 的期望访问数是 $d_z^B a_i(z)$，续行到 $j$ 的概率为 $b_j(z)$。对 $X^2$ 放掉权 $1-H_{iJ}$ 并按两次访问的先后分配，使用 $\sum_i a_i(z)=1$ 即得上界 $2K$。Cauchy–Schwarz 给出 (1)。

$H$ 为双随机矩阵，故 $c_z\ge(1-\sum_i a_i(z)^2)/2$，对 $b$ 同理。若 $k_i(z)$ 是实际第 $i$ 条开迹在 $z$ 的访问数，则
$$
 c_z\ge\mathbb E\left[\left.\frac{\sum_{i<j}k_i(z)k_j(z)}{(d_z^B)^2}\right|B\right]
$$
由 $\mathbb E[k_i(z)\mid B]=d_z^B a_i(z)$ 和 Jensen 即得。$c_z$ 也能在某次实际配对只有一条开迹访问的点非零。

## 与折返损失相接

取[正向整块估计](advance.md#临界整块)的 $a=p,b=0$ 和长度至多 $R$ 的深区。$d_z$ 是压缩前总半度，选 $w_z=(1+d_z)^{-1}$，$F_R=\sqrt{R^3\mathcal B_3(R)}$。长柱两端都足够远且 $R(E_p-E_{p-1})\le c_0$ 时，$\mathbb E_P K\le C(c_0)p F_R^2$。这里 $p,R$ 固定后再取足够长的柱，原上极限可吸收一个常数。写
$$
 \eta=\frac{\mathbb E_P M}{p F_R},\qquad
 \nu=\mathbb E_P\min(1,N/p),
$$
其中 $N$ 是新割返回弧中到达深区的条数。(1) 及 Cauchy–Schwarz 给 $\mathbb E_P D/p\ge c\eta^2$。由[接触匹配的期望估计](dispersion.md#任意分散量的期望下界)，对于偶数 $p$ 与半数反向，得到
$$
 \boxed{\quad
 \frac{\mathbb E_{\widehat P,\rm ord}\log Z_{\rm seq}}p
 \ge c\frac{\eta^2}{\log(e+1/\eta)}-C\nu\log(e/\nu).
 \quad}                                                               \tag{2}
$$
这仍允许对长柱内远离端点的确定分块做平均。此式的第一项只用正向图，第二项只用无向的返回弧数。完整的临界证明仍需第一项的下界及对到达深区的无关弧的控制。
