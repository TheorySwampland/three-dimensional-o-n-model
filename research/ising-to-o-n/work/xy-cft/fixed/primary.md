# 伸缩不动场上竖直盘的磁一次差

**研究推导，待复核。** 在三维最近邻自由 XY 的同一磁聚点上，采用[射线等式及圆盘四角](ceiling.md)和[连通开区的磁压缩](lift.md#连通开区的单次压缩)。假设场有真实伸缩律，分量二点为 $C\delta_{ij}|x-y|^{-2\Delta}$，无接触项，$1/2<\Delta<1$。这些输入在[所有伸缩不动场](../surplus/rigid.md#结论)上成立，无需 W。本页只用二点的共形性质。以下 $\mathcal N$ 是[磁外网](../pulserow/join.md#时空中的同一代数)，$M$ 为[原磁网](entire.md#估计与结论)，暂只用包含 $M\subset\mathcal N$。

## 结论

记 $D(T,a)$ 为下尖 $(T,0)$、上尖 $(T+a,0)$ 的开双锥，$D_\rho=D(-\rho,2\rho)$。固定一枚磁分量，记 $\Phi(X)=\phi^1(X)\Omega$，$\xi_f=\int f(X)\Phi(X)\,dX$，$\mathcal H_1$ 为所有此类一次向量的复闭张成，$\Pi_1$ 为其复投影。对任一开双锥 $O$，令
$$
     K_N(O)=-\frac1{2\pi}\log\Delta_{\mathcal N(O)},\qquad
     K_1(O)=-\frac1{2\pi}\log\Delta_{E_1(O)},
$$
其中 $E_1(O)\subset\mathcal H_1$ 是实测试支在 $O$ 的一次向量的实闭包。两个算子分别在磁空间和一次空间读取。

给定任意 $f\in C_c^\infty(D_\rho,\mathbb C)$，存在 $w_f\in\mathcal H_1$，使全部 $T\in\mathbb R,\ a>2\rho$ 都有
$$
    \boxed{\qquad
      \Pi_1 K_N(D(T,a))\xi_f-K_1(D(T,a))\xi_f=\frac1a w_f .
           \qquad}                                                   \tag{1}
$$
这里是算子作用的向量差，投影只施在左边第一项。对 $U(t)=e^{itH}$ 和 $f_\epsilon(X)=\epsilon^{-3}f(X/\epsilon)$，$\epsilon>0$，在 $a>2\epsilon\rho$ 时，
$$
   \boxed{\quad
       \|(\Pi_1 K_N(D(T,a))-K_1(D(T,a)))U(t)\xi_{f_\epsilon}\|
                         =\frac{\epsilon^{1-\Delta}}a\|w_f\| .
         \quad}                                                      \tag{2}
$$
这一点利用 $\Delta<1$。若直接放缩同一向量的二次型，只会得到 $\epsilon^{1-2\Delta}$。

## 一次生成元在所有测试上的公式

时空双线性型用 $\langle X,Y\rangle_{\rm L}=X^0Y^0-\mathbf X\cdot\mathbf Y$，$e_0=(1,0,0)$。下文以 $X\cdot\partial$ 表沿坐标向量 $X$ 求导。定义在向量值分布上的作用
$$
 \begin{aligned}
    D_1\Phi(X)&=-i(X\cdot\partial+\Delta)\Phi(X),\\
    Q_1(e)\Phi(X)&=-i\left[
          (2\langle e,X\rangle_{\rm L}X-\langle X,X\rangle_{\rm L}e)
                           \cdot\partial
                   +2\Delta\langle e,X\rangle_{\rm L}\right]\Phi(X).
 \end{aligned}
$$
记以零为下尖、$a e$ 为上尖的双锥为 $O(a,e)$，$e$ 是任一未来单位类时向量。对任意复光滑紧支测试，有
$$
          K_1(O(a,e))\xi_f
                          =\big(D_1-Q_1(e)/a\big)\xi_f .              \tag{3}
$$
右边均先作用到点分布，再逐项对 $f$ 积分。

当 $f$ 支在双锥内部，由[一次空间的双曲时间 (4)–(5)](../modular/projection.md#一次空间的模流只用二点)直接求导，以平移和等比变换从中心半径一换成下尖为零，然后作 Lorentz 变换，得到 (3)。内部复光滑测试向量是该生成元的算子核心。确实它们张成稠密线性空间且在模酉下不变，由紧时间光滑平均先对生成元图作逼近，再在固定平均宽度下用 Hilbert 范数稠密性和图范数 Riemann 和即可。

为扩充到全部测试，令 $v(X)$ 是 (3) 右侧的向量场，$\lambda(X)=1-2\langle e,X\rangle_{\rm L}/a$。则
$$
    \big(v(X)\cdot\partial_X+v(Y)\cdot\partial_Y
              +\Delta\lambda(X)+\Delta\lambda(Y)\big)
                     \langle\Phi(X),\Phi(Y)\rangle=0.
$$
在二点解析核 $C[-\langle Y-X,Y-X\rangle_{\rm L}]^{-\Delta}$ 上，先将 $Y$ 放入正虚时管。平方距离沿两端同动的导数恰为自身乘 $\lambda(X)+\lambda(Y)$，故此式在管内成立。取分布边值，所有多项式系数和导数一并传递。于是右侧向量与任意内部测试配对都给该核心上的伴随作用，得 (3) 以及一般测试的算子域断言。以上无需预先构造高阶共形群。

对 $e=e_0$，下尖移到 $Te_0$，由 (3) 的微分式即有
$$
 K_1(D(T,a))\xi_f
       =\left(D_1-TH-\frac{Q_1(e_0)-2T D_1+T^2 H}{a}\right)\xi_f .
                                                                    \tag{4}
$$

## 时间一次项消失

物理双锥的真空图在磁空间约化到 $\mathcal N(O)$ 的真空图。事实上由紧群平均可把物理图的两槽同时投到磁不动部分，该部分的代数压缩恰为[磁外网 (4)](lift.md#连通开区的单次压缩)。故[盘的反演 (1)](inverse.md#结论)适用于 $K_N$。对 $\xi_f$ 用其中的 $u=0$ 情形，因 $\xi_f$ 是局部物理图向量且 $H$ 光滑，见[真实局部向量](../armmotion/moment.md#真实局部向量)。尤其当 $a>2\rho$，由[实轴界 (3)](../armmotion/heat.md#直到实轴)知 $\xi_f\in\operatorname{Dom}K_N(D(T,a))$。

一次真空图包含于外网真空图，故在全部共同有绝对矩的 $\zeta\in\mathcal H_1$ 上，
$$
             K_N(O)[\zeta]-K_1(O)[\zeta]\ge0 .                       \tag{5}
$$
用[图预解变分式 (3)](../equality/compression.md#只嵌入一次空间)对 $s>0$ 积分即可，$\zeta$ 本身不须在内部制备。代入 $\zeta=\xi_f$，由反演和 (4) 两边对应的 $q(T)$ 都有二次首项 $H[\xi_f]/2$。差多项式写作 $dT+e'$，则对全部 $T$ 有
$$
                      -d-2(dT+e')/a\ge0.
$$
故 $d=0$。特别 $a(K_N-K_1)[\xi_f]$ 与 $T,a$ 均无关。对同一 $D_\rho$ 内所有复测试作极化，其一次向量张成 $\mathcal H_1$ 的稠密子空间，见[一次空间的循环性](../modular/projection.md#从不等式到一次空间的不变性)。因此相应向量差在 $\mathcal H_1$ 上只有一份值，得到 (1)。若可用多个 $\rho$，各自的结果在共同长盘上相同。

## 时间平移与小尺度

场的真实伸缩给出保真空酉 $L_\epsilon$，
$$
     L_\epsilon\Phi(X)=\epsilon^\Delta\Phi(\epsilon X),\qquad
                   \xi_{f_\epsilon}=\epsilon^{-\Delta}L_\epsilon\xi_f .
$$
它搬动原磁网，逐个搬动外楔的交，故也搬动 $\mathcal N$。此处只需磁空间上的伸缩，无须指定其在整个物理空间上的延拓。$L_\epsilon,U(t)$ 都约化 $\mathcal H_1$ 并搬动一次实空间。因此 (2) 左边取范数之前恰为
$$
       \epsilon^{-\Delta} U(t)L_\epsilon
          \left(\Pi_1 K_N(D((T-t)/\epsilon,a/\epsilon))
                       -K_1(D((T-t)/\epsilon,a/\epsilon))\right)\xi_f
            =\frac{\epsilon^{1-\Delta}}a\,U(t)L_\epsilon w_f .
$$
特别即使 $t$ 不在待测盘的时间段内，右边的范数也无损。下面的[偏心盘](equal.md)只使用一小段 $t$。
