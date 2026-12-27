# 无被动场时全距离活动二点的转移

研究推导，待复核。三维三、四分量。只取齐次两块普通键，无单点势。与[有被动场的无序区](torque.md)不同，这里在最终比较的两份图上都无场。记 $G_{\gamma,\kappa}(x)=E[P_0\cdot P_x]$ 为任一零场偶周期聚点。$\beta$ 为各向同性无序点，$g_\beta(x)=G_{\beta,\beta}(x)$，$M_\beta(t)$ 为各向同性正场均值，$S_\beta(t)=M_\beta(t)/t$。键强在固定正紧段。

## 结论

令 $\delta=|\kappa-\beta|+(\gamma-\kappa)$，$\gamma\ge\kappa$。若 $0<t\le1$、$\delta S_\beta(t)\le c$，则
$$
 \boxed{\qquad
      \sup_{x\in\mathbb Z^3}|G_{\gamma,\kappa}(x)-g_\beta(x)|
             \le C\big[M_\beta(t)^2+\delta \sqrt{S_\beta(t)}\big] .
             \qquad}                                               \tag{1}
$$
不要求改变参数后依然零磁化。若 $\beta\in\mathcal D_N$，可取 $S_\beta(t)=c/\delta$，此时第二项是 $O(\sqrt\delta)$。任取 $d>135/7$，改取 $t=C_d\delta^{d/(d-1)}$，则由[各向同性场界](../anisotropy/combine.md)右边至多 $C_d\delta^{2/(d-1)}$。这个估计在整个零磁化开带上允许同一紧段常数。

## 只在途中加活动场

固定 $t>0$，从 $\beta$ 的各向同性图先走到 $\kappa$ 的各向同性图，再将活动普通键增加到 $\gamma$。在任一中间图记 $M=E X_0$，$K(x)=E Y_0Y_x$，$S=M/t$，场为 $t X$。活动圆周转动给 $\sum K(x)=S$。在有限周期有
$$
              |\partial_{\rm path} M|\le C M^2/t,\qquad
                       \partial_{\rm path}\in\{\partial_\beta,
                                                        \partial_\gamma\}
                                                                    \tag{2}
$$
前者只沿各向同性。该处由[真实场的倒数界](../fieldpower/thermal.md#证明)。第二段以 $(X,Z)$ 和 $(Y,W)$ 为两块，三分量略去 $W$。每块普通角差与角和系数非负，活动场在第一根强轴，故两份 $XX$ 协方差非负，$XX$ 与 $YY$ 的协方差非正，$Y$ 二点随 $X$ 场不增，见[正交分块](../enhancement/cross.md#两头相距时的单点界)。于是
$$
     0\le\partial_\gamma M
      =3\partial_t E[P_0\cdot P_{e_1}]
      \le3\partial_t E[z_0 z_{e_1}]
      \le C M^2/t,\qquad z=X+\mathrm iY .
$$
最后用[同号荷变场 (2)](../passage/slope.md#一枚磁词的复参数)及同号两腿上界，相应的[两荷源稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)只需 $\gamma\ge\kappa$。由 (2) 积分 $1/S$，对充分大周期整段的 $S$ 至多 $2S_\beta(t)$。

## 两点对任意真边

沿途任一位移，活动场下有
$$
     |\partial_{\rm path} E[P_0\cdot P_x]|
                \le C(M^2 S+\sqrt S+S^2/V).
$$
各向同性段用[两条远键的比较 (1)](../relink/orthogonal.md#逐项比较)，求和后只需一次 $K$ 的行和与[横向平方和](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)。活动增键段只读 $XX,YY$，同一证明逐项适用。具体地，上节分块还给两份 $YY$ 的协方差非负，所以所有项均由 $XX-YY$ 与同类差的协方差支付。其行列式上界只读活动平面有稳定逼近的两束源及 $K$，普通键之间的强弱次序已保证这一点。非零频率的 $K$ 用活动坐标反射高斯支配，另有 $\widehat K\le S$，在 $|p|=S^{-1/2}$ 分开即得 $\sum K^2\le C(\sqrt S+S^2/V)$。

最后在任一中间图，撤掉活动场使点积下降至多 $2M^2$，由[正交两头 (7)](../enhancement/cross.md#两头相距时的单点界)，三分量见[较小余量](../loading/minimum.md#结论)。沿路径积分，利用 $\delta S_\beta(t)\le c$，先送周期再对任意 $x$ 取上界即得 (1)。未对无场聚点假定唯一性，只有各向同性起点用了零磁化的同温唯一性。
