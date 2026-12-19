# 相位曲率的 Rayleigh 单调性

取有限无自环图，可有平行边，另加任意个外部源标签。标签的角固定，内部点的角按 Haar 概率积分。每条边 $e$ 两端的定向角差记作 $D_e\theta$，标签端在此定义中取零，实际标签角并入偏移量。允许边上任意实相位偏移 $A_e$。定义
$$
Z_J(A)=\int\exp\left(\sum_e J_e\cos(D_e\theta+A_e)\right)d\theta,
\qquad J_e\ge0.
$$

## 任意偏移的比较

对每条边 $e$ 有
$$
\partial_{J_e}\log Z_J(A)\le\partial_{J_e}\log Z_J(0).\tag{1}
$$
右侧是无偏移模型的边点积期望，左侧插入的可观测量须带同一条边的偏移。为证明此式，取独立变量 $\theta,\theta'$，前者无偏移，后者有偏移。设 $\theta=\alpha+\delta$、$\theta'=\alpha-\delta$，按 $2\pi$ 取模。积 Haar 概率不变，这是满射环面同态的推前性质。两份相乘的指数为
$$
2\sum_f J_f\cos(D_f\alpha+A_f/2)\cos(D_f\delta-A_f/2).
$$
被比较的两项之差为
$$
-2\sin(D_e\alpha+A_e/2)\sin(D_e\delta-A_e/2).
$$
将 $\delta$ 反号，指数逐边按幂展开，未归一化的差变成
$$
2\sum_{n\in\mathbb N^E}\prod_f\frac{(2J_f)^{n_f}}{n_f!}
\left[\int\sin(D_e\alpha+A_e/2)\prod_f\cos(D_f\alpha+A_f/2)^{n_f}d\alpha\right]^2.
$$
各项非负，绝对收敛由指数展开保证，除以 $Z_J(0) Z_J(A)$ 即得 (1)。这是 Ginibre 双角展开在任意边相位下的直接应用，可与[经典 XY 不等式的双副本推导](https://arxiv.org/pdf/1611.06019#page=8)对照。

对任意实边向量 $A$，写
$$
\mathcal E_J(A)=-\left.\frac{d^2}{dt^2}\right|_{0}\log Z_J(tA).
$$
(1) 表明对任意 $J'\le J$ 逐边成立的两组非负耦合，$\log Z_J(0)-\log Z_J(tA)$ 不小于 $\log Z_{J'}(0)-\log Z_{J'}(tA)$。在 $t=0$ 相等，故
$$
0\le \mathcal E_{J'}(A)\le\mathcal E_J(A).
\tag{2}
$$
左端来自再取零耦合比较。全图上任意多条边同时改变也成立。

## 标签相位与重定向

各标签 $a$ 到内部点的耦合组成向量 $h^a\ge0$。标签间不直接相连。各标签转角为 $t\lambda_a$，内部键无偏移。记 $h=\sum_a h^a$，$K_h(i,j)=\langle Y_iY_j\rangle_h$，$m(h)=K_h h$。二次微分给出
$$
\begin{aligned}
\mathcal E_J(\lambda)
&=\sum_a\lambda_a^2 (h^a)^\mathsf T m(h)
 -\sum_{a,b}\lambda_a\lambda_b(h^a)^\mathsf T K_h h^b\\
&=\sum_{a<b}(\lambda_a-\lambda_b)^2 (h^a)^\mathsf T K_h h^b.\tag{3}
\end{aligned}
$$
因此整个标签上的 Laplace 矩阵按二次型单调。须注意三个量词。

* 恰有两个标签 $u,v$ 时，$T(u,v)=u^\mathsf T K_{u+v}v$ 随任一内部耦合、任一 $u_i$、任一 $v_j$ 增大而不减。若标签更多，先把**全部**标签分成两组，各组使用同一角速度，同一结论也适用于这两组的读数。
* 有第三标签 $w$ 时，$u^\mathsf T K_{u+v+w}v$ 本身反而随 $w$ 增大而不增，由[正场横向单调性](../response.md#正场与分离源)给出。固定总场 $h$，将其逐点拆成 $u+v=h$ 所得各割的比较，并不推出对任意 $f,g$ 查询的 $f^\mathsf T K_hg$ 比较。
* 逐点横向核对内部耦合的单调性也没有由 (2) 得到。例如两点仅有一条耦合 $J$，两点各受相同正场 $h_0$。从 $J=0$ 增至趋于正无穷，$K_h(1,1)$ 从 $I_1(h_0)/(h_0 I_0(h_0))$ 变到 $I_1(2h_0)/(2h_0 I_0(2h_0))$，后者严格较小。此处用单点的 Ward 恒等式及 $I_0$ 的 Bessel 乘积，$I_1(s)/(s I_0(s))$ 是 $s>0$ 的严格减函数。

加入第三标签 $w$，设 $h=u+v$，写 $p=u^\mathsf T K_{h+w}w$ 和 $q=v^\mathsf T K_{h+w}w$。比较加入前后标签角速度 $(1,0,\lambda)$ 的二次型，由 (2) 得
$$
0\le u^\mathsf T (K_h-K_{h+w})v
\le (1-\lambda)^2p+\lambda^2q.
$$
选最优 $\lambda=p/(p+q)$，零分母时右端按零解释，得到
$$
\boxed{0\le u^\mathsf T (K_h-K_{h+w})v
\le \frac{pq}{p+q}
\le \frac{w^\mathsf T m(h)}4.}\tag{4}
$$
末步用 $p+q=w^\mathsf T K_{h+w}h\le w^\mathsf T K_h h$。若 $w$ 在多个位置有质量，可以拆成多个标签，分别优化附加角速度，得到相应的二次型极小值，取相同角速度即恢复 (4)。

## 在分离面上的用途

若某个 $w\ge0$ 能使 $u^\mathsf T K_{h+w} v\le(1-\epsilon)T(u,v)$，则 (4) 立刻给出 $T(u,v)\le w^\mathsf T m(h)/(4\epsilon)$，进而可用[相对角压强比较](angle.md)。在 $m\le M$ 的贴片上，每片只要用总质量 $O(1/\sqrt q)$ 的场达到固定比例衰减，便可在 $M=O(\sqrt q)$ 时得到每片常数级的压强代价。这个固定比例衰减仍待证明，不能用无限强的边界钉扎来替换有限成本的 $w$。
