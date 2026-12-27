# 带一次单点倾斜的对数坐标输运

研究推导，待复核。令 $\lambda$ 为 $(0,1)^S$ 上满足格条件的概率，$n=|S|<\infty$。每个坐标给定其余坐标的密度与 $\operatorname{Beta}(\alpha,\alpha')$ 一致可比，$\alpha,\alpha'>0$ 固定。写
$$
     u_i(a)=\log\frac{a_i}{1-a_i},\qquad
     d_+(a,b)=\sum_{i\in S}(u_i(a)-u_i(b))_+,\qquad
     d\lambda_s\propto\exp(s\sum_{i\in S}a_i)\,d\lambda .
$$
用 $W_+(\mu,\nu)$ 表示这两份表以 $d_+$ 为代价的最小期望。次序有别。

对任意概率 $\nu$ 使 $D=D(\nu\Vert\lambda)<\infty$，任意 $0<t\le1,\ L\ge1$，有
$$
 \boxed{\qquad
 W_+(\nu,\lambda_t)+W_+(\lambda_{-t},\nu)
                 \le C L D/t + C n e^{-cL}.
 \qquad}                                                            \tag{1}
$$
尤其给定熵为 $D$ 的事件条件律，所付代价在 $t$ 固定时只有 $O(D\log(e+n/D))$。允许同时指定两个不同的条件事件，通过两端的倾斜去连接。常数只读条件密度比较和两个先验指数。

## 从零阶矩起步

先固定 $f$ 满足 $f(a)-f(b)\le d_+(a,b)$。它递增且对 $u$ 的每一坐标都是一阶 Lipschitz 常数至多一的函数。对 $0<|z|\le z_0$ 写 $F=\operatorname{sgn}(z)e^{zf}$，$z_0$ 取小于 $\min(\alpha,\alpha')/4$。在 $|s|\le1$ 下，$\lambda_s$ 仍有格条件，且其本身及另乘 $e^{zf}$ 后归一的律都满足
$$
             \Pr(|u_i|>R\mid a_{S\setminus i})\le C e^{-cR}
                       \qquad(R\ge1).
$$
确实单点倾斜比在 $a_i=1/2$ 的值归一后介于 $e^{\pm z_0|u_i|}$ 之间。故下列微分与协方差均可积。由 $\sum_i u_i-f$ 递增，有
$$
 \begin{aligned}
  0\le \operatorname{Cov}_s(F,f)
     &\le\sum_i\operatorname{Cov}_s(F,u_i)\\
     &\le C L\sum_i\operatorname{Cov}_s(F,a_i)
                  + Cn e^{-cL}\lambda_s(e^{zf}).                     \tag{2}
 \end{aligned}
$$
为得第二行，把 $u_i$ 截到 $[-L,L]$，余项直接用两种尾估计。给定 $a_i$ 后 $F$ 的条件均值递增，故截断部分只需对 $a_i$ 的阈值事件核对。阈值两侧的截断均值之差至多 $2L$，坐标均值之差有统一正下界，由一维边缘密度与固定先验可比即得。这里没有用对数坐标的最大斜率。

置 $K(s,z)=\log\lambda_s(e^{zf})$。对 $z>0$，(2) 给
$$
         \partial_z K(s,z)
          \le\lambda_s f+C L\partial_s K(s,z)+C n e^{-cL}.
$$
令 $\eta=t/(CL)$，可将 $C$ 放大使 $\eta\le z_0$。从 $(t,0)$ 沿 $s=t-C Lz$ 积到 $(0,\eta)$，用 $\lambda_s f\le\lambda_t f$，得到
$$
      \eta^{-1}\log\lambda(e^{\eta f})
                   \le\lambda_t f+ C n e^{-cL}.
$$
对 $1-a$ 及 $-f$ 作同样的事，得到 $-\eta^{-1}\log\lambda(e^{-\eta f})\ge\lambda_{-t}f-C n e^{-cL}$。两边用相对熵变分就控制了 $\nu f$。

## 返回耦合

三份表在 $u$ 坐标都有有限一阶矩，对 $\nu$ 由熵变分和小指数矩可见。因
$$
          2d_+(a,b)=\|u(a)-u(b)\|_1+\sum_i(u_i(a)-u_i(b)),
$$
普通一次输运对偶立即给 $W_+(\mu,\mu')=\sup_f(\mu f-\mu'f)$，其中 $f$ 正取上面的类。两个最优计划都存在，且可在共同边缘上粘合。故上一步证明了 (1)。此式没有声称 $\nu$ 相对原表有逐点的随机序，也未要求其密度递增。
