# 删去标记点后仍能估计该点的导数

研究推导，待复核。对铁磁 Ising 的二点，用两个副本的同号区和异号区，可将任意偶数条外腿对二点的协方差用其中两条控制。这使[全表温标](gradient.md)的每个正权关于其**本点**的平方模有统一对数导数界，允许将该点完全删去。下面的二点要求也包括连到共同场点的一阶矩。

## 二腿对多腿

取任意有限无场铁磁 Ising 图，记 $\sigma_T=\prod_{x\in T}\sigma_x$，$T$ 为标签表，位置允许重复。对 $B=\{u,v\}$ 和任意偶数枚标签 $T$，
$$
      \boxed{\quad
     0\le\operatorname{Cov}(\sigma_B,\sigma_T)
          \le\sum_{\{i,j\}\subset T}
                     \operatorname{Cov}(\sigma_B,\sigma_i\sigma_j).
             \quad}                                                  \tag{1}
$$
求和按无序标签对。允许非负外场，只要把每个奇次单项式补一枚共同场点的标签。

先记一个通常的配对上界。在无场图中 $D$ 有奇数枚标签时，
$$
         \langle\sigma_u\sigma_D\rangle
                   \le\sum_{i\in D}\langle\sigma_u\sigma_i\rangle .
$$
事实上在自由 FK 图上，左边的非零条件均值要求每个簇含偶数枚标签，故 $u$ 所在簇还要含 $D$ 中的一枚。右边各项正是相应的连接概率。

取两份独立符号，给定同号区和异号区的划分。第一份在两个区域上独立，都是内边加倍、无场的自由 Ising。第二份在异号区反号，其余相同。把协方差写成两差之积的均值的一半。只有 $u,v$ 分属两区且 $T$ 在每区均有奇数枚标签时才有贡献。此时条件贡献为二乘两区内各自的一根对奇数枚的矩的乘积，均非负。对两区各用一次上界，得到二乘所有跨区标签对的两个二点的乘积之和。在同一划分下，这正是 (1) 右侧的条件贡献。对其它划分右侧仍非负。若 $u=v$ 则两边均为零。

## 星形变量

将一个点 $i$ 的符号拿掉，余图仍为无场铁磁图。本点接回时加入
$$
           \sqrt q\,\sigma_i A,\qquad
          A=\sum_x a_x\sigma_x,\quad a_x\ge0,\quad
                        \sum_x a_x\le L,\qquad 0\le q\le1 .
$$
记 $F(q)$ 为下列任一测试的均值，
$$
              \sigma_u\sigma_v\quad(u,v\ne i),\qquad
                      \sqrt q\,\sigma_i\sigma_v\quad(v\ne i).
$$
有常数只依赖 $L$ 使
$$
   \boxed{\quad
       e^{-L^2 q}F'(0)\le F'(q)
               \le(\cosh L+\tfrac L2\sinh L)F'(0),
                 \qquad |F''(q)|\le C_L F'(q) .\quad}               \tag{2}
$$
特别地，右侧为零时整个函数为常数。令 $\langle\cdot\rangle_0$ 为余图的均值，
$Z(q)=\langle\cosh(\sqrt q A)\rangle_0$。由[同一尺度的系数比较](gradient.md#抬高任意一个数字)，$Z^2 F'$ 有非负系数。因 $Z(q)\le e^{qL^2/2}$，得到下界。

第一种测试取 $B=\{u,v\}$，有
$$
      Z(q)[F(q)-F(0)]
          =\sum_{n\ge1}\frac{q^n}{(2n)!}\,
                          \operatorname{Cov}_0(\sigma_B,A^{2n}).
$$
右侧全非负。由 (1)，第 $n$ 项的系数至多
$$
  \frac{\binom{2n}{2}L^{2n-2}}{(2n)!}
                 \operatorname{Cov}_0(\sigma_B,A^2)
                      =\frac{L^{2n-2}}{(2n-2)!}\,F'(0).
$$
第二种测试有 $F(0)=0$，$Z F=\sqrt q\langle \sigma_v\sinh(\sqrt q A)\rangle_0$。用一根对奇数枚的配对上界，$q^n$ 的系数至多
$$
       \frac{(2n-1)L^{2n-2}}{(2n-1)!}\langle\sigma_v A\rangle_0
                    =\frac{L^{2n-2}}{(2n-2)!}\,F'(0).
$$
两式微分后因 $Z\ge1,\ Z'\ge0$ 即得 (2) 上界。再微分一次，分子的前两阶导数和函数值均至多 $C_L F'(0)$，$Z$ 的前两阶导数有一致上界，结合下界即得末式。

## 温标中的权

取[温标定义](gradient.md#读数)中的 $f_R,w_i,W,U$。有
$$
         |\partial_{q_i}w_i|\le C w_i,\qquad
          w_i(q)\asymp w_i(q_{\ne i},0),                            \tag{3}
$$
只读固定温区间，与盒长、其余平方模无关。确实对场从零积分 $m_v$，每个一阶矩先接到场点，恰好是 (2) 两种情形乘不依赖 $q_i$ 的非负因子。因此
$|\partial_{q_i}^2 P|\le C\partial_{q_i}P$。再用
$|\partial_{q_i}P|\le C/V$ 及 $Vh^{3/2}\ge1$，在温度上积分即得 (3)。这里固定 $i$ 时其它点的权未必在 $q_i=0$ 保持可比。

特别地，若按 $w_i$ 倾斜原表且 $\mathbb E w_i>0$，给定其它全部原自旋，本点平方模的条件密度仍与 $\operatorname{Beta}(1/2,(N-1)/2)$ 在两个统一正倍数之间。故固定 $0<\alpha<1/2$ 时
$$
       \mathbb E[w_i q_i(1-q_i)]\asymp \mathbb E w_i,\qquad
                  \mathbb E[w_i q_i^{-\alpha}]
                                \le C_\alpha\mathbb E w_i .
$$
在三分量实际等向偶周期，由[正权的旋转式](gradient.md#温度导数与正权)，$T_{ii}=q_i(1-q_i)/2$，所有 $T_{ij}\ge0$，故
$$
             -\operatorname{Cov}(f_R,q_i)\ge c\,\mathbb E w_i .
$$
在无磁化发散点先送周期再送读数盒长趋于无穷，单是这些对角项之和已有严格正下界，由 $\mathbb E U\to1$ 得到。尚未由此估计热协方差中两块的抵消。
