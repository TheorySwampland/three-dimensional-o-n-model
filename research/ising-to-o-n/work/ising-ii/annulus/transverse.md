# 有共同横向的任意外场比较

## 单点和整图

有限铁磁 $O(N)$ 图上取 $N\ge2$，自旋为单位球面点，边强 $J_{ij}\ge0$ 对称且无自环。各点外场可任意，假设都在某个公共超平面内。令 $Y_i$ 为该超平面单位法向上的分量，$K_{ij}=\langle Y_iY_j\rangle$。则 $K$ 逐项非负，且
$$
\begin{aligned}
K_{ij}&\le\frac1N\sum_l J_{il}K_{lj}\qquad(i\ne j),\\
K_{ii}&\le\frac1N+\frac{N-1}{N(N+2)}\sum_l J_{il}K_{li}.\tag{1}
\end{aligned}
$$
特别地，若 $\|J\|_{2\to2}<N$，
$$
0\le K\le(NI-J)^{-1}\qquad\text{逐项}.\tag{2}
$$
在 $XY$ 中这允许任意有符号纵场，不限制单条边强。与[任意方向场中的比较](correlation.md)相比，共同横向使线性迭代的系数恰为 $1/N$。

### 单点公式

记单自旋在总场向量 $H$ 下的配分为 $Z_N(|H|)$，$r=|H|$，取
$$
a_N(r)=\frac{Z_N'(r)}{r Z_N(r)},\qquad
Z_N(r)=\sum_{k\ge0}\frac{(r^2/2)^k}{k! N(N+2)\cdots(N+2k-2)}.
$$
空乘积为一，零点用连续延拓。级数由球面偶矩得到。故 $a_N=Z_{N+2}/(N Z_N)$，也是用 $Z_N$ 级数项作权重的 $1/(N+2k)$ 的平均，随 $r$ 递减，至多 $1/N$。以 $y$ 为 $H$ 的法向分量，固定其余分量。则条件纵轴以外的这一分量均值 $F(y)=a_N(r)y$ 是奇函数，且
$$
0\le F'(y)=\operatorname{Var}(Y)\le1/N .
$$
另外两次求导给出
$$
\langle Y^2\rangle=a_N(r)+a_N(r)a_{N+2}(r)y^2 .
$$
对全部 $N$ 个方向求和得 $N a_N+a_Na_{N+2}r^2=1$。从而
$$
\langle Y^2\rangle\le\frac1N+
\frac{N-1}{N(N+2)} yF(y).\tag{3}
$$

### 符号的正关联

固定所有自旋在超平面内的投影，各 $Y_i$ 的模长随之确定，符号构成零场铁磁 Ising，故 $K_{ij}\ge0$。现在只固定除 $i$ 以外各点的这些投影。先积分掉 $i$，其余点符号仍满足 FKG 格条件。确实，在原来其余点之间的符号 Ising 权重上，多出因子
$$
Z_N\left(\sqrt{|H_\parallel|^2+y^2}\right),\qquad
y=\sum_l J_{il}Y_l.
$$
其中 $H_\parallel$ 已固定，该因子关于 $y$ 的对数为凸函数，而 $y$ 是符号的非负线性组合。故因子满足格条件，且保持整体符号翻转对称。

对 $j\ne i$，$Y_j$ 和 $y/N-F(y)$ 均为符号的递增奇函数。它们的条件平均为零，乘积平均非负。解除条件得
$$
K_{ij}=\langle F(y)Y_j\rangle\le\langle yY_j\rangle/N.
$$
对角直接用 (3) 和 $\langle yF(y)\rangle=\langle yY_i\rangle$。这就证明了 (1)，将两行合写成 $(NI-J)K\le I$ 再左乘非负逆矩阵即得 (2)。

## 任意子图的传递

取 $S\subset V$，固定其内部边。假设 $C_{ai}\ge0$ 是以下条件协方差的一致上界
$$
\operatorname{Cov}_{S,H}(Y_a,Y_i)\le C_{ai},
\qquad a,i\in S,\qquad H\in(\mathbb R^N)^S .
$$
这里 $S$ 上的外场须允许任意方向，包括非零横向。则在原来的共同横向场图上，对 $a\in S,b\notin S$，
$$
K_{ab}\le\sum_{i\in S,j\notin S} C_{ai} J_{ij} K_{jb}.\tag{4}
$$

固定外侧各点的超平面投影，把 $S$ 整体积分。$S$ 内的平行场固定，各横向场为 $y_i=\sum_{j\notin S} J_{ij}Y_j$。内点 $a$ 的条件均值 $F_a(y)$ 关于 $y$ 整体变号为奇函数，对 $y_i$ 求偏导等于上述条件协方差。故 $\sum_i C_{ai} y_i-F_a(y)$ 是外侧符号的递增奇函数。为使它与 $Y_b$ 正关联，只需再条件于 $S$ 内所有超平面投影，此时外侧符号服从一份零场铁磁 Ising 的边缘。每个条件下两者均值都是零，故乘积均值非负。再整体积分即得 (4)。此处没有要求消去 $S$ 后的混合符号律满足格条件。

特别地，$XY$ 中若 $S$ 的内部边均不超过 $0.235$ 且 $\|0.53J_S\|<1$，可由[极大相关系数定理](correlation.md)取 $C=\tfrac12(I-0.53J_S)^{-1}$。用 $S$ 为单点则回到 (1) 的非对角部分。

## 两外端的角压强

在零场 $XY$ 图上取两个非负场 $u,v$，$F(c)$ 为二者方向夹角余弦为 $c$ 时的配分。由[二端实根性](../../lee/phase/angle.md)，$\log F$ 关于 $c\in[-1,1]$ 凹。在反向时作角度的混合微分，得到
$$
\log F(1)-\log F(c)
\le (1-c)(\log F)'(-1)
=(1-c)u^{\mathsf T} K_{u-v} v .\tag{5}
$$
具体地，两方向角为 $\alpha,\beta$，取 $\alpha=0,\beta=\pi$，则 $\cos(\alpha-\beta)$ 的混合导数为 $-1$，对数配分的混合导数为 $-u^{\mathsf T} K_{u-v}v$。这一步只需反向场，而非遍历任意两向量场。在 (2) 适用时就有
$$
\log F(1)-\log F(c)\le(1-c)u^{\mathsf T}(2I-J)^{-1}v.
$$
卡在谱条件以外的图仍可使用局部 (1) 和 (4)。
