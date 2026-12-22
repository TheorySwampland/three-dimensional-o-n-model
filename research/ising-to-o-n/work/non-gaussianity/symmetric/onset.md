# 确定剂量下二阶响应的出现时刻

**研究推导，待复核。** 这里保留预先指定的精度，不引入自适应报告。与[秩检验](rank.md)相比，结论控制的平方和更大，但不去掉大奇异值。取[平衡纵场](fisher.md)的 $M,t$，令 $P=M-\mathbb E_t M$ 为该磁场参数的得分。也可以直接用零场和[原始径向读数](initial.md) $P=F-G-\mathbb E(F-G)$。这两种情形在读报告前均有
$$
                 \operatorname{Cov}(P,q_i)=0\qquad(i\in I).
$$
下文的先验期望在指定的磁场中计算。读对应的布朗报告，速率矩阵 $r$ 对角，$r_i=1/Y_R$，报告时刻 $s$ 等于[信息下界](fisher.md#结论)中的 $\tau$。写 $\mathbb E_s$ 为给定截至 $s$ 的报告后取条件均值，
$$
       c_i(s)=\operatorname{Cov}_s(P,q_i),\quad
       \mathcal K_{ij}(s)
          =\mathbb E_s[(P-\widehat P)(q_i-\widehat q_i)(q_j-\widehat q_j)],
       \qquad K_s=\sqrt r\,\mathcal K(s)\sqrt r .
$$

## 正概率的必要下界

沿有 W 和带空带快纪录的同一列。对给定的 $t>0$ 或上述零场径向读数，存在 $a>0$，使每个固定的 $\tau>0$ 满足
$$
 \boxed{\qquad
       \liminf_R\Pr\left\{\tau\int_0^\tau\|K_s\|_{\rm HS}^2\,ds
                                      \ \ge\ a\right\}\ge a .
       \qquad}                                                      \tag{1}
$$
但 $\|K_0\|_{\rm HS}$ 有界，由[平衡场二次上界](quadratic.md#二阶上界)或[零场二访](initial.md#初始能量有界)。因此在任意充分短的区间 $[0,\tau]$ 迫使某处出现 $\gtrsim 1/\tau$ 的 Hilbert–Schmidt 范数，概率下界一致。

确实，存在不依赖 $\tau$ 的 $b>0$，使 $\liminf_R\mathbb E\widehat P_\tau^2\ge b$。有场情形直接用[得分信息 (1)](fisher.md#结论)。零场情形由[两块投影 (1)](projection.md#单次报告)，采用其中恒定 $w$ 和 $r_i=|I|w_i^2\asymp1/Y_R$，调整时间常数即可。具体地，$\operatorname{Var}\widehat J$ 有正下界，而
$$
    \operatorname{Var}\widehat P=\operatorname{Var}\widehat F+
       \operatorname{Var}\widehat G-2\operatorname{Cov}(\widehat F,\widehat G)
      \ge c\operatorname{Var}\widehat J-2D.
$$
后一情形甚至允许 $\tau$ 随图变化，只须 $\tau\ge C_\ell\Delta$。

令 $\sigma\le\tau$ 为 $\int_0^s\|K_u\|_{\rm HS}^2du$ 首达 $\epsilon/\tau$ 或读到 $\tau$ 时停止。按[报告鞅 (1)](adaptive.md#振幅和旋转)，$\sqrt r\,c$ 的漂移为
$-\sqrt r C\sqrt r\,(\sqrt r\,c)$，扩散矩阵为 $K_s$，$C$ 为后验振幅协方差。漂移在平方范数上非正，所以
$$
   \mathbb E|\sqrt r\,c(s\wedge\sigma)|^2\le\epsilon/\tau,\qquad
   \mathbb E\widehat P_\sigma^2
              =\mathbb E\int_0^\sigma|\sqrt r\,c(s)|^2\,ds\le\epsilon .
$$
两处都用了起点为零。$\widehat P_\tau$ 的四阶矩被先验四阶矩一致控制，故
$$
     \mathbb E\widehat P_\tau^2\le
             \epsilon+C\Pr\{\sigma<\tau\}^{1/2}.
$$
取 $\epsilon<b/2$ 即得 (1)。

## 一个等价的弱可观测性检验

下式对任意中心化且四阶矩一致有界的试验列成立，仍要求读报告前 $c(0)=0$，允许 $\tau>0$ 随列改变。以 $\Phi(s,u)$ 为沿实际报告的矩阵常微分方程
$$
       \partial_s\Phi(s,u)=-\sqrt r C(s)\sqrt r\,\Phi(s,u),\qquad
                              \Phi(u,u)=1
$$
的解。只需在演化时间 $s>u$ 用此方程。定义
$$
       J_s=\int_0^s K_u\,dW_u,\qquad
       L_s=J_s-\int_0^s\Phi(s,u)\sqrt r C(u)\sqrt r\,J_u\,du,
$$
其中 $W$ 是创新布朗运动。则
$$
 \boxed{\qquad
      \mathbb E\widehat P_\tau^2\longrightarrow0
           \quad\Longleftrightarrow\quad
      \int_0^\tau |L_s|^2\,ds\longrightarrow0\quad\text{依概率}.
       \qquad}                                                      \tag{2}
$$
的确，先减去 $J_s$，对剩下的有限变差方程用变常数，得 $L_s=\sqrt r\,c(s)$。这一步没有把含未来 $C$ 的 $\Phi(s,u)$ 放入 Itô 积分。于是右侧是 $\widehat P$ 鞅的平方变差。一个方向用等距，反向在平方变差达 $\epsilon$ 时停下，沿用第四矩的估计即可。若删掉漂移，$\tau\int_0^\tau\|K_s\|_{\rm HS}^2ds$ 依概率趋零仍充分，由前节的停止证明直接得到。没有把未经演化压缩的这项当成必要条件。
