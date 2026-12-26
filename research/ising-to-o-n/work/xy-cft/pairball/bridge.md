# 由光面测度取回自旋二的轴值

**条件推导，待复核。** 假设[中点迹公式](midpoint.md)的应力条件，再取四磁腿共形及其守恒自旋二系数 $B_{\rm mag}=0$，使用[螺旋度配平](balance.md)。用实空间坐标 $(x,y)$、实时间 $t$、欧氏时间 $\tau$。磁点在 $t=y=0,\ x=\pm1$，配对按 $2^q\phi(-1)\phi(1)$ 归一为一，$q=2\Delta$。把[轴上势](../pairsector/slope.md)的平移通量写成 $\mathcal Q=2q/\pi$，与外楔交的算子 $Q$ 区分。记
$$
        h(z)=4(1-z^2)\sum_{j\ge2} W_j P_j''(z),\qquad
          W_j=\sum_D w_{Dj} C_D,\quad U_2=\sum_{j\ge2}W_j .
$$
$D$ 为三维初级维数，$j$ 取偶自旋。此处 $h$ 是[配平式 (3)](balance.md#结论)中的同一份角函数。令 $F$ 专指[中点公式 (1)](midpoint.md#两磁点间的真实迹在光面中点的严格检验)的函数，$d=\Delta-1/2$。

## 结论

在 $-1<z<1$，有
$$
    \boxed{\qquad
        F(z)=\frac{\pi}{32}h(z)+\frac{\Delta}{4}(1-z^2).
    \qquad}                                                        \tag{1}
$$
特别 $h$ 在开段上有实解析代表。并且
$$
 \boxed{\qquad
        -\frac{\mathcal Q}6<U_2,\ W_2\ \le-\frac1{3\pi},\qquad
        -\frac{8\Delta}{\pi}<h(0)\le-\frac4\pi .
 \qquad}                                                           \tag{2}
$$
这里两份下界均严格，因为 $B_{\rm mag}=0$ 时磁场不共形，见[应力的磁投影](../separated/sensor-ward.md#共形时的四磁腿)。这排除了[自旋二有号谱例](../pairsector/example.md)的 $U_2=0$，不排除其它谱。推导用虚拟标量的真空向量，不假设该标量本身能作为局部场。

## 光面上的原函数

由[真实应力二点](../separated/curl.md#精确伸缩的情形)，$\Theta=4T_{uv}-T_{yy}$ 的真空向量在正质量锥上除以 $2m^2$ 后仍定义温和的向量值分布，记为 $\mathcal U(X)\Omega$。事实上应力迹的谱密度为常数乘 $m^3$，相除后的平方密度为常数乘 $m^{-1}$，无锥壁原子。实时间波算子 $\square=4\partial_u\partial_v-\partial_y^2$，故
$$
                         \Theta\Omega=-2\square\mathcal U\Omega.
$$
这里 $\Theta$ 是欧氏迹的延拓取反，因而 $\mathcal U$ 正是[线段上的虚拟插入](balance.md#标量虚拟插入)。

先将两枚实磁点都作实光滑时空涂抹，支撑在原点对的两个小邻域，所成乘积记 $C=B_0 A_0$，正轴的一枚为 $A_0$。两窗类空，$C$ 形式自伴。记
$$
    V_C(X)=\langle\mathcal U(X)\Omega,C\Omega\rangle-
                       \langle C\Omega,\mathcal U(X)\Omega\rangle .
$$
这是光滑函数。若 $X$ 与两窗可被同一对互补楔严格分开，则 $V_C(X)=0$。确实将 $X$ 附近的实窗先作用到 $\Theta$，所得真空向量在相应楔的实标准空间，由[应力从属](../pairsector/affiliation.md)成立。质量乘子 $1/(2m^2)$ 的有界实截断与楔模群和共轭均交换，因它们是几何推进及边反射，故保持同一实空间。取截断极限后，与另一楔的形式自伴磁词真空向量的内积为实。特别，若两窗在距原点有界的位置，$V_C$ 只可能支在 $\sqrt{x^2+y^2}\le |t|+c$，取朝空间位置的楔即可。

固定 $z$ 在 $(-1,1)$ 的内紧段，取窗充分小。在 $u=z,\ v<-z$ 时 $X$ 与 $B_0$ 类空，故
$$
         \langle B_0\Omega,[\Theta(X),A_0]\Omega\rangle
                       =-2\square V_C(X).
$$
在 $v\ge-z$ 时左侧为零，因与 $A_0$ 类空。由此
$$
   \int \langle B_0\Omega,[\Theta(z,v,y),A_0]\Omega\rangle\,dv\,dy
                =-8\int \partial_u V_C(z,-z,y)\,dy .                \tag{3}
$$
分部积分时用负端 $\beta(v/L)$ 截断。$\partial_y^2$ 项由支撑消失，$v$ 的大负端误差有 $L^{-1}\beta'(v/L)$ 乘 $\partial_u V_C$，支在 $|y|\le c'\sqrt L$。完全如[二进带上界 (3)](trace.md#因果支撑及大负时间)，此时取分量指数零，因为 $\mathcal U$ 的谱范数即 $dp\,dk\,dm/p$，$\partial_u$ 只多 $\ell=P_u$ 的谱变量。故误差趋零。这里没有将 $\mathcal U$ 与一枚磁窗交换。

## 回到欧氏零时面

可取两枚实空间窗分别固定于两个小盘，并在同一实时间用一个共同的光滑实偶平均 $\rho_\epsilon(t)$，支于 $|t|<\epsilon$，积分一。此时 $C_\epsilon\Omega$ 是两枚等时空间窗乘积 $C_0\Omega$ 的共同时间平移平均。$C_0\Omega$ 是 Hilbert 向量，因[等时磁乘积](../action/plane.md#自由态的等时群)的普通平方矩由局部可积的二点配对控制。故 $C_\epsilon\Omega\to C_0\Omega$ 按原范数成立。

说明 (3) 也可对这些共同平均使用。对严格类空分离的两磁点，乘积作用于真空后关于位置连续，取某个固定的负能量幂范数即可。具体用[双曲线的转移截断](../coboundary/curve.md#双曲线的形式极限)，但固定两点时只用该文的单点图界 (4) 及跨点类空交换。输出能带 $\le L$ 时，将两枚转移同时截在 $8L$，误差按尺度倍增后为 $O_N(L^{-N})$，因为高正转移可换至最左、高负转移可换至最右。首项由点场带界至多 $C L^{2\Delta}$，且随位置连续。相加即得任意负幂次数大于 $2\Delta$ 的所称结论。对共同时间再作固定光滑平均，输出能量乘快速下降函数，故可在所有能量图范数用两时间差的小光滑平均撤到零。零时向量与前述等时磁乘积相同，可在左边取留有热隙的欧氏准备，内部两点在共同实时间零附近严格类空，按[互换两槽的解析延拓](../pairsector/wightman.md#类空交换)恢复等时值。一次空间旋转微分只需移至空间测试上，故 (3) 的大负端估计在撤时间差平均时一致。左边也可直接用[磁点公式 (3)](midpoint.md#结论)的光滑代表。对有相互依赖时间的光滑测试，按乘积窗逼近即可。

令 $E=H+p$ 为普通时间能量，记
$$
        U_\epsilon(\tau,x,y)
          =\langle\mathcal U(0,x,y)\Omega,
                         e^{-|\tau|E} C_\epsilon\Omega\rangle .
$$
按时间反射的实结构此值为实，因为两枚磁点同时用实偶时间平均，$\mathcal U$ 为实标量。故 $V_{C_\epsilon}(0,x,y)=0$，按实时间平移的符号，
$$
    \partial_u V_{C_\epsilon}(z,-z,y)
                   =i\,\partial_\tau U_\epsilon(0+,z,y).
$$
取欧氏 Laplace 算子 $\nabla^2$。将 $\theta_\epsilon$ 定义为 $U_\epsilon$ 公式中把 $\mathcal U$ 换成 $-\Theta$，有分布等式
$$
     \nabla^2 U_\epsilon+\tfrac12\theta_\epsilon
                =2\delta_0(\tau)\partial_\tau U_\epsilon(0+,x,y).
                                                                    \tag{4}
$$
两侧在 $x$ 的上述内紧段上，只用 $y$ 有界的局部测试，因为右侧由楔分隔支撑在有界段内。结合 (3)，先对 $\tau,y$ 用等于一于该支撑邻域的截断，再乘 $-4i$，即得 (3) 的左边。

在远离两磁盘的内部柱上送 $\epsilon\to0$。$\theta_\epsilon$ 按光滑函数趋向真实分离欧氏迹，由[混合场的解析性](../pairsector/wightman.md#有序管与实边)在三点等时互离的邻域成立。对 $U_\epsilon$，在两空间变量的任意固定光滑紧支测试上，$\mathcal U$ 的真空向量留热隙 $|\tau|$ 后的范数为 $O((1+|\log|\tau||)^{1/2})$，$0<|\tau|\le1$。确实在普通空间动量 $k$ 上有快速下降，余下积分为
$$
       \int_{|k|}^\infty e^{-2|\tau|E}(E^2-|k|^2)^{-1/2}\,dE
             \lesssim 1+\log_+(1/(|\tau||k|)).
$$
该上盖局部可积。故由 $C_\epsilon\Omega$ 的原范数收敛，(4) 的左边按分布取极限，$U_0$ 无须另加等时项。

## 缩回两点

对 $\tau\ne0$，$U_0$ 就是[虚拟标量 (1)](balance.md#结论)的点对配对按两个空间窗积分。可先在同一时间反射平面、$|\tau|$ 足够大处用两腿小球展开，随后在 $\tau>0$ 由热隙解析性延拓，$\tau<0$ 用偶性。空间点对稍作移动只需相似变换。将两个空间窗收缩到中心并作固定的 $2^q$ 归一，$U_0$ 在轴附近按局部可积函数收敛到该页的 $\mathcal U(x,\rho)$，$\rho^2=\tau^2+y^2$。事实上按该页式 (8)，在 $x$ 的任一内紧段上用椭圆坐标 $a=\cosh R,\ c=x/a$，有
$$
       \|G(a,\cdot)\|_2\lesssim R^{1-q}(1+|\log R|).
$$
在这里 $\rho\asymp R$，面积元带 $R$ 因子，分母 $a^2-c^2$ 一致离开零。这证明局部可积，固定函数在小平移、转动及尺度变化下按局部一阶范数连续，故上述收缩成立。真实迹直接按分离处的光滑性收缩。由此 (3) 的左侧收缩为 $-4i F''(z)$，而 (4) 的左侧收缩为
$\nabla^2\mathcal U+\tfrac12\operatorname{tr}T^E$，这里已取归一配对。

在轴外最后一个分布为零。用 $a=\text{常数}>1$ 的椭圆面从外部趋于轴，读出其线上系数。对 $x$ 的内紧段上的光滑测试 $\varphi$，延成靠轴只依赖 $x$ 的测试，椭圆面向外通量为
$$
       2\pi\int_{-1}^1
             (a^2-1)\big(\varphi(ac)\partial_a\mathcal U
                           -\mathcal U\,c\varphi'(ac)\big)\,dc .
$$
这是三维柱对称 Laplace 算子的面积元与法向导数的乘积，亦可直接由
$\rho=\sqrt{(a^2-1)(1-c^2)}$ 计算。被删去细管的体积分趋零，由局部可积性和分离迹的有界性。将 $\mathcal U=G/(a^2-c^2)$ 代入，$\mathcal U$ 不带导数的项均由上述上盖趋零。由[配平式 (3)](balance.md#结论)，剩余项正好为
$$
            2\pi\left\langle\frac{h''}{64}-\frac{\mathcal Q}{16},
                                                   \varphi\right\rangle .
$$
其中测试随 $a$ 的变化按光滑拓扑收敛，可直接用该页分部积分证明中的一致上盖。对照 (3)、(4)，有
$$
                F''=2\pi\left(\frac{h''}{64}
                                           -\frac{\mathcal Q}{16}\right).
$$
积分后两端都是偶函数，至多差一个常数。$h/(1-z^2)$ 可积，见[配平证明中 $F(1,\cdot)$ 的一阶范数](balance.md#含角端的弱极限)。而 $F$ 由 (1) 所引 Fourier 积分在两端趋零，故常数为零。代入 $\mathcal Q=4\Delta/\pi$，得 (1)。

## 取角系数

由[轴值绝对收敛](../pairsector/slope.md#到轴的两个估计)和 Legendre 正交，
$$
       \int_{-1}^1 h=16 U_2,\qquad
                  \int_{-1}^1(1-z^2)h(z)\,dz=\frac{64}5 W_2 .
$$
首式用 $\int(1-z^2)P_j''=4$，次式用 $P_2''=3$。在 (1) 中相应得到
$$
 \begin{aligned}
      U_2&=-\frac{\mathcal Q}6+\frac2\pi\int_{-1}^1 F(z)\,dz,\\
      W_2&=-\frac{\mathcal Q}6+\frac5{2\pi}
                                  \int_{-1}^1(1-z^2)F(z)\,dz .
 \end{aligned}                                                      \tag{5}
$$
对每个 $n=0,1$，$\int(1-z^2)^n F(z)\,dz$ 在 $B_o$ 上的谱权严格正，因为换元 $z=\tanh w$ 后只需
$$
     \int \operatorname{sech}(w)^l e^{itw}\,dw
       =\frac{2^{l-1}}{\Gamma(l)}
               \left|\Gamma\!\left(\frac{l+it}2\right)\right|^2,
                  \qquad l=1-d+2n+2 .
$$
下界用 $B_o$ 非零，上界用 $B_o\le1$ 及满值时 $F=d(1-z^2)/4$。同样比较 $F(0)$ 即得 (2)。
