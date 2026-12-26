# 物理伸缩和抛物线速度在一枚磁腿上的差

**条件定理，研究推导待复核。** 取三维零场自由 XY、$\beta_\chi$、W 及[物理能量图界](energy.md)所用的有限相对界 $K$。在重数空间用
$$
  R=\widehat R,\qquad S_t=e^{-itP},\qquad
  Z_t=e^{-itA},\qquad \ell=\Delta-\tfrac12,\qquad \nu=1-\ell .
$$
$S_t$ 是[几何伸缩](../atlas/causal.md#三种半径)，$Z_t$ 是[保楔的极限群](../modulus/criterion.md#同一个楔自同构群)。因此 $P=-i\partial_x,\ x=\log R$ 在正半径上，$A=b=B/2$ 在正半径上，$A=-P$ 在零半径上。$Z_t$ 与物理质量 $\mathsf M$ 未知对易，已有
$$
               \|\mathsf M Z_t\xi\|^2
                     \le e^{K|t|}\|\mathsf M\xi\|^2 .                \tag{1}
$$
这是将 $P_u$ 的界用在 $p$ 的一个正紧段并令 $k$ 支撑缩到零得到的，因为 $P_u=(k^2+\mathsf M^2)/(4p)$。

## 质量变量的两个乘子

以 $I:L^2(m^{2\ell-1}dm)\to\mathcal K$ 为[第一分量一次嵌入](../atlas/causal.md#三种半径)，$R_1$ 为相应的一次半径。取质量窗 $f,g\in C_c^\infty(0,\infty)$，记
$$
     (Tf)(r)=e^{\ell r} f(e^r),\qquad
         \mathcal E(f,g)=\langle R_1 f,R_1 g\rangle-
                                    \langle RI f,RI g\rangle .
$$
在实轴令
$$
        D(s)=(s^2+\nu^2)b_o(s),\qquad
             b_o(s)=1-\|u(s+i)\|^2 .
$$
这里 $u$ 是外楔交的[解析嵌入](../atlas/causal.md#有方向的嵌入)，$b_o$ 为偶函数。则有
$$
     \mathcal E(f,g)
       = \int_{\mathbb R} D(s)
        \overline{\widehat{e^{-r}Tf}(s)}\,\widehat{e^{-r}Tg}(s)\,ds .   \tag{2}
$$
确实由[质量差 (6)–(7)](../atlas/causal.md#质量差与零半径)，该式用 $b_o(s)$ 乘 $T(\partial_m f), T(\partial_m g)$ 的 Fourier 变换，因为 $\widehat{T(\partial_m f)}=(is+\nu)\widehat{e^{-r}Tf}$，得到 (2)。

定义实二次型
$$
    \mathcal V[f]=\mathcal E(m^2 f,m^2 f)
                              -\Re\mathcal E(m^4 f,f).
$$
它只涉及一次的质量窗。下证 $If\in\operatorname{Dom}A$，且存在实偶乘子 $\rho$ 使
$$
 \boxed{\begin{aligned}
 \mathcal V[f]&=\int_{\mathbb R}\rho(s)
                         |\widehat{e^r Tf}(s)|^2 ds,\qquad
                                      \|\rho\|_\infty\le2K,\\
      \check\rho(x)&=(1-\cosh(2x))\,\check D(x),\\
   TI^*AI f&=a(-i\partial_r)Tf,\qquad
           a(z)=\frac i4\big(D(z-i)-D(z+i)\big) .
 \end{aligned}}                                                    \tag{3}
$$
帽子为酉 Fourier 变换，$\check D,\check\rho$ 表卷积核，归一取 $\check D(x)=(2\pi)^{-1}\int e^{isx}D(s)ds$ 的分布意义。$D$ 有到 $|\Im z|<2$ 的全纯延拓，$a$ 定义于 $|\Im z|<1$。这里 $AI f$ 本身不一定在一次空间中。几何上，$H=P_u$、$Q=P_{y^2}$ 的[平移曲率](curvature.md)亏损 $H-\mathcal R$ 压到一次的各个 $p,k$ 后，正是 $\mathcal V/(16p)$。此处按矩阵元读 $\mathcal R$ 的两项，即以 $Q$ 形式在 $H\xi,H\xi$ 和 $H^2\xi,\xi$ 上配对再取差。一次 $Q_1$ 给曲率 $H$，$Q_1-Q$ 只给 $p\mathcal E$，代入 $H=(m^2+k^2)/(4p)$ 后所有 $k$ 项抵消，得到所说因子。

## 在全物理域计算一次项

先说明对 $v=If$ 有
$$
     \langle v,(-P-A)v\rangle
                         =\tfrac12\Im\langle\mathsf M^2 v,R^2v\rangle .
                                                                    \tag{4}
$$
由 $I$ 交织质量和伸缩、半径同阈值的谱序以及 $R_1^2$ 的微分表达，$v$ 属于 $P,\mathsf M^2,R^n$ 的域，后者允许任意正整数 $n$。同一结论适用于 $\mathsf M^2 v$。此外 $R v\in\operatorname{Dom}\mathsf M$。取实光滑有界支撑截断 $F(R)$ 逼近 $R$，保持斜率有界、$|F(r)|\le c r$。由[相位的二次项](../modular/pencil.md#局部相位的精确系数)，
$$
     \|\mathsf M F(R)v\|^2
     \le \Re\langle\mathsf M^2v,F(R)^2 v\rangle
                             +\operatorname{Lip}(F)^2\|v\|^2 .
$$
右边一致有界，闭性即得。

用 $v_+$ 表正半径部分，则 $v_+$ 属于[闭算子笔](../modular/pencil.md#闭包和紧支撑)的形式域。确实先把 $Rv$ 在近零与远处截去。用上式且 $F(r)=r\chi(r)$，$\chi$ 是截去近零及远处的光滑截断，$r\chi'(r)$ 一致有界。得 $\chi(R)v$ 在该形式的图范数有界，其 Hilbert 极限正是 $v_+$。又 $P v_+$ 有限，由 $C[w]\le2A_s[w]+2s^2\|w\|^2$ 在 Fourier 端积分，得到 $v_+\in L^2(dx;\mathcal D)$。按[算子上界](operator.md#两个结论)有 $v\in\operatorname{Dom}A$，包括零半径上的 $A=-P$。

对实光滑 $F$ 紧支于正半轴，直接用 $P^2+2P b+C$ 的形式计算得
$$
    2\Im\langle\mathsf M^2v,F(R)v\rangle
               =-2\Re\langle (P+b)v_+,R^{-1}F'(R)v_+\rangle .
$$
两槽可先在 $F$ 支撑附近留白，按[正半径的同一计算](../copy/shape.md#在单份上和物理伸缩比较)，在 $H^1_x\cap L^2_x(\mathcal D)$ 用光滑紧支张量逼近。具体地，$[P,F(R)]=-iR F'(R)$，两侧的 $R^{-1}$ 除去一个 $R$，作用在左槽上的额外纯虚零阶项在实部消失。令 $F(r)=r^2\chi(r)$，再去掉两端截断。左侧按 $R^2v$ 有限，右侧按 $r^{-1}F'$ 一致有界且逐点趋二，得 (4)。在零半径上左式的 $-P-A=0$ 已准确消去。这里不需假定零半径约化质量。

在一次空间，$R_1^2=-\partial_m^2-(2\ell-1)m^{-1}\partial_m$，故
$$
       \tfrac i4 [R_1^2,m^2]=-i(m\partial_m+\ell)
                                     =I^*(-P)I .
$$
用此式减去 (4) 的极化即得
$$
     \langle I f,A I g\rangle
       =\tfrac i4\big\{\mathcal E(f,m^2 g)-\mathcal E(m^2 f,g)\big\}.   \tag{5}
$$

## 取得第二个带宽

由极化，$\mathcal V[f]=4\Im\langle \mathsf M^2 v,A v\rangle$，直接用 (5) 核算即可。为取上界不需对能量直接求导。写 $w_t=(Z_t-1)v$，按 (1) 有
$$
     2\Re\langle\mathsf M^2v,w_t\rangle
         +\|\mathsf M w_t\|^2
          \le(e^{K|t|}-1)\|\mathsf M v\|^2 .
$$
舍去平方并取两个方向得 $|\mathcal V[f]|\le2K\|\mathsf M v\|^2$。

取 $P_L=\mathbf1_{[L,2L)}(\mathsf M)$，设 $v$ 支在 $\mathsf M\le L_0$，$L\ge2L_0$。由 (1) 及其逆向形式比较，$|t|\le1$ 时，
$$
    |m(\eta,Z_t\zeta)-m(Z_{-t}\eta,\zeta)|
       \le C |t|\|\mathsf M\eta\|\,\|\mathsf M\zeta\| ,
       \qquad m(\eta,\zeta)=\langle\mathsf M\eta,\mathsf M\zeta\rangle .
$$
这是先对 $Z_t^*m Z_t-m$ 作极化，再把第一槽取为 $Z_{-t}\eta$。因此 $X=P_L Z_t\mathbf1_{[0,L_0]}(\mathsf M)$ 的两侧质量平方差 $\mathsf M^2 X-X\mathsf M^2$ 的范数至多 $C |t| L L_0$。如[远带积分](operator.md#相隔的两条谱带)，用两段之间的谱隙得到
$$
                 \|X\|\le C|t|L_0/L .                              \tag{6}
$$
此式可供[磁点的一阶导数](response.md)使用。不把它对全部二进段的质量平方加权和当成有界量。

由上述 $\mathcal V$ 形式界，以及 (2) 在 $\log m$ 下的齐次性，$\mathcal V$ 在 $e^rTf$ 坐标中为有界的平移不变 Hermitian 形式，故有 (3) 第一行。直接在 (2) 中把两端换成此坐标，交叉项在两个变量上乘 $e^{\pm2(r-r')}$，取实部后给 $\cosh(2(r-r'))$，得到 (3) 第二行，初时只作紧支分布。将等式在零以外除回去，$\check D$ 在远端是温和分布 $\check\rho$ 乘一个连同各阶导数按 $e^{-2|x|}$ 衰减的函数。故 $D$ 全纯到所述带内，各严格内带多项式增长。由 (5)，$a$ 的卷积核为 $-\frac i2\sinh(x)\check D(x)$，得 (3) 末行。
