# 保留未投影的零次项得到正核

**研究推导，待复核。** 在[一侧次数的正交向量](score.md)中，把对侧所有负一次空间都保留，可以把核里的两个均值之积换成同一份实际次数的乘积均值。所得行走核关于任意 Gibbs 态的删点比逐项单调。以下给出正路径和上界，与[径向消耗](escape.md)使用不同的路径权。

## 固定图

用[原来的记号](score.md#公式)，$i,k$ 是一侧的无场点，集合记为 $E_0$。$j$ 是另一侧的任意点。记 $r_i=1/(n_i+1)$，$m_i=\mathbb E r_i$，定义对称矩阵
$$
     K_{ik}=\sum_j J_{ij}J_{kj}
                      \mathbb E[r_i r_k\mathbf1_{\{n_j=0\}}].
$$
各项包括 $i=k$。以 $m$ 表示相应对角矩阵，$G_E=(\langle\bar z_i z_k\rangle)_{i,k\in E_0}$，则
$$
    \boxed{\qquad 0\preceq K\preceq I-m G_E^{-1}m,\qquad
                    m\sum_{l\ge0}K^l m\preceq G_E .\qquad}          \tag{1}
$$
特别在最近邻格，$m_i$ 有只依赖 $\beta$ 的一致正下界，故任意有限集及任何边界下每点回返权的总和一致有界。

事实上用 $R_i=Q_i^*r_i A$，不附加原处用来消去交叉项的负一次项。仍有 $\langle R_i,\Phi_k\rangle/Z=m_i\mathbf1_{i=k}$。由[对易式](score.md#直接构造)，$R_i$ 的 Gram 矩阵除以 $Z$ 恰为 $I-K$，其中负项
$$
     -\sum_j J_{ij} J_{kj} Z^{-1}
                       \langle r_i A,P_{j0} r_k A\rangle
$$
给同一张表的三点均值。对角正项为一，使用
$(2n+1)/(n+1)^2+n^2(1/(n+1)-1/n)^2=1$，零次时按原约定。投影到全部 $\Phi_k$ 得第一式。$K$ 是逐 $j$ 的向量外积平均，故半正定，又因 $m_i>0$ 及 $G_E$ 正定，谱半径小于一。求逆得第二式。

## 全格删点的代价

以下取三维 XY，$m_*=0$，平移不变参考态 $\pi$ 和任意 Gibbs 态 $\eta$。给有限窗外固定自旋，在更小固定窗上应用上述联合 Gram 矩阵的正性，再取外角平均，就得真实 $G_E$ 和[次数律](degree.md)的 (1)。这里 $J_{ij}=\beta/2$ 于邻点。$m_i$ 的统一下界也可直接由积分 $m_i=\int_0^1 Z_\eta(t_i=t)\,dt$ 及有限能量得出，$Z_\eta$ 是[改平方半径的归一因子](escape.md#图和变化的半径)。

把矩阵改记为 $K^\eta,m^\eta$ 等，并定义
$$
    d_j=\frac{Z_\eta(t_j=0)}{Z_\pi(t_j=0)}-1\ge0,\qquad
     P^j_{ik}=J_{ij}J_{kj}\mathbb E_\pi[r_i r_k\mathbf1_{\{n_j=0\}}].
$$
$P^j$ 非负且半正定，$K^\pi=\sum_j P^j$。有逐项比较
$$
       m^\eta\ge m^\pi,qquad
       K^\eta_{ik}\ge K^\pi_{ik}+\sum_j d_j P^j_{ik}.              \tag{2}
$$
把 $r_i,r_k$ 分别写成 $\int_0^1 t^{n_i}\,dt$，重合时两份自变量相乘再代入。另把 $t_j$ 取零。由[改弱配分比的单调性](flow.md#删点与唯一性)，每个被积量满足所需比较。$m$ 的比较同样成立。

特别对一侧任意有限支撑实列 $u$，有
$$
      \sum_j d_j\left(\sum_{i\sim j} |u_i|\right)^2
         \le C_\beta\left(\|u\|_2^2-
                      \langle |u|, K^\pi |u|\rangle\right).
                                                                    \tag{3}
$$
直接用 (1)、(2)，且 $P^j_{ik}$ 在 $i,k\sim j$ 时由相同有限能量界有正常数下界。还可在右端括号内扣去
$$
       \sup_{0\ne f\ge0}
               \frac{\langle f,m^\pi |u|\rangle^2}
                         {\langle f,G^\pi f\rangle},
$$
上确界对同一侧非负有限支撑列作。确实由 (1) 第一式及 Cauchy 可以先扣除 $\eta$ 下的量，再用 $m^\eta\ge m^\pi$ 和[任意外角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)给分母的上界。在取上确界前允许把 $u$ 的支撑扩充到也包含 $f$。

另有不同的检验。令
$$
      R=\sum_{l\ge0}(K^\pi)^l,qquad
      B=\sum_j d_j P^j .
$$
$R$ 在全格逐项取递增极限，所有对角元一致有界，非对角元由 Cauchy 同样有界。任意非负有限支撑 $f$ 在同一侧满足
$$
      \boxed{\quad
      \langle m^\pi f,(R+R B R)m^\pi f\rangle
                            \le \langle f,G^\pi f\rangle .
                      \quad}                                       \tag{4}
$$
先在同一侧有限集计算，$K^\eta$ 的所有路径包含按 $K^\pi$ 的项及其中恰好一处换成 $B$ 的项。按 (1) 第二式及逐项比较即可。各项非负，有限集增长得全格式。保留任意多次插入也一样。

## 参考图的严格余量

在 $0<\beta\le\beta_c$，$K^\pi$ 的行和严格小于一。确实平移不变及有限支撑截断先给行和至多一。若取等号，$K^\pi$ 就是平移不变的对称有限步长随机游走核。由独立增量的二阶矩，对半径 $l$ 的盒内点指示表 $f$，有
$$
               \langle f,R f\rangle\ge c_\beta l^5 .
$$
只需对内半盒中各点累加前 $c_\beta l^2$ 步，步数足够小时落在原盒中的概率至少一半。但[普通二点严格幂](../xy/endpoint.md)给 $\langle f,G^\pi f\rangle\le C l^{6-p}$，$p>1$，与 (4) 矛盾。

因此 (3) 自身尚允许在全部格点上有同一个足够小的正 $d_j$。不能将这张确定图的重复访问权当成[真实删弱路](escape.md)的重复停留积分。
