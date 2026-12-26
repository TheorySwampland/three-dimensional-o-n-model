# 任意窄的对数质量窗

**条件定理，研究推导待复核。** 取三维自由 XY、$\beta_\chi$ 和 [W](../normalization.md)。沿用[固定热轨道](ray.md)的 $H,Q,K,R,I,R_1,\gamma,\gamma_1,d,\beta$，特别
$$
   f(t)=e^{(\tanh(t-1))Q}e^{-tK}\gamma,\qquad
   u(t)=I^* f(t)\in L^2(m^{2d-1}dm),\qquad
   \Gamma(t)=\langle\gamma,e^{-tK}\gamma\rangle
                     =\langle\gamma_1,u(t)\rangle,\qquad t\ge1 .
$$
本页只需[该文的短时恒等式和局部上盖](ray.md#跟随双曲正切)，不需要余弦判据。

## 一只窗的充分条件

若 $\beta<d$，对任意固定 $\epsilon>0$ 有
$$
 \boxed{\qquad
   \limsup_{t\to\infty}\frac{-1}{2t}\log
       \int_{e^{-\epsilon t}}^{e^{\epsilon t}}
               |u(t,m)|^2 m^{2d-1}\,dm\ \le\ \beta .
 \qquad}                                                           \tag{1}
$$
所以只需在任意这样一只窗中，沿一列时刻将积分上盖为 $e^{-2dt+o(t)}$，便有全阶磁共形。质量窗也可左右不对称，两侧系数均须为固定正数。

更精确地，取一个实偶 Schwartz 函数 $g$，$g(0)=1$，记 $g_M(m)=g(m/M)$。任取固定 $0<\sigma_-<1,\ \sigma_+>0$，置 $M_-=e^{-\sigma_- t},\, M_+=e^{\sigma_+ t}$。若 $\beta<d$，则
$$
 \begin{aligned}
 \limsup_{t\to\infty}\frac1t
      \log\frac{|\langle g_{M_-},u(t)\rangle|}{\Gamma(t)}
                    &\le -(d-\beta)\sigma_- ,\\
 \limsup_{t\to\infty}\frac1t
      \log\frac{|\Gamma(t)-\langle g_{M_+},u(t)\rangle|}{\Gamma(t)}
                    &\le -(1-d)\sigma_+ .
 \end{aligned}                                                      \tag{2}
$$
例如只需考察 $g(m)=e^{-m^2/4}$ 的低质量读数。若
$$
   \limsup_{t\to\infty}\frac1t
       \log\frac{|\langle e^{-e^{2\sigma_- t}H}\gamma,f(t)\rangle|}
                     {\Gamma(t)}\ge0 ,
$$
已有全阶磁共形。这里容许比例按任意次幂趋零。尚未在 XY 中证明这个下界，或 (1) 所需的相反衰减。

## 低于质量窗

由[固定轨道 (4)、(6)–(7)](ray.md#局部能量和一次截断)，有
$$
     \|u(t)\|\le C,\qquad
     \Gamma(t)=e^{-\beta t+o(t)},\qquad
     \|\chi(R_1/B)u(t)\|_{E_1}\le C_{\chi,\rho} e^{-\beta t}B^\beta
                            \quad(2\le B\le e^{\rho t}),             \tag{3}
$$
其中 $E_1=\operatorname{Dom}\sqrt{H_1}$，$\chi$ 为固定光滑偶紧支函数，任意固定 $\rho<1$。最后一式将该处的 $\rho=1/2$ 放开，只因[指数权积分](orbit.md#不需要曲率的指数上盖)中 $t/(t-\log B)\le1/(1-\rho)$，固定 $\rho$ 时仍有界。中间等式的上界由 $\Gamma(1)<\infty$ 和谱支撑下端 $\beta$ 直接得到。

一次半径的所有固定整次矩满足
$$
               \|R_1^j g_M\|=C_{j,g} M^{d-j},\qquad j\ge0 .         \tag{4}
$$
在 $M=1$ 时，由[一次微分式](../coboundary/parabola.md#一次生成元)，$R_1^2$ 保持偶 Schwartz 类。在零附近 $m^{-1}\partial_m$ 仍给光滑偶函数，远端可先用光滑截断，连同微分式按图收敛。故所有次矩有限，一次质量伸缩给 (4)。

任选 $\sigma_-<\rho<1$，$B=e^{\rho t}$。将 $\langle g_{M_-},u(t)\rangle$ 按 $R_1\le B$ 与补集切开，前项由 (3)、(4) 上盖为
$$
                     C_\rho e^{(-d\sigma_- -\beta+\beta\rho)t}.
$$
后项对任意固定正整数 $j$ 由 (3)、(4) 上盖为
$$
                     C_j e^{(-d\sigma_- -j(\rho-\sigma_-))t}.
$$
在第二项取足够大的 $j$，除以 $\Gamma(t)$，最后让 $\rho$ 降到 $\sigma_-$，得 (2) 第一式。此处不对有号的质量函数作正性假设。

## 高于质量窗

因为 $|1-g(x)|\le C\min(1,x^2)$，
$$
            \|\gamma_1-g_M\|_{E_1^*}\le C M^{d-1}\qquad(M\ge1).
$$
确实对权 $m^{2d-1}/(1+m^2/4)$ 在 $M$ 两侧直接积分即可。取一份在 $R_1\le1$ 为一的固定光滑紧支截断。将 $\gamma_1-g_{M_+}$ 配对在截断内，用 (3) 得 $C e^{-\beta t}M_+^{d-1}$ 的上盖。在截断外，[磁迹只支在半径零](ray.md#局部能量和一次截断)，余下的 $g_{M_+}$ 按 (3)、(4) 只付 $C_j M_+^{d-j}$。取足够大的 $j$，再除以 $\Gamma(t)$ 即得 (2) 第二式。

## 只留中间的磁分量

取 $g$ 支在 $[-2,2]$，在 $[-1,1]$ 为一。于是 $g_{M_+}-g_{M_-}$ 支在 $[M_-,2M_+]$ 的正质量段，且范数不超过 $C M_+^d$。当 $\beta<d$ 时，(2) 给
$$
    \langle g_{M_+}-g_{M_-},u(t)\rangle
                  =\Gamma(t)(1+O(e^{-ct}))
$$
对任意 $0<c<\min((d-\beta)\sigma_-,(1-d)\sigma_+)$ 成立。固定 $0<\sigma_-<\min(1,\epsilon)$ 及 $0<\sigma_+<\epsilon$，该支撑在充分大时落在 (1) 的质量窗内。Cauchy 给 (1) 左侧至多为 $\beta+d\sigma_+$，让 $\sigma_+\downarrow0$ 得证。故所列充分条件均能排除 $\beta<d$，由[正振子磁迹检验](../copy/oscillator.md#结论)得全阶共形。
