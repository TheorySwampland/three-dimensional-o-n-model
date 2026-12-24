# 振幅的 Appell 多项式到真平面的全部固定阶预测

**研究推导，待复核。** 取[振幅生成树界](tree.md#模型和结论)的模型和二荷纪录，特别是三维最近邻 $N=3,4$ 在周期磁化率端点 $\beta_*$ 的全格态，$1<\rho<3/2$。XY 也可用该页的选择。不假设磁场 Wick。记 $n=R^3,\ b=b_R,\ Y=n b^2$。取 $I$ 为边长 $O(R)$ 的格盒，在一张真坐标平面 $\Pi$ 的一侧，间距至少 $cR$。写 $\Theta$ 为平面反射。

## 结论

在有限位置表上定义原图的 Appell 多项式
$$
        \mathcal A(q,t)=
             \frac{\exp(\sum_i t_i q_i)}
                  {\mathbb E_\mu \exp(\sum_i t_i q_i)},\qquad
        A_{\mathbf i}=\partial_{i_1}\cdots\partial_{i_k}
                                        \mathcal A(q,0).
$$
每枚标号分别求导，允许重复位置。$k>0$ 时 $A_{\mathbf i}$ 均值为零，首两阶为 $q_i$ 与 $q_i q_j-\mathbb E q_i q_j$。这里分母使用实际振幅律，不能把它直接换成同协方差高斯律的矩母函数。

对每个固定 $k\ge1$，有
$$
          \boxed{\qquad
         \frac1{Y^k}\sum_{\mathbf i\in I^k}
              \|\mathbb E_\mu[A_{\mathbf i}\mid\Pi]\|_2^2
                              \le C_k .
                   \qquad}                                         \tag{1}
$$
$k\ge2$ 时，将求和限制到至少两枚位置相距不超过 $l$，$1\le l\le R$，右侧可换为 $C_{k,\alpha}(l/R)^\alpha$，其中 $0<\alpha<3-2\rho$。同一结论适用于给定 $\Pi$ 远侧的全部真自旋，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)。

## 一张镜面只留下跨面的块

由反射平方，
$$
 \begin{aligned}
   \|\mathbb E[A_{\mathbf i}\mid\Pi]\|_2^2
        &=\mathbb E[A_{\mathbf i} A_{\Theta\mathbf i}]\\
        &=\sum_{\mathcal P}\prod_{B\in\mathcal P}
                         \kappa(q_x:x\in B),
 \end{aligned}                                                       \tag{2}
$$
其中 $\mathcal P$ 遍历 $2k$ 枚标号的分拆，每个块都至少含一枚原标号和一枚镜像标号。确实将两侧的 $\mathcal A$ 在同一次期望下相乘，取期望后再取对数，分母消掉只含一侧标号的全部累积量。重新取指数再求混合导数即得 (2)。这一步不需要每个跨面累积量逐项为正。

在原侧按距离至多 $u$ 连边，记分量数 $N_u$，位置距离仍下截一、上截 $R$。对 $u<c'R$，$c'$ 固定充分小，每个跨面块在这个尺度都有至少两个分量。故[逐层费用](tree.md#逐层的费用)中的根指示为零。将各块的分量数相加，不少于全表的 $2N_u$。于是整项费用的层指数至多 $2(k-N_u)$。其余 $u\in[c'R,R]$ 只有固定的对数长度。

令 $\mathcal T_{\mathbf i}$ 为原侧标号的一个最小生成树，$d_e$ 为边的截断距离，$d_*=\min_e d_e$。综合 (2) 和[生成树界 (1)](tree.md#模型和结论)，对任意 $\epsilon>0$ 有
$$
         \|\mathbb E[A_{\mathbf i}\mid\Pi]\|_2^2
           \lesssim_{k,\epsilon}
              b^{2k}(R/d_*)^\epsilon
                    \prod_{e\in\mathcal T_{\mathbf i}}(R/d_e)^{2\rho}.
                                                                    \tag{3}
$$
各块的微小损失可先分摊，跨面距离不足 $R$ 时只多固定倍数。$k=1$ 时直接按轴值比较得 $O(b^2)$。

## 位置求和和任意空间权

把 (3) 的右侧放大为对全部标号树的和，再将最短距离额外费用放在一条最短边上。给定该边，其余边按树上逐叶求和，每次付 $C n$，因为 $2\rho<3$。最短边若要求距离至多 $l$，则付
$$
                     C n(l/R)^{3-2\rho-\epsilon}.
$$
这是对三维距离壳直接求和，包括重合位置；可先取 $l<R$，$l=R$ 时用整盒界。最后根位置付 $C n$。取 $0<\epsilon<3-2\rho-\alpha$，即证 (1) 及对角幂尾。

例如对给定 $\Pi$ 后选取的任意实空间权 $v_{\mathbf i}(\Pi)$，若逐样本 $\sum v_{\mathbf i}^2\le1$，则
$$
        \left\|Y^{-k/2}
             \sum_{\mathbf i\in I^k} v_{\mathbf i}(\Pi)
                            \mathbb E[A_{\mathbf i}\mid\Pi]\right\|_2
                            \le C_k^{1/2}.
$$
若只用靠近对角的权，也有相应平方根幂尾。常数只对每个固定阶有限，(1) 尚不提供全阶指数级数的可和性。
