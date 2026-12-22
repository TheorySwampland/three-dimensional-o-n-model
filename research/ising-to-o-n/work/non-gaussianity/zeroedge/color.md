# 删根闭迹同时耦合两套条件 Ising

**研究推导，待复核。** 取[绝对时间的删根闭迹过程](../interior/damping.md)。这里用条件 Ising 的首根及四阶单调性得到另一条传递条件。它要求原图的**条件**方差集中，单凭未条件化的四点 Wick 性尚未给出这条输入。

有限零场铁磁 XY，平方半径表 $P_x=p_x^2$，边强 $J_{xy}p_x p_y$，实际磁窗为 $\sum f_xp_x X_x$，$f\ge0$。令 $A_x=P_x X_x^2$ 为纵向平方幅度。给定 $A$，纵向符号服从耦合 $J_{xy}\sqrt{A_x A_y}$ 的零场 Ising，磁窗为 $\sum f_x\sqrt{A_x}\sigma_x$。用 $T(A),D_I(A)$ 分别表示其方差和负四阶累积量，$\lambda_I(A)$ 为首根，无窗时取无穷大。对 XY 窗写 $V(P),D(P)$。记 $\nu_P$ 为 $A$ 的分布。由[条件符号](../../embedding/gram.md#条件符号)和全方差展开，
$$
      V(P)=\nu_P T,\qquad \nu_P D_I=D(P)+3\operatorname{Var}_{\nu_P}T .
                                                                    \tag{1}
$$

## 可按历史选根

给定初态 $P^0$，每步只按已公开的历史选一个仍有正半径的点 $x$，在当前图读一根 $x\to x$ 普通根闭迹，记其绝对时间表为 $L$，把 $P$ 改成 $P-L$。可用额外独立随机数，允许只读若干步后停止。公开历史可含每根闭迹的步列和各次时间。若最后剩下 $Q$，有如下联合取法。

* 开始为 $A^0\sim\nu_{P^0}$，最后给定公开历史，$A^*\sim\nu_Q$。
* 给定整段公开历史，另有独立公正的 $\epsilon_l\in\{0,1\}$，也与 $A^*$ 条件独立，满足
$$
             A^0=A^*+\sum_l\epsilon_l L^l,\qquad
 P^0-A^0=Q-A^*+\sum_l(1-\epsilon_l)L^l .                            \tag{2}
$$

这里 $L^l$ 是第 $l$ 条迹的整张时间表，一条迹上的时间都用同一个颜色。具体地，先只抽公开历史，再作 (2)，得到的 $A^0$ 在平均历史后服从原律。对每步停止且几乎处处有限的规则适用，包括[随机时间势](../interior/damping.md)的固定时刻。

## 卷积证明

暂设 $P_x>0$。写 $Z(P)$ 为 XY 真空配分，$Z_I(A)$ 为上述 Ising 配分（独立公平符号为先验），定义
$$
   \psi(A)=Z_I(A)\prod_x(\pi A_x)^{-1/2},\qquad
              Z=\psi*\psi,\qquad
   d\nu_P(A)=\frac{\psi(A)\psi(P-A)}{Z(P)}\,dA .
$$
卷积取在非负正交象限，后两式由圆周单点幅度的反正弦律直接得到。置 $K_{uv}=J_{uv}/2$，$K_{uu}=0$。定义非负测度 $R_x(dL)$，对从 $x$ 到 $x$ 的任意步列取沿途每步的 $K$ 之积乘各次停留时间的 Lebesgue 测度，再按各点总时间作推前，计入零步迹的一次停留。关键是
$$
     \int R_x(dL)\,\psi(A-L)=2 A_x\psi(A).                          \tag{3}
$$
负坐标时取零。确实在对角矩阵 $S$ 充分大时，$\psi$ 的 Laplace 变换为 $\det(S-K)^{-1/2}$，按正负符号分开实高斯积分即可。$R_x$ 的变换由几何级数为 $(S-K)^{-1}_{xx}$。对 $S_{xx}$ 微分和 Laplace 变换唯一性得 (3)，几乎处处即可。

给定 $P$，实际根闭迹的律是 $R_x(dL) Z(P-L)/(P_x Z(P))$，由[时间密度](../../os/vector/suffix.md#时间密度)得到，允许保留步列数据。给定 $L$ 依 (2) 做一步。分母为 $2 P_x Z(P)$，$A^0$ 的密度分子为
$$
 \int R_x(dL)
     [\psi(A^0-L)\psi(P-A^0)+\psi(A^0)\psi(P-A^0-L)] .
$$
由 (3) 恰还原 $\nu_P$。逐步倒推就得到 (2)。非有界步数先在固定步数截断，最后用停止时间几乎处处有限。原图平方半径为零的点可先删除。

## 条件首根与方差

两套符号的平方幅度各自逐点不增，因而在 (2) 的联合律下有
$$
 \lambda_I(A^*)\ge\lambda_I(A^0),\qquad
 D_I(A^*)\le D_I(A^0).
$$
用的是 [Camia、Jiang、Newman 的 Ising 单调性](https://arxiv.org/abs/2207.12247)和[更正证明](https://arxiv.org/pdf/2611.09151#page=1)。也可直接由前者的交替累积量逐系数结论处理非负窗的缩小。取期望，得
$$
 \boxed{\quad
 \mathbb E D(Q)+3\mathbb E\operatorname{Var}_{\nu_Q}T
 \le D(P^0)+3\operatorname{Var}_{\nu_{P^0}}T .
 \quad}                                                            \tag{4}
$$
等价地，若 $D_{\rm av}$ 是先抽 $Q$ 再抽残图磁窗所得混合律的负四阶累积量，则
$$
 D_{\rm av}+3\operatorname{Var} V(Q)+3\mathbb E\operatorname{Var}_{\nu_Q}T
      \le D(P^0)+3\operatorname{Var}_{\nu_{P^0}}T.
$$
例如原图条件 Ising 首根依概率趋无穷且 $V(P^0)$ 有界，就有 $\mathbb E D(Q)\to0$。确实 $D_I(A^0)\le6 T(A^0)\lambda_I(A^0)^{-2}$，又 $D_I(A^0)\le3 T(A^0)^2$。由条件 Jensen 和原图的零点乘积，$T(A^0)$ 各固定阶矩一致有界，得 $\nu_{P^0}D_I\to0$。反向也由 $12\lambda_I^{-4}\le D_I$ 得到。故在 $D(P^0)\to0$ 且 $V(P^0)$ 有界时，这项条件等价于 $\operatorname{Var}_{\nu_{P^0}}T\to0$。若另有 $D_{\rm av}\to0$，则 $\operatorname{Var} V(Q)\to0$。

式 (4) 没有把条件 Ising 的随机幅度换成原图半径。特别是对确定的一条指定迹，其余图半径已固定时，(2) 产生的 $A^0$ 的条件分布一般不是 $\nu_{P^0}$。先抽实际根闭迹的步骤不能略去。
