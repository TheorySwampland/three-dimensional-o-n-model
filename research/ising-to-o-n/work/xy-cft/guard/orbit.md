# 整球原函数的一枚定点磁导数

**G33，固定共形聚点上的推导，待复核。** 接[真场近闭一形式 S55](../screening/orbit.md)、[整球运动 S56](../screening/sweep.md)与[有孔表](../comparison/star.md)。在 S56 中可取一份只用有限长真实共形运动的原函数。它除具有全部已知群运动差外，在每个固定点的加法导数也由同一枚局部表公式给出，误差指数小。高阶加法导数可固定其中一个位置，在其余位置取绝对积分。没有假定磁测度在光滑加法下拟不变。

## 量词

以下 $G=SO_0(4,1),K=SO(4)$，$V_g$ 为保测表示。对一般真场加法速度 $u$，记一形式为
$$
        \Theta(u)=\int_{S^3}\theta(x)\cdot u(x)\,dx ,
$$
其中 $dx$ 取圆体积。$\delta_x$ 为两色加法导数密度，$d_\Phi$ 为[真窗外微分](contact.md#接触在余链上的原函数)。$\Theta$ 由有限张光滑磁表及紧参数积分得到，按内部共同换号取偶部。要求群速度 $X$ 代入后满足 S55 的输入。再要求固定阶数下，$\theta$ 及其加法导数在每个指定位置组合的 $L^p$ 范数为多项式，$p>1$。对 $d_\Phi\Theta$ 代入一枚单位群速度，余下的密度及其加法导数同样测量时为 $O(e^{-cN})$。允许先订任意有限阶数，$p$ 任取充分接近一的固定值。

例子是 S56 的
$$
  \Theta(u)=\int_{S^3}
      \omega_w\left(d_\Phi\Phi^{kD_sO} u,\,
                 \partial_1\Phi^{kD_sO},\partial_2\Phi^{kD_sO},
                 \partial_3\Phi^{kD_sO}\right)\,dk .
$$
这里 $\partial_i$ 是[三球面链的标架](../rayleigh/group.md#用单位四元数封口)，$\omega_w$ 在所示磁场处作用，$s^{-1}$ 为充分大的 $N$ 固定幂。$d_\Phi\Theta$ 为 $d_\Phi\omega_w$ 的同一球面积分，由 Stokes 及无边界性。在 $\omega_w$ 的字母表示中，固定次加法导数总是多项式枚窗核的积，位置范数也只付多项式。外微分系数按[完整环的五次差](../comparison/star.md#在未读块之间找一段完整环)指数小，再用[真窗矩估计](../rayleigh/group.md#表和检测)。因此这个例子满足所列条件。$\theta(x)$ 只读圆距离 $CNs$ 内的磁场，因为一项涉及的所有窗都在同一枚该尺度的球中。

对 $k\ge1$，用
$$
     \|A\|_{k,p}=\sup_{x_1}
             \int\|A(x_1,\ldots,x_k)\|_p\,dx_2\cdots dx_k
$$
测 $k$ 个位置的密度。对任一略低的 $1<v<p$，存在中心化普通变量 $B_*$，由长 $O(N)$ 的有界参数族群运动积分给出，有某个 $c'>0$ 使
$$
 \boxed{\begin{aligned}
    \|B_*\|_v&\le C N^C,\qquad
       \|B_*-B\|_v\le C e^{-c'N},\\
    \|\delta^k B_*-\delta^{k-1}\theta\|_{k,p}
                    &\le C_k e^{-c'N}\qquad (1\le k\le k_0).
 \end{aligned}}                                                       \tag{1}
$$
$B$ 是 S55 的任一中心化解，有该处的多项式矩与群微分逼近。第一行若需在略低一阶 $v$ 才有群微分逼近，就用这一阶。$\delta^{k-1}\theta$ 以 $\theta$ 自身的位置为第一枚。第一行保留群运动的有限差与 S56 的高带检测，亦可保留预定固定阶群导数的逼近，见下。

## 一次远球平均

取 $a_t$ 为距离 $t$ 的标准推进。对 $g=k a_t k'$，先作 $k$，再右乘 $a_r$，$0\le r\le t$，最后右乘 $k'$。两段转动取一致有界长可测路。记 $\gamma_g$ 为这条群路。令
$$
     b(g)=\int_{\gamma_g}\Theta,\qquad
        B_*=-\int_{K^2}\big(b(g)-\mathbb E b(g)\big)\,dk\,dk' .
$$
$\Theta$ 沿 $\Phi\mapsto\Phi^{\gamma_g}$ 拉回，$dk,dk'$ 取 Haar 概率。以下取 $t=\tau N$，$\tau>0$ 充分小固定。由 S55，
$$
         \|b(g)-V_g B+B\|_v\le C(1+t)e^{-cN}.
$$
而 $Q_t=\int_{K^2}V_{k a_t k'}\,dk\,dk'$ 在居中偶部 $L^2$ 的范数为 $O(e^{-2\Delta t})$，见[球面推进的有限转动型](../screening/boost.md#固定长度的平均)。与一阶或无穷阶的常量界内插，居中偶部 $L^v$ 上仍为 $O(e^{-c_v t})$。这给第一行。

若要保留固定阶群导数，改为对 $t\in[\tau N,\tau N+1]$ 作固定光滑平均即可。以下在要求群导数时都采用这份平均。

事实上 $b(g)-V_g B+B$ 是 $\Theta-dB$ 沿路的积分。被积函数的预定固定阶群导数在单位标架仍指数小，由 S55 的高阶多项式界及差商插值得到。经 $V_g$ 只多 $C_k e^{C_k t}$，$\tau$ 充分小即可。对磨光后的 $Q_t B$ 作群导数可移给核。在双曲空间 $\mathbb H^4$ 上该核为常数乘
$\chi(r-\tau N)/\sinh^3 r$，$r$ 为双曲距离。对作用在左端的生成元，求导时距离球心移动，$\cosh r$ 是两双曲向量的 Lorentz 内积。故固定次数导数只是有界径向光滑权乘方向向量的有界次多项式，仍带 $\sinh^{-3}r$。只用固定有限组左 $K$ 型与右平凡型，故仍可按同一算子估计。混合两型时先投到所列型之和，再乘各自的有界投影。由此得到第一行的群导数版本。

## 加法导数

对 $g\in G$ 写 $\mathcal P_g$ 为场映射 $\Phi\mapsto\Phi^g$ 的外形式拉回。在一形式的密度上有
$$
     (\mathcal P_g\theta)(x)=
            \lambda_{g^{-1}}(x)^{3-\Delta}
                          V_g\big(\theta(g^{-1}x)\big).
$$
这是直接代入 $\lambda_g(y)^\Delta u(gy)$ 再换元。对每个加法导数的位置再多同样的权。由 Cartan 公式，
$$
        d_\Phi b(g)=\mathcal P_g\Theta-\Theta
                       -\int_{\gamma_g}\mathcal P_h
                                      \iota_{X(h)}d_\Phi\Theta .
$$
$X(h)$ 为该段的左平移标架速度。最后一项在所需各位置及固定阶加法导数上至多为
$C(1+t)e^{C_{k_0}t}e^{-cN}$，仍为指数小。这里只对有限路微分，$\mathbb E b(g)$ 为普通常数。

置 $b_0=3-\Delta$。对固定 $a_t$，
$$
    \int_{S^3}\lambda_{a_t}(x)^{b_0}\,dx
       \le C \int_0^1\left(\frac{e^{-t}}{e^{-2t}+r^2}\right)^{b_0}r^2\,dr
                   +C e^{-b_0t}\le C e^{-\Delta t}.
$$
$r$ 是离长度因子最大点的圆距离，末步用 $2b_0>3$。故在 $\delta^{k-1}\mathcal P_g\theta$ 上，第一枚位置固定后用 $k$ 的转动平均取得 $C e^{-\Delta t}$，其余位置独立积分各得同一因子。这里 $k$ 作转动参数时与次数无关。$V_g$ 保测，全部系数都可先用原位置的一致矩上盖，所以此项的 $\|\cdot\|_{k,p}$ 至多 $CN^C e^{-k\Delta t}$。对两端转动取平均即得 (1) 第二行。

特别对相距 $d>0$ 的两点，有
$$
 \|\delta_y\delta_x B_*-\delta_y\theta(x)\|_p
          \le C e^{-c'N}\big(1+d^{-2b_0}\big).                       \tag{2}
$$
确实对同一转动，两个位置中至少一个离长度因子最大点不小于 $d/2$，其权至多 $C d^{-2b_0}e^{-b_0 t}$。对另一枚用转动平均即可。在 S56 的例子中 $d>CNs$ 时 $\delta_y\theta(x)=0$，可取 $d$ 为 $N$ 的负幂。若在第二行测定同一点处的两次加法导数，则两枚长度因子不可分开，前述证明不给这种估计。
