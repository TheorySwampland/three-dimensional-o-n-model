# 磁窗条件方差集中时二荷盒和的限制

**研究推导，待复核。** 采用[共同纪录](record.md)的三维临界球面模型、W 和 $N\ge3$。固定实轴 $X=s^1,Y=s^2$。令 $1\le d<N$，$r_i=\sum_{\alpha\le d}(s_i^\alpha)^2$，取一个含 $X$ 的坐标块。记
$$
          Y_R^{\rm sum}=\sum_{x\in Q_R} K(x),\qquad
          A_R=\frac{\sum_{x\in Q_R}X_x}
                        {\sqrt{\langle(\sum_{x\in Q_R}X_x)^2\rangle}},
           \qquad V_R=\mathbb E[A_R^2\mid (r_i)_i].
$$
下文的 $X_i$ 都是自旋分量，磁化率盒和只写成 $X_R$。条件方差是 $V_R$，因为同时翻转 $X$ 时振幅不变。也可只给定 $Q_R$ 内的 $r_i$，或在有限偶周期盒上先用全部振幅再取定标尺寸固定、热力学体积趋于无穷的下极限。

## 单个共同纪录

在满足[共同纪录 (1)](record.md#结论)的任意充分大 $R=2^j$，有
$$
 \boxed{\qquad
       \operatorname{Var} V_R
          \ \ge\ c_{N,d}\frac{w_j}{Y_R^{\rm sum}},
                  \qquad w_j=R^3 b_R^2 .
 \qquad}                                                           \tag{1}
$$
常数还依赖 (1) 中两个上界常数。这里不要求谱平坦。

确实，取 $M=\sum_{Q_R}z_x/\sqrt{\langle|\sum_{Q_R}z_x|^2\rangle}$，则 $A_R=\sqrt2\,\Re M$。令 $Q=\sum_{Q_R}(r_i-d/N)$。由内部旋转不变性和单位长度，
$$
 \begin{aligned}
       \operatorname{Cov}(V_R,Q)
           &=\operatorname{Cov}(A_R^2,Q)
            =\frac{N-d}{2N}\sum_{i\in Q_R}
                              \langle M^2\bar z_i^2\rangle,\\
       \operatorname{Var} Q
           &=\frac{d(N-d)}{4N}
                              \sum_{i,j\in Q_R} K(i-j).
 \end{aligned}                                                     \tag{2}
$$
第一行用 $A_R^2$ 与 $X_i^2-(s_i^2)^2$ 的协方差为 $\langle M^2\bar z_i^2\rangle/2$，再用其余 $N-1$ 个分量等价。第二行可在无迹对角矩阵上计算。各个平方的协方差矩阵的行和为零，差 $X_i^2-(s_i^2)^2$ 与相同差在 $j$ 的协方差为 $K(i-j)/2$。

由[单链局部判据 (8)](../../large-charge/orderhit.md#一个局部的四点判据)，在 $Q_R$ 中有三个分离小盒使 $H$ 平均至少为 $c a_R b_R$。即使普通二点极限没有调和性，W 也使所引判据的第一项趋零。由[磁场紧性](../../continuity/endpoint.md#方差单位和场)，沿任一列都可取子列作矩极限。盒指标按[分离窗的逼近](../../large-charge/oddchannel.md)用光滑窗逼近即可。三盒的体积均为 $\asymp R^3$，$H$ 各项非负，$M$ 的分母平方至多 $C R^6 a_R$。故 (2) 首行至少为 $c R^3 b_R$。次行至多 $C R^3 Y_R^{\rm sum}$，用[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)。对 (2) 作 Cauchy–Schwarz 得 (1)。

## 上指数二的前缀

设 $\log_2 X_{2^n}=(2-o(1))n$ 于一列 $n\to\infty$。若沿[普通半径](record.md#几乎所有普通半径)的集合 $\mathcal A_n$ 上所有趋于无穷的序列都有 $\operatorname{Var} V_{2^j}\to0$，则
$$
                \boxed{\qquad
                    \log_2 Y_{2^n}^{\rm sum}=o(n).
                 \qquad}                                           \tag{3}
$$
尤其对正振幅的全格距高斯自由场，条件方差集中不可能成立。因为[单链有序二访 (1)](../../large-charge/orderhit.md)给 $b_{2^n}=2^{-n+o(n)}$，与 (3) 矛盾。

为证 (3)，令 $y_j=\sum_{i=0}^j w_i\asymp Y_{2^j}^{\rm sum}$，由轴向不增有 $w_{i+1}\le8 w_i$。若 (3) 不成立，沿子列有 $\log_2 y_n\ge\delta n$，其中 $\delta>0$ 固定。取 $0<\gamma<\delta$。在 $2^{-\gamma j}w_j$ 上取自零开始的上纪录，至 $n$ 时必已有至少 $c_\delta n$ 个，因为最终最大值至少 $2^{(\delta-\gamma)n}/(n+1)$，每步倍率至多八。每个纪录均有
$$
     \frac{w_j}{y_j}\ge1-2^{-\gamma},\qquad
                b_{2^i}/b_{2^j}\le 2^{(3-\gamma)(j-i)/2}
                                                \quad(i\le j).
$$
这些纪录中至多 $o(n)$ 个不在 $\mathcal A_n$，故 (1) 与集中矛盾。若只知集中对[固定光滑非负窗](../traceaxis/tilt.md)成立，也能用于这里的指标盒。在相对厚度 $\epsilon$ 的边界层作近似，误差的方差至多 $C\epsilon$，由两点正性和固定倍数盒和比较得到。由[两种源界 (3)](../../os/angular.md#两种标号和自相关的消除)得到误差的四范数为 $O(\sqrt\epsilon)$，条件期望收缩即可。

(3) 控制整盒的历史总量。它仍允许二荷轴值在某些间隔下降很多，随后在很长的局部区间有 $b_{tR}/b_R\asymp1/t$，而 $w_j$ 相对 $y_j$ 一直很小。
