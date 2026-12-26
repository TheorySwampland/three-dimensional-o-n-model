# 真三荷对一整盒磁报告的响应由三枚普通腿控制

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，只设非零磁场全格距极限 W。固定紧盒 $D$，取 $A\subset RD\cap\mathbb Z^3$，$x$ 为外点，$\mathrm{dist}(x,A)\ge cR$。记
$$
 a_R^2=\langle z_0\bar z_{Re_1}\rangle,\qquad
 \phi_i=R^{-3/2} a_R^{-1}s_i\quad(i\in A),
 \qquad C(P)=\langle z^P\rangle .
$$
$\phi$ 含两种实色。定义完全由普通磁腿读取的量
$$
 \rho_R^2=\frac1{R^9 a_R^6}
          \sum_{i,j,k\in A} C(3x-i-j-k)^2 .
$$
允许 $i,j,k$ 重合。令 $\xi$ 为各色各点独立的标准高斯，独立于自旋。对每个固定 $0<T<\infty$，$0<t\le T$ 及 $1\le p<\infty$，
$$
 \boxed{\quad
 c_T t^{3/2}\rho_R\le
       \left\|\mathbb E[z_x^3\mid \xi+\sqrt t\,\phi]\right\|_{p}
       \le C_{p,T} t^{3/2}\rho_R .
       \quad}                                                     \tag{1}
$$
常数可依赖模型与 $D$，不要求 $\rho_R/\sqrt{k_3(R)}$ 有正下界。允许对报告坐标作后处理，保留上界。以下还说明在纯噪声参考律下，全部报告的分子和分母有正、负幂矩控制，其中负幂只用于分母。

## 任意固定强度的两层重叠

