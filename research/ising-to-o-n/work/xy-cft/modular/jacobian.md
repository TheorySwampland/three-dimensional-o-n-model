# 有限张剖面的一阶响应彼此对易

**研究推导，待复核。** 采用[格点近光切分的标准实空间](envelope.md)，可分别用于任意一族 $A_h^\pm$。只用常数平移、正齐次和谱序。不预设整体加性。以下 $h$ 的上确界按给定的逐点函数取。

## 有限维参数

固定有界实函数 $h_1,\ldots,h_m$，令
$$
           h_x=\sum_i x_i h_i,\qquad B(x)=A_{h_x}
                            \qquad (x\in\mathbb R^m).
$$
在几乎处处 $x$ 有强算子微分 $D_i(x)=\partial_i B(x)$，并且
$$
 \boxed{\quad
 [B(x),D_i(x)]=[D_i(x),D_j(x)]=0,\qquad
       B(x)=\sum_i x_i D_i(x).
       \quad}                                                       \tag{1}
$$
若 $h_i\ge0,\ \sum_i h_i=1$，则还满足
$$
                     D_i(x)\ge0,\qquad\sum_i D_i(x)=1 .
$$
更一般地，向量 $v$ 对应的导数给从 $\operatorname{span}_{\mathbb R}\{h_i\}$ 出发的正线性压缩，若包含常数则保单位。将这些对易算子同时作谱分解时，在每个谱点得到一份正线性泛函；对于分区这就是一份概率向量，(1) 给 $B(x)$ 是对 $x_i$ 以该向量作的平均。概率可以依赖基点 $x$。

事实上 [谱序 (5)](envelope.md#谱序) 给 $B$ 关于算子范数 Lipschitz。逐个向量使用 Hilbert 值 Lipschitz 函数的几乎处处可微性，并在可分空间的可数稠密表上合并，借共同范数界得到所述强微分。正线性、保单位及 Euler 公式分别由单调性、平移和正齐次性直接得到。

## 隔开的谱段

对 $s<t$ 令 $E=\mathbf1_{(-\infty,s]}(B(x))$，$F=\mathbf1_{[t,\infty)}(B(x))$。若 $\|h_z\|_\infty\le \delta<(t-s)/2$，则由两侧的常数平移和谱序
$$
 E\le \mathbf1_{(-\infty,s+\delta]}(B(x+z)),\qquad
 F\le \mathbf1_{[t-\delta,\infty)}(B(x+z)).
$$
故 $E B(x+z)F=0$。微分后仍成立，收拢两个谱段到同一分割点，便知 $D_i(x)$ 与 $B(x)$ 对易。这个证明也给出在任意基点的有界差商弱极限都与原算子对易。

为比较两次不同方向的导数，对 $x$ 用紧支光滑近似恒等核作卷积得 $B_\epsilon$。在分布中有
$$
 \partial_i[B_\epsilon,\partial_j B_\epsilon]
     -\partial_j[B_\epsilon,\partial_i B_\epsilon]
                 =2[\partial_i B_\epsilon,\partial_j B_\epsilon].
$$
对任意固定向量，$\partial_i B_\epsilon$ 作用于它后在局部 $L^2$ 收敛到 $D_i$ 作用的结果，因为该 Hilbert 值弱导数有局部一致上界。对固定矩阵元用两槽分别取极限，右侧在局部 $L^1$ 收敛，左侧趋于零分布。由可数稠密表得导数彼此对易。这一步不要求算子范数下二次可微。

## 横向平移

对任意有界 Lipschitz 剖面 $h$，写 $Y(b)=e^{ibP_y}$。横向换标协变给
$$
      D_y=i[P_y,A_h],\qquad
      \|D_y\|\le\operatorname{Lip}(h),\qquad [D_y,A_h]=0 .            \tag{2}
$$
先在 $P_y$ 域中按形式微分，差商有统一界，故给出有界算子。用上节的隔开谱段，或直接对 $h(\cdot-b)$ 比较即得末式。沿 $b$ 积分有界导数也给出强可微性。

如果在某个线性族上额外取得完整实线性，则该族的 $A_h$ 全部对易。取 $h,k$，只需对 $h+tk$ 在 $t=0$ 用同一谱段论证，差商恰为 $A_k$。目前 (1) 只在同一基点处理所有导数，没有把不同基点拼成同一份线性测量。
