# 从不可和到任意弱的易轴有序

研究推导，待复核。考虑三维最近邻单位球面铁磁。固定一根轴，写 $s_i=(X_i,V_i)$，$X_i$ 为标量。每条边计一次，取指数

$$
 J\sum_{ij} X_i X_j + K\sum_{ij}V_i\cdot V_j + u\sum_i X_i^2 .
$$

以 $m_X(J,K,u)$ 表示平移不变 Gibbs 态的 $X$ 均值的最大值。原问题取 $J=K=\beta,u=0$。先陈述不需附加假设的情形。

**定理。** 若 $N=2,3$ 且 $\beta\in\mathcal D_N$，则

$$
 \boxed{\qquad
 m_X(\beta,\beta,t)\ge c t,\qquad
 m_X(\beta+t,\beta,0)\ge c t
           \qquad(0<t\le1).
 \qquad}                                                        \tag{1}
$$

常数在 $\beta$ 的正紧区间上一致。特别在 $\beta_*$ 本身，任意弱的单点易轴项或单轴增键已经足够。两种方向分别改变一个参数。不能将 $K$ 的同步增加包括在结论里。

一般 $N\ge2$ 只要下面的横向格条件成立，证明逐字适用。记 $a_i=|X_i|$，$r_i=\sqrt{1-a_i^2}$，$n_i\in S^{N-2}$。要求所有用到的偶环面上

$$
 B(a)=\int\exp\Big(K\sum_{ij}r_i r_j n_i\cdot n_j\Big)\prod_i d\sigma(n_i)
                      \quad\text{关于 }a\text{ 对数超模}.           \tag{2}
$$

当 $N=2,3$ 时，横向是 Ising 或圆周，增边的点积非负及两键协方差非负给出关于 $r$ 的混合对数偏导非负，同时逐点反向换元仍保留格条件。其余分量数的全图版条件见[半径格条件](../../../ising-to-o-n/work/continuity/permanent.md)，本文没有将该条件视为已证。

## 有限图和揭示不等式

在偶环面上记 $\mu$ 为振幅与第一轴符号的 FK 边图的联合律。给定 $a$，符号是耦合 $J a_i a_j$ 的零场 Ising，记其配分为 $A(a)$。振幅律 $\lambda$ 正比于

$$
             A(a)B(a)\prod_i e^{u a_i^2}\,d\rho(a_i),
$$

$\rho$ 为球面第一坐标绝对值的律，在 $(0,1)$ 密度正比于 $(1-a^2)^{(N-3)/2}$。给定振幅后，图律 $\phi_a$ 对开边集 $D$ 的权为 $2^{k(D)}\prod_{e\in D}v_e$，$v_{ij}=e^{2J a_i a_j}-1$，其中 $k(D)$ 包括孤点。记 $\omega_e=\mathbf1_{e\in D}$。以下默认 $J$ 在正紧区间，$K\ge0,|u|$ 有界，常数可依赖这些界和 $N$。

