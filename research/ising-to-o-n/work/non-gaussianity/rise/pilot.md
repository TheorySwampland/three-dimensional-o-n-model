# 事后选定各高度的首越点，回看整段磁响应

**研究推导，待复核。** 继续用[活动点平方权](reverse.md)中三维零场最近邻单位球面、偶周期磁化率端点先取原温度周期热力学极限、两窗普通桥 $\mathbb P_{wf}$、$p=9/8$、$N=3,4$。不要求 W。令 $Q=Q_{CR}$，$\sigma$ 为寿命与首次出盒之先，$J$ 是前后窗之间的[高度带](layer.md)，与两窗各隔开 $cR$。用 $m_t=\max_{u\le t}(I_u)_1$，连续停留内取值。高度 $b\in J$ 上选 $Y_b\in Q$ 或空值，可以依赖整条桥和其它高度的选择。实际首达点只是一个例子。

定义
$$
     \mathcal A(\chi)=\mathbb E\int_0^\sigma
                    \chi_t^2 h_t^2\,d\ell_t,\qquad
     h_t=G_{q_t}(I_t,f)/q_t(I_t),\qquad d\ell_t=dt/q_t(I_t),
$$
$0\le\chi_t\le1$ 为任意逐时适应权。对于二进 $d$ 和 $L\ge0$，写
$$
    D_b(d,L)=\int_0^\sigma\!\!
       \chi_t\mathbf1_{\{d\le b-m_t<2d,\ |I_t-Y_b|\ge L\}}\,
                                      |d_t G_{q_t}(Y_b,f)|.
$$
先对固定点求变差，再放入选择。空值计零。距离用最大范数。

## 结论

给定 $\eta>0$，有 $\xi>0$，使任意 $M>0$ 都有如下估计（$\xi$ 可依赖 $M$）。
$$
 \boxed{\begin{aligned}
       \mathbb E\sum_{b\in J}D_b(d,0)^2
              &\lesssim_{\epsilon,M} R^\epsilon d^{-7/8}
                                \mathcal A(\chi)+R^{-M},\\
       \mathbb E\sum_{b\in J}\left(\sum_d D_b(d,R^\eta)\right)^2
              &\lesssim_{\eta,M} R^{-\xi}\mathcal A(\chi)+R^{-M}.
 \end{aligned}}                                                     \tag{1}
$$
$\epsilon>0$ 任意。两项也适用于把变差微元换为
$$
           B_{I_t}^{q_t}(Y_b,f)\,dt/q_t(I_t)^2,\qquad
           B_i^q(y,f)=\tfrac12\langle \bar z_i^2 z_y z_f\rangle_q .
$$
允许给每个高度用不同的 $\chi_{b,t}$，只要求 $0\le\chi_{b,t}\le\chi_t$，此时按非负性即可。第一项是高度档的费用，第二项包含**贴面而横距很远**的点。这里没有把 $\mathcal A$ 的平凡上界代入，需要保留来自活动位置的二次矩。

### 带读数的选择鞅

给定末次可测非负 $Z$，$Y$ 在 $n$ 个候选点上取值，允许空值。令
$$
      p_t(y)=\mathbb E_t[Z\mathbf1_{\{Y=y\}}],
           \quad p^*(y)=\sup_t p_t(y).
$$
有
$$
     \left\|\sum_y p^*(y)\right\|_2
                      \le C\log(2n)\,\|Z\|_2 .                     \tag{2}
$$

