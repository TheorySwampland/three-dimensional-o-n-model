# 两种物理螺旋度合在一起的无补项等式

**条件定理，研究推导待复核。** 同[线段上的配平](balance.md)，取 $B=0$，$Q=2q/\pi$。保留 $w_{dj},u_{dj},C_d,W_j,U_j,h$ 等记号，$d$ 为初级维数，$j$ 为偶自旋，$u_{dj}$ 含真实应力的物理螺旋度零，$w_{dj}$ 含物理螺旋度二。令
$$
          \lambda=(d-1)(d-2),\qquad J=j(j+1),\qquad
      \gamma_{dj}= C_d\left(u_{dj}
                    +\frac{\lambda J+\lambda+J-2}{32}w_{dj}\right)
                            \qquad(j\ge2).
$$
在 $|c|<a<1$ 有
$$
 \boxed{\qquad
       \sum_{d,j\ge2}\gamma_{dj}
                         P_{d-2}(a)P_j''(c)
                       =-\frac{9Q}{32}\,a .
             \qquad}                                                \tag{1}
$$
等式取分布意义，右端只剩平移通量。未把式子延到 $|c|\ge a$。在 $E\le d<E+1,\ L=1+E-j$ 上有上盖
$$
    \sum_{E\le d<E+1} |\gamma_{dj}|
          \lesssim j^{1/2} E^{\Delta-1/2}L^{\Delta-1}\,e_{Ej},
                            \qquad \sum_{E,j}e_{Ej}^2<\infty .       \tag{2}
