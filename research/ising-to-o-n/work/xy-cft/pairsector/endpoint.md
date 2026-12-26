# 带迹应力的两磁腿投影与一个单侧极限

**条件定理，研究推导待复核。** 在[平面两腿](plane.md)的条件下，再假定[带迹应力](../separated/sensor-ward.md)的条件 W、H 及单盒恢复 (P)。在 W、[正场环检验 U](../winding/replace.md) 和分离四点共形下可以使用。这里只向两磁腿空间投影，不作全场反演。新的单侧极限有两种可能值，尚未从前提中排除零值。

## 结论

在一个欧氏平面上写 $z=x+it,\ w=x-it$。磁点放于 $x=\pm1,t=0$，定义
$$
   T_{zz}=\tfrac14(T_{xx}-2iT_{xt}-T_{tt}),\qquad
   F(z,w)=\big\langle T_{zz}(x,t)V(-1,1)\big\rangle ,
$$
其中 $V$ 是[归一化单态](plane.md#两个平面最低权)。$T$ 为上引由局部读数得到的带迹应力。置 $z=\cosh\xi,\ w=\cosh\eta$。有一列实数 $c_{hk}$，其中 $(h,k)$ 取自[平面最低权 (1)](plane.md#两个平面最低权)，使
$$
 \begin{gathered}
   \mathcal A(\xi,\eta)=
      \sum_{h,k} c_{hk}
            e^{-(h-1/2)\xi-(k-1/2)\eta},\qquad
   \sum_{h,k}\frac{|c_{hk}|^2}{\lambda_{hk}N(h)N(k)}<\infty,\\
   \boxed{\quad
   F(z,w)=-\partial_z^2
              \frac{\mathcal A(\xi,\eta)}{\sinh\xi\,\sinh\eta}.
          \quad}                                                    \tag{1}
 \end{gathered}
$$
在 $\Re\xi,\Re\eta>0$ 两变元独立，级数及任意阶导数局部一致绝对收敛。在欧氏点 $t<0$ 时从 $-\pi<\Im\xi<0,\ \eta=\bar\xi$ 读取，$t>0$ 时取 $0<\Im\xi<\pi$。两变量还可在 $z,w>1$ 独立取值。

取任一固定 $z>1$，$w$ 沿实正轴送到无穷，则
$$
 \boxed{\quad
   -\frac{4\pi}{3\Delta}(z^2-1)^{5/2}
         \lim_{w\to+\infty} w F(z,w)
     =
   \begin{cases}
       1,& B>0,\\
       0,& B=0 .
   \end{cases}
       \quad}                                                       \tag{2}
$$
其中 $B$ 是[四磁腿系数](../stress/diagonal.md#模板和四磁腿量)。取一的分支等价于全部磁矩共形。正轴上的 $z,w$ 表示保持类空的延拓。若固定 $z$ 改作 $w$ 任意有界变化，两者都在欧氏分离域的共同解析延拓中，不需假定 $T$ 为共形初级。

## 投影只由一列常数指定

先取正时间半平面的 $T_{zz}$ 反射向量。按[联合分离核](../stress/trace.md)与[精确伸缩](../separated/sensor-ward.md#伸缩与单磁腿)，它与自身的 Gram 核可由
$$
     T(\zeta)(p,l)=C p^2 e^{ip\zeta-il\bar\zeta}
                                      \in L^2(\mathbb R_+^2,dp\,dl)
                                                                    \tag{3}
$$
实现。确实反射及复共轭合用仍是 $T_{zz}$，平面转动及维数三使相对坐标的二点正比于 $z^{-5}w^{-1}$，而 (3) 的 Gram 核正是此形，模常数由竖直方向配对决定。若该常数为零，反射 Cauchy 直接给 (1) 且全系数为零。否则可取 $C>0$。(3) 的张成稠密，由 $p-l,p+l$ 的 Fourier 与 Laplace 唯一性即得。

把一般 $T$ 向量投向点对闭包，再送到[两腿直和](plane.md#盘到半平面)，得收缩
$$
      I:L^2(dp\,dl)\longrightarrow\mathcal G .
$$
水平平移、正时间平移及伸缩都交织。前两项用酉平移与自伴半群，点对闭包对它们约化。伸缩用平面反射空间的酉作用，此处全部磁矩有共同伸缩，$T$ 按维数三变换。也可只比较两组向量和交叉项的 Gram 核。

还要用[相反倍数的伸缩 (6)](plane.md#反射空间内的变换)。一对互离正半平面磁点的像记 $V_+$，应力向量为 $T(\zeta)$。对小实 $\theta$，
$$
   \left\langle I D(-\theta)T(\zeta),D(\theta)V_+\right\rangle
                   =\left\langle I T(\zeta),V_+\right\rangle .
$$
因为 $D(-\theta)T(\zeta)=e^{-2i\theta}T(e^{-i\theta}\zeta)$，反射后也把位置转过 $\theta$，应力的转动权被共轭后的系数消掉。把左边第一处 $-\theta$ 换成 $-\bar\theta$，两槽的向量按上引竖带论证和 (3) 全纯或反全纯延拓。取 $\theta=ib$ 即知 $I$ 交织 $D(ib)$，因两种符号的 $b$ 都保持点对闭包。全程只用真实欧氏旋转。

由 $p-l,p+l$ 谱投影的交织，$I$ 在每个分量上均为乘法，乘子向量几乎处处的平方和不超过一。两种伸缩使乘子同时对 $p,l$ 的独立正伸缩不变。取对数坐标，以平移不变性可取常向量 $u=(u_{hk})$。特别地 $\sum |u_{hk}|^2\le1$。

## 直接作 Laplace 变换

在两端之间选水平反射面，用 (3) 与[点对公式 (3)](plane.md#盘到半平面)作内积。$t<0$ 时每项是
$$
    C\bar u_{hk}\sqrt{\lambda_{hk}N(h)N(k)}\ e^{i\pi(h-k)/2}
    \int_{p,l>0} p^2 e^{-ipz+ilw}
                        J_{h-1/2}(p)J_{k-1/2}(l)\,dp\,dl .
$$
对 $\nu\ge0$ 有
$$
       \int_0^\infty e^{-s p}J_\nu(p)\,dp
          =\frac{(s+\sqrt{1+s^2})^{-\nu}}{\sqrt{1+s^2}},
              \qquad \Re s>0 .
$$
可直接对 $s>1$ 展开 Bessel 级数积分，再在右半平面延拓。具体地，抽出 $2^{-\nu}s^{-\nu-1}$ 后以 $s^{-2}$ 为变量，相邻系数比为 $-(2n+\nu+2)(2n+\nu+1)/(4(n+1)(n+\nu+1))$，右端用二项式或微分也满足此递推，首项一。在 $s=iz$ 取 $\sqrt{1+s^2}=i\sinh\xi$，在 $s=-iw$ 取 $-i\sinh\eta$，两相位恰消去。于是 (1) 成立，$c_{hk}=C\bar u_{hk}\sqrt{\lambda_{hk}N(h)N(k)}$。正半平面上的绝对收敛由 (1) 的平方和、[起始质量上界 (2)](plane.md#两个平面最低权)与 $N(h)\lesssim\sqrt h$ 直接得到。

在 $x>1,t=0$ 附近，(1) 给 $t<0$ 的解析延拓。这里 $F$ 确实过 $t=0$ 解析，可用沿第一轴严格分隔后的反射向量，其各自 Gram 只用二点与四点。反射 $t\mapsto-t$ 使 $F$ 变为复共轭，故独立变量 $z,w>1$ 时右边为实，先在对角线附近再解析延拓。这也给 $t>0$ 的公式。$\mathcal A/(\sinh\xi\,\sinh\eta)$ 在 $z\to+\infty$ 时趋零，故由 $\partial_z^2$ 及该边界条件唯一确定，并在双实轴上为实。双 Laplace 唯一性给出各 $c_{hk}$ 为实。

## 极限只有两种

按[最高平面频率的来源](../stress/regge.md#端点上的全部可见谱)，$k=1/2$ 的单态谱只能来自能量三的自旋二初级和保持该权不变的后裔。因而 $B=0$ 时不存在 $k=1/2$ 项。对 (1) 用支配收敛，乘 $w$ 后的极限为零。

若 $B>0$，[四点升级](../mirror/scalar.md)及[应力识别](../separated/sensor-ward.md#共形时的四磁腿)给出同一 $T$ 为共形应力。由[三点系数](../stress/diagonal.md#非零性与-ward)，
$$
     F(z,w)=-\frac{3\Delta}{4\pi}
                       (z^2-1)^{-5/2}(w^2-1)^{-1/2}.
$$
这里 $T_{zz}$ 中的两根复方向与单位三点方向收缩，平方给 $(w^2-1)/(z^2-1)$，归一化单态已扣去两磁点间的距离幂。遂有 (2)。在这一支，由 $\partial_z^2(e^{-2\xi}/\sinh\xi)=3(z^2-1)^{-5/2}$，$\mathcal A$ 只含 $c_{5/2,1/2}=\Delta/(4\pi)$ 一项。反之全磁矩共形由同一应力识别推出 $B>0$。

两磁点向量的共形性还没有给出 (2) 非零。这项极限要控制一个坐标送到无穷而另一个固定的拟光向读数。按两坐标同比例送远，只能检验最低总能量。