先在时间网格用[首个超水平时刻](../stair/adaptive.md#一批概率鞅)。记 $g^*=\sup_t\mathbb E_t g$，对 $g\ge0$、$\lambda>0$，
$$
 \lambda\mathbb E[g\mathbf1_{\{p^*(y)>\lambda\}}]
       \le \mathbb E[g^* Z\mathbf1_{\{Y=y\}}
                                    \mathbf1_{\{p^*(y)>\lambda\}}].
$$
以 $r\lambda^{r-2}$ 积分，$r=1+1/(2\log(2n))$，用 $p^*(y)\le Z^*$，有
$$
     \mathbb E\left[g\sum_y p^*(y)^r\right]
        \le\frac r{r-1}\mathbb E[g^*Z(Z^*)^{r-1}]
        \le C\log(2n)\|g\|_{2/(2-r)}\|Z\|_2^r
$$
用 Hölder 及 Doob。对偶后以 $n^{1-1/r}\le e$ 从 $r$ 次和回到一次和，即得 (2)。通常增广下取右连续版本并加密网格。

### 末图的两种测试

置 $K_*=G_{q_T}$。对 $y$ 高度为 $b$，$\omega_{y,d}$ 为 $Q_{\lfloor c'd\rfloor}(y)$ 的体概率，$c'>0$ 足够小。给定任意小量 $\tau>0$，除任给负幂概率，所有 $d,y$ 同时有
$$
 \begin{aligned}
       \int_0^\sigma K_*(I_t,\omega_{y,d})^2 d\ell_t
                  &\lesssim_\tau R^\tau d^{-15/8},\\
       \int_{t<\sigma,\ |I_t-y|\ge R^\eta}
                         K_*(I_t,y)^2 d\ell_t
                  &\le R^{-\xi_0} .
 \end{aligned}                                                       \tag{3}
$$
$\xi_0>0$ 可在所需的例外精度和 $\eta$ 给定后确定。次行即[单点整列 (2)](vector.md#三维临界的两种列界)，另收各点的总对数时间 $O(\log R)$。首行按末图磁核半正定性，上界为
$$
      \|\sqrt W\,(K_*|_{V\cap Q})\sqrt W\|_{2\to2}
                          \ K_*(\omega_{y,d},\omega_{y,d})
$$
其中 $W$ 是总对数时间的对角阵，$V$ 为去重迹。第一因子按[迹限制 (3)](vector.md#三维临界的两种列界)至多损任给小幂。第二因子先取任意固定高次幂，以 Jensen 和一根实轴磁矩上控。把普通桥染到另一块，按[被动块比较](../amplitude/tilt.md#另一块的整张条件矩表)，期望不超过原图该磁矩。也可直接接回普通桥，放宽为同轴全部配对再用 Cauchy。原图方差至多 $C_\tau R^{\tau/4}d^{-15/8}$，单轴磁矩按方差的对应次幂计。取足够高的矩后并集即可。

### 在条件期望内换窗

由[半径导数](../traceaxis/slope.md#普通两点和一枚标记)及[末图接回](reverse.md#只在较晚的时间开条件期望)，变差只须估
$$
       \frac{B_{I_t}^{q_t}(y,f)}{q_t(I_t)^2}\,dt
                                    =h_t\,\mathbb E_t K_*(I_t,y)\,d\ell_t .
$$

估 (1) 首行时可把右侧换为
$$
          C\log^3(2R)\, h_t\,\mathbb E_t K_*(I_t,\omega_{y,d})\,d\ell_t
$$
并加上总量的二阶矩为任给负幂的误差。逐 $y$ 取正部，按[高度档内的局部均值](layer.md#每个距离档的两份读数)，去掉 $h_t$ 时误差的一阶矩已可取任给负幂。该处可取确定 $y$，对距离档及全部 $y$ 求和。补回 $h_t\le C\|f\|_1$ 只付多项式。未替换的积分由 $\sum_{i\in Q}W_i$ 的固定倍多项式上控，故以四次矩插值即可。此处先在条件期望内换窗，因为整条路径的末图可能已走入该窗。

对 (1) 每项取对偶，任给非负 $Z_b$，$\mathbb E\sum_b Z_b^2=1$，在相应的积分前乘 $Z_b$ 后求和求期望。对每个高度在 (2) 用 $Z_b,Y_b$，设 $U_b=\sum_y p_b^*(y)$，有
$\mathbb E\sum_b U_b^2\le C\log^2(2R)$。
在 $t$ 固定 $y$ 后，被积项去掉 $Z_b\mathbf1_{\{Y_b=y\}}$ 即为当时可读。因此可把这份随机权换成 $p_{b,t}(y)$，去掉 $\mathbb E_t$，然后才放大到 $p_b^*(y)$。这一步对保持距离截断的第二种读数也成立，距离指示在固定 $y$ 时已知。

写 $H_b^2=\int_{t<\sigma,\ d\le b-m_t<2d}\chi_t^2 h_t^2\,d\ell_t$。在 (3) 的好事件上，时间 Cauchy 给两种对偶积分分别至多
$$
     C\log^3(2R)R^{\tau/2}d^{-15/16}
                           \mathbb E\sum_b U_b H_b,
          \qquad R^{-\xi_0/2}\mathbb E\sum_b U_b H_b .
$$
例外上用 $K_*\le1$、$\sum_{i\in Q}W_i$ 的四次矩与 $U_b$ 的二次矩，事先提高例外预算后至多付任给负幂。因每个 $m_t$ 至多对应 $d$ 个这样的 $b$，
$$
          \mathbb E\sum_b H_b^2\le d\mathcal A(\chi).
$$
用 Cauchy 得 (1) 首行，任取 $0<\tau<\epsilon$。对于次行，当 $d\le R^{\xi_0/2}$ 时使用第二种读数，较大 $d$ 则舍弃距离截断用首行，取 $\epsilon$ 足够小。只合并对数多档，故仍有正幂。得到 (1)。

特别地，若首越活动值平方和达到 $\mathcal A(1)$ 的任给小幂以内，则大部分此类平方权要求临近**空间位置**上发生增长。精确地，在 $A_b=G_{q_{\sigma_b}}(Y_b,f)$、$Y_b$ 取留盒首越点时，若
$\mathbb E\sum_b A_b^2\gtrsim R^{-o(1)}(1+\mathcal A(1))$，
则对任意固定 $\eta>0$，按 $A_b^2$ 选取桥和高度后，首越前距 $Y_b$ 至少 $R^\eta$ 的总变差是 $o_{\Pr}(A_b)$。

因为 $\sum_b G(Y_b,f)^2\lesssim_*R^{1-15/8}$，近处的带号增量除以 $A_b$ 则趋一。没有假设所有活动点都能作为首越点，以上最后一项是条件推论。
