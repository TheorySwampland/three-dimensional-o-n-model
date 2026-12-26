# 在每条角边插入两个高斯点

研究推导，待复核。取[两块实场及热响应](refresh.md)的有限三维周期图，
$N\ge3$，$d=N-2$，$f=h/\sqrt2$，$0<h\le1$。$V$ 是体积。活动块为 $XY$ 平面，平方半径 $a_i$，被动块为 $d$ 维，平方半径 $b_i=1-a_i$。记
$$
   x_i=\mathbb E[X_i\mid a],\qquad
   y_i=\mathbb E[Z_i\mid a],\qquad
   F=f\sum_j x_j,\qquad
          q_i=a_i b_i\partial_{a_i} F\ge0 .
$$
这里 $M$ 仍为沿真实场方向的原模型均值。只在最后一节用弱场原幂同阶。

## 一份能同时读出所有角矩的局部记录

在给定全部平方半径后，对任一块把其作用写成单位角的铁磁模型。一条普通边或通往固定角的场边上，写两端单位向量为 $u,v\in S^{k-1}$。维数 $k$ 可为 $2$ 或 $d$，边强 $K$ 是原来边强乘两端半径，固定角的半径算作一。对 $K>0$ 置
$$
      D=\sqrt{1+1/K},\qquad
       Q=\begin{pmatrix}D&-1\\-1&D\end{pmatrix}.
$$
有
$$
 \boxed{\begin{aligned}
  e^{K u\cdot v}
    &=\frac{K^{-k/2}e^{-DK}}{(2\pi)^k}\!
      \int_{\mathbb R^k\times\mathbb R^k}
    \exp\!\left[-\frac D2(|z|^2+|w|^2)
                 +u\cdot z+z\cdot w+w\cdot v\right] dz\,dw .
 \end{aligned}}                                                     \tag{1}
$$
这是 $\det Q=1/K$ 和 $Q^{-1}_{11}=Q^{-1}_{22}=DK,\ Q^{-1}_{12}=K$ 给出的配方。几乎处处 $K>0$。对两个块的全部边同时用 (1)，在给定原自旋后，各边独立按对应的高斯条件律补上两点。记 $\mathcal R$ 为所有新点的长度，边 $e$ 上两数记作 $r_e,s_e$。

给定 $(a,\mathcal R)$，两个块以及各自的新点单位角彼此按两张独立铁磁角图分布。每条边被三条边替换，依次有强度 $r_e,r_e s_e,s_e$。这些强度都不读 $a$，所以给定 $\mathcal R$ 已够。记 $\widehat X_i,\widehat Y_i$ 为两块原顶点沿各自场方向的**单位角**均值，$\widehat A_i$ 为活动块单位圆周二次谐波。则
$$
 \mathbb E[\widehat X_i\mid a]=x_i/\sqrt{a_i},\qquad
 \mathbb E[\widehat Y_i\mid a]=y_i/\sqrt{b_i},\qquad
 \mathbb E[\widehat A_i\mid a]=A_i/a_i .
                                                                    \tag{2}
$$
同时 $\widehat X_i,\widehat A_i$ 和 $\widehat Y_i$ 来自给定 $a$ 后条件独立的两块。特别
$$
       0\le\widehat X_i^4\le\widehat A_i,\qquad
        \mathbb E\widehat X_i\lesssim M,\qquad
        \mathbb E\widehat A_i\lesssim M^2,\qquad
        \mathbb E(\widehat A_i\widehat Y_i)\lesssim M^3 .           \tag{3}
