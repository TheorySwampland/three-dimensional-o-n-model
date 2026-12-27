# 圆球标量对任意局部速度的一阶导数

**条件推导，待复核。** 用[圆球三槽积分 (4)](angular.md#平移中心取完整圆球)的一形式 $\beta=\beta_w$ 和[同一标量势 (3)](angular.md#一形式的有界逆)。本页将其中的方向导数从共形速度和独立磁场扩展到任意确定的局部光滑速度。所估范数在原真实概率下取，尚不需知道非共形变形后的场律是否绝对连续。

## 结论

写单位球坐标，球半径 $R$ 的常数权并入场。对实光滑切向量场 $\xi$，定义分布方向
$$
          V_\xi\Phi=\xi\cdot\nabla\Phi+
                       \tfrac{\Delta}{3}(\operatorname{div}\xi)\Phi .
$$
对球面微分同胚作用的磁权取一阶导数就是此式。支撑可任意小。令 $d=2\Delta>1$，$p>2$ 固定，$\mathcal L=1+R+H+w+w^{-1}$，$R\ge10Hw$。取[球面逆](angular.md#一形式的有界逆)的步长 $\ell$ 充分大，只依赖 $\Delta$。存在 $\gamma>0$，对每个整数 $N\ge1$，
$$
 \boxed{\quad
    \|(d_\Phi f_N-\beta)(V_\xi\Phi)\|_2
       \le C_p\mathcal L^C\|\xi\|_{C^1}
              \left(e^{N\ell}\|d\alpha\|_p+
                             e^{-\gamma N\ell}\|\alpha\|_p\right).
       \quad}                                                       \tag{1}
$$
$C,\gamma$ 不随 $p$ 改变。$\alpha$ 先取光滑柱形式并作规定的两项对称投影。与[独立磁方向](angular.md#一形式的有界逆)一样，$N$ 有限时左边为实际函数的方向导数。对有限个确定 $\xi$ 还可分别乘场依赖的有界系数后相加，右边按上盖加权求和。这里不对这些系数另求导。

特别在[单尺度的极点结论 (1)](pole.md#几何与结论)中可令 $w=\sigma$，先选几何各幂，后取 $N\ell$ 为 $\log(1/\epsilon)$ 的充分大固定倍，再选 $K$ 使 $D\asymp\epsilon^K$。于是 (1) 对所用四形式可压到 $D\epsilon^J$，其中 $J$ 可任意预定。$\beta(V_\xi\Phi)$ 支在 $\operatorname{supp}\xi$ 的 $C H w$ 球面物理邻域，因每个非零被积项的相关窗须碰到该支撑。其余方向可以在该邻域外变动。

## 含速度读数的球面相关

记 $B_\xi=\beta_\Phi(V_\xi\Phi)$。它在场反号下不变，且均值为零。确实其均值是 $\xi$ 的 $K$ 不变线性泛函，$K$ 平均的切向量场逐点为零，因点稳定子对切空间没有不动向量。对 $g\in G$，记 $r(g)\ge0$ 为其 Cartan 距离，即
$g=k_1\exp(r(g)X_1)k_2$，$k_i\in K$。在双曲面模型中由原点的像沿测地线移动即可取此分解。断言
$$
   |\langle B_\xi,U(g)B_\zeta\rangle|
       \le C_p\mathcal L^C\|\alpha\|_p^2
              \|\xi\|_{C^1}\|\zeta\|_{C^1} e^{-d r(g)} .           \tag{2}
$$
先设两速度范数至多一。将 $V_\xi\Phi$ 插入一枚线性磁窗时，按分布微分把空间导数移给测试窗和权，只用一次 $\xi$ 的导数。故所有速度核及信号核都有 $\mathcal L^C$ 的一致上盖。对任意指定球面点，删去半径 $\rho\le1/4$ 以内的信号及速度，得到的读数与 $B_\xi$ 的二阶差至多为
$$
                  C_p\mathcal L^C \rho^{3-\Delta}\|\alpha\|_p .      \tag{3}
$$
具体地，先将空间导数全部移给窗，再删去各核的相应部分。核的改变量以 $C\mathcal L^C\rho^{3-\Delta}$ 为次高斯单位，按球面二点和 Wick，报告的 Hilbert 范数用位置积分及 Minkowski。若该单位小于只依赖 $p$ 的充分小常数，给定场后在报告的原高斯噪声上换元，密度比减一及速度差给上述幂，按[切去小球](../isolation/period.md#大窗)只需 $\alpha$ 自身的 $p$ 阶。若不满足这项小量条件，直接用零读数代替，仍有 (3)，增大固定的 $\mathcal L$ 幂即可。以上先按 $q$ 积分的每项估计，其总体积也只付 $\mathcal L^3$。

在相向的两个极点按 $\rho=2^{-j-2}$ 做此逼近，逐项减去均值，再写成相邻项之差。第 $j$ 项只读极点以外的场，范数至多 $C_p\mathcal L^C 2^{-(3-\Delta)j}\|\alpha\|_p$，首项用 $j=0$。在 $g$ 的两侧先吸收 $K$ 旋转，再在立体图上把两组极点分别取为无穷远与零。把第一侧支撑放在半径 $C 2^j$ 内，第二侧支撑放在半径 $c e^{r(g)}2^{-k}$ 外。两项的配对最多为相应范数之积乘
$$
                           C\,2^{d(j+k)}e^{-d r(g)} .
$$
确实在半周偶去均值的内外球之间，半径比 $s\le1$ 给 $s^d$ 的二阶收缩。可用[球面芽](germ.md#共形时传到能量)和反射谱定理证明：对稠密的中心化半周偶磁多项式先用[两条跨边](../../os/cluster.md#结论)得反射自配对 $O(s^{2\Delta})$，谱投影排除 $d$ 以下质量，再把两份二阶测试条件投到相应球芽。若比例不分离，直接用一。由于 $3-\Delta>d$，相加即得 (2)。

## 对角搬运下的余项

记 $\widehat J$ 为在一形式上作 $J=P_K A_\ell P_K$ 时，同时搬运基点和方向。对 $a$ 为一形式，
$$
               (\widehat J a)_\Phi(h)
                       = E_g a_{T_g\Phi}(T_g h),
     \qquad g=k_1\exp(\ell X_1)k_2 ,
$$
$k_i$ 独立 Haar。每次把 $V_\xi\Phi$ 搬运后，有
$$
        T_g(V_\xi\Phi)=V_{\xi^g}(T_g\Phi),\qquad
        \xi^g(x)=(Dg(x))^{-1}\xi(gx),\qquad
        \|\xi^g\|_{C^1}\le C e^{r(g)}\|\xi\|_{C^1}.                \tag{4}
$$
前两式按共形长度因子的链式法则，取 $T_g\Phi(x)=\lambda_g(x)^\Delta\Phi(gx)$。末式中平移到导数槽的项只付 $\|\nabla\xi\|_\infty$，因 $Dg$ 是正数乘正交阵。其余项至多为 $C\lambda_g^{-1}|\nabla\log\lambda_g|\|\xi\|_\infty$，由共形换度量的联络差
$$
       X(\log\lambda)Y+Y(\log\lambda)X
                           -\langle X,Y\rangle\nabla\log\lambda
$$
即得。$\lambda_g^{-1}$ 是 $\cosh r(g)$ 加球面上一次坐标乘 $\sinh r(g)$，故其值与一阶导数都有所写界。此处对整个乘积 $g$ 一次用 (4)。

令 $G_N$ 是 $N$ 个独立步的乘积，$G_N'$ 为独立副本。由 $r(G_N)\le N\ell$、(2)、(4)，
$$
      \|(\widehat J^N\beta)(V_\xi\Phi)\|_2^2
           \le C_p\mathcal L^C\|\xi\|_{C^1}^2\|\alpha\|_p^2
                    e^{2N\ell} E e^{-d r(G_N^{-1}G_N')}.          \tag{5}
$$
取[球函数 (4)](orbit.md#一个径向方程)的 $m=3,\lambda=d(3-d)$，记为 $\varphi(t)$。则 $\varphi(t)\ge e^{-dt}$，且
$$
             E\,\varphi(r(G_N^{-1}G_N'))=\varphi(\ell)^{2N}.
$$
这一步直接由 $\varphi(r(g))=\int_{S^3}\lambda_g(x)^d dx$（球面概率）及共形长度的乘法得到，每次在相邻两步之间积一枚独立 $K$ 就使中间点均匀。取逆不改步分布。由同页 (5)，$e^\ell\varphi(\ell)\le C(1+\ell)e^{-(d-1)\ell}$。取 $\ell$ 足够大，使其至多 $e^{-\gamma\ell}$。这就是 (1) 末项，使用了 $2\Delta>1$ 的严格余量。

最后按[方向导数的有限步公式](angular.md#一形式的有界逆)，作为场上一形式有
$$
           d_\Phi f_N-\beta
              =-\widehat J^N\beta+\sum_{j=0}^{N-1}\widehat J^j E ,
$$
其中 $E$ 来自长度 $\ell$ 的路径积分，内核只有 $d_\Phi\beta$ 作用于一枚 boost 与搬运后的方向。由[五槽估计 (5)](angular.md#平移中心取完整圆球)的同一证明，
$\|E(V_\zeta\Phi)\|_2\le C_p\mathcal L^C\|\zeta\|_{C^1}\|d\alpha\|_p$。
对每个有限乘积使用 (4) 和酉性再相加，给出 (1) 首项。

本页控制真实样本在零时刻的方向导数。没有对任意非共形有限形变后的报告律取上界，也没有将 $f_N$ 本身写成局部标量之和。
