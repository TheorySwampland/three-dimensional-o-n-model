# 同一条内外桥末图上的两个起点分布

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$。先取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。这里单用一条真实桥的末图，给出二荷比较的另一种有限图形式。它不依赖整层报告定理，也不预设磁高斯极限。

## 两个端点的归一读数

先用任意有限零场铁磁球面图。令 $X=\sqrt2 s$，$V$ 为单实色二点，$z=(X^1+\mathrm iX^2)/\sqrt2$。取非负窗 $w,y,F$，可为格点，取
$$
        h=V(w,y)>0,\qquad g=V(F,F)>0.
$$
按自身质量归一读一条[真实普通桥](../traceaxis/active.md#普通链的绝对时间) $w\to y$，末图二点记作 $K$，有
$$
  A=\mathbb E K(w,F),\quad B=\mathbb E K(y,F),\quad
  D=\mathbb E K(w,y)=\frac{\langle z_w^2\bar z_y^2\rangle}{2h}.
$$
末式按两条同端桥的真实配法得到。设 $A,B>0$。定义两份联合概率 $\nu_w,\nu_y$，都给出整条真实桥和一枚格点 $x$，相对桥的原概率乘位置计数的密度为
$$
          F_x K(x,w)/A,\qquad F_x K(x,y)/B .
$$

记 $q=\sqrt{Dg/(A B)}$。对任意实数 $t>0$，
$$
 \boxed{\quad
       \int\min\{t\,d\nu_w,d\nu_y\}
           \lesssim\min\{t,1,\sqrt t\,q\}.
       \quad}                                                        \tag{1}
$$
事实上，对每张末图和窗 $tw/A,y/B,F$ 使用[有限图重叠式 (2)](locate.md#一个有限图的重叠估计)。再取均值用 Cauchy，得到右侧第三个界，因为[两弱端后的方差界 (1)](../nullcone/orbit.md#有横向平面的有限图)给 $\mathbb E K(F,F)\lesssim g$。其余两项是各自总质量。所有量皆非负，窗有零系数亦可。

当 $0<q\le1$，用
$\sqrt{ab}=\tfrac14\int_0^\infty\min\{ta,b\}\,t^{-3/2}\,dt$，
在 $q^2,q^{-2}$ 处把 (1) 分三段积分，得
$$
           \int\sqrt{d\nu_w\,d\nu_y}
                  \lesssim q(1+\log(1/q)).
$$
特别地，相对熵的两个方向都至少是
$2\log(1/q)-2\log(1+\log(1/q))-O(1)$，由 Jensen 即知。关于两个读数的区分只须保留末图表和 $x$。因而这些估计可在此前任何一次真实停时选好三枚窗和当前半径后用，前提是下一条桥在当时按所选两端的原质量读取。

## 二荷比较的充分条件

用[内外窗](locate.md#两种资料) $F,W$，$w$ 为原点，$y=W$。允许 $3/2<\rho<3$，半径条件仍为
$$
    b_l\lesssim(r/l)^\rho b_r\quad(1\le l\le r),\qquad
    X_s\lesssim s^3g_s,\qquad s\ge C_2 r .
$$

置 $u=g_s/g_r$，$v=b_s/b_r$。在充分大的偶周期图中有
$$
         g\asymp1,\qquad h\asymp\sqrt{g_s},\qquad
         V(F,W)\asymp\sqrt u,\qquad V(W,W)\asymp1 .
$$
这些比较都只需[宽纪录上的普通增长](../twoplane/regular.md#结论)、外端的磁比较和固定倍率反射。并且
$$
        A\gtrsim b_r/\sqrt{g_r},\qquad
        u^{3/2}\lesssim B\le V(F,W),\qquad
        D\lesssim b_s/\sqrt{g_s}.                                  \tag{2}
$$
第一项用 $2h A=\langle z_w^2\bar z_F\bar z_W\rangle$，再取[一枚弱腿的一访下界](../twoplane/weak.md#第二端放到固定倍数的大胞)中的逐点式。第二项由[同窗三次比较 (1)](../returnpath/cube.md#有限图)及[同窗配对上界 (1)](../traceaxis/exchange.md#正交亏损的符号)立即得到。第三项把 $\bar z_W^2$ 与根关于距根 $s/2$ 的面分开，[外端反射](cross.md#两座窗和一次换色)给 $2hD\lesssim b_s$。

故 $q^2\lesssim v/u^2$。尤其令
$$
                 \Lambda=\int\min\{d\nu_w,d\nu_W\},
$$
有
$$
 \boxed{\qquad
          \frac{b_s}{b_r}\ \gtrsim\
                 u^{1/2} B\,\Lambda^2
                        \ \gtrsim\ u^2\Lambda^2 .
        \qquad}                                                      \tag{3}
$$
固定半径后可在右侧取热力学上极限。

这是[任意分量跨距式](cross.md#结论)越过 $\rho=2$ 的一个充分条件。如果 $\Lambda$ 有正底，(3) 给出指数恰为二。若 $\Lambda$ 至少是 $u$ 的任意小正幂的常数倍，可得到指数 $2+\epsilon$。在 $B\asymp\sqrt u$ 时只要 $\Lambda\gtrsim\sqrt u$ 就足以得到指数二。这里未证明这些下界。

## 在同一张末图上移动位置

两份数据中都用[条件起点转移 (3)](sector.md#用条件磁二点移动起点)，现在两份用的是**相同**的 Markov 核
$$
                   T(x,x')=K(x,x')F_{x'}/K(x,F).
$$
例如，令 $H$ 为 $K(x,w)/A\ge K(x,W)/B$。由 (1) 有
$\nu_w(H^c)+\nu_W(H)\lesssim q$。给定桥以后按上述转移走 $j$ 步，桥本身不变。若 $q\le1$，则
$$
     (\nu_w T^j)(H^c)+(\nu_W T^j)(H)
                               \lesssim q^{\,2^{-j}}.              \tag{4}
$$
确实在 (3) 型转移界中对 $p=w$ 或 $p=W$，按真实桥积分后用 Cauchy，每步的新误差至多为旧误差的平方根乘绝对常数，迭代常数有统一上界。故在 $v=o(u^2)$ 的反设下，分类还能保持至任意满足 $2^j=o(\log(u^2/v))$ 的步数。这个条件只涉及两个尺度的比值，不需要对全部格点取并。
