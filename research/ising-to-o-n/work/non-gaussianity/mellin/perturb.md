# 对数尺度上的相对扰动

**研究推导，待复核。** 采用[半球常数](estimate.md)的 $t=1/5,\ \beta=0.1493$ 及角权 $W=(3/2-z)\mathbf1_{z>c_0}$，$c_0>0$ 固定充分小。把 $15/8$ 写成 $\lambda$。令 $U$ 为[参考过程](../growth/cone.md#常数项与首个时间标记)的径向势核，三维正 Yukawa 混合，允许独立死亡。记
$$
    \varepsilon(r_0)=
       \sup_{\substack{0<r\le r_0\\1/2\le a\le2}}
            |\log(U(ar)/U(r))+\lambda\log a| .
$$
假定某个 $r_0>0$ 使此量小于下述固定正门槛。这包括原点正则变化指数为 $-\lambda$ 的核。正则变化时逐个 $a$ 的比值收敛即可，有限网格和单调性给出紧区一致性。

## 结论

固定任意 $0<l<r_0$，取
$$
    L=\log(r_0/l),\qquad
    v(x)=\frac{W(\widehat x)\mathbf1_{\{l<|x|<r_0\}}}
                    {2\pi |x|^3 U(|x|)},\qquad
    K=\sqrt v\,U\sqrt v .
$$
从零出发后按 $tv$ 放标记，$\tau$ 为首次，没有时取 $\infty$，$Z_\tau$ 为标记位置。则 $\varepsilon(r_0)$ 充分小时，
$$
 \boxed{\begin{aligned}
    \Pr_0\{\tau=\infty\}
        +r_0^{-1}\mathbb E_0[|Z_\tau|\,;\ \tau<\infty]
                                 &\le C e^{-\beta L},\\
           t\|K\|&<1,\\
    -\tfrac12\log\det(I-t^4K^4)&\le 0.02325\, L\qquad(L\ge1).
 \end{aligned}}                                                    \tag{1}
$$
门槛及常数与 $L$ 无关。向内的倍率可以没有上界，无需 $U(r)/r^{-\lambda}$ 有正且有限的极限。

## 有限段反演的列界

令 $r_s=l e^s$，在 $0<s<L$ 用测度 $d\mu=ds\,W(\omega)d\nu(\omega)$。将首铃位置密度按这个测度写成 $p(s,\omega)$。如[首铃方程 (5)](cylinder.md#不截外端的首铃)，
$$
 (I+tT)p=t,\qquad
 T(s,\omega;u,\theta)=U(r_s\omega-r_u\theta)/U(r_s).
$$
以下下标 $0$ 表换回 $U_0(x)=|x|^{-\lambda}$ 的相应量，在相同的有限段上计算。设 $P_0(s,\omega;u,\theta)\,d\mu$ 是从 $r_u\theta$ 出发的首铃子概率。取 $b=\beta$，有
$$
 \begin{aligned}
       \int e^{bs}p_0\,d\mu&\le C,\\
       \int e^{bs} P_0(s,\omega;u,\theta)\,d\mu(s,\omega)
                    &\le C e^{bu},\\
       S_0(u,\theta):=1-\int P_0(s,\omega;u,\theta)\,d\mu(s,\omega)
                    &\le C e^{-b(L-u)} .
 \end{aligned}                                                     \tag{2}
$$
第一行由[无限实验](cylinder.md#不截外端的首铃)的首铃指数矩，截去外端只会保留原首铃或以 $s\le L$ 的铃代替原本 $s>L$ 的铃。

后两行先令 $u+\log 8<L$。可去掉 $r_s<8r_u$ 的标记对第二行的远处部分及第三行取上界，第二行近处部分直接付 $8^b e^{bu}$。去掉后的远处加权首铃总量为一份加势后的非负源势，源为 $t v_0 e^{bs}$，势和源均在半径 $8r_u$ 内消失。按[无源盒比较 (1)](../slow/ball.md#结论)在原点与 $r_u\theta$ 比较，常数与势、源无关。缩放时用齐次核。未响铃概率也有同一比较。具体地，用远处一枚非负紧支窗的 $U_0$ 势在原点归一，支撑远离所用固定盒并趋于无穷，使势在此盒上一致趋于一。加势后等于原势减去首次标记处原势的期望，故趋于未响铃概率。于是再次使用第一行及[齐次核的 (2)](cylinder.md#两项费用)，内端改为 $8r_u$，即得 (2)。$u+\log 8\ge L$ 时只用总质量上界即可。

## 首铃扰动

在 $L^1(e^{bs}d\mu)$ 中有
$$
          \|T-T_0\|_{1\to1}=o(1)\qquad(\varepsilon(r_0)\to0)
                                                                    \tag{3}
$$
且估计对 $L$ 一致。只须估每一列，其中 $s$ 的权为 $e^{b(s-u)}$。令 $d=s-u$。固定 $d$ 和 $a=|\omega-e^{-d}\theta|\ne0$ 时，两核之差一致趋零，因 $r_s,r_u\le r_0$，从 $r_s$ 到 $a r_s$ 只需有限次半径比。最后一步若超 $r_0$ 可从 $r_0$ 比，因距离至多 $2r_0$。为支配积分，固定 $\lambda<\sigma<2$，可令门槛充分小。

* $|d|\le2$ 时核至多 $C(1+a^{-\sigma})$，由二进迭代得出。角积分在奇点附近一致可积。
* $d<-2$ 时核至多 $C e^d$，由 $r U(r)$ 不增。
* $d>2$ 时两核与一之差各至多 $C e^{-d}$。确实 Yukawa 混合逐项微分给 $|U'(r)|\le C U(r/2)/r$。乘入 $e^{bd}$ 后仍可积。

由首铃分解有 $(I+tT_0)^{-1}=I-P_0$。在每个固定段上，用 $P_0+tT_0P_0=tT_0$ 即得右逆；倒读加势的对称预解核，亦有 $P_0+tP_0T_0=tT_0$。由 (2)，逆在上述加权范数中一致有界。故
$$
          p=p_0-t(I-P_0)(T-T_0)p,\qquad
                         \int e^{bs}p\,d\mu\le C
$$
由吸收即得。对这份等式在无权下求积分，注意 $I-P_0$ 的列和为 $S_0$。结合 (2)、(3)，
$$
     \left|\int(p-p_0)d\mu\right|
       \le Ct e^{-bL}\int e^{bu}|(T-T_0)p|(u,\theta)d\mu(u,\theta)
                         \le C e^{-bL}.
$$
配上齐次核的未响铃上界及 $e^{s-L}\le e^{b(s-L)}$，证得 (1) 首行。若只用加权范数上界而不看逆的列和，控制不了剩余质量。

## 角核的四次迹

在 $L^2(d\mu)$ 上，去掉零权部分，$K$ 的酉等价核为
$$
      Q(s,\omega;u,\theta)=
           U(r_s\omega-r_u\theta)/\sqrt{U(r_s)U(r_u)} .
$$
写 $E=Q-Q_0$。对 $L\ge1$ 有
$$
          \|E\|_{\rm op}=o(1),\qquad
                       \|E\|_{\mathfrak S_4}=o(1)L^{1/4} .          \tag{4}
$$
第一式仍由行和，$|s-u|>2$ 时有 $C e^{-|s-u|/2}$ 的上界。第二式在离开对角固定距离时用支配收敛，二次范数平方至多为 $o(1)L$，再用算子范数。对角附近按
$|s-u|+|\omega-\theta|\asymp r$
分二进档，核至多 $C r^{-\sigma}$，所以每档算子范数至多 $C r^{3-\sigma}$，二次范数平方至多 $CL r^{3-2\sigma}$。四次范数除以 $L^{1/4}$ 后至多 $C r^{(9-4\sigma)/4}$，可按档求和。固定档用趋零即证 (4)。

于是[半球估计 (1)](estimate.md)的 $D=16/5$ 与 $C_4=53/2$ 各添 $o(1)$ 即可。对 $L<1$ 单独用行和控制扰动。由[行列式的上界 (3)](cylinder.md#两项费用)，在门槛取得足够小时即得 (1) 的其余两式。
