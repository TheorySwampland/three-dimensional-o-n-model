# 两个小球内乘积的远处反射平方

**研究引理，待复核。** 取[小一阶矩的预测](rarity.md#应用于修正角)所用的连续修正角。以两中心间距为一。记 $U(x)=\tau_x U$，其中 $U$ 是一枚径向窗对单位荷修正角的积分，允许乘常数。计入修正后支在半径 $r$ 的球中，$r>0$ 充分小。设 $\|U\|_4\le1$，范数仍为普通概率范数。选正交坐标轴 $e_0,e_1,e_2$。令
$$
        A=U(0)\overline{U(e_1)},\qquad
               m=\min\{1,\ r^{1+\delta}+\|U\|_2^4\},
$$
其中 $\delta>0$ 为[预测幂次 (5)](rarity.md#应用于修正角)，可令 $\delta<1$。

## 结论

存在共同常数 $C$ 使
$$
 \boxed{\quad
       0\le E\overline A\,\tau_{e_0} A-|E A|^2
                    \le C r\log^3(e/r)\ m .
        \quad}                                                      \tag{1}
$$
第一项小量 $\|A\|_2^2\le Cm$ 来自两端模方的预测。第二项小量 $r\log^3(e/r)$ 来自固定法向下降量的二维 Fourier 估计。直接以包含两球的大球使用[正间隙预测](../../../ising-to-o-n/work/continuity/prediction.md#结论)，这一项只能取常数。

## 横向只有三个可能的碰撞中心

记 $A^\circ=A-EA$，$z$ 在 $e_0^\perp$ 内。令
$$
         B(t,z)=E\overline{A^\circ}\,\tau_{t e_0+z} A^\circ,\qquad
         d(z)=\min\{|z|,|z-e_1|,|z+e_1|\}.
$$
普通 Cauchy 给 $|B(t,z)|\le C m$ 对任意实 $t,z$，关于 $t$ 偶。若 $d=d(z)\ge C_0 r$，则
$$
    |\partial_t^2 B(t,z)|\le C\,m\,\log^2(e/r)/d^2
                       \qquad(0\le t\le8r).
\tag{2}
$$

先证当 $|z|\le 3$ 时，$B$ 在上述每个 $t$ 周围半径 $cd$ 的复盘上模至多常数。四枚中心两两距离至少 $\min(1,d)\ge d/3$。选一根方向使六项投影差均为原距的固定正倍以上。按[空带插值 (2)](holder.md#结论)及[逐个间隙的合并](scatter.md#不同间隙的尺度)，每次切开只需四枚普通四阶范数之积。取 $C_0$ 大，所有空带均可留正比 $d$ 的余量，于是每枚中心都有共同独立的 $cd$ 复域。该论证只移动已涂抹的窗，无须撤去积分。实位置的转轴只用四阶矩同时旋转，因为修正取径向，见[修正角的应用](rarity.md#应用于修正角)。四枚窗同移的均值项也有同样旋转。若 $|z|>3$，直接沿 $z$ 把两份乘积作一次分离，空带至少 $c|z|$。改变 $t$ 是整组横移，用两侧普通二阶范数即可，仍得半径 $cd$ 的界。

在半径 $cd$ 的复盘上用常数界，在实直径上用 $Cm$。在任一半盘内，距圆心小于盘半径的 $\eta\le1/2$ 倍时，圆弧的调和测度至多 $C\eta$，由缩放后圆心附近的奇反射导数估计即得。两常数原理给 $C m^{1-C\eta}$。取 $\eta$ 为 $1/\log(e/m)$ 的充分小倍，用 Cauchy 导数估计和 $m\ge r^{1+\delta}$ 即得 (2)。

## 一段正时间下降

相对于 $e_0$，两球的投影厚度总共只用 $2r$，且 $A^\circ$ 关于此反射不变。故在 $t\ge4r$ 有
$$
      B(t,z)=\int e^{-(t-4r)E+i p\cdot z}\,d\nu(E,p),
          \qquad \nu\ge0,\quad |p|\le\gamma E,\quad \|\nu\|\le Cm.
$$
中性聚簇排除 $E=0$。令
$$
    d\lambda(p)=\int(1-e^{-4rE})\,d\nu(E,p),\qquad
             \widehat\lambda(z)=B(4r,z)-B(8r,z).
$$
在三只半径 $C_0 r$ 的圆盘内用普通上界 $Cm$。其外按 (2) 及偶性，
$$
            |\widehat\lambda(z)|\le C m r^2\log^2(e/r)\,d(z)^{-2}.
$$
对任意 $T\ge r$，以边长 $T$ 的二维方块上的归一指数平均的模方积分，得
$$
  \lambda\{|p|\le 1/T\}
    \le CT^{-2}\int_{|z|\le 2T} |\widehat\lambda(z)|\,dz
    \le C m(r/T)^2\log^2(e/r)\log(e+T/r).
\tag{3}
$$
最后一项只把每个中心周围的逆平方在二维环带上积分。若 $T<1/4$，另外两个中心可直接忽略。

对 $t\ge1$，
$$
 \begin{aligned}
      0\le B(t,0)-B(t+4r,0)
          &\le \int e^{-ct|p|}\,d\lambda(p)\\
          &\le C m (r/t)^2\log^2(e/r)\log(e+t/r).
 \end{aligned}
$$
在 $|p|\le1/t$ 及到 $1/r$ 为止的二进环带上应用 (3)，其余用总质量。自 $t=1$ 起以 $4r$ 为步长求和，用中性聚簇去掉末项即得 (1)。三个碰撞中心之外所用的只是四阶范数，不需要八阶的共同上界。
