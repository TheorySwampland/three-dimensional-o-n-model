# 从 Poisson 角局部去掉纵向高斯涨落

**研究推导，待复核。** [点单极二点](lock.md#物理尺度的锁定)在原点有 $e^{c'/|x|}$ 的正奇性。这里在原来的**正角概率**上改变局部读数，半径 $\delta>0$ 固定为物理量。半径以外分离的点间期望完全不变，半径以内的同一份正概率仅有可积幂次。该构造本身不把原点单极延拓为通常分布。

## 定义

取原 GG 的固定参数，$\epsilon=d5^{-N}$，$c=c_e^2\epsilon$。物理质量平方平移在固定非负紧段，先沿共同容许正方偶周期取热力学极限。$Z_x=e^{i\theta_x}$，$Y=c(D\theta-2\pi k)$ 用[精确角表示](../lattice/maxwell.md#定理一有涡线代价的-villain-权)。每个对偶站 $x$ 令
$$
      p_x(z)=\chi(\epsilon(z-x))G_{\rm lat}(z-x),\qquad h_x=Dp_x,
$$
其中 $G_{\rm lat}$ 是三维无限格正 Laplace Green 核，$\chi$ 实光滑径向，半径 $\delta/3$ 内为一，$\delta$ 外为零。记
$$
     u_x=G_{\rm lat}(\cdot-x)-p_x,\qquad n_\delta=\|D u_x\|_2^2.
$$
$u_x(x)=0$ 给出
$$
       \|D p_x\|_2^2=G_{\rm lat}(0)+n_\delta,\qquad
       n_\delta=O_\delta(\epsilon).
$$
事实上 $\langle DG_{\rm lat}(\cdot-x),Du_x\rangle=u_x(x)$。由[格点 Green 差分界](../gauge/green.md#粗协方差和插值)在半径至少 $\delta/(3\epsilon)$ 的区域分壳求和得第二式。对任意整数 $b$，取
$$
 \boxed{\quad
     C_b^\delta(x)=
          \epsilon^{-\Delta_b}e^{b^2 n_\delta/(2c)}
             Z_x^b\,\exp\{-i b(h_x,Y)/c\}.
       \quad}                                                      \tag{1}
$$
$C_{-b}^\delta=\overline{C_b^\delta}$。支撑只扩大到球及其紧邻键。该角在物理长度 $\delta$ 内使用一份 Poisson 边量，未采用无穷远相位。单点普通模方现在至多 $C_{b,\delta}\epsilon^{-2\Delta_b}$。以下沿用[单点的无常数定标](lock.md#全表与轴距)，若改用含 $b[d]$ 的约定，给各点另乘相应固定常数。

## 矩恒等式

给定整数表 $q=\sum_j b_j\delta_{x_j}$，按每个标签保留因子，$u_q=\sum_j b_j u_{x_j}$。总荷非零时期望为零。总荷为零时，
$$
 \boxed{\quad
     E\prod_j C_{b_j}^\delta(x_j)
       =\epsilon^{-\sum_j\Delta_{b_j}}\,
           H(q)
           \exp\left\{-\frac{\|D u_q\|_2^2-
                             \sum_j b_j^2 n_\delta}{2c}\right\}.
       \quad}                                                      \tag{2}
$$
这里 $H(q)=e^{\langle q,G_{\rm lat}q\rangle/(2c)} z(q)$。任意合并顺序均允许，等式在各层先送体积后成立。

**证明。** 在有限环面，取实站表 $p$。平移角并配平方的等式对复参数延拓，得
$$
 E[Z^q e^{-i(Dp,Y)/c}]
          =z(q)\exp\left\{\frac{(q,p)}c-\frac{\|Dp\|_2^2}{2c}\right\}.
                                                                    \tag{3}
$$
也可在[分出 Coulomb 自能的式 (4)](../lattice/maxwell.md#定理二分出-coulomb-自能)取纯梯度源。置 $p=\sum_j b_j p_{x_j}$，给定各固定位置后送周期至无穷，利用
$$
             2(q,p)-\|Dp\|_2^2
                     =\langle q,G_{\rm lat}q\rangle-\|Du_q\|_2^2
$$
即得 (2)。这里保留了 $n_\delta$ 的**正指数**，因为 $p_x$ 是平滑截断，并非将 $DG_{\rm lat}$ 正交投影到局部梯度空间。

当各站的 $\delta$ 球及其一格扩大互离时，$(p_{x_i},\delta_{x_j})=0$ 且 $(Dp_{x_i},Dp_{x_j})=0$ 对 $i\ne j$。故 (3) 直接给
$$
     E\prod_j C_{b_j}^\delta(x_j)
        =\left(\prod_j\epsilon^{-\Delta_{b_j}}
                          e^{b_j^2 G_{\rm lat}(0)/(2c)}\right)z(q).
                                                                    \tag{4}
$$
同理，在若干互离的扩大团内任意给定一组标号，(1) 的乘积在各团之间的配对等于相应未改动定标角的配对乘上**各团各自的确定因子**。若团内只有一个标号，该因子为一。对一个给定团，此说法还适用于与远处角词的配对，只要其余标签的读数不使用这个团内的源支撑。

## 位置的连续定标因子

写 $G(x)=1/(4\pi|x|)$，$u=(1-\chi)G$。若 $\epsilon x_j\to y_j$，则
$$
       \epsilon^{-1}\|Du_q\|_2^2
             \ \longrightarrow
         \left\|\sum_j b_j\nabla u(\cdot-y_j)\right\|_2^2 .
$$
远离截断区按同一 Green 渐近在紧集作 Riemann 和，半径 $A$ 之外的剩余二范数平方至多 $C/A$。因此 (2) 的最后因子在连续位置中为
$$
      \exp\left\{-c_e^{-2}\sum_{i<j} b_i b_j
              (\nabla u(\cdot-y_i),\nabla u(\cdot-y_j))\right\}.
$$
它对任一固定标签表有正上下界。由[带荷余因子唯一性](../current/unique.md#结论)及[行列式的分离公式](../convex/unique.md#结论)，在热压强可微点，互异点极限为
$$
      \exp\left\{-\sum_j b[b_j]-F_{\mathbf b}(\mathbf y)
                 -c_e^{-2}\sum_{i<j} b_i b_j
                   (\nabla u(\cdot-y_i),\nabla u(\cdot-y_j))\right\}
                        R_t(q).
                                                                    \tag{5}
$$
其中 $b[b_j]$ 表逐点确定常数。式 (5) 也适用于相应单侧处方。它在异号点接近时的 Coulomb 项有界。对于单位荷，其余项有[局部可积的幂次控制](smear.md#碰撞界)。
