# 三球面同向源给出的半球相对熵

**伸缩不动磁聚点上的推导，待复核。** 取[三球面压强](sphere.md)的 $P,h,\nu,\rho,V=2\pi^2$。$S^3\subset\mathbb R^4$ 的坐标为 $(x_0,x_1,x_2,x_3)$，赤道是 $x_0=0$。在赤道的单位 $S^2$ 上取磁场径向 Hilbert 空间 $\mathcal H$、能量 $D$ 和真空 $\Omega$。$M$ 为开半球 $x_1>0$ 的磁双锥代数。以 $[F]$ 表 $x_0>0$ 中读数的径向制备，按[球面分隔](../aperture/germ.md)即预测到赤道磁芽。写
$$
   F(T)=F_P(T),\qquad W_+=\widehat X(\mathbf1_{x_0>0}),\qquad
             \xi_T=e^{-F(T)/2}[e^{T W_+}] .
$$
这些向量由球面反射归一，实数 $T$ 可正可负。以下在标准空间中对 $M$ 取 Araki 相对熵。

## 结论

有
$$
 \boxed{\begin{aligned}
      D_M(\xi_T\Vert\xi_U)
         &=(T-U)F'(T)-F(T)+F(U),\\
      \langle\xi_T,D\xi_T\rangle
         &=\frac{4\pi h}{3V}\,T F'(T).
 \end{aligned}}                                                     \tag{1}
