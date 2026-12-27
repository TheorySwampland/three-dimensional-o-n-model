# 反向斜率例的反向实角及全部 Fourier 标号

**研究推导，待复核。** 取[一枚球面端和一个窗](example.md)的正联合律。这里把 $C_a$ 取为充分大的常数，再令 $b>0$ 足够小。说明即使在真实非负幅度的全范围使用两个辅助角，仍有一部分比较无法排除该例的极限。下文只考察 $F$ 的一批同向场、$Y$ 的一批同向场，两批的相对方向任意。

## 两端相对角

令 $e(\theta)=(\cos\theta,\sin\theta,0,\ldots)$，$s,t\ge0$。定义
$$
  K(\theta)=\left\langle e^{s Y_1+t e(\theta)\cdot F}\right\rangle,
       \qquad D(\theta)=\log\frac{K(0)}{K(\theta)},\qquad
                         V=D''(0).
$$
若 $c_n$ 为 $K$ 的 Fourier 系数，则
$$
 \boxed{\begin{aligned}
   & c_n=c_{-n}\ge0,\qquad c_1^4\le c_0^3 c_2,\\
   &(1-\cos\theta)V\le D(\theta)\le\theta^2 V/2,\qquad
     D''(\theta)\le D(\theta)/(1-\cos\theta)\quad(0<\theta\le\pi),\\
   & h^2 V/2\le \log(K(\mathrm i h)/K(0))\le(\cosh h-1)V
                                                  \quad(h\in\mathbb R).
 \end{aligned}}                                                       \tag{1}
