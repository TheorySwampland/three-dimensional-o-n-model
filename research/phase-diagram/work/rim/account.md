# 逐点揭开振幅时两色相关性的总费用

研究推导，待复核。沿用[任意预读](reveal.md)。在全部真实振幅的边缘上，下一点可以依赖已经读到的振幅，允许提早停止。以下给出控制两色符号联合分布增量的一列非负数。整只宏观盒中这些数之和有一致正阶指数矩，不依赖一次揭开多少点。另有带同号概率权的精确望远镜公式。

## 一步

记 $\mathcal D$ 为当前振幅资料，$i$ 为下一个位置，$\mathcal D'$ 添入 $a_i$。$F$ 两种颜色的号全同事件仍为 $W_X,W_Y$。取
$$
 \begin{aligned}
       A&=P(W_X\mid\mathcal D),&
       B&=P(W_Y\mid\mathcal D),&
       C&=P(W_X,W_Y\mid\mathcal D).
 \end{aligned}
$$
用撇记给 $\mathcal D'$ 后的值。给定 $\mathcal D$，把 $A'/A,B'/B$ 作为 $a_i$ 的函数，前者不减，后者不增，均在固定正紧段。单点振幅变动只影响有界个有界作用。另有 $C'/A'$ 不增、$C'/B'$ 不减，这是因为再给一色全同号时，振幅格条件保持，另一色给定全表后的同号概率仍有原来的单调性。$C\le AB$ 也由两色给定全部振幅后独立及正关联得到。

