# 旋度原函数的两段常值

**条件定理，研究推导待复核。** 采用[旋度的混合谱](curl.md)及其中的假设。在尚需排除的 $B=0$ 分支，给出一份对称原函数 $P$。规定 $z=x+it,\ w=x-it$，磁点在 $x=\pm1$，$t$ 是欧氏实坐标。用第一轴平移的符号约定[圆柱通量](flux.md#沿一根圆柱移去硬核)。

## 结论

在 $z=\cosh\xi,w=\cosh\eta,\ \Re\xi,\Re\eta>0$ 上，记
$$
       g_a(z)=e^{-a\xi}/\sinh\xi,\qquad
       g_b(w)=e^{-b\eta}/\sinh\eta .
$$
使用[系数 (1)](curl.md#应力旋度的两种权序)，有绝对局部一致收敛的级数
$$
 \begin{aligned}
 P(z,w)=\sum_{h,k} c^C_{h,k}\,g_b'(w)
 \left((z-w)^3 g_a''(z)-3(z-w)^2 g_a'(z)
             +6(z-w)g_a(z)+6e^{-a\xi}/a\right).
 \end{aligned}                                                       \tag{1}
$$
其性质为
$$
 \begin{gathered}
          P(z,w)=P(w,z),\qquad
           \partial_z P=(z-w)^3 C(z,w),\qquad
           \partial_w P=-(z-w)^3 C(w,z),\\
         \lim_{z\to+\infty}P(z,w)
            =\lim_{w\to+\infty}P(z,w)=0
                    \qquad\text{分别固定另一变量大于一},           \tag{2}\\
         P(x,x)=
             \begin{cases}
                  0,& |x|>1,\\
                  2q/\pi,& -1<x<1 .
             \end{cases}                                           \tag{3}
 \end{gathered}
$$
(3) 内段指从欧氏实点取极限。各点处 $P(x+it,x-it)=P(x,x)+O_x(t^4)$。对 $R>0$，外段常值还给出一份完全不经过内段的消去式
$$
      \sum_{h,k} \frac{c^C_{h,k}}a\,(b+\coth R)e^{-(a+b)R}=0 .
                                                                     \tag{4}
$$

## 两个统一余量

沿[正积分](../stress/contour.md#在交叉通道计正权)取 $1<\tau<q$，使单态角频率 $2$ 的全部谱有 $d-2\ge\tau$。这在 $B=0$ 时由[频率二与有界带有限维](../pairsector/phase.md#交叉正积分)得到。实际上全部非真空单态谱都满足 $d-|m|\ge\tau$。$m=0$ 用 $d\ge q$。在 $m\ge4$ 上，[正和式 (4)](../stress/contour.md#在交叉通道计正权)中括号严格为负，故任一这样的有界谱带把括号取绝对值后的项至多为频率二的正贡献 $O(\rho^\tau)$。对每个固定 $m$ 及有界带送 $\rho\to0$，再对称即可。

记 $\epsilon=(\tau-1)/2$。因此[平面两腿](plane.md#只对两条磁腿用反演)中非真空频率有 $a,b\ge\epsilon$。在 $C$ 的非零系数上还可取
$$
                       a\ge\epsilon,\qquad b\ge1+\epsilon .         \tag{5}
$$
只须重复[一侧起始频率](curl.md#守恒和一侧起始频率)的最后一步。右侧的全部 $w$ 衰减幂现在至少 $2+\epsilon$，故 $b<1+\epsilon$ 的首项为零，因已知 $b\ge1$，此区间内没有更低项的整数上移。由 (5) 和[系数和上盖](plane.md#一个混合核)，(1) 及其各阶导数绝对局部一致收敛。还得到 (2) 的无穷远极限，在固定另一变量的复紧片上对其各阶导数同样成立。

## 两条守恒方程

取三维方向 $(x,t,y)$ 和 $\epsilon_{xty}=1$，令
$$
        S=T-\tfrac12 I\operatorname{tr}T,\qquad
        B_{ij}'=\epsilon_{ikl}\partial_k S_{lj} .
$$
由[带迹应力的旋度](../separated/curl.md#球面通量给出正下界)，$B'$ 在分离区域对称、无迹、守恒，正交变换下另带行列式符号。下式中张量已与归一磁对配对。平面 $y=0$ 上只有
$$
      J=B_{xy}',\quad K=B_{ty}'
$$
及其转置可能非零。绕 $x$ 轴转动给
$\partial_y B_{xt}'=-J/t,\ \partial_y B_{tt}'=-2K/t,\ \partial_y B_{yy}'=2K/t$。
设 $C^t(z,w)=C(w,z)$，则[旋度式 (4)](curl.md#守恒和一侧起始频率)及守恒给
$$
       C=\frac{J-i K}{2t},\qquad
       C^t=\frac{J+i K}{2t},\qquad
               \partial_x(t^2 J)+\partial_t(t^2 K)=0 .
$$
这里 $C=-i\partial_y B'_{zz}$，迹的减项在 $zz$ 处不影响结果。由此
$$
          \partial_w((z-w)^3 C)+
                          \partial_z((z-w)^3 C^t)=0 .               \tag{6}
$$
(6) 在两独立复坐标域中由解析唯一性延拓。对 (1) 直接求导即有 (2) 的 $\partial_z$ 公式。利用 (6)，另一式之差与 $z$ 无关。在 $z\to+\infty$ 时此差为零，因为 $(z-w)^3 C^t=O_w(z^{-\epsilon})$ 由 (5) 得到。两式给交换对称，只差常数，而两坐标同时交换两次使此常数为零。沿 $z=w>1$ 两偏导均为零，且从 (1) 沿共同正无穷可得极限零，故 (4) 成立。$x<-1$ 时在 $\xi=R+i\pi,\eta=R-i\pi$ 上用 $a-b\in2\mathbb Z$，得到同样的零值。

## 内段的平移归一

在 $x\ne\pm1$ 附近，$C$ 的欧氏点值由[联合分离核](../stress/trace.md#取常数项的近似)光滑延到 $t=0$。(2) 中两个导数给出沿实平面的光滑单侧延拓，且各段上常数，误差为 $O(t^4)$。由对称性知上下侧极限相同。为定出内段常数，取[固定实窗](flux.md#固定一只实窗) $f$。有
$$
    \partial_x P=16t^3\Im C=-8t^2 K,\qquad
        K=\partial_y S_{xy}-\partial_x S_{yy}
                       =T_{xt}/t-\partial_x S_{yy}.
$$
于是对 $t>0$，
$$
     \int f'(x)P(x+it,x-it)\,dx
        =8t\int f(x)T_{xt}\,dx
                           +8t^2\int f'(x)S_{yy}\,dx .
$$
第二项趋零，第一项由[圆柱通量](flux.md#沿一根圆柱移去硬核)趋于 $2q/\pi$。左边趋于内段常数，因 $f'$ 支撑避开磁点而在内段上的积分为一。这给 (3)。此处未将角级数逐项延到 $\Re\xi=\Re\eta=0$。
