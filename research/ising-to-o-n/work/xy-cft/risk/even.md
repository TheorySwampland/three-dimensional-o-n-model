# 有噪磁表在闭半圆外角下只付一荷与二荷

**格点推导，待复核。** 在[闭半圆外角](half.md)的任意有限图，读一批真实单点高斯报告 $Y_i=\sqrt{\lambda_i}s_i+N_i$，$N_i$ 是独立标准二维高斯，$\lambda_i\ge0$ 可不等。$p_\eta,p_+$ 为实际外角及全部对齐时的报告密度，均相对于纯噪声 $\gamma$。$p_+^{[A]}$ 表把精度全部乘 $A$。记
$$
      d_1=\left(\sum_i\lambda_i m_i^2\right)^{1/2},\qquad
      d_2=\left(\sum_{i,j}\lambda_i\lambda_j M_{ij}^2\right)^{1/2}
                        \le d_1^2 .
$$
$m_i=E_+z_i,\ M_{ij}=E_+z_i z_j$，对齐到第一轴正向。令 $\mathcal P$ 为将全部报告**一起**作两内部坐标的符号平均，即独立选择第一色和第二色的公共正负号，并在整表上实施。$p_+$ 和 $p_\eta$ 在任意共同坐标系下比较，实际外角只需存在某个闭半圆容纳它们。

对每个 $1\le p<\infty$，有只依赖 $p$ 的 $A,C$ 使
$$
 \boxed{\begin{aligned}
       \|\mathcal P(p_\eta-p_+)\|_{L^p(\gamma)}
               &\le C d_2 \|p_+^{[A]}\|_{L^2(\gamma)},\\
       \|p_\eta-p_+\|_{L^p(\gamma)}
               &\le C d_1 \|p_+^{[A]}\|_{L^2(\gamma)} .
 \end{aligned}}                                                     \tag{1}
$$
第一式直接控制任意公共符号不变的实验统计。第二式同时包括奇的报告函数，不需要对条件密度取导数。右边唯一的高精度代价取自一份已经对齐的真实模型。

## 留下两条同号场路

对 $n$ 个有序标签 $i_1,\ldots,i_n$，位置可重复，记
$$
        C_\epsilon=E_+\prod_{j=1}^n z_{i_j}^{\epsilon_j},
       \quad L_\epsilon=E_\eta\prod_{j=1}^n z_{i_j}^{\epsilon_j},
       \quad R_n=\sum_\epsilon C_\epsilon=2^n E_+\prod_j X_{i_j}.
$$
$\epsilon_j=\pm1$，$R_0=1$。有
$$
 \begin{aligned}
     \sum_{\epsilon:\,|\sum\epsilon_j|\ge1} C_\epsilon
                &\le 2\sum_j m_{i_j} R_{n-1}^{\widehat j},\\
     \sum_{\epsilon:\,|\sum\epsilon_j|\ge2} C_\epsilon
                &\le 2\sum_{j<k} M_{i_j i_k}
                                             R_{n-2}^{\widehat j\widehat k}.
 \end{aligned}                                                       \tag{2}
