# 弱观测的边缘化与长枝检验

沿用[弱观测](../observation.md)的记号。取有限铁磁 XY 图，$r_i=X_i^2-1/2=\cos(2\theta_i)/2$，$u_i=r_i+1/2$，$p_i=\sqrt{u_i(1-u_i)}$，$t_i=X_iY_i=\sin(2\theta_i)/2$。令 $I$ 是实际观测的格点集，$w$ 支撑在 $I$ 且 $\|w\|_2=1$，$Q=\sum w_i r_i$，$\chi=\operatorname{Var}Q$。把有噪声的观测重写成 $Y^{\rm obs}=\sqrt{t}\,r_I+Z$，其中 $Z$ 为独立标准高斯向量。

## 只条件于实际观测

写

$$
V_i=\mathbb E\left[t_i\sum_{j\in I}w_jt_j\mid r\right],\qquad
\widetilde V_i=\mathbb E[V_i\mid r_I],\quad i\in I.
$$

条件于全部振幅后两种符号系独立，所以 $V_i$ 也等于[全格点条件向量](../observation.md) $\sum_j w_j A_{ij}(r)A_{ij}(-r)$。全局旋转分部积分给

$$
\mathbb E[Q g(r_I)]=\mathbb E[\widetilde V\cdot\nabla g(r_I)].
$$

对任意有界 $h$ 取 $g(r_I)=\mathbb E_Z h(\sqrt t\, r_I+Z)$，由高斯分部积分和一次正交投影，

$$
\|\nabla g(r_I)\|^2\le t\operatorname{Var}_Z h(\sqrt t\,r_I+Z).
$$

取 $h(Y^{\rm obs})=\mathbb E[Q\mid Y^{\rm obs}]$，记 $b=\operatorname{Var} h(Y^{\rm obs})$，故

$$
b^2\le t\mathbb E\|\widetilde V\|^2
\left(b-\operatorname{Var}\big(\mathbb E[h(Y^{\rm obs})\mid r_I]\big)\right)
\le t\mathbb E\|\widetilde V\|^2(b-b^2/\chi).
$$

第二步用 $\mathbb E[Qh(Y^{\rm obs})]=b$ 及 Cauchy–Schwarz。因而对 $\chi>0$ 有

$$
\boxed{\quad
\frac b\chi\le \frac{t\mathbb E\|\widetilde V\|^2}
{\chi+t\mathbb E\|\widetilde V\|^2}.
\quad}\tag{1}
$$

在 $w\ge0$ 时，$\widetilde V_i$ 还是坐标 $r_I$ 的非负函数。其来源是全格点函数的条件平均，直接对 $r_I$ 假定两种符号系条件独立通常并不正确。

## 固定耦合的长枝树

下面给出 $\mathbb E\|V\|^2$ 相对 $\chi^2$ 可指数发散，$\mathbb E\|\widetilde V\|^2$ 相对 $\chi^2$ 却一致有界的例子。

从一个根 $o$ 伸出 $m$ 条长度均为 $L$ 的互不相交的枝，除根外没有公共点。各边耦合为同一固定 $J>0$。$I$ 只取 $m$ 个叶，$w_i=m^{-1/2}$。置 $s=I_2(J)/I_0(J)\in(0,1)$，其中 $I_n$ 是第一类修正 Bessel 函数。根角均匀，边角差独立且有密度 $e^{J\cos \phi}/I_0(J)$，相对圆周 Haar 概率计。于是

$$
\chi=\tfrac18(1+(m-1)s^{2L}).\tag{2}
$$

给定全部 $u$，两种 Ising 符号在树上的边乘积分别独立。定义

$$
c(a,b)=\tanh(J\sqrt{ab})\tanh(J\sqrt{(1-a)(1-b)}),\quad
F_i=p_i\prod_{vw\in[o,i]} c(u_v,u_w).
$$

这里乘积沿根到叶的唯一路径。于是