沿用 [Panagiotis–Veitch，第 5 节](https://arxiv.org/pdf/2605.31344#page=17)的先顶点后边揭示次序和随机数替换。这里不需要其定理 1.2 的关点条件 (1.1)。连续振幅的代价直接用 $a_i^2$ 的协方差，再以一次局部缩放处理边代价。若 $f$ 为取值在 $[0,1]$ 的递增函数，算法决定 $f$，且读取一条边前已经读过两端振幅，记各坐标被读的概率为 $\delta_i,\delta_e$。则

$$
 \operatorname{Var}_\mu(f)
 \le C\sum_i\delta_i\operatorname{Cov}_\mu(f,a_i^2)
       +\sum_e\delta_e\operatorname{Cov}_\mu(f,\omega_e).          \tag{3}
$$

**条件单调性。** 给定合法的部分记录，已读的边只连接已读点。其余振幅的条件密度除了单点因子与 $B$，正比于余边上的 Ising 配分，其中把已知开边相连的符号识别，已读闭边删除。已读边的其余权只含已知振幅。识别后的自环也按原边计入配分。Ising 部分关于剩余振幅对数超模，由 Griffiths 不等式对每一对不同坐标求混合对数偏导即得。与 (2) 合用有条件 FKG。增加一个已读振幅时，条件密度比随未读振幅增加。把已读边由闭变开时，识别两个符号后余边的符号二点均不减，故两份配分比也随未读振幅增加。这可用无限强正边的极限验证。给定所有振幅后，余边是普通 FK 图，随振幅和已读开边集随机增加。因此条件联合律正关联，随相同揭示集合上的已读值随机增加，包括空记录的正关联。对零概率的端点只需用连续版本或在满测的开区间内取值。

每个待读振幅，即使已知其余所有振幅和不触它的任意合法边记录，条件律相对 $\rho$ 的密度在 $[c,C]$。事实上它所影响的单点项及两份配分的指数变化都有统一上界。混合仍保留这个界。

**连续坐标。** 任何 $Z\in[0,1]$ 的律相对 $\rho$ 的密度在 $[c,C]$ 时，对有界递增的 $G$ 及任意 $[0,1]$ 值递增的 $P$，

$$
         \operatorname{Cov}(G(Z),P(Z))
                \le C'\operatorname{Cov}(G(Z),Z^2).                \tag{4}
$$

只要对 $G=\mathbf1_{Z>s}$ 验证。两边去掉 $\Pr(Z>s)\Pr(Z\le s)$，左边至多一，右边的平方条件均值差有一致正下界。$s\le1/2$ 时用上段中 $Z\ge3/4$ 的概率，$s\ge1/2$ 时用下段中 $Z\le1/4$ 的概率。再按 Stieltjes 测度积分。

**随机数替换。** 用独立均匀数 $U_1,\ldots,U_n$ 按条件分位数运行决策树，$n$ 为全部坐标数，停止时刻 $\tau$ 后按任一合法的确定规则续到全部读完。记实际次序为 $x_1,\ldots,x_n$。用独立的第二列均匀数 $W$。第 $k$ 份样本沿同一个实际次序依次按它自己已经取到的坐标作条件分位数抽样，只在 $k<j\le\tau$ 时使用 $U_j$，其余用 $W_j$。第零份的 $f$ 等于原样本的 $f$，第 $n$ 份独立于原样本且有律 $\mu$。

固定 $U_1,\ldots,U_{k-1}$，在 $k\le\tau$ 上比较第 $k-1,k$ 份。它们共同的前缀 $P_0$ 按 $\mu$ 在固定的前 $k-1$ 个位置取样。第 $k$ 个坐标给定 $P_0$ 后由两枚独立均匀数生成，记为 $Z,Z'$。以后各步使用同一枚均匀数。由于实际次序和下一步选择哪列均在该步之前确定，给定两份过去，每一份的下一步仍用新的均匀数。对任一测试在 $\mu$ 下给定当前已读值的条件期望逐步使用鞅性，可知给定至第 $k$ 步后，每一份最终的 $f$ 均值分别为 $G(Z),G(Z')$，其中 $G(z)=\mu[f\mid P_0,x_k=z]$，这里 $x_k=z$ 表示该位置读数为 $z$。以后两份始终保持第 $k$ 步的大小次序，由条件单调性可知。因此两份 $f$ 之差的绝对值取条件平均后恰为 $|G(Z)-G(Z')|$。

再对这两个坐标值平均并除以二，边坐标得到 $\operatorname{Cov}_\mu(f,\omega_e\mid P_0)$，连续坐标得到 $2\operatorname{Cov}(G(Z),F(Z)\mid P_0)$，其中 $F$ 是所用的条件分布函数。后者由 (4) 至多为 $C\operatorname{Cov}_\mu(f,a_i^2\mid P_0)$。对前缀平均所得条件协方差不超过无条件协方差，因为两个条件均值都随前缀增加且前缀律正关联。最后由 $[0,1]$ 内两数的差平方不超过差的绝对值，对初末两份取半个差平方的期望，用逐步绝对差求和即得 (3)。

## 将一条边的协方差移到它的两端

对 $e=xy$，证明

$$
 0\le\operatorname{Cov}_\mu(f,\omega_e)
        \le C\big[\operatorname{Cov}_\mu(f,a_x^2)
                        +\operatorname{Cov}_\mu(f,a_y^2)\big].      \tag{5}
$$

先给出普通 FK 的局部比较。若 $f_1,f_2$ 都随开边集增加，则 $\operatorname{Cov}_{\phi_a}(f_1,f_2)$ 乘 FK 配分平方后是关于 $v$ 的非负系数多项式。确实把两份开边集 $D,D'$ 按交集与并集分组，使用两个读数之差的乘积除以二。在每一组内，分配只开一次的那些边到 $D$ 或 $D'$，权是 $2^{k(D)+k(D')}$。这个权关于分配给 $D$ 的子集对数超模，因为 $k$ 超模，对补集反向后仍然超模。两差都递增且由交换对称均值为零，故每组非负。这给出所称系数符号。

记 $a=a_x,b=a_y$，其余振幅为 $z$。若 $a$ 换为 $s\in[a/2,a]$，只有至多六条边的 $v$ 变化，各自比值在 $[c,1]$。上述多项式中每边至多二次，故对固定的两个边图递增读数，协方差与原值一致可比。以下 $C_e(a,b,z)=\phi_{a,b,z}(x\leftrightarrow y)$ 也是条件符号二点。为同时处理星上其它边，$C_l$ 表示边 $l$ 的两个端点间的同一读数。有

$$
 \partial_{z_i} C_e(s,b,z)\ge c\,\partial_{z_i} C_e(a,b,z)
                     \qquad (s\in[a/2,a]).                        \tag{6}
$$

这是因为对以 $i$ 为端点的各边 $ij$，微分所得为连接指标与 $\omega_{ij}$ 的协方差乘 $2J a_j/(1-e^{-2J z_i a_j})$，系数在这段上一致可比。

写 $g(a,b,z)=\phi_{a,b,z} f$，$p_e(a,b,z)=\phi_{a,b,z}\omega_e=(1-e^{-2Jab})(1+C_e)/2$。两者均递增。先固定 $z$，只将 $a$ 从一半升回原值。给 $f$ 中的显式振幅参数固定为原值，沿这段对边图均值求导，仅保留 $e$ 项，再用局部比较，得

$$
 g(a,b,z)-g(a/2,b,z)
          \ge c\operatorname{Cov}_{\phi_{a,b,z}}(f,\omega_e),      \tag{7}
$$

因为 $2J b/(1-e^{-2Jsb})\ge1/s$，显式振幅变化只会增加左侧。

再令 $\lambda_{a,b}$ 是给定两端后的其余振幅律，$w=d\lambda_{a/2,b}/d\lambda_{a,b}$。有 $c\le w\le C$。横向项由 (2) 对 $-\partial_{z_i}\log w$ 贡献非负。纵向项满足

$$
 \begin{aligned}
  -\partial_{z_i}\log w
   &\ge \int_{a/2}^{a}\partial_{z_i}\partial_s\log A(s,b,z)\,ds\\
   &\ge J b\int_{a/2}^{a}\partial_{z_i} C_e(s,b,z)\,ds
    \ge c\,\partial_{z_i} p_e(a,b,z).
 \end{aligned}                                                     \tag{8}
$$

中间用 $\partial_s\log A=J\sum_{j\sim x}a_j C_{xj}$，每项的偏导都非负，末步用 (6)。因此 $C(1-w)-p_e(a,b,\cdot)$ 递增。给定两端的 FKG 给出

$$
 \operatorname{Cov}_{\lambda_{a,b}}(g,p_e)
 \le C\operatorname{Cov}_{\lambda_{a,b}}(g,1-w)
 = C\big[\lambda_{a,b} g(a,b,\cdot)-\lambda_{a/2,b} g(a,b,\cdot)\big].
$$

与 (7) 的条件平均合用，写 $G(a,b)=\mu[f\mid a,b]$，由两份其余振幅律的随机序与 $g$ 的单调性，得到

$$
      \operatorname{Cov}_\mu(f,\omega_e\mid a,b)
                         \le C[G(a,b)-G(a/2,b)].                   \tag{9}
$$

对 $b$ 固定，$a$ 的条件分布与 $\rho$ 一致可比。因而

$$
    \Pr(s<a\le 2s\mid b)\le C\Pr(a\le s\mid b)\Pr(a>s\mid b)
                                      \qquad(0<s<1).
$$

$s\le1/4$ 时用零点附近密度有界且离零，其余用 $\Pr(a\le s\mid b)$ 的正下界。与 (4) 相同地按 $G(\cdot,b)$ 的增量积分，(9) 的均值至多为 $C\operatorname{Cov}_\mu(f,a_x^2)$。余项是 $G(a,b)$ 与 $\mu[\omega_e\mid a,b]$ 的协方差。先给定 $b$ 用 (4)，再对两份条件均值用 (4)，即由 (5) 的右侧控制。两处丢掉的条件均值协方差均非负。这就证明了 (5)。

## 两个参数的导数

令 $q=\mu f$，$f$ 不随参数变化。由指数族的微分，

$$
        \partial_u q=\sum_i \operatorname{Cov}_\mu(f,a_i^2),
        \qquad c\partial_u q\le \partial_J q\le C\partial_u q .    \tag{10}
$$

说明两个比较。$\partial_J q$ 是条件 FK 图的导数平均加上

$$
                    \sum_{e=xy}\operatorname{Cov}_\lambda
                                     (g,a_x a_y C_e).
$$

两者均非负。前者每边是 $\operatorname{Cov}_{\phi_a}(f,\omega_e)$ 乘 $2a_xa_y/(1-e^{-2J a_xa_y})$ 再平均，系数有统一上界，可用 (5) 控制。后者的上界也沿用 (8)–(9)，把 (8) 末项中的 $p_e$ 换成 $ab C_e$ 仍然成立，其余只用有界与递增。

下界只看后一项。给定 $a_x=a$，$C_e\ge\tanh(Jab)\ge c ab$，故 $abC_e-c' a^2 b^2$ 在 $a$ 上递增。更直接地，对 $a'>a$，保持其余振幅不变时

$$
 a'b C_e(a',b,z)-abC_e(a,b,z)\ge c(a'-a)a'b^2.
$$

这由把差拆为 $(a'-a)b C_e(a',b,z)$ 和 $ab(C_e(a',b,z)-C_e(a,b,z))$ 得到。其余振幅的条件律随 $a$ 随机增加，$\mathbb E[b^2\mid a]\ge c$，故 $\lambda[a_xa_y C_e\mid a_x=a]-c''a^2$ 递增。再由给定 $a_x$ 的 FKG 及条件均值的协方差得 $\operatorname{Cov}_\lambda(g,a_xa_y C_e)\ge c''\operatorname{Cov}_\mu(f,a_x^2)$。逐点选一条邻边即可。

## 由微分不等式得到有序

记 $\theta_n$ 为原点在开边图中连接到 $Q_n$ 内表面的概率，$\theta_0=1$，$S_n=\sum_{k=0}^n\theta_k$，先取 $4n<L$。对 $k=1,\ldots,n$ 分别用从 $\partial Q_k$ 向两侧探索 $Q_n$ 内所有触面簇的算法，每次查边前查两端。它们都决定该事件。某点被读要求它自身或某个邻点在 $Q_n$ 中连到所选面。故对 $k$ 求和后每个点或边的揭示概率总和至多为 $C S_{n-1}$，由三角不等式、平移不变性及 $\theta_k$ 单调即可。给定振幅时原点的六条边全闭的概率一致离零。由 (3)、(5)、(10) 得到

$$
       \partial_t\theta_n(t)\ge c\,n\theta_n(t)/S_{n-1}(t),         \tag{11}
$$

这里 $t$ 沿 (1) 两条路径中的任意一条，$0\le t\le1$。

固定 $0<v\le1$，$w=v/2$。沿共同偶体积子列，使 $0,w,v$ 的全部固定半径概率收敛，仍用原记号表示极限。先积 (11) 再取极限，

$$
   \theta_n(0)\le \exp(-c w n/S_{n-1}(w)),\qquad
   \sum_{j=1}^n \frac{\theta_j(v)-\theta_j(w)}j
                      \ge c(v-w)\log S_n(w).
$$

第二式用 $\theta_j(t)/S_{j-1}(t)\ge\log(S_j(t)/S_{j-1}(t))$ 再对 $j$ 求和。若 $\limsup_n\log S_n(w)/\log n<1$，第一式给出伸缩指数上界。零参数的单轴二点 $\langle X_0 X_y\rangle=\mu[a_0a_y\mathbf1_{0\leftrightarrow y}]$ 由 $\theta_{|y|_\infty}(0)$ 控制，点积核是其 $N$ 倍。这样周期极限二点可和，违反[端点定理所用的可和判据](../../input/README.md#哪些温度必须分清)。故这个上极限是一。第二式除以 $\log n$，利用左边的调和平均得到 $\lim_n\theta_n(v)\ge c v/2$。

最后在有限环面给各开簇独立公平符号。加齐次场 $hX$ 的每点增压等于

$$
 \frac1{L^3}\log\mu\prod_{D\text{ 为开簇}}\cosh\Big(h\sum_{i\in D}a_i\Big)
           \ge h\,\mu[a_0\mathbf1_{0\leftrightarrow\partial Q_n}]
                        -\frac{\log 2}{n}
           \ge c h\,\theta_n(v)-\frac{\log 2}{n}.
$$

先用 Jensen，只保留至少有 $n$ 个点的簇，再用正关联和 $\mu a_0\ge c$。先沿子列取体极限，再送 $n\to\infty$。对 $h>0$ 用压强割线下界有限正场磁化，再送 $h\downarrow0$ 取平移不变 Gibbs 聚点，便有 (1)。

上述论证消去了关点比较及单轴升温中的振幅损失。各向同性增键时，$\partial_K\log B$ 在振幅上递减，附加协方差可抵消 (10) 中的增益。这里没有给出足以排除该抵消的估计。