$$
即[两枚辅助角的前三项](../returnpath/phase.md#两个辅助角)、[实角二阶界](spike.md#实角二阶导数)和[场腿相位 (1)](../../../../phase-diagram/work/rootwave/phasefield.md#结论)在这两组上都成立。还有给定 $Y$ 的平面长度后的全部 Fourier 标号比较，见 (3)。这里不把这些比较扩大到任意分拆 $F$ 和 $Y$ 所得的许多独立转角。

## 带一次因子的圆周权

从[联合配分 (1)](example.md#两窗联合律)先积分 $X$，给定 $\lambda=\sqrt{Y_1^2+Y_2^2}$。忽略与角无关的因子后，两端角核等于两个圆周函数的归一 Haar 卷积，
$$
  k_1(\phi)=e^{s\lambda\cos\phi},\qquad
  k_2(\phi)=e^{x\cos\phi}(1+w\cos\phi),\qquad
    x=\epsilon t\lambda,\quad w=\frac{b t\lambda}{1+a t^2/2}.
$$
可使 $w\le1/4$ 且 $w^3\le x/16$，因为 $w^3/x\le C_a^{-1}t^2/(1+a t^2/2)^3$，后一个比值有界。$x=0$ 时也有 $w=0$。

对任一个 $k=k_1,k_2$，下式在圆周上是半正定核，
$$
                     R(\phi,\psi)=k(\phi+\psi)k(\phi-\psi).          \tag{2}
$$
$k_1$ 直接展开即可。对 $k_2$ 设 $p=\cos\phi,\ q=\cos\psi$，则
$$
       R=e^{2x p q}
             (1-w^2+2w p q+w^2 p^2+w^2 q^2).
$$
$x>0$ 时按基 $\sqrt{(2x)^n/n!}\,p^n$ 展开，系数阵为
$$
      d_n=1-w^2+w n/x,\qquad
      h_{n,n+2}=h_{n+2,n}
                       = w^2\sqrt{(n+1)(n+2)}/(2x),
$$
其余非对角元为零。用 $d_n$ 归一化，$n\ge1$ 时
$h_{n,n+2}/\sqrt{d_nd_{n+2}}\le(w/2)\sqrt{(n+1)/n}<1/4$，$n=0$ 时此比的平方至多 $w^3/(4x(1-w^2))<1/16$。每行至多两个非对角元，故正半定。级数绝对收敛，得到 (2)。

对任一上述偶函数 $k$，将 (2) 的两个变量取 Fourier 系数，有
$$
  \boxed{\quad
      \left(\mathbf1_{m\equiv n\pmod2}\,
         \widehat k\big((m+n)/2\big)
           \widehat k\big((m-n)/2\big)\right)_{m,n\in\mathbb Z}
                                      \succeq0 .
       \quad}                                                       \tag{3}
$$
用有限子表检验。因 (3) 在卷积下是逐项乘法，$k_1*k_2$ 也满足 (3)，因而其核 (2) 仍半正定。取指标 $0,2$ 给 $c_1^4\le c_0^3 c_2$ 的条件版本。对 $\lambda$ 平均时，先以相应的常数 Fourier 系数作权，再用 Jensen 得第一行。这里每份系数本身非负，直接展开两个圆周权可见。

## 曲率和虚角

先用 $K_\lambda=k_1*k_2$。对核 (2) 用 Cauchy，有
$$
      \big(K_\lambda(\phi+\psi) K_\lambda(\phi-\psi)\big)^2
           \le K_\lambda(2\phi) K_\lambda(2\psi) K_\lambda(0)^2 .
$$
令 $\phi=(r+v)/2,\ \psi=(r-v)/2$，在 $v=0$ 取二阶项，可见 $D_\lambda''(r)\le V_\lambda$。这里 $D_\lambda,V_\lambda$ 按 $K_\lambda$ 定义。同一不等式对 $K_\lambda(\mathrm i\,\cdot)$ 也成立，因为 (3) 逐系数构成半正定型，将两列 $e^{n\phi},e^{n\psi}$ 代入即可。各实有界区间绝对收敛，由偶性可交换正负号。于是 $\log(K_\lambda(\mathrm i r)/K_\lambda(0))$ 的二阶导数不小于 $V_\lambda$。两次积分并按零角配分为权用 Jensen，分别给 (1) 的实角上界与虚角下界。

为得其余几项，说明 $K$ 和 $K_\lambda$ 都在 $d=\cos\theta\ge-1$ 时对数凹。二者均只需考察
$$
         J(R)=L(R)+c(R+x^2-y^2)L'(R),
        \qquad R=x^2+y^2+2xy d,\qquad c\ge0.
$$
对于 $K_\lambda$ 取 $y=s\lambda$，$L(R)=I_0(\sqrt R)$，$c=w/x$。对于 $K$ 取 $\lambda=1$ 的 $x,y,w$，$L(R)=A(R/2)$，仍取 $c=w/x$，$A$ 来自 $N$ 维均匀球面。此式由将 $1+w\cos\phi$ 的第二项视作对 $x$ 的导数得到。若 $x y=0$ 直接用常数角核。

把 $L$ 的负实根乘积先截为有限项。$J$ 的根全实，因为 $L'/L=-1/(c(R+x^2-y^2))$ 的两侧在上半平面虚部反号，$c=0$ 直接成立。且 $R\ge(x-y)^2$ 时 $J>0$。确实在此段有 $R+x^2-y^2\ge-2x\sqrt R$，截断后的 $L'/L$ 不超过未截断值，后者由球面均值至多为 $1/(2\sqrt R)$。故 $J\ge(1-w)L$，零处取极限。这样 $\log J$ 在该段凹，取极限即得所称对数凹性。$K$ 在 $d=1$ 的对数切线给 (1) 实角下界和虚角上界。再对 $K_\lambda$ 使用下界 $D_\lambda(\theta)\ge(1-\cos\theta)V_\lambda$，照[实角二阶界](spike.md#实角二阶导数)用换权后的方差和相对熵，即得 (1) 剩余一项。

因此在这两组源上，角转动、给定平面长度后的 (3) 以及联合场锥均与反向斜率极限相容。例子不满足的真实图条件仍有许多，例如它的 $F$ 在每一步就具有无界支撑。此处只划出上述输入的适用边界。