$$
上标表示删去指定标签。采用[复荷的实色配对](../pressure/local.md#一次出现的盒子)及[抽路后的逐点削弱](../arm/vacuum.md#记号与抽路)。同号腿不能直接配对，异号相接给二，通场给一。故净荷绝对值至少二的每项都能选出两个同号标签，各自通到场端。固定这两个标签及其符号后先抽这两条路，在每一份剩余图上把未抽标签的磁矩用未削弱的同一磁矩上盖，因所有标签与非负场可合在一张带幽灵点的零场图上用 Ginibre 增边，逐点余振幅至多一。留下的两条通场路径的总质量恰为 $M_{i_j i_k}$，因为双同号的完整读数也只有这种配对。其余标签任取正负，再对两种同号选择求和，得到第二式。第一式只需抽一个标签。

## 整个张量

对报告信号 $U_i=\sqrt{\lambda_i}s_i$ 写 $T_n^\eta=E_\eta U^{\otimes n}$，$T_n^+$ 类似。用同一个符号 $\mathcal P$ 作用于坐标张量。在第 $n$ 阶张量中乘入 $\prod_j\sqrt{\lambda_{i_j}}$，并对所有标签表求平方和，则 $R_n$ 的所得范数至多为
$$
                             r_n=2^n\|T_n^+\|_{\rm HS}.
$$
由任意外角对齐比较 $|L_\epsilon|\le C_\epsilon$。当 $n$ 偶时，按[高阶中性词](half.md#高阶中性词)并对非中性项直接用上述比较，有
$$
        \sum_\epsilon (C_\epsilon-\Re L_\epsilon)
           \le 4\sum_{\epsilon:\,|\sum\epsilon_j|\ge2} C_\epsilon
           =:D_n .
                                                                    \tag{3}
$$
确实中性项在共同转动下不变，可先转到 $X$ 投影非负，按该文 (4) 前的**亏损总和**支付两倍非中性和，再用两倍支付当前坐标系的非中性项。无需对每个中性词重新付一次总和。

实分量磁矩展开成 $L_\epsilon$ 的线性组合，每个系数模为 $2^{-n}$。$\mathcal P$ 只保留每色次数均为偶数的分量，其系数都是实数，故差的每个分量至多 $2^{-n}D_n$。对未经投影的差，使用
$$
      \sum_\epsilon |C_\epsilon-L_\epsilon|
                       \le\sqrt{2R_nD_n}
$$
由 $|C_\epsilon-L_\epsilon|^2\le2 C_\epsilon(C_\epsilon-\Re L_\epsilon)$。代入 (2)，位置求和时对平方根的乘积用 Cauchy，即得
$$
 \begin{aligned}
  \|\mathcal P(T_n^\eta-T_n^+)\|_{\rm HS}
                    &\le C n^2 d_2 r_{n-2},\\
  \|T_n^\eta-T_n^+\|_{\rm HS}
                    &\le C n\sqrt{d_2 r_{n-2}r_n}\qquad(n\ge2\text{ 偶}).
 \end{aligned}                                                       \tag{4}
$$
$n$ 奇时投影为零，不投影则用 (2) 第一式，给
$$
                  \|T_n^\eta-T_n^+\|_{\rm HS}
                              \le C n d_1 r_{n-1}.                 \tag{5}
$$

## 高斯报告和显式费用

在标准高斯下第 $n$ 阶 Hermite 分量的二阶范数为对应张量范数除以 $\sqrt{n!}$，参见[磁报告的张量展开](../arm/moment.md#全阶与报告)。符号投影相容。于是
$$
            r_k\le (2/\sqrt A)^k\sqrt{k!}\,\|p_+^{[A]}\|_2 .
$$
用高斯超收缩，各项再付 $(1\vee(p-1))^{n/2}$。若 $A>16(1\vee(p-1))$，则 (4)、(5) 除以 $\sqrt{n!}$ 后绝对可和，由 $\sqrt{d_2}\le d_1$ 得 (1)。对报告值先取至多固定次普通导数再取 $L^p$ 的 Hilbert–Schmidt 范数也成立，此时常数另依赖导数阶。因为一次导数把 $n$ 阶 Hermite 范数乘 $\sqrt n$，阶数降一，新增的多项式因子仍可和。

给一个只用二点和一荷的估计。以 $G^0$ 记撤去外场后同图内部点积二点，置
$$
       B_{ij}=\sqrt{\lambda_i\lambda_j}\,G^0_{ij},\qquad
             a_i=\sqrt{\lambda_i}\,m_i .
$$
若 $2A\|B\|_{\rm op}<1$，则
$$
  \boxed{\quad
    \|p_+^{[A]}\|_2^2
          \le\det(I-4A^2 B^2)^{-1/2}
                \exp\left(2A\,a^\top(I-2A B)^{-1}a\right).
         \quad}                                                     \tag{6}
$$
事实上，对齐时任一实分量矩的模不超过同一组第一色矩，由复荷展开对系数取绝对值得到。再逐条抽路，通场付 $m_i$，第一色标签互配费用至多为撤场点积 $G^0_{ij}$，见[指定标签的抽取](../pressure/local.md#一次出现的盒子)。这正被均值 $a$、协方差 $B$ 的一份实高斯 $X$ 的普通矩上盖，权已乘入。对所有颜色求平方和时至多付 $2^n$。故左边按次数求和至多为 $E\exp(2A X\cdot X')$，$X'$ 为独立副本。对和与差作正交分解便得 (6)。

特别在 $d_1+\|B\|_{\rm HS}\le C_*$ 且 $2A\|B\|_{\rm op}\le1-\eta$ 的几何里，(1) 两个费用的额外乘子均一致有界。以足够小固定精度开始时，这个结论不需要先给出整张强报告表的负矩。大精度下的 (1) 仍须控制对齐模型的似然平方和。
