# 单缝的条件局部极限与薄柱版本

**条件推导，待复核。** 沿用[单缝中心极限](central.md)的三维临界自由 XY 与标准柱曲率一致有界假设，取同一组密度一尺度 $R=2^n$、同一小盒边长 $m=2^{n-\lfloor\sqrt n\rfloor}$ 和盒外流 $\mathcal E_n$。给定非零实测试 $f\in C_c^\infty(\mathbb R^2)$，写
$$
          Q=Q_R(f),\qquad M=M(R)\asymp\log R,
          \qquad \sigma^2=\int |\nabla f|^2 ,
$$
用 $\rho_\sigma$ 表方差 $\sigma^2$ 的中心正态密度。

## 精确到接近一个格步的窗口

只要 $w=w_R>0$ 且 $Rw\to\infty$，
$$
 \boxed{\quad
 \mathbb E\sup_{a\in\mathbb R}\frac{\sqrt M}w
  \left|\Pr\{Q\in[a,a+w]\mid\mathcal E_n\}
      -\int_{a/\sqrt M}^{(a+w)/\sqrt M}\rho_\sigma(x)\,dx\right|
              \longrightarrow 0 .
       \quad}                                                       \tag{1}
$$
取半开或开窗也成立。这里和[中心极限 (1)、(2)](central.md#结论)还可改用任何自由有限子图，只要它含所有支撑所需小盒及其内部普通边。例如可用时间厚度仅为 $m$ 的自由柱，横截面较测试支撑各多留两倍 $m$ 的距离即可。所有极限按这种子图选择一致。

有限子图的中心极限沿用原证明。给出盒外流以后，各盒的条件方差仍有相同下界；总方差由[增边](../../continuity/cumulant.md#增边导数)至多为全格值。四次矩所用的平滑截断可在全格上定义，并仅在实际存在的边上读数，由[实流偏移增边](../../lee/potential.md#纯虚偏移的单调性)取指数矩上界。因此该文 (8) 及其后的条件余项均不变。

## 条件特征函数

记 $\psi_n(t)=\mathbb E[e^{\mathrm i t Q/\sqrt M}\mid\mathcal E_n]$。给定盒外流后，[条件小盒估计 (1)](seam.md#给定全部外流再铺盒)仍给
$$
 |\psi_n(t)|\le
 \begin{cases}
         e^{-c t^2}, & |t|\le\sqrt{RM},\\
         e^{-c t^2/M},& \sqrt{RM}<|t|\le c_0 R\sqrt M .
 \end{cases}                                                       \tag{2}
$$
事实上在一阶导数模有正下界的固定小方块内，用半边长至多 $c\sqrt R$ 的更小盒读 (5)。只须把这些盒全放在边长 $m$ 的原盒内部。因 $m/\sqrt R\to\infty$，每个原盒中仍可铺满固定比例的面积，且有正比例的原盒可用。给出其余边后无论剩余整数荷为何，均有同一衰减。小方格回路同理。若只保留 $f$ 支撑所需的原盒，可把一阶导数的开小方块进一步缩到 $f\ne0$ 的区域内。

于是由条件中心极限、支配收敛及 (2)，
$$
       \mathbb E\int_{|t|\le c_0 R\sqrt M}
             |\psi_n(t)-e^{-\sigma^2t^2/2}|\,dt\longrightarrow0 .
$$
同时按[反集中 (2)](seam.md#给定全部外流再铺盒)，$Q/\sqrt M$ 的条件律在任意长 $a\ge0$ 的区间上质量至多 $C(a+1/(R\sqrt M))$。

取概率密度 $k(x)$ 正比于 $[\sin(x/4)/(x/4)]^4$，其 Fourier 支撑在 $[-1,1]$，一阶绝对矩有限。以 $A=c_0R\sqrt M$、$k_A(x)=A k(Ax)$ 分别卷积条件律和正态律。由上式及 Fourier 反演，两密度一致距离的期望趋零。长 $w/\sqrt M$ 的窗上误差至多为长度乘该一致距离。撤去卷积的误差由两端移动及反集中界至多为 $C/A$，对两种律都成立。乘 $\sqrt M/w$ 后这项趋零，证得 (1)。