若 $\phi'$ 来自独立副本，则
$$
                \sup_{R,A}\ E e^{T\phi\cdot\phi'}<\infty
                                      \qquad(T<\infty).             \tag{2}
$$
由[磁张量阶乘增益 (1)](../arm/moment.md)，将重叠指数展开，各阶矩就是相应磁张量的平方范数，故 (2) 成立，不要求柱曲率。下段给出有标准柱曲率界 H 时的另证。

先在边长 $l$ 的小盒上用该尺度的 $\phi$。由[严格磁维数](../endpoint/strict.md)及全格二点正规变化，对 $2\Delta<q<3/2$，核
$$
            g_l(i,j)=l^{-3}a_l^{-2} G(i,j),\qquad
            G(i,j)=C(i-j)
$$
有一致有界的 Hilbert–Schmidt 范数。确实 $G(i,j)/a_l^2\lesssim (l/(1+|i-j|))^q$。这给 (2) 的小 $T$ 版本。直接展开重叠的各阶矩，每层用[同色 Wick](../../os/cluster.md#分量不等式)替成协方差 $g_l/2$ 的两种独立实高斯。高斯上界为
$\det(1-T^2 g_l^2/4)^{-1}$，小 $T$ 时一致有界。删边的子图有同一上界。

再把 $RD$ 用边长 $l=\lfloor\delta R\rfloor$ 的小盒铺开，按格位模一个固定大整数分成 $J$ 类，使同类小盒各放大十倍后仍分离。对不同类先用 Hölder，同类盒用[删边比较](../../ising-ii/annulus/twist.md#任意记录与删边集合)，在每座小盒外的固定比例间隙处切开，逐层把联合密度上界为独立删图之积乘 $e^{C N}$，$N$ 为小盒数。每次切口到全部观察盒有固定比例的间隔，故[一张切口的代价](../stress/volume.md#一张切口的代价)只用 H。
小盒中用的参数变成 $JT l^3 a_l^2/(R^3a_R^2)$，可取固定 $\delta$ 充分小，使它处在小 $T$ 的范围内。$N$ 至多是只依赖 $D,\delta$ 的常数。有限多个过小的 $R$ 由有界自旋处理。

## 三枚实际配偶

用标准噪声律 $\gamma$ 作参考。报告密度和复权分子为
$$
 D_t(w)=E e^{\sqrt t\, w\cdot\phi-t|\phi|^2/2},\qquad
 N_t(w)=E z_x^3 e^{\sqrt t\, w\cdot\phi-t|\phi|^2/2}.
$$
Hermite 展开给
$$
 \begin{aligned}
   \|D_t\|_{2,\gamma}^2
       &=\sum_{m\ge0}\frac{t^m}{m!}\|E\phi^{\otimes m}\|^2
         =E e^{t\phi\cdot\phi'},\\
   \|N_t\|_{2,\gamma}^2
       &=\sum_{n\ge3}\frac{t^n}{n!}
                                 \|E z_x^3\phi^{\otimes n}\|^2 .
 \end{aligned}
$$
两色改取酉基 $(z_i,\bar z_i)/\sqrt2$。第二行 $n=3$ 时的平方张量范数就是 $\rho_R^2/8$，更小的次数由总荷归零而消失。一般 $n$ 下，选出 $x$ 处三条正腿的三枚实际配偶，按[配对分组](../stress/ring.md#保留真实配对)，每种选择的贡献逐项非负，至多为该组的完整磁矩乘余组的完整磁矩。因选中的三枚伙伴必是负号，坐标缩放相同，故由张量三角不等式
$$
 \|E z_x^3\phi^{\otimes n}\|
      \le {n\choose3}\,2^{-3/2}\rho_R
                                   \|E\phi^{\otimes(n-3)}\| .
$$
这里对同一子集的三条腿不再指定其各自接到 $x$ 的哪个编号，故完整三配偶磁矩已经覆盖该子集。附加的次数多项式可在第一行把 $t$ 换为 $2T$ 吸收。由 (2) 得
$$
    \frac{t^3\rho_R^2}{48}\le \|N_t\|_{2,\gamma}^2
                         \le C_T t^3\rho_R^2 .                       \tag{3}
$$
又 $N_t$ 由 $N_{Lt}$ 经过相关参数 $L^{-1/2}$ 的高斯半群得到。用高斯超收缩，$L\ge\max(1,p-1)$，即有 $\|N_t\|_{p,\gamma}\lesssim_{p,T}t^{3/2}\rho_R$。对实虚部分可分别使用。同一证明给 $D_t$ 的固定正幂矩一致有界。

## 分母的全部负幂

由 (2)，$\int |\nabla D_t|^2d\gamma$ 也一致有界，只需给其 Hermite 平方和第 $m$ 项乘 $m$，仍由 $2T$ 处的级数控制。又 $\int D_t\,d\gamma=1$，用二阶矩下尾和 Markov，有集合
$$
       E=\{D_t\ge1/2,\ |\nabla D_t|\le C_T\},\qquad
                  \gamma(E)\ge c_T>0 .
$$
$\log D_t$ 是实线性函数指数积分的对数，因而为凸函数。在 $E$ 上以切平面作下界，取距目标点最近的一处，可得
$$
        \log D_t(w)\ge-\log2-2C_T\,\mathrm{dist}(w,E).
$$
到非空集合的距离是 $1$-Lipschitz，故由标准高斯浓缩及 $\gamma(E)\ge c_T$ 有与维数无关的高斯上尾，得到 $\sup_{t\le T,R,A}\int D_t^{-p}d\gamma<\infty$，每个固定 $p$ 均如此。

条件均值的 $p$ 次矩为 $\int |N_t|^p D_t^{1-p}d\gamma$。上界由刚才的正、负幂及 Cauchy。一次绝对矩就是 $\|N_t\|_{1,\gamma}$，由 (3) 和四次矩上界插值有 (1) 的下界，证毕。若把三荷换成任意固定正整数 $k$，把 $\rho_R^2$ 换成
$$
          \frac{\sum_{i_1,\ldots,i_k\in A}
                         C(kx-i_1-\cdots-i_k)^2}{R^{3k}a_R^{2k}}
$$
并把 (1) 的 $t^{3/2}$ 换成 $t^{k/2}$，结论同样成立，常数可依赖 $k$。此推广不需高荷倍增。

## 真三荷不可见时

若沿[不可见聚点](factor.md)的尺度列，$A$ 处在与原点分离的固定有界区域，$x=0$，则
$$
 \sup_{0<t\le T}
 \left\|\mathbb E[z_x^3\mid\xi+\sqrt t\,\phi]\right\|_p
                                             =o(\sqrt{k_3(R)}).
$$
确实，互异位置由分离核给零。近对角由[三枚负腿的一致上界 (1)](../virial/third.md#三枚方向任意的负腿)及真三荷固定倍率比较舍去。这里取极限时精度有界，(1) 本身没有把这种小量延伸至无噪声的整张格点表。
