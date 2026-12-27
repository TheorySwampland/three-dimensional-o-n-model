# 同向外壁的两种明确费用

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，在偶周期磁化率端点 $\beta_*$ 先取该温度的周期热力学极限 $\pi$。用[完整盒](squeeze.md#原图盒与单位)的 $V,a_R$，$m_R$ 为同向固定外邻下半径一半的内部点磁化上确界。不需要 W。则
$$
            \boxed{\qquad
               m_R^2\lesssim_\gamma
                 \min\{R a_R,\ R^{-2\gamma}\},
                          \qquad 0<\gamma<7/71 .
                      \qquad}                                      \tag{1}
$$
第一项便于在磁二点已有较快衰减时使用。第二项改进了仅用[正场隔离](squeeze.md#一组明确的倍率)的 $7/90$。

## 内部的线性磁窗

沿对齐方向 $e$ 读 $X$ 坐标。固定半径 $L=\lfloor R/8\rfloor$ 的同向边界盒，内取 $C=Q_{\lfloor L/2\rfloor}$。写 $M_C=\sum_{x\in C}X_x$，$\pi_+$ 为该小盒的对齐律。由[正边界的区域比较](../../center-plane/twoblock.md#正边界的任意聚点)，把 $C$ 内任一格平移到原先所测的点，整座小盒仍在大盒内，故
$$
                 m_R\le |C|^{-1}\pi_+ M_C .
$$
对每个 $t>0$，
$$
       t|C|m_R
           \le\log\pi_+ e^{tM_C}
           \le C_0 R+\log\pi e^{tM_C}.                            \tag{2}
$$
第二步用[有号投影的对齐密度上界](../../../../phase-diagram/work/oneaxis/signed.md#两个同向场的夹逼)，让第一块为包含 $e$ 的二维平面。取剩余一或二维。在 $C$ 与小盒外壁之间线性改变转角，能量至多 $C_0R$。也可直接对两边该正场测试做正负九十度转动，用指数凸性支付相同能量；外壁垂直于所测平面时，平面内的正场指数矩按[两块比较](../../center-plane/twoblock.md#两个有序测试)不超过原周期图。取极限次序为固定 $R,t$ 先送大周期。

按单窗 Lee–Yang 乘积，
$$
             \log\pi e^{tM_C}\le t^2\pi(M_C^2)/2
                                \lesssim t^2 |C| R^3 a_R .
$$
在 (2) 优化得到 $m_R^2\lesssim R a_R$。

另用周期图上的[逐层棋盘估计](../../lee/density.md#两类压强的棋盘估计)，只用其周期 Schatten Hölder 一步，不涉及去边或补边。于是 $\log\pi e^{tM_C}\le |C| P(t)$，$P$ 为齐次实场的体增压。由原温度端点 $m_*=0$ 和[齐次场的幂 (2)](../../../../phase-diagram/work/anisotropy/combine.md#终点横向磁化率与两种稀疏记录)，有 $P(t)\lesssim_\alpha t^{1+\alpha}$，任取 $0<\alpha<7/135$，$0<t\le1$。在 (2) 取 $t=R^{-2/(1+\alpha)}$ 得 $m_R\lesssim_\alpha R^{-2\alpha/(1+\alpha)}$，即 (1)。

## 完整盒的倍率

在[普通二点精度 (1)](minimum.md#完整盒只需以普通二点校准同向边界的磁化)中，$g_s\gtrsim s^{-\rho}$，故可取
$$
                     s\le R^\kappa,\qquad
                            \kappa<\frac{14}{71\rho}.
$$
若另有 $g_u\lesssim(s/u)^{1+\delta}g_s$ 于 $u\ge s$，$0<\delta<1$，则按 [普通逐点比较](../../continuity/prediction.md#逐点的尺度比较)及 $a_s\asymp g_s$ 求和，
$$
              m_{\lfloor R/2\rfloor}^2/g_s
                    \lesssim R a_R/g_s
                    \lesssim s(s/R)^\delta .
$$
因此 $\kappa<\delta/(1+\delta)$ 也充分。两项都只是所需倍率的充分条件；没有把正边界磁化当作普通零场二点的平方根。
