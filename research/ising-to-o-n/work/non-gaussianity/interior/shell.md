# 弱外端在缩向终点的壳上留下的信号

使用[内区二访](residue.md)及[任意弱外端的一访](response.md)。本页进一步记录二访上下界对**真实时间随机测度**的含义。仍只研究磁高斯反设 W、无纯接触子列及普通上纪录。外部图任意，要求未动盒半径与当前半径之比趋于无穷。

固定非负非零光滑紧支终点权 $f$。按 $f\,d\nu_R$ 除以其质量取概率，保留终点位置 $B=t/R$ 和定标后的时间测度
$$
                      \mathcal T_R=(N b_R)^{-1}
                                   \sum_x T_x\delta_{x/R}.
$$
由[相对高矩](../interiorbox/power.md#定理)，可取局部弱极限 $(B,\mathcal T)$，局部固定阶矩一致可积。终点密度为 $fh/\int fh$。以下等式都是这个概率空间上的极限等式，记
$$
          p(b)=\lambda(b)/(\alpha h(b)),\qquad 1/2\le p(b)\le1 .
$$

## 一个非负的二次可积读数

有非负 $Z\in L^2$，是任意小终点邻域内时间测度和终点位置的函数，满足
$$
 \boxed{\begin{aligned}
   \mathbb E[Z\mid B]&=\mathbb E[Z^2\mid B]=p(B),\\
   \mathbb E[Z\,\mathcal T(\phi)\mid B]
         &=\mathbb E[\mathcal T(\phi)\mid B]\quad(\phi\in C_c).
 \end{aligned}}                                                      \tag{1}
$$
对任意开球有
$$
    \Pr\{\mathcal T(B_r(B))>0\ \text{对每个 }r>0\mid B\}
                                                     \ge p(B).       \tag{2}
$$
若 $p=1$ 则 $Z=1$ 几乎处处。反过来，若某终点区域上 $p<1$，则该区域内的条件方差 $p(1-p)$ 为正；这里并未将 $Z$ 认作事件指示。

用[两壳的记号](residue.md#终点周围的两个不同比例)，置
$$
       Z_s=\mathcal T\!\left(\phi_s(\cdot-B)\right)/(\alpha I_s).
$$
有 $\sup_s\mathbb E Z_s^2<\infty$。对任意光滑终点测试 $\psi$，有
$$
  \lim_{s\downarrow0}\mathbb E[\psi(B) Z_s]=\mathbb E[\psi(B)p(B)],
    \qquad
  \lim_{d\downarrow0}\lim_{s\downarrow0}
        \mathbb E[\psi(B)Z_s Z_d]=\mathbb E[\psi(B)p(B)] .            \tag{3}
$$
这些正是所引文 (4)–(6) 换终点权。对固定 $\phi$ 还可得
$$
  \lim_{s\downarrow0}\mathbb E[\psi(B)Z_s\mathcal T(\phi)]
                                =\mathbb E[\psi(B)\mathcal T(\phi)] .
                                                                    \tag{4}
$$
先将 $\phi$ 的读数限制在距 $B$ 至少 $\delta$ 处。内点在后时，(1) 的二访主项以 $\phi_s G/I_s$ 取近似恒等值；内点在先的项及两个 $K$ 误差只付 $O_\delta(1/I_s)$。因此得到相应的 (4)，右侧用一访式。去掉截断时用 Cauchy，令 $\delta\downarrow0$。由一访的联合密度知 $\mathcal T(\{B\})=0$，故被略去的时间以二次范数趋零。

取可数稠密的一族 $\psi$。递归选取 $s_j\downarrow0$，使对前 $j$ 个测试，(3) 的第一项及外尺度 $d=s_j$ 的交叉极限误差至多 $1/j$，而与每个旧尺度的交叉矩距相应的内尺度极限至多 $1/j$。这些要求只需每步选得充分小。于是
$$
                     Z=\lim_{n\to\infty}\frac1n\sum_{j=1}^n Z_{s_j}
                                                  \quad\text{于 }L^2
$$
存在。确实两个平均的自配对及互配对皆趋于 $\mathbb E p(B)$，相同指标的项由统一二阶界支付，其余项按 (3) 求和。带任意固定终点测试时同样成立，得 (1) 首行，(4) 给第二行。$Z$ 可由任意末尾的平均恢复，因此只要某个终点邻域的时间为零，就有 $Z=0$。条件 Cauchy 给 (2)。同一证明还说明 $Z$ 是常数一到下述闭线性空间的正交投影，
$$
        \overline{\operatorname{span}}\left\{
           \psi(B)\mathcal T(\phi):\ \psi,\phi\in C_c
                                         \right\}.
$$
每个 $Z_s$ 通过连续乘积测试逼近属于该空间，(1) 第二行给所需正交性。故无需预先固定所用的壳形状或选列。

## 另一种表述

在 (4) 中令 $\phi$ 非负且只留距 $B$ 至少 $\delta$ 的部分。若 $Z_s$ 中的内标记在这个外标记**以前**，相应交叉矩趋零，由所引二访式的反向项即得。这只涉及按时间看到的访问。尚未排除物理步列在时间看不见的时候已到达任意小的终点邻域，随后才产生一次外层标记。因而不能直接从 (2) 推出在已经读到的真实首达记录中也有 $Z=1$。
