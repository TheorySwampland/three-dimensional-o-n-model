# 固定两份角振幅后的删图比较

**有限图定理，研究推导待复核。** 设 $0\le J'\le J$ 是同一有限点集上的零场铁磁 XY 耦合，允许任意孔和零边。用同一非负实窗 $f$，记
$$
    F=X_f=\sum_i f_i X_i,\quad U=Y_f,\qquad
    V=E_J F^2,\qquad d=-\kappa_4^J(F),
$$
并以 $V',d'$ 记弱图读数。下文设 $V>0$，定义 $z=d/(3V^2)\in[0,1]$。估计 $d'$ 时仍以**原图方差**作单位。无须预设 $V'$ 接近 $V$。

## 两份振幅

独立取两份角 $\theta,\theta'$，以 $\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$ 表示。逐点先验为 $\alpha,\gamma$ 的两套独立 Haar。振幅表 $\omega$ 由每点两角的正余弦绝对值构成，等价于知道每点的两个乘积 $X_i X_i',Y_i Y_i'$。记其分布为 $\pi_J$。置
$$
 O=(F+F')(F'-F)(U+U')(U-U'),\qquad
            H_J(\omega)=E^{\otimes2}_J[O\mid\omega] .
$$
这里 $F',U'$ 只在副本公式内表示独立副本。则
$$
       \boxed{\quad
          0\le H_{J'}(\omega)\le H_J(\omega),\qquad
          \int H_J\,d\pi_J=2d/3 .
              \quad}                                                \tag{1}
$$

确实，四个因子除以二，依次是 $\cos\alpha\cos\gamma,\sin\alpha\sin\gamma,\sin\alpha\cos\gamma,\cos\alpha\sin\gamma$ 的同一非负窗。给定 $\omega$ 后是符号的非负系数多项式。双份作用
$$
    2\sum_{i<j} J_{ij}\cos(\alpha_i-\alpha_j)
                             \cos(\gamma_i-\gamma_j)
$$
也是独立公平符号上的非负系数多项式，各系数随 $J$ 不减。因此第一、第二 Griffiths 不等式给出 (1) 的逐表比较。这里允许多体符号作用。直接证明是对符号单项式先展开指数，非负性来自每个符号次数为偶时积分为一。对任意两单项式的协方差另取两份符号，换成各符号的半和与半差。两份作用之和只含偶数枚差，两个单项式的差各只含奇数枚差，所有展开系数非负。半和与半差在同一点互斥，任一单项式的先验积分非负，故协方差也非负。该计算加强了[两份角的实色正性](../thermal.md#两份样本中的支配)，同时比较给定同一振幅时的两张不同图。

最后
$$
            E_J^{\otimes2}O=2(V^2-E_J F^2 U^2)=2d/3
$$
用的是整体转角 $E_J F^4=3E_J F^2 U^2$。对 $p\ge1$，
$$
                 \|H_{J'}\|_{L^p(\pi_{J'})}\le C p^2 V^2 .         \tag{2}
$$
条件 Jensen、四个因子的 Hölder、零点乘积给的次高斯上界及 $V'\le V$ 即得。

## 只对振幅支付相对熵