设 $E_{\mathcal D}$ 为给 $\mathcal D$ 后的条件均值。定义
$$
     \delta_i=1-E_{\mathcal D}\frac{A'B'}{AB},\qquad
     V_i^X=E_{\mathcal D}(A'/A-1)^2,\qquad
     V_i^Y=E_{\mathcal D}(B'/B-1)^2.
$$
以 $p_Z'$ 为给 $\mathcal D'$ 后 $F$ 的全部本色号律，$p_Z$ 同理。则
$$
 \boxed{\qquad
   \left\|E_{\mathcal D}(p_X'\otimes p_Y')-
                              p_X\otimes p_Y\right\|_{\rm TV}
                   \le C_1\delta_i,\qquad
      0\le\delta_i\le (V_i^X V_i^Y)^{1/2}.
       \qquad}                                                      \tag{1}
$$
事实上对两个可能读数 $v,w$，[条件号比较 (2)](reveal.md#单色的预读不增加平均代价)给
$$
  \|p_X'(v)-p_X'(w)\|_{\rm TV}
                         \le C_2 |A'(v)-A'(w)|/A
$$
及另一色对应式。用协方差的两样本公式，两差因方向相反可消去绝对值，给第一式。第二式是 Cauchy。这里的 $A,B,C$ 都是未给任何真实号时的概率。(1) 控制的是先给振幅再分别抽色的联合概率。

## 非负的余量

对任意初始资料 $\mathcal D_0$ 及有限串后续询问，用下标 $k$ 表询问 $k$ 次以后的量，$\delta_{i_k}$ 用询问前的资料。则
$$
        E\left[\sum_{k=1}^n
          \frac{A_{k-1}B_{k-1}}{A_0 B_0}\delta_{i_k}
             \,\bigg|\,\mathcal D_0\right]
             =1-\frac{E[A_n B_n\mid\mathcal D_0]}{A_0B_0}
             \le 1-\frac{C_0}{A_0B_0}.                              \tag{2}
$$
若最后给了全表，末步为等号。直接对积作条件期望即可。还有不带此权的对数余量，
$$
          G=\log(AB/C)\ge0,\qquad
                       E_{\mathcal D}G'\le G.                      \tag{3}
$$
为证 (3)，单点取 $\mathcal J(q)=\log E_{\mathcal D}q-E_{\mathcal D}\log q$。两个非负不减函数的乘积满足 $\mathcal J(fg)\ge\mathcal J(f)+\mathcal J(g)$，反向一起也同样成立。方向相反时不等号反向。把 $\log C'$ 分为沿 $v$ 的递增总变差及负的递减变差再加常数，写成 $C'=c_+c_-$，两因子分别不减、不增。由于 $C'/A'$ 不增、$C'/B'$ 不减，有 $A'/c_+$ 不减、$B'/c_-$ 不增。上述分解可在开区间内直接对数微分，由连续性延至两端。总变差受两种已知对数振幅之和控制。于是
$$
       \mathcal J(C')\le\mathcal J(c_+)+\mathcal J(c_-)
                             \le\mathcal J(A')+\mathcal J(B'),
$$
这就是 (3)。没有用 (3) 单独控制 (1) 的无权和。

## 真实远端的局部上界

设全部询问位置都在 $Q_b$，$F$ 在 $Q_{R-1}^c$，$R\ge16b\ge16$。初始时先给 $Q_b$ 外全部振幅。令
$$
       T_X=\sum_{k=1}^n V_{i_k}^X,\qquad
       T_Y=\sum_{k=1}^n V_{i_k}^Y,\qquad
       T=\sum_{k=1}^n\delta_{i_k}.
$$
则
$$
 \boxed{\begin{aligned}
          E e^{c(T_X+T_Y+T)}&\le C_3,\\
          E(T_X+T_Y+T)&\le
                       C_3(b/R)^{2\gamma}(1+\log(R/b)).
 \end{aligned}}                                                       \tag{4}
$$
对提早停止可在后面补齐其余问询，左边只增加，故以下按给完全部振幅说明。第一色置
$$
        A_* = P(W_X\mid a,\ W_{Q_{2b}}^X),\qquad H=\log(A_*/A_n).
$$
$A_*$ 只读初始振幅，因 $Q_{2b}$ 内同号时所有接触 $Q_b$ 的本色作用都成为常数。$H$ 是给定全部振幅后的同号交比对数。由[接线矩 (1)](../../../ising-to-o-n/work/xy-cft/clock/wire.md#可以读哪一批资料)和[同号交比亏损 (1)](../../../ising-to-o-n/work/xy-cft/clock/neutral.md#两份同向的条件概率)得
$$
        E e^H\le C,\quad H\ge0,\qquad
              E(1-e^{-H})\le C(b/R)^{2\gamma}.
$$
这里小接线幂来自[小盒到远壳](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)。因 $A_0\le A_*$，故
$$
  E\log(A_0/A_n)\le E H
                 \le C(b/R)^{2\gamma}(1+\log(R/b)).
$$
最后一步在 $H=C_4(1+\log(R/b))$ 截断即可。

写 $U=A'/A$。$E_{\mathcal D}U=1$，$U$ 在统一正紧段，故
$$
    E_{\mathcal D}[-\log U]\ge c_1 V_i^X,\qquad
    E_{\mathcal D}\sqrt U\le e^{-c_1 V_i^X}.
$$
前式逐项求和给 $E T_X$。后式逐次取条件期望给
$$
      E\!\left[e^{c_1 T_X}\sqrt{A_n/A_0}\right]\le1 .
$$
用 $E(A_0/A_n)^{1/2}\le E e^{H/2}\le C$ 再作 Cauchy，便有 $E e^{c_1 T_X/2}\le C$。另一色相同，$2T\le T_X+T_Y$，证明 (4)。

## 一张薄层所需的改进

任取预先指定的一部分 $S\subset Q_b$，先给 $S^c$ 全部振幅，再只给 $S$。把给全表后的 (1) 反向依次求和，则按 $S^c$ 条件独立拆开两种颜色的代价至多为
$$
                            C_1 E T.                               \tag{5}
$$
自适应次序也成立，因为允许下一点只靠已知振幅及私有随机数选择。仍有 (4)，可在更长的询问串中先问 $Q_b\setminus S$。下面从 (2) 得到只用两端交比的面积可和幂。每一步的
$$
      \frac{A_{k-1}B_{k-1}}{A_0B_0}
        \ge E[e^{-H_X}\mid\mathcal D_{k-1}]
            E[e^{-H_Y}\mid\mathcal D_{k-1}]
$$
在此处仍成立，$H_X,H_Y$ 分别用两色的 $H$。因二者有任一固定阶的正指数矩，Jensen 及两次 Doob 极大不等式使这些权的最小值倒数有全部固定阶矩。于是任意 $0<\theta<1$ 下，
$$
          E T\le C_\theta
                 \left(E[1-C_0/(A_0B_0)]\right)^\theta ,            \tag{6}
$$
把 $T^{1-\theta}$ 用 (4) 支付即可。这里 $0$ 是本次 $S^c$ 的起始资料。式 (6) 的小量仍含两份同号事件在**尚未给定 $S$ 振幅时**的负相关。


实际上，取 $q_Z$ 为在 $Q_{2b}$ 及 $Q_{R-1}^c$ 两端删除端内全部本色作用的[交比亏损](../../../ising-to-o-n/work/xy-cft/density/bare.md)。则 $q_Z$ 已由 $\mathcal D_0$ 确定，且 $1-e^{-H_Z}\le q_Z$。由于 $A_*,B_*$ 也已知，
$$
  0\le1-\frac{C_0}{A_0 B_0}
       =\frac{-\operatorname{Cov}(e^{-H_X},e^{-H_Y}\mid\mathcal D_0)}
         {E[e^{-H_X}\mid\mathcal D_0]E[e^{-H_Y}\mid\mathcal D_0]}
       \le\frac{q_Xq_Y}
         {E[e^{-H_X}\mid\mathcal D_0]E[e^{-H_Y}\mid\mathcal D_0]} .
$$
两份分母的倒数都有全部固定阶矩，$E q_X q_Y\le C(b/R)^{4\gamma}$。由 Hölder 和 (6)，任意 $\epsilon>0$ 下，
$$
                         E T\le C_\epsilon(b/R)^{4\gamma-\epsilon}.
                                                                    \tag{7}
$$
这给出**整串增量的绝对值求和**，容许各步更换测试。$S$ 可以仅是面片或几条线，尺度仍由包住整个 $S$ 的盒子决定。若先后揭开许多相邻面片，第二片开始的资料可能尚未给出这片以外的振幅，因而不能逐片相加 (7)。
