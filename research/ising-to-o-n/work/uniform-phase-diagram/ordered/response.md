# 固定窗边缘的弱场增量

在[两阶旋转](rotation.md)的有序点，记 $\nu_h$ 为齐次场 $hT$ 的平移不变态，$\nu=\nu_0$ 是沿 $T$ 的零场纯态，$M(h)=\nu_h T_0$，$m=M(0)$。固定任意有限窗 $D$，记
$$
              u_F(n)=\nu_n^0 F,\qquad n\in S^{N-1},
$$
$\nu_n^0$ 表示磁化为 $m n$ 的纯态。$e$ 是 $T$ 的单位方向。球面 Laplace 算子 $\Delta_S$ 在一次谐波上取值 $-(N-1)$。下文为研究证明，待复核。

对任意 $F$ 支在 $D$ 上、相对乘积球面概率的 $\|F\|_1\le1$，沿全部 $h\downarrow0$ 一致有
$$
 \boxed{\quad
       \nu_h F-\nu F=
       -\frac{\Delta_S u_F(e)}{(N-1)m}(M(h)-m)
                  +O_D\big(h^{3/4}\sqrt{\log(2/h)}\big) .
       \quad}                                                        \tag{1}
$$
特别地，除以 $\sqrt h$ 的极限为
$$
                         -\frac{\lambda^{3/2}}{8\pi m}
                                         \Delta_S u_F(e),
                  \qquad \lambda=m/\rho ,                             \tag{2}
$$
由[纵向系数 (1)](coefficient.md)。这同时是固定窗概率密度在一致范数下的展开。式 (1) 中保留真实的磁化增量，不对它本身的下一项作假设。对于所有旋转不变局部读数，(1) 的首项为零。

## 一　平行于纵向的部分

先令 $F$ 光滑，固定到八阶的范数有界。在有限周期立方体以稳定 $e$ 的正交群平均 $F$ 得 $H$。这不改变 $\mu_h F$ 及它的场导数。$H$ 的一阶共同转动导数均值为零，二阶导数均值矩阵为标量阵。因此在每一个 $L^{-2}\le h\le h_0$，设
$$
      c_{L,h}=-\frac{\sum_a\mu_h(D_a^2 F)}{(N-1)\mu_h T_0},
$$
则 $H-c_{L,h}T_0$ 的一、二阶导数均值全为零。这里迹在横向正交变换下不变，$\mu_h D_aD_b T_0=-\delta_{ab}\mu_h T_0$。由[两阶相消 (1)](rotation.md)，
$$
 \begin{aligned}
    \frac1V\operatorname{Var}_{\mu_h}
            \sum_x(H\circ\tau_x-c_{L,h}T_x)&\le C\log(2/h),\\
    \frac1V\operatorname{Var}_{\mu_h}\sum_x T_x&\le C h^{-1/2}.
 \end{aligned}
$$
按平移不变性对**原** $F$ 求场导数，再在协方差里减去纵向项，Cauchy 给出
$$
       \left|\partial_h\mu_h F-c_{L,h}\partial_h\mu_h T_0\right|
                       \le C h^{-1/4}\sqrt{\log(2/h)} .              \tag{3}
$$
此处没有对 $c_{L,h}$ 求导。系数一致有界，由同一证明，六阶范数有界时 (3) 也成立。

对固定 $0<b<h\le h_0$ 积分后送 $L\to\infty$。$c_{L,t}$ 逐点趋于 $c_t=-\sum_a\nu_t(D_a^2 F)/((N-1)M(t))$，有限图磁化导数在 $[b,h]$ 一致有界，且由[正场解析极限](coefficient.md#二只微分一份横向二点)趋于 $M'(t)$。故送 $b\downarrow0$ 得
$$
        \nu_h F-\nu F=\int_0^h c_t M'(t)\,dt
                       +O\big(h^{3/4}\sqrt{\log(2/h)}\big).
$$
尤其对六阶有界读数有 $O(\sqrt h)$ 增量界。因而对本节的 $F$，用于 $D_a^2 F$ 给 $c_t-c_0=O(\sqrt t)$，换为 $c_0$ 只费 $O(h)$。从 $e$ 出发的坐标大圆给 $\sum_a \nu D_a^2 F=\Delta_S u_F(e)$，由此得 (1)。

## 二　一般读数

在 $D$ 更新一次，写 $H_t=\gamma_{D,t}F$。这是只读相邻外层的光滑函数，任意预定阶的光滑范数以及再求一次 $t$ 导数的范数，均至多为相应常数乘 $\|F\|_1$，因为固定窗内密度及其导数一致有界。于是
$$
         \nu_h F=\nu_h H_0+O_D(h),\qquad
                \nu_n^0 F=\nu_n^0 H_0 .
$$
第一节用于 $H_0$ 即得 (1)。在固定窗内对密度另求任意给定阶的自旋变量导数，仍可直接以更新核对这些变量的导数为光滑外层读数，用同一证明。因而固定窗密度的展开在任一固定阶连续可微范数下也成立。
