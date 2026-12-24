# 两份球面自旋的和与差

**研究推导，待复核。** [实能量与无迹张量](bochner.md)的方差比较可在两份独立复本上写成一个条件二阶矩问题。以下给出一项充分条件及逐份条件比较失败的例子。这没有否定所需的整体方差比较。

## 冻结和向量

记 $x,x'$ 为有限铁磁单位球面图的两份独立复本，维数 $N\ge3$。设 $a_i=x_i+x'_i,\ d_i=x_i-x'_i$，将各向量的转置按行排成矩阵 $B,D$。则
$$
                d_i\perp a_i,\qquad |d_i|^2=4-|a_i|^2 .
$$
给定所有 $a_i$ 后，$d_i$ 在各自的超平面球面上取条件 Gibbs 律。先验是各处的独立均匀概率，边 $ij$ 的作用是 $J_{ij} d_i\cdot d_j/2$。这由独立先验的转动不变性及两份边作用相加直接得到。只考虑 $0<|a_i|<2$，其余位置的条件律可不指定。

对实对称格点矩阵 $H$，有
$$
       X^{\mathsf T}H X-(X')^{\mathsf T} H X'
                    =\operatorname{sym}(D^{\mathsf T}H B),\qquad
       \operatorname{sym}R=(R+R^{\mathsf T})/2 .
$$
若 $\mathbb E[\operatorname{vec}D\,(\operatorname{vec} D)^{\mathsf T}\mid B]$ 能写成若干 $\operatorname{vec}V\,(\operatorname{vec}V)^{\mathsf T}$ 的正组合，每个 $V$ 的矩阵秩至多 $N-1$，则
$$
 \mathbb E[(\operatorname{tr}D^{\mathsf T}H B)^2\mid B]
       \le N(N-1)
           \mathbb E[\|(\operatorname{sym}(D^{\mathsf T}H B))_0\|_{\rm F}^2
                                                                  \mid B].
                                                                    \tag{1}
$$
下标零表示去掉迹。确实两边都是 $D$ 的二次型，故只须把 $D$ 换为上述任一 $V$。取 $\ker V$ 中的单位向量作第一轴，$\operatorname{sym}(V^{\mathsf T}H B)$ 的第一枚对角元为零，对其余 $N-1$ 枚对角元用 Cauchy 即得。若几乎处处有 (1)，则平均并除以二给出[能量方差界](bochner.md#能量与无迹张量)的一个较弱版本，常数 $N(N-1)$ 仍足以排除磁极点。

## 完全图上的障碍

取 $N$ 点的完全图，任意两点之间的强度同为 $\lambda>0$。固定 $0<r<1/(N-1)$，取 $a_i$ 为单位向量且 $a_i\cdot a_j=-r$ 于异点。此 Gram 矩阵正定。记
$$
          v=\frac{\sum_i a_i}{|\sum_i a_i|},\qquad
          \xi=v\cdot a_i=\sqrt{(1-(N-1)r)/N}.
$$
在该份条件律下，$\lambda\to\infty$ 时 $D$ 等概率集中到互为整体负号的两份配置。取其中一份，
$$
                  d_i=\frac{\sqrt3\,(v-\xi a_i)}{\sqrt{1-\xi^2}} .
$$
确实最大化边作用等价于最大化 $|\sum_i d_i|$。给定合向量的单位测试方向 $w$ 时，投影和至多
$$
         \sqrt3\sum_i\sqrt{1-(w\cdot a_i)^2}
                 \le \sqrt3 N\sqrt{1-\|Bw\|^2/N}
                 \le \sqrt3 N\sqrt{1-\xi^2}.
$$
最后一步要求 $w$ 位于 $B^{\mathsf T}B$ 的最小特征空间，此空间恰由 $v$ 张成。两方向都能达到上界，每点须取 $w$ 在对应超平面内投影的方向。这证明最大点的刻画，再用紧性和整体反号对称性即得集中。

取所需的非负对角减去正秩一的形式
$$
                 H=I-\mathbf1\mathbf1^{\mathsf T}/(N-1).
$$
$B^{\mathsf T}B$ 在 $v$ 及其垂直补的特征值分别为 $N\xi^2,\,1+r$。$H$ 在 $\mathbf1$ 及其垂直补的特征值为 $-1/(N-1),\,1$。代入正号配置，利用 $N(1-\xi^2)=(N-1)(1+r)$，得到
$$
                  D^{\mathsf T}H B
                     =-\frac{\sqrt3\,\xi(1+r)}{\sqrt{1-\xi^2}} I .
$$
因此 (1) 左边趋于严格正数，右边趋零。任取依赖 $N$ 的有限常数代替 $N(N-1)$ 亦然。固定充分大的有限 $\lambda$ 后，此严格不等仍在这些 $a_i$ 的一个开邻域成立，因为附近可为各个超平面选连续标架，积分随 $B$ 连续。该邻域在原图的两份复本中有正概率。
