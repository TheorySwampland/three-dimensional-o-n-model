# 宏观偶探针的平移散度与真实余梯度

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 的标度协变磁场极限，二点为 $\delta_{ab}|x-y|^{-q}$，$1<q=2\Delta<3$，无接触项。平移偶探针在四阶范数下有一阶原函数。因此[真实矩形梯度](../mirror/rectangle.md#真实信号的物理平移)只需小到足以支付一枚小窗的位置导数。无需对余得分截断或预先给它一个增长幂。

## 一个四阶平均

设 $f$ 为实向量窗，支在固定盒内且有统一上确界。写 $U_x$ 为场的平移作用，记
$$
              F=\cos\Phi(f)-E\cos\Phi(f).
$$
对任意 $T\ge2$ 和实权 $g$，若 $\|g\|_1\le C$、$\|g\|_\infty\le C T^{-3}$，则
$$
  \left\|\int g(x) U_x F\,dx\right\|_4\le C_f B(T),\quad
  B(T)=
  \begin{cases}
     T^{-q},&q<3/2,\\
     T^{-3/2}\sqrt{\log T},&q=3/2,\\
     T^{-3/2},&q>3/2 .
  \end{cases}                                                       \tag{1}
$$
常数只用统一的盒宽、上确界及 $q,C$。此式也适用于每个固定偶磁多项式减均值。

取独立整场副本，先以 Jensen 将中心化换成两副本之差。在四次乘积里按余弦级数展开，每组均为正偶次数。若四组总次数为 $2m$，对[双副本奇偶切换](parity.md#双副本差)留下的每个匹配，组内费用至多 $C_f$，跨组费用至多 $C_f K(x_i-x_j)$，其中 $K(y)=(1+|y|)^{-q}$。令 $d\nu=|g|dx$，则
$$
 \sup_x\int K(x-y)d\nu(y)
      +\left(\iint K(x-y)^2d\nu(x)d\nu(y)\right)^{1/2}\le C B(T).
$$
只须在半径 $T$ 内用密度界，外面用总质量。每组有至少两条跨边，按[箭头图积分](parity.md#以二点矩阵控制中心化和)得每个匹配至多付 $C_f^{2m} B(T)^4$。连同匹配数、副本数及四个指数阶乘，所需级数不超过固定常数乘
$$
             \sum_{m\ge0} C_f^{2m}
                  (2m-1)!!\,\frac{4^{2m}}{(2m)!}<\infty.
$$
先取部分和再用磁窗指数矩收敛即可。这里四阶固定，无需小振幅。

## 平移原函数

令 $p_t$ 为 $\partial_t p_t=\Delta_{\mathbb R^3}p_t$ 的标准热核。定义
$$
             G_j=\int_0^\infty\int_{\mathbb R^3}
                         (\partial_j p_t)(x)U_x F\,dx\,dt.
$$
这些积分在 $L^4$ 中收敛且范数一致有界。$0<t<4$ 用核的一阶范数 $C t^{-1/2}$，$t\ge4$ 对 $t^{1/2}\partial_j p_t$ 在 (1) 中取 $T=\sqrt t$，所余积分为
$$
                     C_f\int_4^\infty t^{-1/2} B(\sqrt t)\,dt<\infty ,
$$
正好用到 $q>1$。设 $\partial_j^{\rm tr}$ 为平移生成元，则以分布意义
$$
               F=\sum_{j=1}^3\partial_j^{\rm tr}G_j .                 \tag{2}
$$
确实截到 $[\epsilon,L]$ 后，右侧由分部积分等于 $\int(p_\epsilon-p_L)(x) U_x F\,dx$。前项由平移连续性趋于 $F$，后项由 (1) 趋于零。故对平移可微的 $R$，
$$
      |E[R F]|\le C_f\sum_{j=1}^3\|\partial_j^{\rm tr}R\|_{4/3}.       \tag{3}
$$
只要求 $R\in L^{4/3}$ 且弱导数属于 $L^{4/3}$。也可先截断原函数积分，再直接用平移不变性。这只是一条对固定宏观探针的估计。

## 应用于真报告

取有限表
$$
 X_i=r_i^\Delta\Phi(\psi_i),\qquad Y_i=X_i+\xi_i,\qquad
 F_Y=\cos \sum_i c_i\cdot Y_i,
$$
每槽可读一色或两色。$\xi_i$ 为彼此独立的标准高斯，独立于场。$\psi_i$ 是以 $r_i$ 缩放的单位积分平滑窗，形状任取固定有界光滑族，故 $\|\partial_j^{\rm tr} X_i\|_4\le C/r_i$。设 $\sum_i c_i\cdot X_i=\Phi(f)$ 满足 (1) 的支撑和上确界条件。对真实数据的光滑函数 $R=R(Y)\in L^2$，有
$$
 \boxed{\qquad
   |\operatorname{Cov}(R,F_Y)|
       \le C_f\sum_i (r_i^{-1}+|c_i|)\|\nabla_i R(Y)\|_2 .
 \qquad}                                                            \tag{4}
$$
若各槽噪声不与探针共用，则不需要 $|c_i|$ 项。

先只对场作平移，所有附加噪声不动。链式法则及 Hölder 给
$$
  \|\partial_j^{\rm tr} R\|_{4/3}
     \le\sum_i \|\nabla_i R\|_2\|\partial_j^{\rm tr}X_i\|_4
     \le C \sum_i r_i^{-1}\|\nabla_i R\|_2 .
$$
有限二阶矩和数据梯度的二阶矩足以作此计算。沿有限平移段可在每个样本上对光滑磁窗求导，再以联合律平移不变积分，得到相同的弱导数界。由 (3) 就得到对 $\cos\Phi(f)$ 的估计。

给定真场后，$F_Y$ 的噪声均值是 $e^{-\sum |c_i|^2/2}\cos\Phi(f)$。余下条件协方差用高斯插值，令 $\xi(\tau)=\tau\xi+\sqrt{1-\tau^2}\xi'$，$\xi'$ 为独立副本。对 $R(X+\xi) F_{X+\xi(\tau)}$ 的条件期望微分并分部积分得到
$$
       \sum_i E_\xi[\nabla_i R(X+\xi)\cdot
                            \nabla_i F_{X+\xi(\tau)}] .
$$
$\nabla_i F$ 模长至多 $|c_i|$，在 $\tau\in[0,1]$ 积分后再对真场平均，得到 (4)。

## 矩形条件中的幂

在[矩形求和](../mirror/rectangle.md#一维消去与三维乘积)和[分区单色版本](rectangle.md)中，$r_i=N^{-1}$，$|c_i|\le C_f N^{-3+\Delta}$，且 $ER=0$。因此余项只需
$$
                  \sum_i\|\nabla_i R(Y)\|_2=o(N^{-1}).              \tag{5}
$$
若逐矩形界给 $\|\nabla_i R(Y)\|_2\le C_k N^{-1}M^{-k}$，$M\asymp N^\delta$，则只要 $k>3/\delta$。这一改进同样适用于[折叠符号正源条件](gaussian.md#一个固定幂的检验)。本页没有取得矩形局部性本身。
