# 仅翻转跨端开迹的有限尺度熵

沿用[两端射线](ray.md)，在两份同向固定角流中取总定向 $A$、相对定向 $D'$ 和无向配对 $\pi$。令 $N$ 是 $A$ 从一端到另一端的开迹数，$I_A$ 为全部跨端开迹按方向求和。$T$ 是单份对齐扭转曲率。本页给出有限图的精确熵估计。误差只按真实跨端轨道计费，不按边界层中出现的所有箭头计费。

## 取向与其余数据的分离

将未变换律记为 $P$。令 $\mathcal G$ 包含 $m,D',\pi$ 及全部非跨端轨道的 $A$ 方向。给定 $\mathcal G$ 后，剩余 $N$ 个取向为独立公平正负号。比较两个新概率律。

* $Q_t$ 把两份原流都用同一实化学势 $t$ 倾斜，即密度为 $e^{tI_A}/\mathbb E_P e^{tI_A}$。
* $R_t$ 保留 $\mathcal G$，在每条跨端开迹独立选取概率为 $e^{\pm t}/(2\cosh t)$ 的方向。这可以通过按需反转整条线的 $A$ 方向实现，另一套方向不动。

令 $a=\log\cosh t$，$\Psi(s)=\log\mathbb E_P e^{sN}$。条件取向律相同，故
$$
\frac{dR_t}{dP}=e^{tI_A-aN},\qquad
\frac{dQ_t}{dR_t}=e^{aN-\Psi(a)}.
$$

由[角度零点表示](../../lee/phase/angle.md)及 $\mathbb E_P c^N=(Z(\arccos c)/Z(0))^2$，$N$ 的分布是独立 Bernoulli 和的极限，每项成功概率至多 $1/2$，总均值趋于 $2T$。此处仅使用分布恒等式，不把实际开迹当作独立的随机几何对象。有限图上 $N$ 受总边重数控制，有所有指数矩。角配分截断在复紧集上一致收敛，故固定 $s\ge0$ 处母函数及导数也收敛。于是
$$
\mathbb E_P N=2T,\qquad
T\le\operatorname{Var}_P N\le 2T,\qquad
0\le \Psi''(s)\le 2T e^s\quad(s\ge0).
$$

## 熵界与局域改接

用自然对数，有
$$
\begin{aligned}
D(R_t\Vert P)&=2T(t\tanh t-a),\\
D(R_t\Vert Q_t)&=\Psi(a)-2Ta\le2T(e^a-1-a),\\
D(Q_t\Vert R_t)&=a\Psi'(a)-\Psi(a)\le 2T((a-1)e^a+1).
\end{aligned}                                                        \tag{1}
$$
两条上界分别来自 $\int_0^a(a-s)\Psi''(s)ds$ 和 $\int_0^a s\Psi''(s)ds$。前两式在 $t$ 小时分别为 $O(Tt^2)$ 和 $O(Tt^4)$。与[无限轨道的翻转](../../continuity/current.md)不同，有限图的 $R_t$ 已有明确的局部 Gibbs 核误差。它比较的是两份正边界，不声称一份自由流与一份正边界流的外腿可无代价混合。

具体取互不相交且不接触标签的有限顶点集 $U_1,\ldots,U_k$。每个 $U_j$ 的隐藏资料包括其内部边和所有该集内的配对，所有接口边的编号和方向留在外部资料 $E$ 中。令 $K_j$ 为给定接口按流的原始阶乘权重和内点守恒填充内部、再均匀配对的核。$Q_t$ 条件于 $E$ 后为各 $K_j$ 之积，因为 $I_A$ 完全由标签处的数据确定。对任意只用 $E$ 且含所需接口的数据 $E_j$，由相对熵链式法则、给定外部后相对于乘积参考的超可加性及条件 Jensen，
$$
\sum_j\mathbb E_{R_t}D\big(R_t(\mathrm{内}_{U_j}\mid E_j)\Vert K_j\big)
\le 2T(e^a-1-a).                                                     \tag{2}
$$
也可隐藏所有 $A$ 配对，只保留方向和重数，此时 $Q_t$ 给定后是逐点独立的均匀配对。相同的熵上界控制所有配对的条件联合律相对于此乘积律的偏离。

## 大曲率将迫使什么

若有一列几何使 $T\to\infty$，取 $t=z/\sqrt{2T}$，$z$ 在固定有界集内。由 Pinsker 不等式和 (1)，

$$
\|R_t-Q_t\|_{\rm TV}=O_z(T^{-1/2}).
\tag{3}
$$

特别 $Q_t$ 在 $\mathcal G$ 上的分布与 $P$ 相差 $O_z(T^{-1/2})$，两图可以比较任何依赖整个无向开迹系统的有界读数，而不要求局部化。式 (2) 的全部误差之和为 $O_z(T^{-1})$。另一方面 $I_A/\sqrt{2T}$ 在 $P$ 下收敛到标准高斯，在 $R_t$ 和 $Q_t$ 下收敛到均值 $z$、方差一的高斯。第一项由 $N/(2T)\to1$ 于 $L^2$ 及条件公平符号和的特征函数给出，第二项对偏置符号同理，最后用 (3)。还可以保留一列任意有界的 $\mathcal G$ 测试，因条件特征函数在 $P$ 下依概率趋于相应常数且一致有界。

如果给出一个不依赖曲率和图大小的统计量，在倾斜前后仅从 $\mathcal G$ 就能以固定正优势判别，即能排除大曲率。这里未构造三维临界模型的这种判别。直接用边界净流测试不行，它需要未被 $\mathcal G$ 保留的方向。

## 任意耦合方向的响应预算

若 $S_b=\sum_e b_e m_e$，各耦合按 $J_e\mapsto J_e e^{r b_e}$ 改变，则轨道表示的分数为 $S_b-\mathbb E S_b$。由 (1) 前的方差界，
$$
\left(2\sum_e b_e J_e\partial_{J_e}T\right)^2
=\operatorname{Cov}_P(N,S_b)^2
\le 2T\operatorname{Var}_P S_b.                                     \tag{4}
$$
右侧还可写为
$$
\operatorname{Var}_P S_b=2\sum_e b_e^2 J_e\langle\cos\nabla_e\theta\rangle+
2\operatorname{Var}\left(\sum_e b_eJ_e\cos\nabla_e\theta\right),
$$
其中末项是单份原自旋律。这个预算利用 $N$ 的方差为 $O(T)$，若只用净流平方，方差通常为 $O(T^2)$。