$$
特别地，$F(T)=D_M(\Omega\Vert\xi_T)$。同一相对熵结论对[完整物理网](../fixed/group.md#结论)的半球也成立，向量留在磁子空间内。

在这些旋转不变态上取半球一侧的能量权 $2\pi(x_1)_+$，对全能量的平均权为 $\pi/2$。于是如下有限差有精确公式，
$$
 \boxed{\begin{aligned}
       S_*(T)
        &:=\frac\pi2\langle\xi_T,D\xi_T\rangle-D_M(\xi_T\Vert\Omega)\\
        &= F(T)-\frac1\rho T F'(T)\\
        &= -\frac23 V B_P T^\nu+\mathcal F(P)+O(T^{-\nu})
                                                 \qquad(T\to+\infty).
 \end{aligned}}                                                     \tag{2}
$$
此处第一行**定义**所用的有限量。没有对半球单独赋予绝对熵，也未证明按原格熵相减或按穿缝极限恰为这一数。完整模对数在此对称态上的两侧差为零，不能以它代替第一行的单侧权。

## 赤道上的磁乘子和模角

赤道上写 $n=(x_1,x_2,x_3)\in S^2$。令
$$
      B=2\pi\int_{S^2}(n_1)_+ X_0(n)\,d\sigma(n)
$$
为球面磁迹乘子，$X_0$ 表对数半径零的第一色。$B$ 从属于 $M$。确实对支撑紧含于半球的光滑窗，用[时间零局部磁迹](../comparison/germ.md)及[磁球换图](../fixed/cayley.md#映射)即可。再以光滑窗作球面二阶逼近，酉指数强收敛。球面迹与原等时乘法的换图可在有隙磁词制备之间先验算矩，再用 Wick 及稠密性，见[磁场标签的识别](../copy/magnet.md#基本磁标签的识别)。

以 $R_\theta$ 表使 $x_0$ 的速度为 $x_1$、$x_1$ 的速度为 $-x_0$ 的三球面旋转。$B_\theta$ 是上述真读数转动后的版本。体积元在 $(\theta,n)$ 中为 $n_1\,d\theta\,d\sigma(n)$，其中 $n_1>0$。因此
$$
    \int_0^{1/2}B_{2\pi v}\,dv=W_+,\qquad
    \int_0^1 B_{2\pi v}\,dv=\widehat X(1).                         \tag{3}
$$
可先在二阶中算，等角及异角的球迹配对均由可积的弦长核给出。各 $B_\theta$ 有共同的全体指数矩。

## 向量的角延拓

令 $K=\log\Delta_{M,\Omega}$、$C=K/(2\pi)$。在球面芽的径向坐标中，有限能带上
$$
                            C=-\tfrac12(P_1+K_1),
$$
右侧为朝 $n_1$ 的平移和特殊共形生成元。这是[赤道坐标的模生成元](../fixed/cayley.md#径向坐标中的实时间生成元)，该文平坦单位盘在球面对应于其第一坐标为负，故取其第一坐标为 $-n_1$。直接核对，在 $x_0>0$ 对应的单位球坐标 $y=(x_1,x_2,x_3)/(1+x_0)$ 中，$R_\theta$ 的速度为
$$
               -\tfrac12(e_1+2 y_1 y-|y|^2e_1).
$$
这也确定了实幂方向。

若 $G$ 是若干不同角上 $B_{\theta_i}$ 的有界连续函数，$0\le\theta_i\le\pi$，且 $0\le\theta\le\pi-\max_i\theta_i$，有
$$
                          e^{\theta C}[G]=[R_\theta G].             \tag{4}
$$
给出定义域论证。在各角严格内部时，对任意有限能带向量 $\eta$，有
$$
         \frac d{du}\langle\eta,[R_uG]\rangle
                       =\langle C\eta,[R_uG]\rangle .
$$
先在互离的磁点词和严格位于上半球的紧集上用[径向生成元](../stress/radial.md#截能生成元)的点变换律，每个点带自身标量权。这也可先将有限能带测试放在南极，再将共同旋转倒移到该测试上，使用[球面点场的生成元](../copy/cylinder.md#生成元)。对窗的多项式可先去掉赤道旁小条带和成对相近的积分位置，再用 Wick 的可积上盖。对有界连续函数则以有限磁迹的多项式在普通二阶中逼近，因为这些变量有全部指数矩。各误差在共同转动下不变，故微分式以分布传递，右侧连续。到达边角时以二阶连续性取极限。

若 $\eta$ 支在 $D\le E$，每次 $C$ 只加一档且范数成本至多 $C_0(E+1)$，见[带上的估计](../copy/cylinder.md#生成元)。所以全体有限能带向量有共同正的解析半径。将所示微分式迭代，余项用同样的带界及 $G$ 的二阶界控制，得对充分小的 $\theta$，
$$
                 \langle e^{\theta C}\eta,[G]\rangle
                         =\langle\eta,[R_\theta G]\rangle .
$$
有限能带向量是此小 $\theta$ 的 $e^{\theta C}$ 的图核心。事实上，若一个图向量与所有这类图配对为零，则在测试端先作 $e^{zC}$，仍在零点所有导数为零。按共同余量延拓到整根虚轴，得到对 $e^{itC}$ 平移后的所有图都为零。用实参数高斯平均及有限能带的 Hilbert 稠密性，平移后的图张满整图。故小步的闭算子配对给 (4)，沿途分段即得全角。端点的极限也可每步直接用闭性。

## 有界扰动再取极限

对实有界连续函数 $f$，以 $f(B)\in M$ 作扰动。由[有界模扰动 (2)](araki.md#单个有界扰动)，
$$
 \begin{aligned}
       e^{(K+f(B))/2}\Omega
           &=\left[\exp\left(\int_0^{1/2}
                                 f(B_{2\pi v})\,dv\right)\right],\\
       Z(f(B))&=E_P\exp\left(\int_0^1 f(B_{2\pi v})\,dv\right).
 \end{aligned}                                                       \tag{5}
$$
确实从每一项的右端起作 (4)，每次再在赤道放一个乘子即乘同一份 $f(B)$，这是制备按给定赤道取条件期望的性质。于是展开中的时间单纯形积分就是普通指数的相应项。第二行由赤道反射及给定芽后两侧独立即得。对完整物理半球，磁乘子按[共同物理实现](../modular/axisboost.md#在全部局部量子激发上变换磁算子)提升，真空及模群约化到磁空间。半球由楔或盘换图，见[完整物理共形群](../fixed/group.md#结论)。故所有含这些乘子的 (5) 也在完整空间成立。

令 $B_l$ 表将 $B$ 的数值截在 $[-l,l]$，此处下标专用于截断。记 $T B_l$ 对应的归一向量为 $\xi_{T,l}$。由 (3)、(5)，有
$$
          \xi_{T,l}\to\xi_T,\qquad
           \log Z(TB_l)\to F(T),\qquad
        \langle\xi_{T,l},B_l\xi_{T,l}\rangle,\,
        \langle\xi_T,B_l\xi_T\rangle\to F'(T).                      \tag{6}
$$
前两项由 Jensen、共同指数矩以及赤道条件预测的二阶收缩。后两项对整圈球面插入截断乘子，极限为全源下 $B$ 的均值，即 $F'(T)$，因整圈平移不改真实场律。由[闭性 (5)](araki.md#一列扰动的闭性)即得 (1) 在 $U=0$ 的情形。

对一般 $U$，先用[有界时的两态公式 (6)](araki.md#改变参考态)，同时取 $TB_l,UB_l$，由下半连续得所求相对熵的上界。特别地 $D_M(\Omega\Vert\xi_U)<\infty$，故 $\xi_U$ 对 $M$ 分离。每份 $\xi_{U,l}$ 都被真空模共轭固定，故 $\xi_U$ 也循环。固定整数 $m$，在参考向量 $\xi_U$ 上用扰动 $W=(T-U)B_m$，则
$$
 \begin{aligned}
    D_M(\xi_T\Vert\xi_U)&\ge\langle\xi_T,W\xi_T\rangle
                                             -\log Z_{\xi_U}(W),\\
    Z_{\xi_U}(W)
       &=\lim_{l\to\infty}
                  \frac{Z(UB_l+W)}{Z(UB_l)} .
 \end{aligned}
$$
第二行由[换态与模图极限 (6)–(7)](araki.md#改变参考态)。送 $m\to\infty$，用 (5) 和同样的指数可积性，第二行趋于 $e^{F(T)-F(U)}$，第一行给相反方向。故 (1) 首式成立。

## 整份能量

用欧氏半径等于一对应赤道的立体坐标，令 $v$ 为半径的对数。球面度量为 $\operatorname{sech}^2(v)(dv^2+g_{S^2})$。写 $Y_v$ 为[球柱时间磁迹](pulse.md#一串等距球面)在**第一色**取常数窗一的读数。于是
$$
    W_+=\int_{-\infty}^0 a(v)Y_v\,dv,\qquad
                              a(v)=\operatorname{sech}^{3-h}(v).
$$
对制备施 $e^{-sD}$，将各读数移到 $v-s$，$s\ge0$。故 $[e^{TW_+}]$ 的热演化在零点的右导数为
$$
       T\left[e^{TW_+}
                  \left(\int_{-\infty}^0 a'(v)Y_v\,dv-Y_0\right)\right].
$$
确实在值域 $L^p$ 中先取线性插入对 $s$ 的导数，因 $Y_v$ 的共同有限矩和时间连续性，右侧各项收敛。指数由 Jensen 的共同指数矩在二阶传递。这也证明 $\xi_T\in\operatorname{Dom}D$。

与本身配对后，整球加源时每一 $Y_v$ 的均值是
$$
                4\pi\,\operatorname{sech}^h(v) F'(T)/V.
$$
使用 $\int_{-\infty}^0 a'(v)\operatorname{sech}^h(v)\,dv=(3-h)/3$，得到 (1) 余式。因 $\rho^{-1}=(3-h)/3$，代入即得 (2) 的精确等式。最后用[球面强场展开及导数](sphere.md#两个发散系数及有限部)得到所述有限部。
