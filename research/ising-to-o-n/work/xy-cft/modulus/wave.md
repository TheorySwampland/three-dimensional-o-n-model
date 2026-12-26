# 两个固定余弦时刻的单轨判据

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。沿用[磁点热轨道](orbit.md)的 $H=\mathsf M^2/4,\ Q=R^2,\ K=H+Q,\ d=\Delta-1/2,\ L,\ V$ 及真空磁点标签 $\gamma$。本页将[高次曲率](power.md)的测试换为两次固定的有界余弦作用，并且只要求一枚磁点给出的热轨道。没有假设 $B$ 算子实现、弱交换子界、零半径投影消失或压强条件。

## 结论

设 $a,b>0$ 且 $a/b$ 无理。固定下列有界算子之一，
$$
   D=2-\cos(a\sqrt H)-\cos(b\sqrt H),\qquad
   D=1-\frac{\sin(\sqrt H)}{\sqrt H}.
$$
第二种在零处取连续值，也可写作 $\int_0^1(1-\cos(t\sqrt H))dt$。对 $0<\theta<1/2$，取 $T$ 充分大，令
$$
       r=\theta T,\qquad s=\tanh r,\qquad
       f(t)=e^{sQ}e^{-tK}\gamma,\quad T\le t\le2T .
$$
所有测试只读
$$
            X(t)=\langle f(t),D f(t)\rangle,\qquad
       q(t)=\frac{H(D f(t),f(t))+\Re\{-iL(D f(t),f(t))\}}{X(t)} .
                                                                    \tag{1}
$$
$H(\cdot,\cdot)$ 为能量形式，因此第一项是非负实数。若
$$
  \boxed{\qquad
    \liminf_{\theta\downarrow0}\frac1\theta\,
       \limsup_{T\to\infty}\frac1T
           \int_T^{2T}(d-q(t))_+\,dt=0 ,
          \qquad}                                                 \tag{2}
$$
则全阶磁共形。只需在任一列 $\theta\downarrow0$ 上的长时间负差平均为 $o(\theta)$。保留 (1) 的热能正项很重要。

同一判据也可用 $D=(H/(1+H))^m$，$m$ 为任一固定正整数。后一种的全空间充分条件见[高次的单侧比较](power.md)，本页不需要该比较。还没有从实际 XY 推出 (2)。

## 任一低谱中都有一份有限半径见证

