# 从二荷斜率到齐次磁化的自然尺度

**条件定理，研究推导待复核。** 三维最近邻铁磁 XY 在磁化率端点 $\beta_\chi$，取零场自由态，假设[非零全格距磁极限 W](../normalization.md)。齐次正场 $h$ 的全格磁化记作 $m=M(h)$，二荷磁化记作 $U(h)$。取
$$
     a_r^2=\langle z_0\bar z_{re_1}\rangle_0,\qquad
     b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle_0,\qquad
     d_r=b_r/a_r^2,\qquad h_r=(r^3a_r)^{-1}.
$$
有
$$
       \boxed{\quad M(h_r)\asymp a_r,\qquad
                   U(h_r)\asymp b_r .\quad}                       \tag{1}
$$
等价的磁化尺度为
$$
     \boxed{\quad
      s(m)=\max\{r:m\le\epsilon_0a_r\},\qquad
                hm\,s(m)^3\asymp1\qquad(h\downarrow0) .
        \quad}                                                     \tag{2}
$$
此处 $\epsilon_0>0$ 为充分小的固定数。下文把[横向二荷行和](../pulse/bound.md)和[两类接合之差](response.md)合用。两项只在 $q=hm\,s(m)^3\to0$ 的假设下需要。没有假设 $\partial_{\log h}\log M$ 在小场上一致有正下界，也未使用柱曲率、正场环检验或共形。

## 选一段稍弱的场

由[一荷、二荷定标](../arm/calibrate.md#结论)，
$$
       m\asymp a_{s(m)},\qquad
       U(h)\asymp b_{s(m)}\asymp m^2 d_{s(m)} .
$$
这里 $a_r,b_r,d_r$ 的正规变化指数分别为 $-\Delta,-D_2,-(D_2-2\Delta)$，其中[严格维数](../endpoint/coincidence.md)给 $1<2\Delta<D_2<3/2$。故若 $0<h'\le h$，$m'=M(h')$，对任意固定 $p>1/\Delta$，
$$
 \begin{aligned}
       1\le s(m')/s(m)&\le C_p(m/m')^p,\\
       U(h')/U(h)&\le C (m'/m)^2 .
 \end{aligned}                                                     \tag{3}
$$
第一行用磁化单调及 $a_{s(m')}/a_{s(m)}\lesssim_p(s(m)/s(m'))^{1/p}$。第二行用 $d$ 的严格负指数，常数对两场的比例一致。

取[已有的齐次小场幂](../../large-charge/pinnedcharge.md#两个直接推论与限制) $M(h)\le C h^\zeta$，$\zeta>0$。固定上式的 $p$，选
$$
                0<\alpha<\min\{\zeta,1/(3p-1)\}.
$$
再选 $0<\delta<1$ 足够小使 (3) 的 $C\delta^{2\alpha}\le1/2$。

若 (2) 的下界不成立，取 $h_0\downarrow0$ 使 $q(h_0)\to0$。对每个 $h_0$，取沿 $h=h_0\delta^j$ 的首个 $j\ge0$ 满足
$$
                 M(\delta h)\le\delta^\alpha M(h).
$$
若没有这样的 $j$，则 $M(h_0\delta^j)\ge\delta^{\alpha j}M(h_0)$，与 $\zeta>\alpha$ 矛盾。这正是[按磁化选择区段](../antibubble/scale.md#可选场强)的办法。由首个位置的选择和 (3)，
$$
 \begin{aligned}
    M(h)&\ge (h/h_0)^\alpha M(h_0),\\
    q(h)&\le C_p q(h_0)(h/h_0)^{1-\alpha(3p-1)}\longrightarrow0,
                & U(\delta h)&\le U(h)/2 .
 \end{aligned}                                                     \tag{4}
$$

## 二荷必须同时有增量且无增量

在 $[\delta h,h]$ 上有 $\delta M(h)\le M(v)\le M(h)$，用[正场的单点谱表示](../../lee/response.md#单点谱表示)。因而由 (3) 整段都有 $q(v)\le C_\delta q(h)$。对每条 $v\in[\delta h,h]$ 的选取列，重定半径为 $s(M(v))$，均满足[横向二荷行和界 (1)](../pulse/bound.md)的条件。因此 $\Theta_v$ 沿所选列有界。由[二荷斜率 (1)](response.md)有
$$
                 v\,\partial_v\log U(v)\longrightarrow0 .
$$
这与 (4) 矛盾。事实上只须在每段对 $\log U$ 作一次中值定理，便有一处该读数至少为 $\log2/\log(1/\delta)>0$。因此 (2) 的下界成立。

## 固定半径的单位

在全格零场自由态取 $F=\sum_{i\in Q_r}\cos\theta_i$。由[磁窗单位](../normalization.md)，$EF^2\asymp r^6 a_r^2$。用反号对称和 Ginibre，
$$
      0<c\le\log(1+h_r^2 E F^2/2)
           \le\log E e^{h_r F}\le h_r|Q_r| M(h_r).
$$
末步沿场强积分，支持于 $Q_r$ 的场逐点补成齐次场只增磁化。因此 $M(h_r)\gtrsim a_r$。在 $s=s(m)$，$m\le\epsilon_0a_s$。取 $\epsilon_0$ 小于这个下界常数，就有 $h<h_s$，从而 $q(h)\le C$，证完 (2)。

令 $h=h_r$。由 (2) 有 $h_{s(m)}\asymp h_r$，而 $h_r$ 的正规变化指数为 $-(3-\Delta)<0$。于是 $s(m)\asymp r$，代入双向定标即得 (1)。同理若先有 (1)，将任意小 $h$ 夹在两个相邻的 $h_r$ 值间，便有 $m\asymp a_r$ 及 $s(m)\asymp r$，恢复 (2)。特别地两个齐次场的对数指数分别为 $\Delta/(3-\Delta)$ 和 $D_2/(3-\Delta)$。这里没有宣称相对于纯幂的常数振幅存在。
