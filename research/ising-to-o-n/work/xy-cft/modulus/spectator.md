# 用远处一枚楔算子跨过零半径边界

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。以下引理在只具[磁楔的局域性与横向聚簇](../modular/fiber.md)、[光面测度及楔内移](../action/moment.md)和[外楔交半径的有限传播](../modular/pencil.md#局部相位的精确系数)的情形也适用。写 $\mathcal M=M(W)$ 为楔代数，$R=\widehat R$，$H=P_u$，$p=P_v$，在 $p>0$ 上有 $H=(k^2+\mathsf M^2)/(4p)$。以下的 $\mathsf M$ 都指物理质量。

## 从内部对易到全局对易

设酉 $Z$ 保持真空，$Z\mathcal M Z^*\subset\mathcal M$，且与 $p,k,R$ 强交换。假设在 $p>0$ 的每个 $0<a<R<b<\infty$ 紧留白段内，$Z,Z^*$ 保持 $\operatorname{Dom}\mathsf M$，并保持质量形式
$$
                   \|\mathsf M Z\xi\|^2=\|\mathsf M\xi\|^2 .         \tag{1}
$$
这里只对支撑在正半径紧段的向量作此假设。则
$$
               \boxed{\qquad ZH=HZ,\qquad
                              Z\mathsf M=\mathsf M Z .\qquad}      \tag{2}
$$
等式均指强交换。重点是没有假设 $Z$ 保持零半径处的边界条件。证明把一枚中心化楔算子沿横向复制至远处，使乘积真空向量的光面半径趋于无穷。取极限后两份热矩阵元分解成同一数的平方，由其非负性取回原数。

## 横向分离的两个楔算子

设 $X,Y\in\mathcal M$，$Y_d=T_y(d)Y T_y(-d)$，$\xi_d=XY_d\Omega$。对任意平移 $T(z)$，有
$$
    \lim_{d\to\infty}\langle \xi_d,T(z)\xi_d\rangle
      =\langle X\Omega,T(z)X\Omega\rangle\,
                    \langle Y\Omega,T(z)Y\Omega\rangle .             \tag{3}
$$
若左右两端的 $X,Y$ 分别换成不同的固定楔算子也成立。先在有界局部区域中用真磁局域性，把两份相隔 $d$ 的插入按区域分组。由 $\ker p=\mathbb C\Omega$ 且其正交补上 $k$ 是 Lebesgue 直积分，$T_y(d)$ 弱趋于真空投影，故得 (3)。

一般楔算子按强星拓扑取一致有界局部逼近。右侧 $Y$ 的误差在乘积向量中由 $\|X\|$ 乘真空误差控制。为说明左侧 $X$ 的误差对 $d$ 一致，取 $A'\in\mathcal M'$ 使 $A'\Omega$ 逼近 $Y\Omega$。则
$$
      \|(X-X_n)Y_d\Omega\|
      \le\|X-X_n\|\|(Y-A')\Omega\|
                 +\|A'\|\|(X-X_n)\Omega\| .
$$
这是因为横移保持 $\mathcal M'$。先固定 $A'$ 再送 $n$ 到无穷即可。此论证还允许两枚算子随 $d$ 变化，只要在移开之前各自一致有界并强收敛至固定楔算子。

设 $X,Y$ 均中心化且非零，令 $f\ge0$ 为光滑紧支剖面，$f_d(y)=f(y/d)$。在 $\xi_d$ 上 $P_{f_d}=\int f_d\,d\mu$ 的谱律满足
$$
 \lim_{d\to\infty}\langle\xi_d,e^{-irP_{f_d}}\xi_d\rangle
   =\langle X\Omega,e^{-ir f(0)p}X\Omega\rangle\,
                 \langle Y\Omega,e^{-ir f(1)p}Y\Omega\rangle
                       \qquad(r\in\mathbb R).                       \tag{4}
$$
先取 $r\ge0$。记 $U_d=e^{-irP_{f_d}}$，则 $U_d$ 将楔共轭进自身。在共同光面谱上由 $\mu(\mathbb R)=p<\infty$ 逐点有 $P_{f_d}\to f(0)p$，所以酉及伴随强收敛。横移协变同样给 $T_y(-d)U_dT_y(d)\to e^{-ir f(1)p}$。因此 $U_d\xi_d$ 是两枚楔算子的乘积向量，在各自移开前的算子强收敛至相应的 $v$ 平移。用上段带不同两槽的 (3) 即得 (4)。负的 $r$ 取复共轭。

## 两原子分离迫使半径放大

在 (4) 取两个 $0\le f,g\le1$，分别在 $0,1$ 附近为一，支撑间距 $a>0$。归一 $\xi_d$，由 (3) 和 (4)，$p$ 的谱律紧，$P_{f_d},P_{g_d}$ 各自弱趋于对应单枚算子中的 $p$ 谱律。后两份在零都无原子，因为两枚算子都中心化。因此对任意小误差，可以选固定 $0<\epsilon<K$ 使充分大的 $d$ 时除去该误差的谱权都有
$$
            P_{f_d},P_{g_d}\ge\epsilon,\qquad p\le K.
$$
这里仅用三份边缘律。在这份共同谱上
$$
      R^2=\frac1{2p^2}\iint(y-z)^2d\mu(y)d\mu(z)
              \ge\frac{a^2d^2}{p^2}P_{f_d}P_{g_d} .
$$
两个系数次序的矩形互离，故下界没有 $1/2$。于是把真空也算在 $R=0$ 上，对每个固定 $A<\infty$，
$$
            \lim_{d\to\infty}\|\mathbf1_{[0,A]}(R)\xi_d\|=0 .        \tag{5}
$$

## 余弦在触到边界前相同

假设 (1)。对支在 $0<a\le R\le b<\infty$ 的 $\xi\in\operatorname{Dom}\mathsf M^2$，有 $Z\xi\in\operatorname{Dom}\mathsf M^2$ 且
$$
                    \mathsf M^2 Z\xi=Z\mathsf M^2\xi .               \tag{6}
$$
确实用任意 $\eta\in\operatorname{Dom}\mathsf M$ 测试，先对第一槽乘半径光滑紧支截断，在 $[a,b]$ 邻域取一。该截断保持形式域，且由[传播给出的局域性](../atlas/pencil.md#紧支测试与局域性)，被删的部分对 $Z\xi$ 的质量形式配对为零。对留下的截断测试可把 $Z^*$ 搬过形式，再使用 $\mathsf M^2\xi$。后者仍支于 $[a,b]$，由 $2h^{-2}(1-\cos(h\mathsf M))\xi\to\mathsf M^2\xi$ 和有限传播立得。故可撤去第一槽截断，得到 (6)。

对上述 $\xi$，$\cos(r\mathsf M)\xi$ 在 $|r|<a$ 仍支在正半径紧段且在同一算子域。因此 $Z\cos(r\mathsf M)\xi$ 和 $\cos(r\mathsf M)Z\xi$ 满足相同的二阶波动方程和初值。投影到每个有界质量带即得唯一性。于是
$$
          [Z,\cos(r\mathsf M)]\mathbf1_{(A,\infty)}(R)=0
                            \qquad(A>|r|).                          \tag{7}
$$
一般向量先截去大半径，再以 $F(\delta\mathsf M)$ 使之进入算子域，其中 $F$ 为 Fourier 变换光滑紧支的偶 Schwartz 函数且 $F(0)=1$。有限传播保证小 $\delta$ 时支撑的下端仍大于 $|r|$，强收敛即得 (7)。

## 取回单枚算子的热读数

由 (5)、(7)，任意固定 $r$ 有 $\|[Z,\cos(r\mathsf M)]\xi_d\|\to0$。对 $\ell>0$，在 $p>0$ 有
$$
       e^{-\ell H} =
        \int_{\mathbb R}
             e^{-\ell k^2/(4p)}
              \sqrt{\frac p{\pi\ell}}e^{-pr^2/\ell}
                                 \cos(r\mathsf M)\,dr .
$$
先把 $p$ 限在正紧段，积分核的算子范数由可积高斯控制，且除余弦外都与 $Z$ 对易。由支配收敛，热交换子作用在该频带的 $\xi_d$ 上趋零。再由 (3) 在 $T_v$ 上给出的 $p$ 谱律收敛，极限律在零无原子，且 $Z$ 保持 $p$，可撤去此截断。得到
$$
       \langle Z\xi_d,e^{-\ell H}Z\xi_d\rangle
               -\langle\xi_d,e^{-\ell H}\xi_d\rangle\to0 .
$$
因 $Z$ 保持真空和横移，$Z\xi_d$ 恰是把 $X,Y$ 换成 $ZXZ^*,ZYZ^*$ 的同型乘积。这两枚也在同一楔内。对两端分别使用 (3)，取 $T_u$ 的 Cauchy 平均给 $e^{-\ell H}$，由 $H\ge0$ 即可。令 $Y=X$，两边极限分别是
$$
            \langle ZX\Omega,e^{-\ell H}ZX\Omega\rangle^2,
          \qquad
            \langle X\Omega,e^{-\ell H}X\Omega\rangle^2.
$$
正性给未平方的数也相同。中心化楔算子的真空向量在真空正交补中线性稠密，故极化给 $Z$ 与热群强交换。连同 $p,k$ 的交换得 (2)。