记 $\beta$ 为 $\gamma$ 所见 $K$ 谱的下端。若 $\beta\ge d$，已经由[正振子检验](../copy/oscillator.md#结论)得共形。以下设 $\beta<d$。任取 $\beta<\lambda<d$，置
$$
               \eta=\mathbf1_{[0,\lambda]}(K)\gamma,\qquad
               F=e^Q\eta .
$$
$F$ 只作局部向量解释。由[不使用曲率的指数上盖 (4)](orbit.md#不需要曲率的指数上盖)，对 $B\ge2$ 取 $s=1-B^{-2}$，可得
$$
             \|\mathbf1_{\{R\le B\}}F\|
                            \le C_\lambda B^\lambda\|\eta\| .        \tag{3}
$$
断言必有一枚有界半径支撑的 $\psi$ 满足
$$
                  \langle D\psi,F\rangle\ne0 .                     \tag{4}
$$
对两种余弦测试，$D$ 只有固定有限传播，故配对有定义。对 $D=(H/(1+H))^m$，(4) 中将 $D\psi$ 换成 $H^m\psi$，要求 $\psi\in\operatorname{Dom}H^m$。

先证余弦情形。否则对任意有界半径 $\psi$，
$$
              A(t)=\langle\cos(t\sqrt H)\psi,F\rangle
$$
是增长至多 $C_\psi(1+|t|)^\lambda$ 的连续函数。这里用余弦相对 $R$ 的速度至多 $1/2$。以 $\cos(t\sqrt H)\psi$ 作 (4) 的测试，在第一种情形即得
$$
    2A(t)-\tfrac12(A(t+a)+A(t-a))
                -\tfrac12(A(t+b)+A(t-b))=0.
$$
在第二种情形得到同一单位区间上的连续平均等式。用紧支半径截断可在每个有界 $t$ 区间验证积分与余弦乘法公式。作温和分布 Fourier 变换，$\widehat A$ 只支在 $2-\cos(a x)-\cos(bx)$ 或 $1-\sin(x)/x$ 的零点，所以只支在零。故 $A$ 为多项式，由 $\lambda<1$ 必为常数。对 $\operatorname{Dom}H$ 中的有界半径测试取二阶导数得 $\langle H\psi,F\rangle=0$。高次幂版本同样由[局部高次方程](power.md#从高次局部方程降到零能)给 $A^{(2m)}=0$ 及同样结论。

由有限传播的余弦平滑，任意有界半径支撑的形式测试可在共同有界半径内逼近。$F$ 局部属于 $\operatorname{Dom}\sqrt H$，故 $H(\psi,F)=0$ 对全部这些测试成立。取 $g=e^{-(1-s)Q}$，由[半径切开式](../copy/harmonic.md#半径截断的基本式)和 (3)，
$$
         H[e^{sQ}\eta]=\tfrac14\|g'(R)F\|^2
                         \le C_\lambda(1-s)^{1-\lambda}\|\eta\|^2 .
$$
截去高斯的远端再取极限的依据同[高次方程的末段](power.md#从高次局部方程降到零能)。而 $\langle\gamma,e^{sQ}\eta\rangle=\langle\gamma,\eta\rangle$，由 $e^{-sQ}\gamma=\gamma$ 得到。将[磁迹插值 (7)](orbit.md#用磁迹看预解向量)用于它，并使用 $\|e^{sQ}\eta\|\lesssim(1-s)^{-\lambda/2}\|\eta\|$，
$$
             \|\eta\|^2=|\langle\gamma,\eta\rangle|
                \le C_\lambda(1-s)^{(d-\lambda)/2}\|\eta\|\to0 .
$$
这与 $\beta<\lambda$ 矛盾，证明 (4)。此处只用单个低谱向量的零能方程。

## 一条 Laplace 变换不能过快衰减

固定 (4) 的见证，记 $w=D\psi$ 或 $H^m\psi$。两者都有有界半径支撑，并有
$$
               |\langle w,f\rangle|\le C_\psi\sqrt{\langle f,D f\rangle}.
                                                                    \tag{5}
$$
余弦的情形用 $D^{1/2}$ 即可，高次幂用 $w=D(1+H)^m\psi$。设
$$
             Y(t)=\langle e^Q w,e^{-tK}\gamma\rangle .
$$
对任意 $\lambda'>\lambda$，必有趋于无穷的时刻 $t$ 使 $|Y(t)|\ge e^{-\lambda't}$。否则在 $t=n+1$ 的读数也有相同指数上界。它们是 $e^{-K}$ 在 $e^Qw$ 与 $e^{-K}\gamma$ 中的有限复谱测度的 $n$ 阶矩。其 Cauchy 变换的无穷远级数延至 $|z|>e^{-\lambda'}$，并在这一区域的上下半平面均与原变换相同。故原测度在 $(e^{-\lambda'},1]$ 上为零，取上下边差的 Poisson 平滑即可。这与 $\langle e^Q w,\mathbf1_{[0,\lambda]}(K)\gamma\rangle\ne0$ 矛盾。这里先对有限复测度使用结论，再在有界 $K$ 区间消去非零的 $e^{-K}$ 权。

令上述时刻为 $2T$。由 $w$ 支撑有界，$\|e^Q w-e^{sQ}w\|\le C_w e^{-2r}$。又 $\|e^{-2TK}\gamma\|\le C_\beta e^{-2\beta T}$。固定 $\theta$ 后取 $\beta<\lambda<\lambda'<\min(d,\beta+\theta)$，便有
$$
                     X(2T)\ge c_\psi e^{-4\lambda'T}               \tag{6}
$$
沿上述序列成立，由 (5) 即得。相对[直接的磁迹插值](orbit.md)，这里不损失随 $m$ 增长的指数，只须保留一列时刻。

## 轨道的积分比较

每个 $D$ 与 $R$ 的一次及二次交换子均有界，由[传播宽度的界](power.md#半径传播与低次幂)即可。故 $D$ 保持 $V$，在 $\operatorname{Dom}Q$ 上有
$$
                       \Re\langle D f,Q f\rangle\ge-C_D\|f\|^2.
$$
$D$ 在 $H>0$ 无核。$f(t)$ 的磁迹是严格正的 $\langle\gamma,e^{-t K}\gamma\rangle$，而 $\gamma$ 消去 $\ker H$，故 $X(t)>0$。

按[热轨道上界与配对 (5)–(6)](orbit.md#不需要曲率的指数上盖)，$\|f(t)\|^2\le C_\beta e^{-2\beta(t-r)}$。用 $D f(t)$ 作该处配对的第一槽，由 $H(D f,f)\ge0$ 得
$$
        -\tfrac12 X'(t)
          \ge s q(t) X(t)-C_D(1-s^2)e^{-2\beta(t-r)} .
$$
记 $A_T=\int_T^{2T}(d-q(t))_+\,dt$，$Z(t)=e^{2\beta(t-r)}X(t)$。当 $sd>\beta$ 时，积分一次得
$$
              Z(2T)\le C_D e^{2s A_T}
                    \left(e^{-2(sd-\beta)T}
                          +\frac{e^{-2r}}{sd-\beta}\right) .
$$
用到 $Z(T)$ 一致有界及 $1-s^2\le4e^{-2r}$。代入 (6)，对所选列取上极限并令 $\lambda',\lambda\downarrow\beta$，得到
$$
         \limsup_{T\to\infty}\frac{A_T}{T}
                \ge \min(d-\beta,\theta)-\beta\theta .
$$
左侧上极限在全部 $T$ 上取，允许各 $\lambda,\lambda'$ 的见证列不同。再除以 $\theta$ 并令 $\theta\downarrow0$，下极限至少为 $1-\beta>0$，与 (2) 矛盾。于是 $\beta\ge d$，由[磁点正振子检验](../copy/oscillator.md#结论)得证。

本页的余弦时刻可以预先固定。$D$ 有界只指该乘子本身，(1) 中的 $L$ 和 $H$ 仍按形式读取。
