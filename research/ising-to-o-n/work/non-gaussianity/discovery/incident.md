# 三阶累积量从点到远点对的算子

**研究推导，待复核。** 在[零场短报告](mode.md)中考察从一个格点到一对格点的矩阵。这里不用磁窗作第三槽。用当前两点函数给每对位置定权，再加一项对线性量三次方的费用，矩阵的算子范数在每一份报告上都不超过绝对常数。但在 W 下必须有正概率在 $T\to0$ 前积累正的平方和，任意删去 $o(1/T)$ 个最大的奇异值后仍然如此。

## 单次后验的算子上界

取任意有振幅格条件的后验，$C_{ij}$、$\kappa_{ijk}$ 为当前振幅协方差与三阶累积量。$w_i>0$，$H=\sum w_i q_i$，写 $H^\circ=H-\widehat H$。取
$$
      v_i=(Cw)_i+w_i/r_i+c_i^{(H^\circ)^3},\qquad
                      \lambda_i\le w_i/v_i .
$$
一次取协方差时把 $\widehat H$ 当常数。$c_i^{(H^\circ)^3}\ge0$，且
$\sum w_i c_i^{(H^\circ)^3}=\mathbb E_s(H^\circ)^4$。故当 $\sum w_i^2/r_i=1$ 且 $\lambda_i=w_i/v_i$ 时，均值下的逆速率费用至多 $1+\mathbb E H^2+16\mathbb E H^4$。

给任意一组有序点对 $E$ 和非负数 $b_{ij}$，定义行 $(i,j)\in E$、列 $k$ 的矩阵
$$
      \mathcal M_{ij,k}
       =\sqrt{\frac{w_i w_j\lambda_k}{C_{ij}+b_{ij}}}\,
                        \kappa_{ijk} .
$$
分母为零时取零。这些行也可依历史选择。则
$$
               \boxed{\qquad
                 \|\mathcal M\|_{\rm op}^2\le 4/3 .
                      \qquad}                                       \tag{1}
$$

**证明。** 给定当前历史后取振幅的两个独立副本，$\Delta q=q-q'$，$\Delta H=H-H'$。给定每点无序对后，交换符号有格条件并全反号对称，故 $\mathbb E[\Delta q_i\Delta q_j\mid\text{无序对}]\ge0$，同[无序对的符号](gap.md#一张非负密度)。对任意单位向量 $x$，取 $P=\sum x_k\sqrt{\lambda_k}(q_k-\widehat q_k)$，则
$$
 \begin{aligned}
   C_{ij}&=\tfrac12\mathbb E_s[\Delta q_i\Delta q_j],\\
   \sum x_k\sqrt{\lambda_k}\kappa_{ijk}
     &=\tfrac12\mathbb E_s[(P+P')\Delta q_i\Delta q_j].
 \end{aligned}
$$
因为 $P+P'$ 只读无序对，可对上述非负权作 Cauchy，零分母也给零分子。再对全部点对求和就有
$$
 \begin{aligned}
    \|\mathcal M x\|_2^2
      &\le\tfrac12\mathbb E_s[(P+P')^2(\Delta H)^2]\\
      &=\tfrac12\mathbb E_s[(H^\circ+(H')^\circ)^2(P-P')^2].
 \end{aligned}
$$
交换和与差的等号只用中心化，两边同为
$\mathbb E_s[P^2(H^\circ)^2]+\mathbb E_s P^2\,\mathbb E_s(H^\circ)^2-2(\mathbb E_s PH^\circ)^2$。

记 $B_{ij}=\tfrac12\mathbb E_s[(H^\circ+(H')^\circ)^2\Delta q_i\Delta q_j]$。则 $B$ 逐项非负。对两个中心量的立方差展开，得 $B w\le(4/3)c^{(H^\circ)^3}$，余项的符号来自 $\mathbb E_s[\Delta q_i(\Delta H)^3]\ge0$。这也是[三次方的行和](../symmetric/rank.md#对每个后验的算子界)的中心化版本。按正向量检验 $\|\sqrt\lambda B\sqrt\lambda\|_{\rm op}\le4/3$，即得 (1)。

## 时间积分

现在回到[零场短报告](mode.md)，$w_i=w$、$r_i=r$，$\lambda_i=w/v_i$，$b_{ij}=b_R^2$，$E=\{(i,j)\in I^2:|i-j|\ge\epsilon R\}$。$D/T\to0,\ T\to0$。存在固定 $\epsilon,c>0$，使任取 $l=l_R$ 且 $lT\to0$ 都有
$$
 \boxed{\quad
   \liminf\Pr\left\{\int_0^T
                 \sum_{j>l}\sigma_j(\mathcal M(s))^2\,ds\ge c\right\}
                                                    \ge c .
       \quad}                                                        \tag{2}
$$
这里 $\sigma_j$ 按不增次序取奇异值。起点的平方和在三分量快纪录上为 $O_\epsilon(1)$，由 $\lambda_k\le r$、分母至少为 $b_R^2$ 和[初值 (1)](origin.md)直接得出。四分量时起点矩阵为零。

记 $z=C_{ij}(0)$，对 $x\ge0$ 使用
$$
    f_z(x)=\frac{(x-z)^2}{x+z+b_R^2},\qquad
    |f_z'|\le3,\qquad 0\le f_z''(x)\le8/(x+b_R^2).
$$
写 $A(s)=\sum_E w^2 f_{C_{ij}(0)}(C_{ij}(s))$。按[协方差变化 (5)](mode.md#协方差的空间变化)取 $\epsilon$ 足够小，有 $\Pr\{A(\sigma)\ge c_1\}\ge 1/2$，其中 $\sigma$ 是独立均匀时刻。确实 Cauchy 给
$$
       V_\epsilon(s)^2\le A(s)
                 [\operatorname{Var}_s H+1+n^2 w^2 b_R^2] ,
$$
括号在 $\sigma$ 时依概率有界。对任意停时 $\tau\le T$，由[协方差演化 (3)](column.md#证明)及 Itô 公式，
$$
       \mathbb E A(\tau)
           \le 3T+4\,\mathbb E\int_0^\tau
                               \|\mathcal M(s)\|_{\rm HS}^2\,ds .
$$
取 $\tau$ 为 $\sigma$ 与平方和积分首达小固定数 $\delta$ 的时刻中的较早者，允许一开始加入独立时刻。故平方和积分在终时超过或等于 $\delta$ 的概率有正下界。最后由 (1)，沿任意路径删掉前 $l$ 项至多付 $4lT/3$，得到 (2)。

式 (1) 也适用于[逐列减速](column.md)再加入本页三次方费用的实验。该实验把协方差运动限制在小量内，(2) 用的是**未做**逐列减速、仍有逆速率预算的实验。这两条结论不在同一条历史上相减。
