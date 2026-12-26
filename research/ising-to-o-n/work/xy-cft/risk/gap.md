# 固定剂量的谱隙与稀有事件

采用[独立交错号](mask.md)的全格距假设与[后验双抽样](lower.md)的记号。$q_t$ 表给定报告后独立抽两份全格自旋所得密度，相对两份独立先验 $\mu^2$ 计算。它定义正自伴 Markov 算子 $Q_t$。报告可以取壳内完整高斯或独立保留交错真号，**掩膜参与平均**。以下为研究推导，待复核。

## 密度的全部有限阶

对每个 $t$ 固定及 $1\le j<\infty$，有
$$
       \sup_a\int(q_t^j+q_t^{-j})\,d\mu^2<\infty,\qquad
       \|q_t^{\rm Gauss}-q_t^{\rm bit}\|_{L^j(\mu^2)}
                       \longrightarrow0 .                            \tag{1}
$$
负幂取[重叠下界 (1)](lower.md#两个完整样本的密度)。说明正幂只需控制单份报告密度的负矩。以 $L_x$ 表给定配置 $x$ 的似然，$p=\int L_x\,d\mu(x)$ 为报告密度，参考 $\nu$ 在高斯时为纯噪声，在符号时为**直接的独立删点与公平号**。后者不重复同一点，参考的全部可能结果均有严格正概率。由[磁张量与报告](../arm/moment.md#全阶与报告)和[稀疏真号的负矩](../channel/erasure.md#自由圆周自旋)，$\int p^{-h}\,d\nu$ 对每个固定 $h>0$ 一致有界。

记 $K(x,y)=\int L_xL_y\,d\nu$。高斯的 $K$ 是[磁重叠](lower.md#两个完整样本的密度)的指数。直接删点在第 $i$ 点的 Gram 因子为 $1+q_aR_i(x)R_i(y)$，故
$$
         K(x,y)\le\exp\left(q_a\sum_i R_i(x)R_i(y)\right).
$$
两类 $K$ 的任意正矩均一致有界，后者用 $q_a\le\pi^2t/(8c_a)$ 及[混合矩](mask.md#混合符号矩)。任取 $h>j$，由 Hölder，
$$
         q_t(x,y)\le K(x,y)^{1-1/h}
                        \left(\int L_x L_y p^{-h}\,d\nu\right)^{1/h}.
$$
括号在 $\mu^2$ 下的均值为 $\int p^{2-h}d\nu$。再用 Hölder 得 $q_t$ 的 $j$ 阶界。由[同剂量总变差](mask.md#结论)和更高阶一致界插值得到 (1)。特别是两重抽样算子的差在 Hilbert–Schmidt 范数趋零。

## 稀有事件和全部平方可积检验

若 $Z$ 表报告，$B$ 为任意先验事件，$j>2$，则
$$
    \frac{\|\mathbb E[\mathbf1_B\mid Z]\|_2^2}{\mu(B)}
                 \le C_{t,j}\,\mu(B)^{1-2/j}.                       \tag{2}
$$
分子即为 $\int_{B\times B} q_t\,d\mu^2$。同理对任意 Hilbert 空间值 $F$ 有
$$
  \|\mathbb E[F\mid Z]\|_2^2
      \le C_{t,j}\left(\int \|F\|^{j/(j-1)}\,d\mu\right)^{2(j-1)/j}.
                                                                    \tag{3}
$$

存在 $\kappa_t>0$ 不依赖格距，满足
$$
       \boxed{\qquad
       \mathbb E\|F-\mathbb E[F\mid Z]\|^2
                   \ge\kappa_t\,\mathbb E\|F-\mathbb EF\|^2
                   \qquad(F\in L^2(\mu)).\qquad}                    \tag{4}
$$
只需证明中心化实值、二范数一的情形。将 $F$ 截在 $[-M,M]$ 得 $G$，令 $H=F-G$。由 (3) 取 $j=4$，
$$
         \|\mathbb E[H\mid Z]\|_2\le C_t M^{-1/2},\qquad
                                      |\mathbb EG|\le1/M .
$$
取 $M$ 足够大。若 $\|G\|_2\le3/4$，则 $\|\mathbb E[F\mid Z]\|_2\le7/8$。否则 $\operatorname{Var}G\ge1/2$，对 $G/M$ 用[负矩下界 (4)](lower.md#无法以固定剂量恢复非退化量)。截断为一 Lipschitz，给定报告后的平方误差可用独立双抽样之差的平方均值表示，故 $F$ 的误差不小于 $G$。得 (4)。

同一截断还将[掩膜风险 (3)](mask.md#结论)加强为
$$
        \sup_{\|F\|_{L^2(\mu)}\le1}
           \mathbb E_M|R_{P,M}(F)-R_G(F)|\longrightarrow0.             \tag{5}
$$
这里 $M$ 改指符号保留集，$G$ 改指高斯报告。确实，只需比较两种预测的平方范数，因为先验二阶矩与掩膜独立。先把 $F$ 投到半径 $D$ 的闭球，余项的两个预测二范数按 (3) 都是 $O_t(D^{-1/2})$。给定掩膜的预测平方范数差在取绝对值后再平均，仍可用 Cauchy 得到同一误差。对有界部分用已知比较，再送 $D\to\infty$。

(2) 与[稀有事件的真外部检验](../mirror/rare.md)形式相近，此处给定的是固定剂量报告。未取得对无噪真外部的一致常数。若固定一份非空掩膜后再选择检验，单枚已读位就是零预测损失的非平凡变量，不能按这个次序使用 (4)、(5)。
