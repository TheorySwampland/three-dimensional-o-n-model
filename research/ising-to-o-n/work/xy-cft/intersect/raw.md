# 阶梯两侧在原格超积中的乘积泛函

**条件推导，待复核。** 在[阶梯互信息](arc.md#一格能增加多少互信息)的格距超滤中，取两侧 $I,D$，使用唯一的前提
$$
          \lim_{\mathscr U}I_\Omega(I:D)<\infty .                    \tag{1}
$$
不在中间插入任何能量投影。本页在整个 Hilbert 超积中给原格配对的紧性，另说明为何这尚不等于完整物理低能闭包上的乘法。

## 乘积表示中的正规性

物理 Hilbert 空间逐格按 $I,D$ 和其余部分取张量分解。记 $\mathfrak M_I$ 为 $I$ 上的一致有界算子列作用在整个超积后生成的 von Neumann 代数，$\mathfrak M_D$ 同样。它们对易，真空向量为 $\Omega=[\Omega_R]$，记 $\omega$ 为向量态。则
$$
 \boxed{\quad
     X\otimes Y\ \longmapsto\ \omega(XY)
         \quad(X\in\mathfrak M_I,\ Y\in\mathfrak M_D)
     \ \text{在 }\mathfrak M_I\bar\otimes\mathfrak M_D
                          \text{ 上有正规态延拓。}
       \quad}                                                       \tag{2}
$$
没有要求两份边缘在原格超积上忠实。

逐格用 $\rho$ 表 $ID$ 的真空边缘，$\sigma=\rho_I\otimes\rho_D$。由 (1)，在属于超滤的格距集合上 $D(\rho\Vert\sigma)\le C$。取 $K>1$，以 $\rho-K\sigma$ 的正谱投影作二元测量，得
$$
                 \operatorname{Tr}(\rho-K\sigma)_+
                      \le (C+\log2)/\log K=:\epsilon_K .
$$
由[带代价的纯化](../modular/paid.md#带代价的边缘与纯化)，存在正迹类 $\rho^{(K)}\le K\sigma$，使
$\|\rho^{(K)}-\rho\|_1\le 2\sqrt{\epsilon_K}$。
具体可令 $E=(\rho-K\sigma)_+$，将 $\rho$ 的纯化写成 $K\sigma+E$ 的直和纯化的环境收缩像，只保留第一项。所得纯化向量范数至多一，与原向量的距离至多 $\sqrt{\epsilon_K}$。故可在同一纯化空间上用 $\xi_K,\xi$ 分别表示 $\rho^{(K)},\rho$ 的纯化，先逐格取再作超积。只在纯化的环境中扩维。

设 $\mathcal C_I,\mathcal C_D$ 为两类真实算子列的像。对有限和 $Z=\sum_j X_j\otimes Y_j$，两侧先取这些像，记 $\widehat Z$ 为相应逐格乘积之和在纯化空间上的作用。像中范数为零的列，其算子范数沿超滤趋零，因此定义与提升无关。令 $\omega_K(Z)=\langle\xi_K,\widehat Z\xi_K\rangle$。由支配，
$$
              0\le\omega_K(Z^*Z)
                \le K\,\|Z(\Omega\otimes\Omega)\|^2 .
$$
故 $\omega_K$ 在空间张量积上有正规正延拓。确实以 $\omega_K(Z_1^*Z_2)$ 在 $Z_j(\Omega\otimes\Omega)$ 的闭线性包上定义有界正型，其代表与两侧代数的作用对易。取该代表的平方根作用于 $\Omega\otimes\Omega$ 即给正规向量表示，范数至多一。

最后不能把一般 $\|\widehat Z\|$ 当作空间张量积的范数。所需的比较只在上述向量上，
$$
       \|\widehat Z\xi_K\|^2=\omega_K(Z^*Z)
                                    \le \|Z\|_{\rm sp}^2 .
$$
因而
$$
 |\omega_K(Z)-\omega_{K'}(Z)|
   \le 2(\sqrt{\epsilon_K}+\sqrt{\epsilon_{K'}})\|Z\|_{\rm sp}.
$$
将此估计从有限和用有界强星稠密性传至 von Neumann 张量积。取正规泛函的范数极限，真算子列的乘积上即得到原真空值。各自的分开正规性给 (2)。

在两片都物理有界时，也可将 (2) 的真空换成真空生成空间内任一向量。因在一个足够大的外部，可用有界真算子列作用真空在范数中逼近该向量。具体用[远处且保持局部空间的制备](../equality/physical.md#保持同一循环空间的局部制备)，可先取有限和。每个这样的向量对两片乘积的正期望受 (2) 的固定倍数支配，用同一正型论证及向量近似即可。对无限远端，(2) 本身不需作这步。

## 两个紧性结论

若 $X_j$ 在 $\mathfrak M_I$ 单位球且 $X_j\Omega$ 弱趋零，则
$$
       \sup_{Y\in\mathfrak M_D,\ \|Y\|\le1}
                              |\omega(Y X_j)|\longrightarrow0 .       \tag{3}
$$
将 (2) 的正规泛函用有限个正常乘积泛函的和在范数下逼近，知 $X\mapsto\omega(\,\cdot\, X)$ 从单位球到 $\mathfrak M_{D*}$ 的像范数相对紧。对每个固定 $Y$，弱零假设又给数值趋零，所以有 (3)。

若 $Y=Y^*$，(3) 中还可只要求 $\|Y\Omega\|\le1$，不设共同的算子范数上界。事实上取 $P=\mathbf1_{|Y|>L}$。则
$$
             |\omega(YP X_j)|
              \le \|Y\Omega\|\|P X_j\Omega\|
              \le \|X_j\|\|P\Omega\|\le L^{-1} .
$$
对余下部分用 (3)。因此 $\mathfrak M_I$ 单位球作用于真空后向
$\overline{\mathfrak M_{D,\rm sa}\Omega}^{\mathbb R}$
的实正交投影像相对紧。为见最后一步，在任意序列中取 $X_j\Omega$ 的弱收敛子列，任意两条趋向无穷的子序列之差满足前述弱零条件，故投影像为 Cauchy 列。

以上另一种读法是从 (1) 在真空上得到两侧真实单位球的交叉紧性，不用先要求作用后有物理能量紧性。与[两处实现的交叉配对](compact.md)不同，这里 $X$ 本身要在 $I$ 上有单一的真实支撑。

## 联合核性的区别

(2) 只对两个算子列的乘积及其所生成的空间张量积作断言。一个有限维例子说明为何仍要区分它与所有联合收缩的读数。令 $d\to\infty$，$S$ 交换两份 $\mathbb C^d$，取
$$
       \rho=\frac{1-S}{d(d-1)},\qquad \sigma=\frac1{d^2}1 .
$$
边缘皆为归一迹，故 $\sigma$ 是两边缘之积，$\rho\le 2d(d-1)^{-1}\sigma$。由 $\operatorname{Tr}(S(X\otimes Y))=\operatorname{Tr}(XY)$，乘积收缩上两态之差至多 $2/(d-1)$。但在联合收缩 $S$ 上两值分别为 $-1,1/d$。这是一般态的现象，未在 XY 上构造此种差异。要把 (2) 用于格点同层乘法，也还须排除压缩前留在无界物理能量的两端向量之间的配对。
