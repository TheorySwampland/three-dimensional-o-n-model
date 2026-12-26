# 同号标记给中心化二次型的双侧指数界

**有限图定理，研究推导待复核。** 取有限零场铁磁 XY。非负数 $\ell_i$ 给出 $w_i=\ell_i z_i$，$z_i=e^{\mathrm i\theta_i}$。设 $A$ 是实对称、逐项非负的半正定矩阵。观察可含非邻点的二次型
$$
          D=w^*Aw=\sum_{i,j} A_{ij}\ell_i\ell_j
                                    \cos(\theta_i-\theta_j).
$$
普通边强仍按原模型取值。另选任意非负纵场 $H$，只在右端使用。写
$$
     b_i=\ell_i E_H X_i,\qquad K_{ij}=\ell_i\ell_j E_H Y_iY_j,
               \qquad B=K^{1/2}A K^{1/2}.
$$
$X_i,Y_i$ 是单位圆自旋的两分量。若 $|s|\|B\|\le1/32$，则
$$
 \boxed{\quad
   \log E_0 e^{s(D-E_0D)}
       \le C |s| b^{\mathsf T}A b+C s^2\operatorname{Tr} B^2 .
     \quad}                                                        \tag{1}
$$
尤其在零场计算负二次改权时，只要能选到 (1) 的 $H$，便能保留一次项的准确系数，无需 $\operatorname{Tr}(AK)$ 有界。

## 正场中保留横向配偶

对任意标号腿 $i_1,\ldots,i_n$ 及任意正负号 $\sigma_j$，记 $w^{(+)}=w$、$w^{(-)}=\bar w$。令 $\zeta=b+\xi+\mathrm i\eta$，其中 $\xi,\eta$ 是相互独立、协方差均为 $K$ 的中心实高斯表。有
$$
         0\le E_H\prod_j w_{i_j}^{(\sigma_j)}
                              \le E\prod_j\zeta_{i_j}^{(\sigma_j)} . \tag{2}
$$
按[实色路抽取](../arm/vacuum.md#记号与抽路)从第一枚标签开始。若到另一枚标签，颜色收缩给 $1-\sigma_1\sigma_j$，若到场腿则给一。第一种的路权为 $(1-\sigma_1\sigma_j) K_{i_1 i_j}$，第二种合并所有场腿为 $b_{i_1}$，由 Ward 即得。各路还须在被削弱的剩余图上读其余标签的同一复矩。该读数是非负的角荷期望乘各标签振幅，恢复场、耦合与读数振幅均由 Ginibre 放大。这样每次只抽一条路，下一步总在原图上做。归纳得到的递推正是右边高斯矩的配对展开。此处未对有号实线性组合使用逐项比较。

## 同号二次型

取 $D'$ 为独立副本。令 $F=\Re(w^{\mathsf T}A w)$，即每个 $\theta_i-\theta_j$ 都换成 $\theta_i+\theta_j$。由[偶数个能量差的估计 (3)](../arm/even.md#有限图的偶次不等式)，对偶数 $m$，
$$
            E_0(D-D')^m \le 8^m E_0 F^m .
$$
确实每个差标记引入常数四及一项正负号求和，两种符号之和是同号余弦的两倍。重合端与对角项都可用。左边奇阶为零。因 $A$ 逐项非负，$F^m$ 是正负角荷单项式的非负组合，增场后可用 (2)。由 Jensen 和指数级数，
$$
 \begin{aligned}
       E_0 e^{s(D-E_0 D)}
         &\le E_0 e^{s(D-D')}\\
         &\le E\exp\!\left(8|s|\Re(\zeta^{\mathsf T}A\zeta)\right).
 \end{aligned}
$$
末步把增场后的奇阶也加回。高斯端在所用范围内指数绝对可积。置 $r=8|s|$，由实部为 $(b+\xi)^{\mathsf T}A(b+\xi)-\eta^{\mathsf T}A\eta$，右端的对数等于
$$
  -\tfrac12\log\det(I-4r^2 B^2)
     +r b^{\mathsf T}A b
     +2 r^2 b^{\mathsf T} A K^{1/2}(I-2rB)^{-1}K^{1/2}A b.
$$
因 $2r\|B\|\le1/2$，第一项至多 $C r^2\operatorname{Tr}B^2$，末项至多 $4r^2\|B\| b^{\mathsf T}A b$，得到 (1)。