$$
V_i=m^{-1/2}\left(p_i^2+F_i\sum_{j\ne i}F_j\right).\tag{3}
$$

给定根振幅 $u_o$，各枝振幅独立且同分布，因为圆周转移核在两个坐标符号反射下不变。若一条边的父振幅为 $a$、子振幅为 $b$，写 $p(a)=\sqrt{a(1-a)}$。由 $\mathbb E[t_{\rm child}\mid\theta_{\rm parent}]=s t_{\rm parent}$，或直接按两种符号求和，有

$$
\mathbb E[p(b)c(a,b)\mid a]=s p(a).
$$

而且存在 $\delta=\delta(J)>0$，对所有 $a$ 都有

$$
\mathbb E[p(b)^2c(a,b)^2\mid a]\ge(1+\delta)s^2 p(a)^2.
$$

确实，$p(b)c(a,b)/p(a)$ 有连续延拓到闭正方形，这是把两个 $\tanh u$ 都除以相应自变量即可看出的。每个固定 $a$ 下，此比值在 $b=0,1$ 为零而在内部严格正。$b$ 给定 $a$ 的密度相对反正弦分布连续且一致严格正，故条件方差连续且有严格正的最小值。由沿枝迭代，

$$
\mathbb E[F_i\mid u_o]=s^L p_o,\qquad
\mathbb E[F_i^2\mid u_o]\ge(1+\delta)^L s^{2L} p_o^2.
$$

用 (3) 舍弃 $p_i^2$，再用枝独立和 Jensen 不等式，得到

$$
\mathbb E\|V\|^2\ge
(m-1)^2(1+\delta)^L s^{4L}\mathbb E p_o^4.\tag{4}
$$

例如取 $m=\lceil s^{-3L}\rceil$，则 $\chi\to\infty$ 且该二矩与 $\chi^2$ 之比指数发散。此时每个 $\mathbb E V_i=\chi/\sqrt m$，均值向量的平方范数正好是 $\chi^2$。只控制均值并不足够。

## 积掉枝的内部

给定根角和叶振幅，叶上的符号对独立。长度 $L$ 的角转移核相对 Haar 的密度为

$$
1+2\sum_{n\ge1} \left(\frac{I_n(J)}{I_0(J)}\right)^L\cos(n\phi).
$$

任意 $L\ge1$ 时该密度都至少为 $e^{-J}/I_0(J)$，因为一次核有此下界，后续做概率卷积。给定叶振幅 $u_i$，四个候选叶角以此核加权，条件均值 $\mathbb E[t_i\mid\theta_o,u_i]$ 的分子只保留 $\sin(2k\theta_i)\sin(2k\theta_o)$ 项，所有奇次和余弦项都因符号平均消失。正 Fourier 系数沿偶序列递减，由对 $e^{J\cos\phi}\sin(n\phi)$ 积分分部得到 $I_{n-1}-I_{n+1}=2nI_n/J>0$。再由 Fourier 级数绝对收敛，

$$
\left|\mathbb E[t_i\mid\theta_o,u_i]\right|
\le C_J\sum_{k\ge1} (I_{2k}/I_0)^L\le C'_J s^L.
$$

所以对 $i\ne j$，先保留根角作条件独立，再积分掉根角，有

$$
|\mathbb E[t_i t_j\mid r_I]|\le (C'_J)^2s^{2L}.
$$

结合 $t_i^2=p_i^2\le1/4$，逐点得到 $|\widetilde V_i|\le C''_J \chi/\sqrt m$。因而 $\mathbb E\|\widetilde V\|^2\le (C''_J)^2\chi^2$，代入 (1) 证明弱观测结论对该树族一致成立。

这个树例的根度数随规模增长。它否定对一般有限图直接使用全振幅静态二矩的充分条件，不能据此排除有界度图或三维临界态上的相应估计。式 (1) 与长枝论证显示，选择实际观测集合以及先积掉哪些隐藏变量会影响可证明的估计。
