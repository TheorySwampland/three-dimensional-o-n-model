# 有界块大小、实分量数及重复标记

## 任意多个块

固定整数 $n\ge2$。允许有限图的总顶点数任意大，要求正边图的每个点双连通块至多有 $n$ 个顶点，桥视为一个块。对整数分量数
$$
                            N\ge N_1(n+2)
$$
及任意非负边强，都有[有符号比较及端点增广](saddle-signed.md#定理)中的 (2)–(4)，其中端点增广先取两个连通端点。因为每个块都满足增广条件，而[单点拼接](glue.md#结论)保持该条件，迭代时不需要再增大分量数。若图不连通，指定点分属不同分量时由独立旋转直接有 $W_f=0$；指定点在同一分量时，$W_f$ 在该分量外为零。

作为另一种扩展，用[隐藏高斯点消元](cubic/schur.md#消去高斯点)可取全部这类图的任意高斯 Schur 补，得到任意两键下界。即使消元后出现任意大的完全图也成立。这里使用消元前固定全部半径的角相关和半径格条件，未把有符号矩阵本身传过高斯积分。

这个阈值没有总顶点数依赖。它仍依赖最大块的顶点数，不能将其用于块大小无界的三维方盒。

## 实参数结论

设 $\Lambda$ 为任意阶实对称正定 $M$ 矩阵，其非对角非零支撑满足上述块大小限制。记 $A=\Lambda^{-1}$。给非负整数向量 $k$，$A[k]$ 表示第 $i$ 行列同时重复 $k_i$ 次得到的方阵，次数为零就删去该行列。定义
$$
      p_\alpha(k)=\operatorname{per}_\alpha(A[k]),\qquad
      \operatorname{per}_\alpha B
         =\sum_\pi\alpha^{\#\mathrm{cyc}(\pi)}\prod_j B_{j,\pi(j)},
                  \qquad p_\alpha(0)=1.
$$
存在只依赖 $n$ 的 $\alpha_0(n)$，使所有**实数** $\alpha\ge\alpha_0(n)$ 及任意 $k,l$ 都有
$$
       \boxed{\quad
         p_\alpha(k\vee l)p_\alpha(k\wedge l)
                                  \ge p_\alpha(k)p_\alpha(l).
           \quad}                                                     \tag{1}
$$
这里重复次数不限制。$A$ 还可换成它的任意主子矩阵，因只须把未用的重数填为零。特别是，允许先引入许多额外高斯点，只要求消元前的精度满足块大小条件。此结论可与[积和式的球面化约](../continuity/permanent.md)对照。

## 小块的实分量数

写 $d=2\alpha$。对 $b\le n$ 个点，$d>b-1$ 时，以正定单位对角矩阵 $F$ 上的概率密度
$$
           c_{b,d}\,(\det F)^{(d-b-1)/2}
                  \prod_{i<j} d F_{ij}
$$
定义零耦合 Gram 先验。$d$ 为足够大的整数时，就是球面 Gram 先验。任意实 $d$ 足够大时，[固定顶点数两键比较](saddle-global.md)仍适用于这个先验及作用 $\sum_{i<j} h_{ij} F_{ij}$，$h_{ij}\ge0$。理由如下。

* 对固定 $J=h/d$，积分在实 $d\to\infty$ 的展开系数与整数列相同，直接由 Gram 密度的 Laplace 展开，或用展开的唯一性。故在整数模型中通过半径方程得到的每个系数的全参数相对界仍然成立。
* [切空间及等值面论证](saddle-jet.md)从始至终只用这个积分，解析延拓后消失性对全部充分大的实参数成立。于是用同一单项化证明得到任意实 $d$ 的一致余项，最后取 $J=h/d$ 即可。这里不依靠对分量数的整函数插值。

从而对于每个块的配分函数，任意两条键的对数混合导数非负，各键的一阶对数导数也非负，后者从零耦合处的零值沿非负方向积分即可。

## 拼合半径密度

令 $J_{ij}=-\Lambda_{ij}$ 于 $i\ne j$。对每个块 $B$ 记
$$
   \mathcal F_B(u_B)=
        \mathbb E_{|B|,d}
             \exp\left(\sum_{ij\in B}2J_{ij}\sqrt{u_i u_j}\,F_{ij}\right),
$$
其中和遍历块内无向边。对任意两个不同坐标 $u_i,u_j>0$，
$\partial_{u_i}\partial_{u_j}\log\mathcal F_B\ge0$。的确，链式法则中的 Hessian 项是两键协方差乘非负系数，另一项是单键均值乘非负系数。于是
$$
      \prod_i\frac{u_i^{\alpha-1}}{\Gamma(\alpha)}
                  e^{-\Lambda_{ii}u_i}
                                \prod_B \mathcal F_B(u_B)\,du        \tag{2}
$$
在正象限上具有 FKG 格条件。它可积，因 $|F_{ij}|\le1$，总指数不超过 $-(\sqrt u)^{\mathsf T}\Lambda\sqrt u$。下证其总质量恰为 $(\det\Lambda)^{-\alpha}$，即使 $d$ 小于总顶点数也成立。

先看单个块。令 $S_{ij}=\sqrt{u_i u_j}F_{ij}$，$S_{ii}=u_i$。由这个变量替换，(2) 在单块上正比于
$$
           (\det S)^{(d-b-1)/2} e^{-\operatorname{tr}(\Lambda S)}\,dS
                   \quad(S\succ0),\qquad b=|B|.
$$
作正定合同变换 $S=\Lambda^{-1/2}Y\Lambda^{-1/2}$，对称矩阵的体积乘 $(\det\Lambda)^{-(b+1)/2}$，故积分随 $\Lambda$ 正好按 $(\det\Lambda)^{-\alpha}$ 变化。取 $\Lambda=I$ 时总质量为一。积分在 $d>b-1$ 可积，由下三角 Cholesky 分解直接得到，对角变量在零处的幂次是 $d-j$，$1\le j\le b$。

现在取一个叶块，$x$ 是它与其余图的唯一公共点，$I=B\setminus\{x\}$。在单块等式中只改变 $\Lambda_{xx}$，由一维 Laplace 变换的唯一性和 Schur 补得到
$$
 \int\mathcal F_B(u_B)
       \prod_{j\in I}\frac{u_j^{\alpha-1}}{\Gamma(\alpha)}
                                  e^{-\Lambda_{jj}u_j}\,du_I
      =(\det \Lambda_{II})^{-\alpha}
          \exp\big(u_x\Lambda_{xI}\Lambda_{II}^{-1}\Lambda_{Ix}\big).
$$
两端都是 $u_x>0$ 上的连续函数，等式处处成立。故消去叶块内部只在 $x$ 改变一个精度对角元，得到的正是原精度的 Schur 补。逐块消去即证总质量公式，孤点用普通 Gamma 积分。

给 (2) 归一化，将 $u$ 看作随机向量。对角元平移给出
$$
        \mathbb E e^{z\cdot u}=\det(I-A\operatorname{diag}z)^{-\alpha},
                            \qquad
        \mathbb E\prod_j u_j^{k_j}=p_\alpha(k).
$$
第二式可由第一式取多重导数，展开对数中的迹时，把同一原指标的各次微分当成不同标签，正好得到重复矩阵上的置换。对 (2) 先乘上 $\prod_i u_i^{(k\wedge l)_i}$ 再归一化。格条件保持，余下的两份幂函数都递增。用正关联便得 (1)，可按[半径格条件到矩的论证](../continuity/permanent.md#从键到半径再到矩)用紧盒网格逼近。由同一密度，还可把 (1) 中的矩延拓到任意非负实数次幂；此时只作矩的解释。

## 任意阶中只限制公共指标

还有一个不要求全图的精度支撑满足块大小条件的推论。对任意阶正定逆 $M$ 矩阵 $A$，取任意重复标记 $k$，若其支撑 $I$ 至多有 $n$ 个不同点，则实 $\alpha\ge\alpha_0(n)$ 时对任意点 $a,b$ 有
$$
   p_\alpha(k+e_a+e_b)p_\alpha(k)
            \ge p_\alpha(k+e_a)p_\alpha(k+e_b).                      \tag{3}
$$
直接用 (1) 在 $I\cup\{a,b\}$ 的主子矩阵上可得阈值 $\alpha_0(n+2)$。下述条件回归还可用原阈值，取 $\alpha_0(n)$ 时一并要求 $2\alpha_0(n)>n+1$ 即可。

在 $I$ 上取精度 $(A_{II})^{-1}$。按单块 Gram 积分，给定半径后内部点积 $S_{ij}=\sqrt{u_i u_j}F_{ij}$ 的条件协方差非负，各条件均值随全部 $u$ 递增。这对于 $i=j$ 也成立，此时点积就是 $u_i$。用 (2) 乘任意单点幂次后格条件保持。全协方差公式给出在这些标记下**任意两条内部点积**的协方差非负。

余下的 $a,b$ 可按[无标记行的消去 (4)](../continuity/trace.md#只需完全标记矩阵)处理。为解释在此处的实参数，取 $S$ 的密度正比于
$(\det S)^{(d-|I|-1)/2}e^{-\operatorname{tr}((A_{II})^{-1}S)}\prod u_i^{k_i}$。把 $2S$ 代入该文的矩阵读数，就有完全相同的条件回归矩公式。确实在整数 $d$ 足够大时，$2S$ 是相应的高斯 Gram 矩阵，标记只作用于 $I$。固定 $A,k$，任意有限阶矩都是 $d$ 的有理函数，因其可由 $(\det D)^{-d/2}$ 作精度微分后除掉公共因子与标记矩得到。故这一代数恒等式对当前实 $d$ 成立。回归系数与残差协方差均非负，内部标记后的点积均值和协方差非负，故 $S_{aa},S_{bb}$ 的协方差非负，正是 (3)。若 $I$ 为空，则直接用 $\alpha A_{ab}^2\ge0$。
