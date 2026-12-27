# 时间平均后以全球均值取代北极读数

**研究推导，待复核。** 用[球面单位和球面方程 (1)](latitude.md)。取 $\varepsilon$ 和 $M$ 如该页，在拟使用的时间段及两端 $C\log(1/\varepsilon)$ 余量内有 $H_\nu+\sigma\le C'\varepsilon$。记
$$
  [f]=\int f(t) j_L(t-t_*)\,dt,\qquad
          j_L(t)=L^{-1}j(t/L),\qquad L=\varepsilon^{-1/3},
$$
$j$ 为固定非负光滑概率密度，支在 $(-1,1)$。假定该平均窗有上述余量。$B_R$ 仍为[时间端点位移 (3)](curvature.md#端点位移量)，$\bar\lambda=\int\lambda\,d\mu$。下文保留的指数先于速度包络的小指数 $\nu$ 固定，$A_s=1+s+s^{-1}$。

## 结论

对 $\varepsilon^2\le s\le\varepsilon^{-2}$，有某个 $\delta>0$ 和固定 $C<\infty$ 使
$$
 \boxed{\begin{aligned}
       [\overline P]&=[P]+O(\varepsilon^{1+\delta}A_s^C),\\
       [\overline H]-[H]&=[B_R]-\bar\lambda[K[1]]
                                    +O(\varepsilon^{1+\delta}A_s^C).
 \end{aligned}}                                                    \tag{1}
$$
记号 $K[1]$ 指中心处的变分 $K(t,s)[g]$ 取 $g\equiv1$，外面的方括号才是时间平均。由于[原格源的普通微分 (5)](profile.md#单源的两条恒等式)，
$$
             K[1]=(\partial_t+2s\partial_s-3)P+\mathcal R.         \tag{2}
$$
因此 (1) 所余的一项可以对曲率作分部积分。

另在 $1\le s\le\varepsilon^{-2}$ 有不增长过快的估计。对任意固定 $0<\tau<1/4$，
$$
    |\overline H-H|\le C_\tau\varepsilon^{1-\tau}s^{1/2},
       \qquad |\overline P|+|P|+|B_R|\le C\varepsilon s^{1/2}.     \tag{3}
$$
这里不作时间平均。

## 先在弱意义下移动

取 $N=\varepsilon^{-\alpha}$，$\alpha>0$ 充分小，将[带回北极 (4)](latitude.md#以标量位置作图原点)用在 $1+|x(p)|/r\le N$。在 $P$ 及 $K[g\circ U_p]$ 的时间平均中，把 $t+\lambda(p)$ 的偏移移给 $j_L$，代价由
$$
             \|j_L(\cdot-u)-j_L\|_1\le C |u|/L
$$
及[球面尾 (2)](latitude.md#球面尾)控制。外面的 $|J\lambda|$ 有有限积分，$\lambda\le C\log(2N)$ 在所用范围内。略去的 $p$ 用该页 (2) 和北极上盖，付 $C\varepsilon A_s^C N^{-\eta}$。于是 $P$ 的平均式成立，并且对所有球面旋转生成元，
$$
   \int [H_p]\, Jg(p)d\mu(p)
      =\int J\lambda(p)\,[K[g\circ U_p]]\,d\mu(p)
               +O(\varepsilon^{1+\delta_0}A_s^C\|g\|_{C^k}) .      \tag{4}
$$
只须先固定 $k,C$，再使 $\varepsilon^2 N^C\le\varepsilon^{3/2}$，然后取 $\delta_0>0$。这是[球面方程 (1)](latitude.md#球面方程)在全部方向上积分。这里没有将时间偏移乘上零阶的 $H$。

另有
$$
                 [B_R]=[K[\lambda]]+O(\varepsilon^{1+\delta_0}A_s^C).
                                                                    \tag{5}
$$
$\lambda(o)=0$，$K[\lambda]$ 按北极处的非对角积分定义。对[时间端点位移 (3)](curvature.md#端点位移量)，在 $|x|\le\varepsilon^{-C_0}$ 把 $\theta\lambda$ 移给 $j_L$；内积分的变量 $x$ 是**各自当前单位**的位置。损失至多 $C\varepsilon A_s^C/L$，由该页 (4) 型上盖乘 $\lambda^2$ 后积分。这里 $s<1$ 时允许只用 $\varepsilon(1+s^{-1})^C$，直接在该页大曲率估计的固定几何上多付源的普通范数即可。外端 $|x|>\varepsilon^{-C_0}$ 按 $4+\eta$ 次衰减及 $\lambda$ 的对数上盖估去。取 $C_0$ 固定充分大即可。若 $B_R$ 原来在相邻的图上用不同孔，先把 $x$ 位置按该页的 $z=-e^{t+\theta\lambda_s(x)}x$ 换元，再用[图间比较](step.md#同一时刻任选一张图)，或直接对非对角部分补孔到固定倍 $|x|$，以 $\lambda=O(s|x|^2)$ 控制靠近对角的费用。

## 只作绕极旋转的平均

令 $D$ 为保持北极的旋转群，$dk$ 为其 Haar 概率。定义
$$
       h(p)=\int_D[H_{kp}]\,dk,\qquad
       T g(p)=\int_D [K[g\circ U_p\circ k]]\,dk .
$$
$U_p$ 为[北极移到 $p$ 的旋转](latitude.md#以标量位置作图原点)。在 (4) 中同时旋转 $J,g$ 后平均，因 $\lambda$ 为径向且 $U_{kp}=kU_pk^{-1}$，得到
$$
        \int h\,Jg\,d\mu
          =\int J\lambda\,Tg\,d\mu
                       +O(\varepsilon^{1+\delta_0}A_s^C\|g\|_{C^k}).
                                                                    \tag{6}
$$
$T$ 与整个旋转群交换。这由 $U_p k$ 在所有送 $o$ 到 $p$ 的旋转中取均匀概率立即得到。尤其 $J(Tg)=T(Jg)$。先对光滑 $g$ 使用，$Tg$ 仍光滑，因为在任何球面小片可光滑地选择这样的旋转。用 $J\lambda$ 可积、$\lambda$ 在南极仅有对数奇性分部积分，可将 (6) 右侧主项写成 $-\int\lambda\,T(Jg)d\mu$。

取 $0<u<1/8$，$\chi_u$ 为支于 $\theta<u$ 的径向光滑核，积分一，$l$ 阶导数上盖 $C_l u^{-3-l}$，绝对积分有共同上界。可在北极法坐标中预先消掉次数 $1$ 至任意指定 $k_0$ 的矩，允许核有两号并将体积因子并入定义。于是
$$
                     \chi_u-1=\sum_i J_i g_i,\qquad
               \max_i\|g_i\|_{C^k}\le C_{k_0} u^{-C_k}.            \tag{7}
$$
$J_i$ 用四维的坐标平面旋转，平方和为球面 Laplace 算子。取径向函数 $F$ 满足
$$
     F'(\theta)=(\sin\theta)^{-2}
                 \int_0^\theta(\chi_u(z)-1)\sin^2 z\,dz,
                       \qquad g_i=J_i F .
$$
在南极改用相反的尾积分；在北极内按 $\theta/u$ 作单位。两端光滑及 (7) 随即成立，$C_k$ 不依赖消矩阶。

代入 (6) 得
$$
    [\overline H]-\int h\chi_u\,d\mu
        =\int\lambda\, T\chi_u\,d\mu-\bar\lambda[K[1]]
                +O_{k_0}(\varepsilon^{1+\delta_0}A_s^C u^{-C_k}).  \tag{8}
$$
右边首项正是 $[K[\lambda_u]]$，其中
$$
      \lambda_u(z)=\int \lambda(p)\chi_u(\operatorname{dist}(p,z))d\mu(p).
$$
确实 $\chi_u(U_p k z)$ 的值只取决于 $\operatorname{dist}(k^{-1}U_p^{-1}o,z)$，而 $k^{-1}U_p^{-1}o$ 给定 $\theta(p)$ 后为同纬度的均匀点。积分与 $K$ 可以交换，因为被积的球面测试有统一的 $C^k$ 上盖。没有要求真实格点核本身旋转不变。

## 取回中心

有某个 $\eta'>0$ 使
$$
         |K[\lambda_u]-K[\lambda]|
                          \le C_{k_0}\varepsilon A_s^C u^{\eta'} .
                                                                    \tag{9}
$$
在离南极固定正距处 $\lambda_u-\lambda$ 的任一所需固定阶导数为 $O(u)$，在北极附近连同对角项用[球面尾 (2)](latitude.md#球面尾)。在距南极 $z$ 很小处，非对角核对半径 $z$ 小帽的绝对积分至多 $C\varepsilon A_s^C z^{1+\eta}$，由 $|x|>1$ 的[非对角远端上盖](curvature.md#端点位移量)，缩小 $\eta$ 即可。半径 $\sqrt u$ 内用 $\|\lambda_u\|_\infty\le C_{k_0}\log(e/u)$，未抹的 $\lambda$ 按二进档相加，其外 $\lambda$ 的一阶导数至多 $C/\sqrt u$。这证明 (9)。

另一方面[北极的磁点导数 (3)](latitude.md#球面尾)和消矩给
$$
      \left|[H]-\int h\chi_u\,d\mu\right|
                               \le C_{k_0}A_s^{C_{k_0}}u^{k_0}.
$$
先取 $u=\varepsilon^\zeta$，使 $\zeta C_k<\delta_0/2$，再取 $k_0>2/\zeta$。由 (5)、(8)、(9) 即得 (1)。

最后在大曲率时用(7) 直接测试[未换极的球面方程](latitude.md#球面方程)，得
$$
     |\overline H-H|\le C_{k_0}(\varepsilon s^{1/2}u^{-C_k}+u^{k_0}).
$$
先定 $\zeta C_k<\tau$ 再选消矩阶即得 (3) 首项。其余来自[球面尾 (2)](latitude.md#球面尾)和[端点位移量](curvature.md#端点位移量)。整个步骤只用北极固定处的 $K$ 及球面光滑方向，不在有局部质量的核上逐点取对角。
