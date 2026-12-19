# 纯虚偏移的单圈判据

在有限无自环铁磁 $XY$ 图上取任意定向约定、边耦合 $J_e\ge0$、实边向量 $A$。允许平行边。若有外场，将其视为加到同一个幽灵点的边。记 $Z_J(-\mathrm i s A)$ 为[带纯虚角偏移的配分](potential.md#纯虚偏移的单调性)，$s\in\mathbb R$。令 $I_A=\sum_e A_e I_e$，其中 $I_e$ 是普通零场 Fourier 展开中有向边净流。

## 单圈与全体

按内积幂次展开，在每个度 $2k$ 的点上每个无向配对权为 $1/(2^k k!)$，每圈再乘 $2$。把整个正权和按 $Z_J(0)$ 归一化，所得圈族记为 $\mathcal L$，允许重复。给圈 $\ell$ 任取方向，沿之取 $A$ 的代数和 $w_\ell(A)$。置

$$
 B_A(s)=\mathbb E\sum_{\ell\in\mathcal L}
       (\cosh(s w_\ell(A))-1),\qquad
 S_A=\sum_{\ell\in\mathcal L}w_\ell(A)^2.
$$

有

$$
\boxed{\quad
1+B_A(s)\le \mathbb E e^{s I_A}\le \exp B_A(s),\qquad
\operatorname{Var}I_A=\mathbb E S_A.\quad} \tag{1}
$$

这些结论使用单份配分函数。边的二维旋转矩阵沿圈有序相乘，逆行取转置，所得迹为 $2\cosh(s w_\ell(A))$。于是矩母函数等于 $\mathbb E\prod_\ell\cosh(s w_\ell(A))$，给出左界和二阶等式。这里每条圈用完整的代数和，不能把多次环绕的同一圈算成多个独立方向。

**标记删除。** 对基于圈几何的任意非负函数 $f$，标记一条圈并选任一起点、走向时，有积分恒等式

$$
 \mathbb E_J\sum_{\ell\in\mathcal L}
    f(\ell) H(\mathcal L\setminus\{\ell\})
 =\int f(\ell)\mathbb E_{J^p}H(\mathcal L)\,d\omega_J(\ell,p),\qquad
 J^p_{xy}=p_x p_y J_{xy},\quad 0\le p_x\le1 . \tag{2}
$$

这里 $H$ 是非负的余圈函数。右端先按有向闭游走 $\ell=(x_0,\ldots,x_n=x_0)$ 求和，平行边保留标签。$k_x$ 为 $x_0,\ldots,x_{n-1}$ 中 $x$ 的出现次数。具体测度为

$$
 d\omega_J(\ell,p)=
 \frac1n \left(\prod_{j=1}^n\frac{J_{x_{j-1}x_j}}2\right)
 \frac{Z_{J^p}(0)}{Z_J(0)}\prod_x d\lambda_{k_x}(p_x^2),
$$

其中 $\lambda_0=\delta_1$，$d\lambda_k(u)=(1-u)^{k-1}du/(k-1)!$ 在 $[0,1]$ 上。证明与[开路删除](screen.md#任意源的不等式)相同。按圈序挑选带标号边副本抵消阶乘。给定圈在 $x$ 消去 $k_x$ 对，余图还有 $m_x$ 对时，权重比为 $2^{-k_x}m_x!/(m_x+k_x)!$，因而可用上述积分。圈的 $2n$ 种带标号起点与方向同每圈的 $2$ 相消后留下 $1/n$。即使有向游走的无标号序列有更小周期，这个带标号计数仍然有效。有限图中每圈长度至少为二，整族长度为所有边的幂次之和，故以下各式在 $s$ 紧集上可逐项微分及积分。

记 $M_J(s)=Z_J(-\mathrm i sA)/Z_J(0)$。对乘积微分，再按 (2) 删除标记圈，得到

$$
 \frac{d}{ds}\log M_J(s)=
 \int w_\ell(A)\sinh(s w_\ell(A))
       \frac{M_{J^p}(s)}{M_J(s)}\,d\omega_J(\ell,p).\tag{3}
$$

对 $s\ge0$ 被积量非负，由[纯虚偏移的单调性](potential.md#纯虚偏移的单调性)，配分比至多为一。再用 (2) 在零偏移时的读数，右侧至多 $B_A'(s)$。积分并利用对称性即得 (1)。

## 与另一个标记的负比较

固定任意 $k$ 条互异圈组成有序组 $L$，这里互异按边副本区分，记 $\sum_L$ 为对样本中全部这样有序组求和。对非负 $f(L)$，重复 (2)，或一次消去所有标记圈，得

$$
 \mathbb E\sum_L f(L)\sum_{\ell\notin L} w_\ell(A)^2
 \le \mathbb E\sum_L f(L)\cdot\mathbb E S_A .\tag{4}
$$

使用的仅是 $\operatorname{Var}_{J^p} I_A\le\operatorname{Var}_J I_A$，即 (3) 所用单调性的二阶项。取 $k=1,f(\ell)=w_\ell(A)^2$ 即得

$$
 \operatorname{Var} S_A\le \mathbb E\sum_{\ell} w_\ell(A)^4.
$$

这并非任意两种圈事件的负相关。对任意 $a>0$，令 $N_a=\#\{\ell:|w_\ell(A)|\ge a\}$。在 (4) 取 $f$ 为组中全部圈达到门槛的指标，逐次归纳危险圈的降阶乘，得

$$
 \mathbb E\binom{N_a}k\le
 \frac1{k!}(\operatorname{Var} I_A/a^2)^k.
$$

## 立方环面

在边长 $n$ 的立方环面取 $A$ 为一个时间接缝的有向边指示，$W_n=I_A$，$w_\ell=w_\ell(A)\in\mathbb Z$ 为单圈绕数。定义

$$
 b(m)=\sup_{n\ge4\ \mathrm{even}}\mathbb E\#\{\ell: |w_\ell|=m\},\qquad m\ge1 .
$$

由 (1) 与[绕数判据](../continuity/winding.md#定义与判据)，有等价性

$$
 \sup_R\mathcal T_R<\infty
 \quad\Longleftrightarrow\quad
 \bigl[ b(m)<\infty\ (m\ge1)\ \text{且} \limsup_{m\to\infty} b(m)^{1/m}=0 \bigr].\tag{5}
$$

事实上若每个固定 $s>0$ 时矩母函数一致有界，则 $b(m)\le C_s/(\cosh(sm)-1)$。反向按 $m$ 求和控制所有 $B_A(s)$ 即可。式 (4) 表明一旦二次矩有界，非零绕数圈的总数就有一致的 Poisson 型尾。真正额外所需的是一条圈多重绕行的超指数尾。此性质在三维临界点尚未证明。
