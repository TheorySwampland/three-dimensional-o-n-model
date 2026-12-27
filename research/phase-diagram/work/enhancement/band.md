# 低磁化倾斜后的有序改动与水平带

研究推导，待复核。取有限图上 $[0,1]^V$ 的格条件律 $\lambda$，以 $a_i$ 为坐标，$\ell_i=1-\log a_i$。假定每点给定其余坐标时的密度同固定的 $\operatorname{Beta}(\alpha,\alpha')$ 一致可比，两参数为正。度数一致有界。以 $F>0$ 为递减权，$\lambda^- =F\lambda/\lambda F$，取 $1<p\le2$。以下假定所列的矩有限。

## 只付同阶的对数

可取 $a^+\sim\lambda$ 和 $a^-\sim\lambda^-$ 的有序耦合 $a^+\ge a^-$，使 $D_i=\mathbf1_{a_i^+\ne a_i^-}$ 满足
$$
  \mathbb E\sum_i D_i\left[(\ell_i^-)^p+\sum_{j\sim i}(\ell_j^-)^p\right]
      \le C\sum_i\operatorname{Cov}_\lambda(F,\ell_i^p)/(\lambda F).
                                                                    \tag{1}
$$
这里不能简单用对数差乘另一个低端对数的幂，那样会多花一阶。

按任一确定次序揭示。已给定两个有序前缀时，下一点低侧的条件密度除以高侧的条件密度是递减函数。先把高侧前缀降到低侧，再乘给定前缀和该点的 $F$ 条件均值，分别用格条件。作保序最大耦合，保留两密度的较小值，余下两块按分界点分开。因高侧的单点条件密度有统一上下界，给定过去有
$$
      \mathbb E[D_i\mid\mathcal P]
                  \le C\mathbb E[a_i^+-a_i^-\mid\mathcal P].
$$
确实总变差等于低高密度比与一个阈值指标在高侧的协方差，由[连续坐标比较 (4)](../disorder/axis.md#有限图和揭示不等式)即得。又
$$
   \mathbb E[D_i (\ell_i^+)^p\mid\mathcal P]\le C\mathbb E[D_i\mid\mathcal P],
$$
因为高侧的不重合部分相对于高侧原密度的比值递增，且原高侧有统一矩。若 $j$ 比 $i$ 后揭示，同样有 $\mathbb E[D_i(\ell_j^+)^p]\le C\mathbb E D_i$。若 $j$ 先揭示，则
$$
   \mathbb E[D_i(\ell_j^+)^p]\le
      C\mathbb E[(1-a_i^-)(\ell_j^-)^p-(1-a_i^+)(\ell_j^+)^p].
$$
该差的均值至多为 $C\sum_{k=i,j}\operatorname{Cov}(F,\ell_k^p)/(\lambda F)$，用[两处对数的乘积 (6)](../disorder/sprinkle.md#两处对数的乘积)同一证明。具体给定两坐标后 $F$ 条件均值递减，层分解为递减事件。两点边缘与独立先验可比，各单坐标协方差控制对应独立协方差及事件方差之和的固定倍。左侧乘积至多为 $\ell_j^p$，对递减事件 $A$ 用 $\lambda(A^c)\lambda(\mathbf1_A\ell_j^p)$ 作协方差上界，换入乘积律并分成无关项和单坐标协方差即可。最后高侧幂改为低侧幂只须再加两个边缘的幂矩差，得 (1)。

## 从很低到不很高

在两张表上用[平面正负矩](negative.md)的圆周，也允许加入与表无关的非负单位角平方势。对一个给定点 $o$，记 $m_o^\pm$ 为单位角有场磁化，用同一张正场底表。允许另用 $a$ 作为绝对值的平方，角图换成 Ising 符号。取 $L\to\infty$，若
$$
     -\log m_o^-\ge c_0 L,\qquad
    \sum_i D_i\left[(\ell_i^-)^p+\sum_{j\sim i}(\ell_j^-)^p\right]\le C_0 L,
                                                                    \tag{2}
$$
则 $m_o^+\le e^{-c_1 L}$，$c_1>0$ 依赖 $c_0,C_0,p$ 及模型参数范围。这里普通边的非零底强须有统一正下界，场底强不需要正下界。

用[水平带 (1)](../disorder/band.md#结论)，将 $S_*$ 中的 $B_e^2$ 全改成 $B_e^p$。所得 $S_p$ 受 (2) 左边改动量的常数倍控制，因为非零的相对改动必有一端实际被改，普通边的对数只读低表两端，场边读两场之比。说明较低幂仍够用。该证明 (4) 后选带宽、估带内撤边总强和带外两组的指数和只须一次幂。在其 (5) 第二行，令 $D_e=\Delta_e\partial_{p_e}\log m_o(t)$，$l_e$ 为该键被带覆盖的参数区间长度。对普通键和自环有 $l_e\le C w B_e$ 且 $D_e\le C U_e$，场边有 $l_e\le f_i+2w$ 及 $D_e\le C U_e\min(1,e^{B_e-f_i})$。故
$$
     \int D_y\,dy\le \sum_e l_e D_e
              \le C w S_p^{1/p}
                      (\partial_t\log m_o(t))^{1-1/p} .
$$
所引下界仍为对数落差 $d$ 的固定正倍，故当 $S_p\le C d$ 时有同样的 $\partial_t\log m_o(t)\ge c d$。最后沿增强线从一到二积分不变。Ising 情形可用同一段割估计及 Griffiths，导数乘配分平方的正系数见[两份符号](../axis/comparison.md#标量比较)。圆周中的单位角磁化在 Ising 中就是单位符号磁化。

## 一般反向用法

若试图排除 $-\log m_o\ge c_0 L$ 具有 $e^{-A L}$ 量级的概率，可用大的固定负幂将低表倾向于此事件。只要 (1) 右边仍为 $O_A(L)$，且普通高表上 $-\log m_o=o(L)$ 依概率成立，(2) 便排除这种倾斜后占据充分大概率的情形。对一处实际半径，极小振幅本身就可能造成 $e^{-A L}$ 的事件，故下一步要改测适当的邻域平均。
