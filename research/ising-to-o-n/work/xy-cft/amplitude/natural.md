# 在磁化对应的半径读出点二荷

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。记 $g_s=G(0,se_1)$、$a_s=\sqrt{g_s}$、$b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle}$、$\Gamma_s=s^3b_s$。由[二荷维数](../pole/exponent.md#二荷维数的上界及取等代价)，$2\Delta<D_2\le3/2$。

## 一枚弱窗

在给定有限图中加非负纵场 $h$，取边长 $s$ 的体窗 $Q$，均匀概率为 $f$，要求 $Q$ 内纵场有统一上界。允许普通边任意削弱。写
$$
   m_i=\langle X_i\rangle_h,\quad m_Q=\sum_i f_i m_i,\quad
   m_*=\max_{i\in Q}m_i,\quad
   K(i,j)=\langle Y_iY_j\rangle_h,\quad
   U_i=\langle\cos(2\theta_i)\rangle_h .
$$
若对 $i\in Q$ 有 $K(i,f)\ge c g_s$，则
$$
   \boxed{\qquad
       \sum_i f_i U_i\le C m_* m_Q\,\frac{b_s}{g_s}\log^A(2s) .
   \qquad}                                                         \tag{1}
$$
这里 $C$ 可依赖 $c$ 及场的上界，$A$ 是[真实远端的指数矩](relative.md#结论)中的固定常数。确实，按[指定腿的矩阵上界](../arm/pairing.md#两端分配)写
$$
     B_i(f,h)=\tfrac12\int (1-p_i^2)\,d\mu^h_{fh},
              \qquad M=B_i(h,h)=U_i .
$$
由[换腿 (1)](../arm/transfer.md#有限图的换腿)有 $M K(i,f)\le 2m_i B_i(f,h)$，包括 $m_i=0$。在 $Q$ 上求和，$\sum_{i\in Q}(1-p_i^2)$ 不超过实际步数加二，故按 (1) 所引指数矩及 $K(f,h)=m_Q$，
$$
     c g_s\sum_{i\in Q}U_i
             \le C m_* m_Q\,\Gamma_s\log^A(2s).
$$
于是得到 (1)。若图在 $Q$ 外仍保留固定充分大倍率的完整邻域，且 $m_*\le c_0 a_s$，$c_0$ 充分小，横向核下界由[全格探针的留域](../arm/transfer.md#保留软端占据)即得。

## 齐次场和正边界

在全格齐次场令 $m=M(h)$，取最大的整数 $s$ 使 $m\le c_0 a_s$。当 $h$ 足够小时 $s$ 存在且 $m\asymp a_s$，由临界磁化趋零和固定倍率可比得到。先在充分大的有限盒用 (1)，然后送自由穷竭。于是
$$
     \langle\cos(2\theta_0)\rangle_h
      +\langle\cos(\theta_0+\theta_{e_1})\rangle_h
                          \le C b_s\log^A(2s).                     \tag{2}
$$
从同点到邻点可用[电荷换位](../../embedding/energy.md#有界电荷的局部换位)。对正边界情形定义 $W_R,U_R$ 如[正场二荷](source.md#结论)，为与单点指标区别，本节 $U_R$ 只指正边界的邻点二荷。

有
$$
   W_R\gtrsim a_R,\qquad U_R\gtrsim b_R .
$$
为证，先取原全格，自中心向外距离可比于 $R$ 且在 $Q_R$ 外的一枚边长 $R$ 的均匀概率窗 $F$，加场 $F/a_R$。分母 $\langle e^{X_F/a_R}\rangle_0\le C$ 由普通 Wick 得到。对第一荷保留分子的一次项，得 $c a_R$。对第二荷保留二次项，用[普通桥二荷三点下界](../../embedding/association/harmonic-bridge.md#结论)，将两枚负腿限于两枚相距可比于 $R$ 的固定比例子窗，有 $\langle z_0^2\bar z_F^2\rangle_0\ge c g_R b_R$。分子其它各项非负。再把所有外点的正场增到无穷，最后作邻点换位。这也给出全格齐次场 $h\gtrsim1/(R^3 a_R)$ 时同点二荷至少为 $c b_R$，常数可依赖场下界的系数。

对正边界令 $m=W_{\lfloor R/4\rfloor}$，仍取最大 $s$ 使 $m\le c_0 a_s$。由上段磁化下界，可令 $s\le R/100$。在 $Q_{\lfloor R/2\rfloor}$ 外正固定时，中心小窗磁化至多 $m$，而每点的同点二荷不小于 $Q_R$ 外正固定的中心二荷，见[小尺度选取](source.md#选择小尺度)。该图的点积二点不小于全格临界值，$K(i,f)$ 的所需下界由 $m\le c_0 a_s$ 及[横向核下界](../arm/vacuum.md#记号与抽路)给出。故
$$
         \boxed{\qquad U_R\le C b_s\log^A(2s)
                 \qquad (a_s\asymp W_{\lfloor R/4\rfloor}).
             \qquad}                                               \tag{3}
$$

## 指数

由 $a_s=s^{-\Delta+o(1)}$、$b_s=s^{-D_2+o(1)}$，对任何 $\sigma<D_2/\Delta$，(2)、(3) 的右边均可用 $C_\sigma m^\sigma$ 控制。用[横向核逐步削弱](thermal.md#在逐步削弱中保留同号项)时，以 $hM+C_\sigma M^\sigma$ 替该文的 $b_i$ 上界，得 $M^2+C_\sigma M^{1+\sigma}/h\gtrsim1$。因此
$$
   \boxed{\qquad
       \liminf_{h\downarrow0}\frac{\log h}{\log M(h)}
                           \ge 1+\frac{D_2}{\Delta}.
    \qquad}                                                        \tag{4}
$$
若标准柱曲率至多为任意小正幂，则 $W_R=R^{-\Delta+o(1)}$，由 (3) 及下界还有 $U_R=R^{-D_2+o(1)}$。此时[正场尺度比较](../../lee/equation.md#两个方向的比较)取 $h=1/(R^3a_R)$ 有 $M(h)=R^{-\Delta+o(1)}$，由 (2) 和上述齐次场二荷下界也得 $\langle\cos(2\theta_0)\rangle_h=R^{-D_2+o(1)}$。这里未排除曲率的正幂增长。

## 去掉对数

由[弱磁化平面 (1)](planar.md#从一枚真实场腿消去二荷上界的对数)，全格齐次场满足 $M(h)\le\epsilon_0 a_s$ 时，同点二荷至多 $C M(h)^2 b_s/g_s$。正边界由[外部六个半空间 (1)](face.md#任意外场的六个半空间与二荷上界)作同样处理。故 (2)、(3) 在上述取 $s$ 的方式下均可去掉 $\log^A(2s)$。这时 (4) 所用的横向逐步估计还给出尺度形式
$$
         h\le C M(h)b_s,\qquad
               s=\max\{l:M(h)\le\epsilon_0 a_l\}.
$$
若[标准柱曲率](../../os/vector/twist.md)一致有界，由上面两个方向的比较，$h\asymp 1/(R^3 a_R)$ 时
$$
   M(h)\asymp W_R\asymp a_R,\qquad
   \langle\cos(2\theta_0)\rangle_h\asymp U_R\asymp b_R .
$$
这里 $s$ 与 $R$ 只差固定倍率，因为 $a_l$ 正则变化且指数严格为负。由[中段逐边变温](thermal.md#正边界和固定端柱)，还可在面距为 $R$ 量级的固定端柱的中段同时降低所有普通边的逆温度，曲率总损失至多 $C R^3 b_R$ 乘单边最大减量。
