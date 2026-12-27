# 同一探针的两端角平均

**研究推导，待复核。** 沿用[角剖面取等](ceiling.md)的物理网 $\mathcal F$、射线等式和圆盘四角。关键是两端必须使用同一个时间函数，且探针可以在待测盘外。参照 [Ising 的轴高度](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Cone/Axis.lean#L33)与[切锥比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Diamond/ConeComparison.lean)，以下直接用有限次排序得到两向等式。无需 W。

## 两端的同一函数

记 $U(t)=e^{itH}$ 为时间平移，$D(T,a)$ 为下尖 $(T,0)$、上尖 $(T+a,0)$ 的开双锥。固定 $\rho>0$，取[复热探针](../armmotion/heat.md)
$$
   \eta=e^{-uH}\xi,\qquad
   (\xi,\xi^\sharp)\in
   \overline{\{(A\Omega,A^*\Omega):A\in\mathcal F(D(-\rho,2\rho))\}}.
$$
允许 $u>0$，或 $u=0$ 且 $\xi$ 为 $H$ 光滑向量。取
$$
   k(O)=-\langle\eta,\log\Delta_{\mathcal F(O)}\eta\rangle/(2\pi),
   \qquad S(T,a)=k(D(T,a)),\qquad b=H[\eta]/2 .
$$
每个空间方向 $n\in S^1$ 取 $z$ 轴沿 $n$，用[截锥公式 (2)–(5)](../armmotion/moment.md#两根生成元的共同形式域)中的 $K_{0,n},P_n,Q_n$。记 $dn$ 为单位圆上均匀概率，令
$$
       q(T)=\int Q_n[U(-T)\eta]\,dn,\qquad
             d\gamma(c)=\frac{dc}{\pi\sqrt{c(1-c)}}\quad(0<c<1).
$$
则 $q(T)$ 非负有限。任意 $T\in\mathbb R,\ a>2\rho$ 有
$$
 \boxed{\begin{aligned}
     \int S(T,a/c)\,d\gamma(c)&=ba-q(T+a)/a,\\
     \int S(T-a/c,a/c)\,d\gamma(c)&=ba-q(T-a)/a .
 \end{aligned}}                                                     \tag{1}
$$
两项都绝对收敛。固定两个端点之一时，另一端点向外移动，读数不减。令下尖和上尖同时从内部趋于给定位置，读数趋于给定读数。故 $S$ 关于两变元联合 Borel 可测，例如取两端均严格内缩的递增二进区间逼近。这些性质用[模对数两半的单调性](../armmotion/moment.md#沿另一光方向搬运二次矩)、[递增穷竭](ceiling.md#有界带下的连续性)及热探针在每只直径大于 $2\rho$ 的竖直盘上有绝对矩。

## 截锥读数

以 $T$ 为过去尖端，记 $C^+_n(T,a)$ 为其开未来锥与 $\{t-T-z<a\}$ 的交。令 $C^-_n(T,a)$ 为前者按 $t-T,z$ 同时取负的像。记 $\eta_T=U(-T)\eta$。有
$$
  k(C^\pm_n(T,a))=
     \pm K_{0,n}[\eta_T]+aP_n[\eta]
                            -Q_n[U(\mp a)\eta_T]/a .               \tag{2}
$$
正向用 $c=1/a$ 的[截锥公式 (5)](../armmotion/moment.md#真实局部向量)。该式的证明只要求 $|K_{0,n}|,P_n,Q_n$ 一阶矩有限，由[热探针任意锚点](../armmotion/heat.md#任意锚点)成立。原式中的平移 $T_n(a)$ 保持 $v=t+z$，将 $z-t$ 增加 $a$，与 $U(-a)$ 仅相差增加 $v$ 的平移，而 $Q_n$ 与后者强对易。反向用[楔模共轭](../armmotion/boost.md#正确的群律) $J_n$ 将 $\eta_T$ 换成 $J_n\eta_T$。它反转 $K_{0,n}$，保持 $P_n,Q_n$，并且 $J_n U(-a)J_n=U(a)$。故两端的 $Q_n$ 相同。

各项可测，因相应生成元由强连续的旋转酉共轭得到，先用有界连续谱截断即可。对固定 $a,T$ 角上有一致绝对矩界，见[热探针的紧参数界](../armmotion/heat.md#任意锚点)。亦可用 $C^\pm_n$ 含相应竖直盘及 $Q_n\ge0$ 夹住末项。由 $K_{0,-n}=-K_{0,n}$ 和 $P_n+P_{-n}=H$，(2) 的角平均就是 (1) 的右边。

## 从倾斜双锥到反正弦分布

先取正向与 $0<\epsilon<1$。在以 $T$ 为过去尖端的圆周上采用[逆半径](height.md#圆周上的逆半径)
$$
     \ell_n(\omega)=
      \frac{\epsilon+(1-\epsilon)(1-n\cdot\omega)/2}{a}.
$$
对应真实倾斜双锥 $D_n^\epsilon$，上尖相对坐标是
$$
       \left(\frac{a(1+\epsilon)}{2\epsilon},
                  \frac{a(1-\epsilon)}{2\epsilon}n\right).
$$
各盘都包含 $D(T,a)$，都在 $C_n^+(T,a)$ 内。由[圆周排序 (7)](height.md#圆周上的逆半径)，
$$
   \int k(D_n^\epsilon)\,dn
           =\int S\!\left(T,\frac a{\epsilon+(1-\epsilon)c}\right)
                  d\gamma(c).                                      \tag{3}
$$
此处只需用 $[\epsilon/a,1/a]$ 上的排序，常数截锥与共同下界双锥的绝对矩都已验证。

具体地取任意起角的 $m$ 个等分方向，逐点将 $m$ 张 $\ell_n$ 由小到大排序。有限次取最大和最小保持连续性和总读数。对固定 $\omega$，角量 $(1-n\cdot\omega)/2$ 的经验分布函数同 $\gamma$ 的分布函数一致相差至多 $2/m$，因为每个下水平集是一段圆弧。故排序后第 $j$ 张由两张常数剖面夹住，分别用
$$
             c=\sin^2(\pi v/2),\qquad
             v=\max(0,(j-3)/m),\quad \min(1,(j+2)/m).
$$
按反单调性，两端的总读数除以 $m$ 都趋于 (3) 右边，因有界单调函数可作 Riemann 积分。对起角作均匀平均，原读数的平均恰为 (3) 左边，夹逼得证。这里只对真实双锥的读数用角可测性。

令 $\epsilon\downarrow0$，$D_n^\epsilon$ 递增穷竭 $C_n^+(T,a)$。事实上上尖沿同一光线向远端移动，$t-T-z=a$ 固定，$t-T+z=a/\epsilon$ 增大。对任一紧内点，与上尖的正时间差及严格类时间条件最终均满足。左侧按递增穷竭收敛，右侧用竖直盘递增收敛。两边被积函数均可先减去 $S(T,a)$，再用非负单调收敛。由 (2) 得第一式，亦得绝对收敛。

将整个排序在反时间坐标重做，或者先用保持空间位置的物理时间反演将探针变换，再将读数搬回。此时固定未来尖端 $T$，竖直盘是 $D(T-a/c,a/c)$，极限截锥按 $n$ 改号即为 $C^-_n(T,a)$。故第二式同样成立。整个排序不曾要求 $\eta$ 为实向量或由任一待测区域内部制备。