记 $K=\operatorname{Ent}(\pi_{J'}\mid\pi_J)$。则
$$
          \frac{d'}{3V^2}\le
              C\left(\sqrt z+\sqrt{\frac{K+1}{\log(2/z)}}\right).
                                                                        \tag{3}
$$
事实上 $H_J>2V^2\sqrt z$ 在原表中的概率至多 $\sqrt z$。对两点分区用相对熵，该事件在弱表中的概率至多 $(K+\log 2)/\log(1/\sqrt z)$。在 $z\le1/2$ 时用 (1)、(2) 及 Cauchy 得 (3)，其余用 $d'\le3V^2$。$z=0$ 直接用绝对连续性。若 $d/V^2\to0$ 且 $K=o(\log(1/z))$，就有 $d'/V^2\to0$。

另记 $\rho=d\pi_{J'}/d\pi_J$。对任意 $t>0$，写 $a=t/(t+2)$，有
$$
            \frac{d'}{3V^2}\le
              C z^{a}\left(\int \rho^t\,d\pi_{J'}\right)^{a/t} .     \tag{4}
$$
在弱表中把 $H_{J'}$ 写成
$(H_{J'}/\rho)^a(\rho^t)^{a/t}(H_{J'}^2)^{(1-a)/2}$。三个指数之和为一。第一因子的底数均值至多 $2d/3$，再用 (2) 即得。

以上比较也可只在弱图中 $H_{J'}$ 实际依赖的振幅上付费。例如完整删除一批点时，在其外保留的振幅上读两图的相对熵即可。确实原图将 (1) 再对保留表取条件均值，不改变右端全均值，左端不变。此时若删点还要删去窗系数，一开始就用删去后的窗；原图对这一更小的窗仍有原来的方差和四阶亏损上界，后者用[逐项荷亏损](../../sector/matching.md#二洞与四洞)。若原方差单位不变，可直接在上面各式中使用原来的两个上界。

## 真实有孔图

取三维最近邻 XY，$0\le J'\le J\le\beta_\chi$，改动支在一座 $Q_R$。记 $Y_R$ 为全格临界真二荷盒和，
$$
       \Delta_e=J_e-J'_e,\qquad M=\sqrt{Y_R}\|\Delta\|_2 .
$$
存在只依赖于模型的 $C_1,C_2$ 使
$$
    \boxed{\quad
       \frac{d'}{3V^2}\le C_1
          \left(z\,e^{C_2 M^2}\right)^{1/(1+C_2 M)} .
       \quad}                                                        \tag{5}
$$
特别 $M$ 可以为任意有界量，甚至允许 $M^2=o(\log(1/z))$。**此处不需要二荷白噪声条件。** 容许完整删除边。只要求改动支撑在所列盒内，磁窗不必支在该盒，也不需要磁窗系数的逐点上界。若 $V$ 有界，则 $d'\to0$ 亦即所有非负子窗的首根同时逃向无穷，零窗按无穷处理。

为证 (5)，置 $W=\sum_e\Delta_e\,s_{i(e)}\cdot s_{j(e)}$，单份弱图对强图的密度为 $D=e^{-W}/E_J e^{-W}$。沿 $J-s\Delta$，
$$
 \operatorname{Ent}(\mu_{J'}\mid\mu_J)
         =\int_0^1 s\,\operatorname{Var}_{J-s\Delta} W\,ds
         \le C M^2 .
$$
这里 $\mu$ 表示原角分布。方差及下列小指数矩均由[任意有孔图的真指数矩](dose.md)给出，把三个轴向分别处理即可。若 $M>0$，取 $t=c/M$，$c>0$ 足够小，则
$$
 \log E_{J'} D^t
    =t\,\operatorname{Ent}(\mu_{J'}\mid\mu_J)
            +\log E_{J'} e^{-t(W-E_{J'}W)}
    \le C t M^2+C .
$$
两份振幅是从两份原角得到的记录。条件 Jensen 使 $\int\rho^t d\pi_{J'}\le(E_{J'}D^t)^2$。代入 (4) 得 (5)，取同一个 $C_2$ 时可先在 $z e^{C_2 M^2}\le1$ 上放宽指数，其余用平凡界。$M=0$ 无需估计。以上图比较先在有限自由盒成立，再按同一穷竭取极限。

例如均匀剂量 $|\Delta_e|\le A/\sqrt{R^3 Y_R}$，$A$ 任意固定，得到原图 $z$ 的固定正幂。更一般地，若只需 (3)，可将 $M^2$ 换成非均匀实际能量的积分方差，也可用[固定半周偶记录](../channel/quadrupole.md)将其上界为各轴向删量在全格 $K$ 核中的二次型之和乘常数。上述传递尚不允许无代价地删除一张大面。