$$
确实第一项用[标量单位窗 (7)](balance.md#含角端的弱极限)，第二项用[旋度窗 (5)](../pairsector/origin.md#低正则的另一端)，因所乘多项式至多是 $C E^2 j^2$。上述常数选择也可在共形项上校准，此时只留 $d=3,j=2$，$u_{dj}=0,\ C_dw_{dj}=-Q/6$，恰得 $\gamma_{dj}=-3Q/32$。

## 标量的角传播

先写一份只用普通 Legendre 多项式的新等式。在同一三角形上，
$$
  \begin{aligned}
    K_0(a,c)&:=\sum_{d,j\ge0} u_{dj} C_d P_{d-2}(a)P_j(c)\\
      &=\sum_{j\ge2}\left[
           \frac{(j-1)^2j^2}{32}U_j
                        +\frac Q{48}\mathbf1_{\{j=2\}}\right]
                          D_j(a,c),\\
     D_j(a,c)&=P_j(a)P_{j-2}(c)-P_{j-2}(a)P_j(c).
  \end{aligned}                                                       \tag{3}
$$
其中第一行也包括 $j=0$。证明使用 $a=\cos\tau,\ c=\cos\theta$，$0<\tau<\theta<\pi-\tau$。

在 $a>1$，标量 $\mathcal U=G/(a^2-c^2)$ 满足
$$
       \left(\partial_a(S\partial_a)
             +\partial_c(T_0\partial_c)\right)\mathcal U
                          =-\tfrac12(a^2-c^2)\operatorname{tr}T .
                                                                    \tag{4}
$$
右端指与归一化两腿的真实配对，等式由[标量的构造](balance.md#标量虚拟插入)及椭圆坐标中的三维 Laplace 算子得到。在角变量的任一内紧段，右端可穿过 $a=1$，到实 $|c|<a\le1$ 保持实解析。这是[线段的复带](../pairsector/segment.md#结论)对各真实应力分量的同一证明。具体在 $a=\cos\tau$ 时，$x=ac,\ r=i\sin\tau\sqrt{1-c^2}$，有 $|\Im r|<1-|x|$，由 $\theta\in(\tau,\pi-\tau)$ 即得。过 $a=1$ 时迹是 $r$ 的偶解析函数。沿这段路径，左侧以 $a$ 上岸续取。由[径向积分的边值 (4)](../pairsector/wave.md#径向因子到虚轴)，
$$
              \Im\mathcal U(a+i0,c)=-\pi\,K_0(a,c)/(a^2-c^2).
                                                                    \tag{5}
$$

给出到边的估计。令 $a=\cosh R$，$\Re R\ge0$，$|\Im R|\le\pi/2$，$0<|R|\le1$。取[径向积分 (3)](../pairsector/wave.md#径向因子到虚轴)，略去共同常数后有
$$
        |L_d(a)|/C_d\lesssim
            \begin{cases}
               1+|\log(d|R|)|,& d |R|\le1,\\
               (d|R|)^{-1/2},&d |R|\ge1 .
            \end{cases}
$$
确实积分小段只需估计
$\int_0^1 e^{-c d s} (s(s+|R|))^{-1/2}ds$，大段有指数尾。标量可能有 $1<d<2$，此时 $d-1$ 仍有正下界，用同一估计即可。结合[单位窗 (7)](balance.md#含角端的弱极限)，在普通 $L^2(dc)$ 中
$$
                        \|G(a,\cdot)\|_2\lesssim |R|^{1-q} .
$$
在固定 $j$ 的 $E$ 和中作 Cauchy 即可。每个二幂段 $M\le E<2M$ 内，$\sum E^{q-1}(1+E-j)^{q-2}\lesssim M^{2q-2}$。低段乘对数平方，高段乘 $(M|R|)^{-1}$，由 $1<q<3/2$ 均可求和，余下一份平方和来自真实螺旋度零。此方法给出固定非零边角时的二阶收敛。于是 (5) 成立，(4) 的边值及导数也可按分布取得。在内紧角段，(4) 还可直接用作对 $a$ 的一维方程，角微分移给测试。

特别写 $b=a-1$，在小上半圆中，$\partial_a(S\partial_a\mathcal U)=O(|b|^{(1-q)/2})$，按内紧角测试理解。由[配平式 (3)](balance.md#结论)沿实正边得到
$$
                    S\partial_a\mathcal U\longrightarrow
                                   h''/64-Q/16 .
$$
分母的导数另给 $O(S\|G\|_2)$，不影响极限。沿半圆积分第一条界，再沿射线积分一次，得到
$$
      \mathcal U(a,c)=
           (h''/128-Q/32)\log b+\mathcal U_*(c)+o(1)
$$
弱地一致到两边。减去对数项后，径向导数至多付 $O(|b|^{(1-q)/2})$，故常数项与辐角无关，由右侧为实。由 (5) 得
$$
       \frac{K_0(\cos\tau,c)}{\cos^2\tau-c^2}
                        \longrightarrow Z(c):= Q/32-h''(c)/128
                         \qquad(\tau\downarrow0).                  \tag{6}
$$
右侧按内段分布理解。

在开三角形，(4) 的虚部无源，故 (6) 左端 $Y$ 满足
$$
     (\partial_\tau^2+\cot\tau\,\partial_\tau)Y
                                  =\partial_c(T_0\partial_c Y) .
$$
这次是二维球面上的测地圆平均。唯一性与[六维球面的传播证明](../pairsector/wave.md#沿球面传播)相同，将 $\sin^5\tau$ 换成 $\sin\tau$ 即可。具体地，先在角变量以小支撑转动光滑化，然后由 $(\sin\tau\,Y_\tau)'=\sin\tau\,\Delta_{S^2}Y$ 及零点有限极限得到 $Y_\tau=O(\tau)$。差的初值为零时，在按单位速度缩小的球内对梯度和时间导数平方积分，边项非正，内项为 $-2\cot\tau$ 乘时间导数平方的积分，故差为零。再撤去光滑化。于是 (6) 左端在该片上由 $Z$ 的球面平均给出。

## 相邻项系数

将 $h''$ 以 $\int h\varphi''\,dc$ 延拓到整段，普通球面的轴向测度正比于 $dc$。这份延拓给出的 $Z$ 可用于开三角形上的平均，因为测地圆不遇两极。按[球面平均的正交积分](diamond.md#球面平均只留下相邻项)，写 $K_l^2=(l-1)l(l+1)(l+2)$，在 $l=0$ 取零，置
$$
           M_l=\sum_{j\ge2} W_j K_{\min(j,l)}^2 .
$$
则 $\int h P_l''\,dc=2M_l$，故 $P_l$ 在 $Z$ 中的系数为
$$
              \frac Q{32}\mathbf1_{\{l=0\}}
                         -\frac{2l+1}{128} M_l .
$$
球面平均将每个 $P_l(c)$ 乘上 $P_l(a)$。再乘 $a^2-c^2$ 后，同一级消去，只余相邻的 $D_j$。从 $P_l$ 升至 $P_{l+2}$ 的乘 $c^2$ 系数为
$(l+1)(l+2)/[(2l+1)(2l+3)]$，反向用正交性。因
$$
            M_{l+2}-M_l=4(2l+3)(l+1)(l+2)U_{l+2},
$$
相邻项的系数就是 (3) 所写的值，包括 $l=0$ 时的 $Q/48$。这些求和可先在球面光滑测试上作，反复移入 Laplace 算子保证任意次数的系数衰减。

## 与二频合用

定义
$$
        X(a,c)=\sum_{d,j\ge2}\alpha_{dj}P_{d-2}(a)P_j(c),
                             \qquad \alpha_{dj}=w_{dj}C_d .
$$
对[开三角上的仿射式 (2)](../pairsector/origin.md#逆积分)在 $c$ 上积分两次，利用 $c$ 偶性，得
$$
       X(a,c)=-\sum_{j\ge2}U_j D_j(a,c)
                     +\frac Q6(1-a) P_2(c)+C(a).
$$
$C(a)$ 是只依赖 $a$ 的分布。这里已把 $U_2P_2(a)$ 并入 $C(a)$。两向各用 Legendre 算子
$L_z=-\partial_z((1-z^2)\partial_z)$，令
$$
                         \mathcal D=L_a L_c+L_a+L_c-2 .
$$
$\mathcal D$ 在 $P_{d-2}(a)P_j(c)$ 上乘 $\lambda J+\lambda+J-2$，而在 $D_j$ 上恰乘 $j^2(j-1)^2$。因此 $K_0+\mathcal D X/32$ 中全部 $U_j$ 各自消去。其余显式项为
$$
          \frac Q{48}\big(P_2(a)-P_2(c)\big)
                  +\frac Q{192}(4-18a)P_2(c).
$$
最后取 $c$ 的二阶导数，$C(a)$ 的贡献同时消去，得到 (1)。在这一式中不能随意把 $u_{dj}$ 设为零。例如在[纯二频的有号表](../pairsector/example.md)上 $U_j=0$，若要补全真实应力，(3) 就要求 $K_0=Q(a^2-c^2)/32$ 于整个开片。
