# 多个独立时间的稳定取样

**研究推导，待复核。** 以下给出一组全纯的线性系数，用于把实格点上带指数误差的共同解析图，转成有辅助空间的算子范数估计。对[内柱八点图](../modular/touch.md)只需取八个坐标。各槽的系数可同用一套，不要求逐次插值时用缩小的指数率支付后面所有系数。

## 一个变量

取开矩形
$$
          D=\{z: |\operatorname{Re}z|<r,\ |\operatorname{Im}z|<h\},
$$
一个关于两轴对称的闭内矩形 $D_0$，以及含零的非退化实闭区间 $I\subset D_0$，$I=-I$。取样集为 $J_d=I\cap d^{-1}\mathbb Z$。记 $\mathscr H=A^2(D)$ 为面积测度的平方可积全纯空间，$\delta_z$ 为评价泛函。对任意固定 $\eta>0$，有一组全纯系数 $p_x(z)$，$x\in J_d$，满足
$$
 \begin{aligned}
      &p_{-x}(-z)=p_x(z),\qquad
                 \overline{p_x(z)}=p_x(\bar z),\\
      &\sup_{z\in D_0}\sum_x |p_x(z)|\le C e^{\eta d},\\
      &L_z=\sum_x p_x(z)\delta_x,\qquad
        \sup_{z\in D_0}\|L_z\|_{\mathscr H^*}\le C,\qquad
        \sup_{z\in D_0}\|\delta_z-L_z\|_{\mathscr H^*}
                                      \le C e^{-\gamma d} .           \tag{1}
 \end{aligned}
$$
$\gamma>0$ 可以依赖所有固定几何和 $\eta$，不要求大于 $\eta$。

取 $S:\mathscr H\to\ell^2(J_d)$ 为实格点评价乘 $|J_d|^{-1/2}$。将奇异值小于 $e^{-\eta d}$ 的部分置零，对余下奇异值取逆得 $R:\ell^2\to\mathscr H$。则 $P=RS$ 是正交投影，取
$$
                   p_x(z)=|J_d|^{-1/2}(R e_x)(z).
$$
反射和复共轭等变性随奇异值截断保持。由紧内区的均值界，$\sup_{D_0}\|\delta_z\|<\infty$。于是 $\sum_x|p_x(z)|\le\|\delta_z R\|$，且 $L_z=\delta_z P$，得前面各项。对 $\|f\|_{\mathscr H}\le1$，残差 $g=(1-P)f$ 的范数至多一，在 $J_d$ 上有 $|g(x)|\le |J_d|^{1/2} e^{-\eta d}$。在稍大内矩形有一致常数界。按[实网格插值和三圆传递](../modular/tilt.md#交域估计)，$D_0$ 上 $\sup|g|\le C e^{-\gamma d}$。具体可先在 $I$ 的小子段取 $\lfloor c d\rfloor+1$ 个近等距格点，在较大复盘内用 Cauchy 余项，取 $c$ 小使插值权不超过 $e^{\eta d/2}$。由小复盘沿有限个重叠圆盘传至 $D_0$。这给出 (1)。

## 多个变量

固定整数 $m$。设 $F_d$ 在 $D^m$ 中全纯，$\sup |F_d|\le e^{o(d)}$，格点函数 $G_d$ 满足
$$
              \sup_{J_d^m}|G_d-F_d|\le e^{-c_0 d},
                    \qquad c_0>0 .
$$
取 $m\eta<c_0/2$。每槽给任一点 $z_j\in D_0$，对第 $j$ 槽可用 $L_{z_j}$，也可在 $z_j\in J_d$ 时改用 $\delta_{z_j}$。则这些泛函的乘积作用于 $G_d$ 所得模至多 $e^{o(d)}$。若至少一槽改用 $\delta_{z_j}-L_{z_j}$，$z_j\in J_d$，则所得模至多 $e^{-c_1 d}$，某个 $c_1>0$ 对所有选择一致。

事实上格上误差付至多 $(1+Ce^{\eta d})^m$。对 $F_d$ 本身用 $A^2(D^m)=\mathscr H^{\otimes m}$，可由单轴正交基及 Fubini 得到。对全纯部分每槽只付 (1) 的对偶范数，因此只要一槽为残差即有固定指数率。结论也适用于反射、复共轭及二者的组合。这样并未把一个实格点处的转移视为能在整个复带中解析移动的算子。
