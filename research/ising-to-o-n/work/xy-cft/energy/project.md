# 以一个实投影读出四磁腿应力系数

**条件推导，待复核。** 采用[小双锥与逆能量读数](radial.md)的共形磁子列、实子空间 $K_r(z)$ 及 $W=H^{-1}P_-$。以 $\Pi_r(z)$ 为将 Hilbert 空间看作实空间、内积取 $\Re\langle\,\cdot\,,\,\cdot\,\rangle$ 时到 $K_r(z)$ 的正交投影。下面计算其作用在 $W$ 上的首项。

## 结论

在[外部两磁点 (3)](radial.md#外部两磁点)中置
$$
 \begin{gathered}
   q=2\Delta,\qquad d=\sqrt{|x_1-x_2|^2-(t_1-t_2)^2},\\
   n=\frac{d_1d_2}{d}
        \left\{\frac{(-u_1,y_1)}{d_1^2}
                      -\frac{(-u_2,y_2)}{d_2^2}\right\},
       \qquad u_j=s-it_j,\quad y_j=x_j-z,\quad d_j^2=u_j^2+|y_j|^2 .
 \end{gathered}
$$
$z$ 是时间零的空间位置，$n$ 是复三维向量，满足 $n^t n=1$。取实对称矩阵 $\mathcal T=\mathcal T(f,g;z)$，只保留 $0i,i0$ 分量，$i=1,2$，
$$
    \mathcal T_{0i}=\mathcal T_{i0}
       =2\Im\int f(t_1,x_1)g(t_2,x_2)
               d^{3-q}\int_0^\infty
                 \frac{n_0 n_i}{(d_1d_2)^3}\,ds\,
                        dt_1\,d^2 x_1\,dt_2\,d^2 x_2 .
$$

则在所述紧集上有一致极限
$$
        \boxed{\qquad
              \lim_{r\downarrow0} r^{-6}
                       \|\Pi_r(z) W\|^2
                =\frac5{16}\, B\,(\mathcal T:\mathcal T) .
                          \qquad}                                 \tag{1}
$$
这里 $B$ 是[六对面对角模板的四磁腿系数](../stress/diagonal.md#模板和四磁腿量)。可以只选一对固定的实磁窗及一个中心使 $\mathcal T\ne0$。这给出一个等价的非零性检验，尚未证明左端为正。

## 四分之一个模群

先取单位双锥，沿用[前页 (2)](radial.md#从实局域向量到径向向量)的自伴 $X$，记双锥的模共轭为 $J$。有
$$
        K_1(0)=\operatorname{Fix}(J e^{-\pi X}),\qquad
        J X J=-X,\qquad
        \mathcal C J\mathcal C^{-1}=\mathcal R_0\Theta_{\rm rad}.
                                                                        \tag{2}
$$
$\mathcal R_0$ 是径向空间中第零坐标的欧氏反射，$\Theta_{\rm rad}$ 是系数共轭。说明这些公式所用的几何。取[单位双锥到正楔的共形变换](../coboundary/radial.md#单位双锥到楔)。它把整个实双锥标准子空间酉送至正楔实空间。对内部紧支的磁词用引文的实时间换图，逆方向也一样，因正楔中任一紧集的逆像紧含在单位双锥内。两边取实闭包即可。

按[有序楔词的模几何](../action/pair.md#有序词的实闭包)，正楔上的模共轭为时间反演乘第一空间坐标反射。作用于欧氏正时间点词时，就是系数共轭和这一空间反射。将该反射按前述换图拉回，得关于原点的单位球反演。由 $\mathcal C$ 的坐标式，它在径向空间上恰为 $\mathcal R_0$。故得 (2)。

$\xi\mapsto\zeta=e^{-\pi X/2}\xi$ 将 $K_1(0)$ 送到 $J$ 的实不动空间，且
$$
                \|\xi\|^2=\|\cosh(\pi X)^{1/2}\zeta\|^2 .           \tag{3}
$$
确实 $\xi=e^{\pi X/2}\zeta$，$J\zeta=\zeta$ 使 $\zeta$ 的 $X$ 谱对称。反向对任意 $J$ 不动且右端有限的 $\zeta$，同一公式给 $\xi\in K_1(0)$。因此对 $J\eta=\eta$，
$$
       \sup_{\xi\in K_1(0),\ \|\xi\|\le1}
            |\Re\langle e^{-\pi X/2}\xi,\eta\rangle|
                       =\|\cosh(\pi X)^{-1/2}\eta\|.
                                                                        \tag{4}
$$
极值方向取 $\zeta=\cosh(\pi X)^{-1}\eta$。若 $\Theta\eta=-\eta$，可只取 $\Theta\xi=-\xi$，因为 $\Theta X\Theta=X$。

## 只余混合方向

对 $\xi\in K_r(z)$ 先取时间反演奇的部分，记 $\xi_*=\mathcal C e^{-\pi X/2}U_{r,z}\xi$。由 (2) 有
$$
                \xi_*=i\,\xi_0,\qquad
           \Theta_{\rm rad}\xi_0=\xi_0,\qquad
                   \mathcal R_0\xi_0=-\xi_0 .
$$
按[低阶时间导数的消去](radial.md#低阶的时间导数)，在 $D\le3$ 的反足磁对上，除维数三的自旋二投影外，转动标量及其后裔对 $W$ 的实配对均为零。这里可把前页 (6) 的 $b(d)$ 只取转动标量部分，消去过程不变。标量部分在 $\mathcal R_0$ 下为偶，因它是对方向取球平均得到。空间一阶后裔仍为偶，时间一阶后裔的积分由该文 (7) 为实。

以 $W_{\rm rad}(A)$ 表[应力投影 (3)](../stress/diagonal.md#不用紧谱的分离极限)，避免与本页的 $W$ 混淆。由该处 (4) 及两内部颜色求和，[前页外点的径向向量](radial.md#外部两磁点) $V_r(s)$ 的维数三、自旋二部分为
$$
            2 r^3 d^{3-q}(d_1d_2)^{-3}
                       W_{\rm rad}(nn^t-I/3).
$$

这是因为反演后的两点间距是 $r d/(d_1d_2)$，共同平移不改变初级投影。所有量按双线性多项式作复延拓。取与 $\xi_*$ 的实配对只留虚部，$\mathcal R_0$ 奇性又只留矩阵的混合方向。由[能量三以上的尾](radial.md#三以上的尾)，在 $\|\xi\|\le1$ 中一致有
$$
       \Re\langle\xi,W\rangle
            =r^3\Re\langle\xi_*,i W_{\rm rad}(\mathcal T)\rangle
                                                         +o(r^3).
$$
$W_{\rm rad}(\mathcal T)$ 是实的、径向第零轴反射为奇，故 $\eta=i\mathcal C^{-1}W_{\rm rad}(\mathcal T)$ 满足 (4) 的两个实条件。按 (4) 取上确界，得到 (1) 的左端等于
$$
                        \langle\eta,\operatorname{sech}(\pi X)\eta\rangle .
                                                                        \tag{5}
$$

## 维数三的系数

对任意维数 $b>0$ 的径向初级向量 $v$，有
$$
              \langle v,e^{is\mathcal C X\mathcal C^{-1}}v\rangle
                            =\cosh(s/2)^{-2b}\|v\|^2.
$$
由[球内升降关系](../coboundary/radial.md#球内升降与块正性)，$\mathcal C X\mathcal C^{-1}$ 是第零轴升降算子之和的一半或其相反数，负号只需将 $s$ 换号。设取正号。
以 $P_0$ 为径向升算子，$K_0=P_0^*$。有
$$
           K_0 P_0^k v=k(2b+k-1)P_0^{k-1}v,\qquad
           \|P_0^k v\|^2=k!(2b)_k\|v\|^2 .
$$
因此
$$
       \cosh(s/2)^{-2b}
           \sum_{k\ge0}\frac{(i\tanh(s/2))^k}{k!}P_0^k v
$$
在各紧实段可按生成元图范数逐项微分，直接满足生成元 $i(P_0+K_0)/2$ 的演化方程。取与 $v$ 的配对即得。由于
$$
       \operatorname{sech}(\pi x)
           =\frac1{2\pi}\int_{\mathbb R}e^{isx}
                                       \operatorname{sech}(s/2)\,ds ,
$$
其中标量积分可令 $q=e^s$ 后用 Beta 积分，故 (5) 等于
$$
         \frac1{2\pi}\int_{\mathbb R}\operatorname{sech}^7(s/2)\,ds
                                      \,\|\eta\|^2
                         =\frac5{16}\,\|\eta\|^2 .
$$
而 $\|\eta\|^2=B(\mathcal T:\mathcal T)$，证明 (1)。

## 一对具体位置

取 $z=0$，将 $f,g$ 先分别收缩至 $(\tau,a e_1),(0,-a e_1)$，$a>0$。在 $\tau=0$ 处，$n_0=0,\ n_1=1$，且
$$
    \left.\partial_\tau\mathcal T_{01}\right|_{\tau=0}
          =\frac{(2a)^{3-q}}{a}
                         \int_0^\infty
                              \frac{a^2-s^2}{(a^2+s^2)^4}\,ds
          =\pi\, 2^{-q}a^{-3-q}.
$$
这里只对几何核取点极限，不使用点状实时间向量。取 $\tau$ 固定非零充分小，再用附近两枚足够窄的实光滑概率窗，所得 $\mathcal T$ 非零。位置、中心可作共同平移。于是无需对所有磁窗同时验证 (1) 左侧的正性。
