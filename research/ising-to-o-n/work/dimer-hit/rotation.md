# 条件转角不保持条件磁化平方的单调性

在[振幅揭示](reveal.md)的零场 XY 记号下，$r_i=X_i^2$，$A_{ij}(r)=\mathbb E[X_iX_j\mid r]$，$Rr=1-r$。给定振幅，按两种条件 Ising 分布独立抽取符号，再把整张图的自旋转过角度 $t$。记重新读出振幅的条件转移算子为
$$
P_t F(r)=\mathbb E\big[F((X_i\cos t-Y_i\sin t)_i^2)\mid r\big].
$$
逐坐标平方。这个保持振幅边缘分布的算子一般不满足半群律。它对每个 $r_i-1/2$ 的特征值是 $\cos 2t$，但即使在条件磁化平方这一类递增函数上，也不保持单调性。

## 二阶变化

对二次连续可微的 $F$，
$$
\left.\partial_t^2P_t F\right|_{t=0}=
\mathcal L F=
2\sum_i(1-2r_i)\partial_i F+
4\sum_{ij}A_{ij}(r)A_{ij}(Rr)\partial_i\partial_j F.
\tag{1}
$$
两组符号条件独立且各自全局反号不变，故一阶变化为零，二阶式由链式法则得到。对任意两光滑函数 $U,V$，全局转角分部积分也给出
$$
-\mathbb E[U\mathcal L V]=
4\mathbb E\sum_{ij}\partial_i U\, A_{ij}(r)A_{ij}(Rr)\,\partial_j V.
$$
这包含[弱观测的静态公式](../switch/observation.md#静态替代条件)中线性 $V$ 的情形。

## 六环

取六环，边为 $i-a-b-k-c-j-i$，耦合都为同一个任意固定的 $J>0$。取
$$
F(r)=\mathbb E[(X_i+X_j)^2\mid r]=r_i+r_j+2 A_{ij}(r).
$$
令 $r_a=r_b=r_c=0$，$r_i=r_j=\epsilon>0$ 充分小。只改变 $r_k$，从 $1/4$ 增至 $3/4$。在这两点，$F$ 值及全部一阶、二阶偏导都与
$$
F_0=r_i+r_j+2\sqrt{r_ir_j}\tanh(J\sqrt{r_i r_j})
$$
相同。确实，令 $t_{pq}=\tanh(J\sqrt{r_pr_q})$，$T=t_{ia}t_{ab}t_{bk}t_{kc}t_{cj}$，则
$$
A_{ij}(r)=\sqrt{r_i r_j}\frac{t_{ij}+T}{1+t_{ij} T}.
$$
这是 Ising 环上分开两条路径作高温展开所得的式子。因每个 $t_{pq}$ 为 $\sqrt{r_p r_q}$ 乘一个关于 $r_pr_q$ 的实解析函数，此处 $F-F_0$ 含因子 $r_a r_b r_c$，余项光滑。又 $\partial_i\partial_j F_0\to 2J>0$ 当 $\epsilon\downarrow0$。

在 (1) 中，随 $r_k$ 改变的项只剩
$$
8 A_{ij}(r)A_{ij}(Rr)\partial_i\partial_j F_0 .
$$
其中 $A_{ij}(r)>0$ 固定，$A_{ij}(Rr)$ 则严格递减。这是因为在互补振幅下替代路径上的所有边都严格正且含 $k$ 的两条边严格减小，分式对 $T$ 的导数为 $(1-t_{ij}^2)/(1+t_{ij} T)^2>0$。因此 $\mathcal L F$ 在两个相同函数值的有序点上严格反序。由二阶展开，对所有充分小的正 $t$，$P_t F$ 也在这两点反序。

上述边界振幅用连续延拓定义。固定一个有严格反序的 $t$ 后，将三个零振幅同时移到微小正值，仍有严格反序。因此不是零概率配置上的条件期望版本问题。若某保序半群将这个 $F$ 纳入生成元的逐点定义域，并以 $\mathcal L$ 或其正倍数为生成元，两个等值有序点的右导数必须同序，也与本例冲突。
