# 原格点平面的最佳线性预测与接触项

**研究推导，待复核。** 沿用[原始单层分类](contact.md)的三维临界自由 XY 和尺度列，设 $B_R/A_R\to L\in[I,\infty]$。$\mathcal L$ 是全部时间零格点自旋的实线性组合的 $L^2$ 闭包，两个分量都允许，$P_{\mathcal L}$ 为正交投影。它与给定整层自旋的条件期望一般不同。令 $c=L-I$，允许为无穷。$\widehat C$ 是极限体场点积二点的 Fourier 密度。记
$$
   H(\xi)=\int_{\mathbb R}\widehat C(\omega,\xi)\frac{d\omega}{2\pi},
       \qquad \xi\in\mathbb R^2 .
$$
这是平面点积密度 $C_\Pi$ 的 Fourier 变换。它严格正，在 $\xi\ne0$ 时有限。

## 结论

对任意体场实光滑紧支测试 $w$、固定单位自旋方向 $e$，
$$
 \boxed{\quad
 \lim_R\|P_{\mathcal L}(e\cdot\Phi_R(w))\|_2^2
 =\frac12\int_{\mathbb R^2}
       \frac{\big|\int \widehat w(\omega,\xi)
                       \widehat C(\omega,\xi)\,d\omega/(2\pi)\big|^2}
            {H(\xi)+c}\,\frac{d^2\xi}{(2\pi)^2}.
 \quad}                                                             \tag{1}
$$
特别地，$L=\infty$ 时，允许任意随 $R$ 改变的线性系数，任何固定体磁窗能由完整一层线性预测的方差仍趋零。

对[单层函数](prediction.md)的窄窗 $w=\rho_d\otimes f$，先取 $R\to\infty$ 再送 $d\downarrow0$，整层条件期望和线性投影之差的二阶矩趋于
$$
             \frac12\int |\widehat f(\xi)|^2
                     H(\xi)\frac{c}{H(\xi)+c}\frac{d^2\xi}{(2\pi)^2}.
                                                                    \tag{2}
$$
$c=\infty$ 时末因子取一。极限为零当且仅当 $c=0$，此处要求 $f\ne0$。式 (2) 只用到二阶矩，未将非高斯场的最优预测等同于正交线性投影。

## 格点投影

记 $I_R=[-\pi R,\pi R]$，点积 Fourier 密度为 $\widehat G$，写
$$
  C_R^*(p)=\frac{\widehat G(p/R)}{X_R},\quad
  H_R(\xi)=\int_{I_R} C_R^*(\omega,\xi)\,\frac{d\omega}{2\pi},
  \quad W_R(p)=R^{-3}\sum_{x}w(x/R)e^{\mathrm i p\cdot x/R}.
$$
将密度在相应的 $I_R^n$ 外置零。由[频率比较和临界密度](../../infrared/scale.md#fejér-核与滑动红外界)，
$$
    C_R^*(p)\lesssim1+|p|^{-2},\qquad
       |W_R(p)|\lesssim_{w,m}(1+|p|)^{-m}\quad(p\in I_R^3).
                                                                    \tag{3}
$$
第一式用 $X_t$ 的单调和滑动红外，第二式按最大频率方向作格点分部求和。临界密度可用随每个 $|p_i|$ 不增的版本，因在亚临界点有[逐坐标单调性](../../infrared/scale.md#频率比较)，弱极限保留分布意义下的单调性。$H_R$ 也有此性质。

在所选实分量的谱空间中，时间零线性子空间为只依赖 $\xi$ 的函数。事实上格点平移给出的三角多项式在边缘测度下稠密。另一个正交实分量与该空间正交。用 $p$ 表物理单位频率，$\Phi_R(w)$ 的单分量范数平方为 $\tfrac12\int |W_R|^2 C_R^*\,d^3p/(2\pi)^3$。正交投影即对法向频率作条件平均，故有 (1) 的格点版本，分子用 $W_R,C_R^*$，分母用 $H_R$。

## 两个密度的极限

$C_R^*$ 弱收敛到 $\widehat C$。可用空间位移测度收敛和逆变换验证，半径 $D\ge1$ 的球内质量至多 $C D^2$，故容许 Schwartz 测试。在 Fourier 空间，把 $C_R^*$ 周期延拓的其余各周期对 Schwartz 测试无贡献，每周期的总质量至多 $C R^3$。同理，$\ell_R^2 H_R$，其中 $\ell_R^2=A_R/B_R$，在频率上弱收敛到
$$
                      L^{-1}H+(1-I/L).
$$
此处用[单层位移 (2)](contact.md#二点余量的位置)。其平面空间位移测度在半径 $D\ge1$ 的球内质量至多 $C D^2$，由单位正方形归一和轴值比较即可；二维频率每周期总质量至多 $CR^2$。$C_\Pi$ 的谱公式可将[正质量叠加](../spectrum/rank.md#从格点轴谱到质量谱)逐个质量限制到平面。等价地，对法向抹一个高斯核再令宽度趋零，空间用 $C_\Pi$ 支配，频率用单调收敛。质量平方 $\lambda$ 的项给 $1/(2\sqrt{|\xi|^2+\lambda})$。在任意离开零的 $\xi$ 紧集上连续且有限，因为得到的正谱局部有限、各项径向递减。

在各个坐标分量均非零的位置，两种密度的弱收敛均可提升为点态收敛。只需在同一卦限内用该点作为角点，取向原点及背离原点的两个小方盒，在其中分别平均，上下夹逼，最后用极限连续性。这给出几乎处处 $C_R^*\to\widehat C$，以及 $H_R\to H+c$，含 $c=\infty$。对固定非零横向频率，(3) 给分子积分的支配。对整个商用 Cauchy，格点及极限的商均由相应的法向二阶积分
$$
                      \int |W_R|^2 C_R^*\,\frac{d\omega}{2\pi}
$$
上控，(3) 给横频可积包络。于是有 (1)。

最后用整面 Markov 及反射，给定整层的条件期望的二阶矩是反射二点积分。对 $\rho_d\otimes f$ 当 $d\downarrow0$ 时趋于平面方差 $\tfrac12\int|\widehat f|^2 H\,d^2\xi/(2\pi)^2$。在 (1) 中用 $|\widehat\rho_d|\le1$，同一方差给可积控制。由两投影空间嵌套，相减即得 (2)。