$$
第一步是任意有限图上的[双角 Gram](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)。其余各步由 (2) 和[真实角图的同号估计及本点半径比较](refresh.md#重抽时高响应的保留概率)。$k=1$ 时取单位角为两种符号，(1)–(2) 不变，(3) 未对这一块声称二次谐波下界。

## 条件得分只有近邻项

以 $t_i=\log(a_i/b_i)$ 为坐标。给定 $\mathcal R$ 后，真实平方半径相对 $\prod_i dt_i$ 的密度正比于
$$
     \prod_i a_i b_i^{d/2}\prod_e
     K_e^{-k_e/2}\exp\!\left[-D_e K_e-\tfrac12 D_e(r_e^2+s_e^2)\right] .
                                                                    \tag{4}
$$
的确，辅助角的配分此时是常数。记 $L_i$ 为 (4) 的 $t_i$ 对数导数。异点且不相邻时
$$
    \mathbb E[L_i L_j\mid\mathcal R]=0,\qquad
    \mathbb E[L_i F\mid\mathcal R]=-\mathbb E[q_i\mid\mathcal R].
                                                                    \tag{5}
$$
第一式由 $\partial_{t_i}L_j=0$ 分部，第二式由 $\partial_{t_i}F=q_i$。在任意有限图给定其余坐标后，两端的通量消失，因为正场对应的新长度几乎处处非零，在 $K\downarrow0$ 时 (4) 中的 $e^{-D(r^2+s^2)/2}$ 快于任意幂下降。得分均值也为零。

有统一 $c,C>0$ 使
$$
                     \mathbb E e^{c|L_i|}\le C .
                                                                    \tag{6}
$$
确实 $|\partial_{t_i}\log K_e|\le1/2$，$|K\partial_K D|\le D/2$，$DK$ 有界，故
$$
            |L_i|\le C\left(1+\sum_{e\ni i} D_e(r_e^2+s_e^2)\right).
$$
给定原自旋后，$(\sqrt D z,\sqrt D w)$ 的协方差算子范数至多 $D/(D-1)$，其均值范数至多 $\sqrt{2D}/(D-1)$，都由 $K$ 的固定上界控制。每点边数有界，即得 (6)。

置 $I_i=1+\mathbb E[L_i^2\mid\mathcal R]$。按奇偶类对 (5) 使用 Bessel，有
$$
    \sum_i \frac{\mathbb E[q_i\mid\mathcal R]^2}{I_i}
                 \le 2\operatorname{Var}(F\mid\mathcal R).
$$
由 $\operatorname{Var} F\le C V hM$ 和平移不变性，任意平方可积的记录测试 $T$ 均有
$$
    \boxed{\quad
       |\mathbb E[q_i T]|\le C\sqrt{hM}\,
                              (\mathbb E[I_i T^2])^{1/2}.
                \quad}                                               \tag{7}
$$
(6) 和条件 Jensen 给 $\|I_i\|_p\le C p^2$，$p\ge1$。在 $|T|\le1$ 时可把右端换成
$$
      C\sqrt{hM}\,\|T\|_2\log(2/\|T\|_2).
$$
若 $T=0$ 取零。这只用 Hölder 和 $p=1+\log(1/\|T\|_2)$。例如 $T=\widehat X_i$ 时由 (2)–(3) 和 $\mathbb E\widehat X_i^2\lesssim M^{4/3}$ 得
$$
         \mathbb E[q_i x_i]\le C\sqrt{hM}\,M^{2/3}\log(2/M).
                                                                    \tag{8}
$$
与[普通次数的重抽](refresh.md)相比，(7) 的记录仍足以给出任意真实角荷的无偏估计，且是在相同的条件图上保留角矩不等式。

## 大响应处的被动单位角

沿[弱场原幂同阶](pressure.md)，$M=u^5$，$h\asymp u^{11}$，$h(M-h M')\gtrsim u^{16}$。令 $I$ 为[真实半径的热响应事件 (2)](refresh.md#重抽时高响应的保留概率)，因而在 $I$ 上
$$
       a_i,b_i\gtrsim1,\qquad x_i\asymp u,\qquad
       q_i\asymp A_i\asymp u^4,\qquad
                       \mathbb E[y_i\mathbf1_I]\asymp u^{11}.
$$
存在统一 $c>0$，记 $H=\{\widehat X_i\ge cu\}$，使
$$
 \boxed{\begin{aligned}
      \Pr(I)&\lesssim u^7\log(1/u),\\
      \mathbb E[\mathbf1_I\widehat Y_i
         \mathbf1_H\mathbf1_{\widehat Y_i\ge c u^3/\log^2(1/u)}]
                      &\gtrsim u^{11}.
 \end{aligned}}                                                       \tag{9}
$$
确实在 $I$ 上给定 $a$，(2)–(3) 和 Hölder 给出 $\Pr(H\mid a)\ge c_0>0$。由 $\Pr(H)\lesssim M^2/u^4\lesssim u^6$，在 (7) 取 $T=\mathbf1_H$ 即得第一式。又由条件独立，
$$
       \mathbb E[\mathbf1_I\widehat Y_i\mathbf1_H]\gtrsim u^{11},
          \qquad \mathbb E[\widehat Y_i\mathbf1_H]\lesssim u^{11},
$$
后一项用 (3)。在 (7) 中取 $T=\widehat Y_i\mathbf1_H\mathbf1_{\widehat Y_i\le w}$，得
$$
        \mathbb E[\mathbf1_I T]\lesssim u^4
                      \sqrt{w u^{11}}\log(1/u)
$$
于 $w$ 为 $u$ 的固定正幂乘对数幂时成立。取 $w=c u^3/\log^2(1/u)$，充分减小 $c$ 即证第二式。

第一式已经是关于真实半径的结论，推出 $\mathbb E[y_i\mathbf1_I\mathbf1_{y_i\ge c u^4/\log(1/u)}]\gtrsim u^{11}$。若 $N=3,4$，真实半径有 FKG，$y_i$ 不增，$x_i$ 不减。故
$$
    \mathbb E[y_i\mathbf1_{y_i\ge c u^4/\log(1/u)}]\gtrsim M
$$
由 $\Pr(x_i\ge c_1 u)\lesssim u^6$ 和反向 FKG 即得。这排除了[真实被动熵小](precision.md#结论)的同阶情形。这里没有断言 $q_i$ 自身单调，也没有把第二式的被动单位角门槛直接用于真实的 $y_i$。
