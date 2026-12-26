# 一枚磁点的响应是光面曲率的正权平均

**条件定理，研究推导待复核。** 取三维零场自由 XY、$\beta_\chi$、W 和[有限弱交换子界](energy.md)。以 $\psi_t$ 表[原点共轭得到的标量场](scalar.md)，从第一实磁分量 $\phi$ 出发，取 $Z_t=e^{-itA}$。沿用[一次质量的乘子](radial.md) $D,a,\rho,\ell,\nu$。在磁场原单位下写
$$
       \langle\Omega,\phi(x)\psi_t(y)\Omega\rangle
                     =c(t)\langle\Omega,\phi(x)\phi(y)\Omega\rangle .
$$
这是 Wightman 分布等式。实数 $c(t)$ 存在，因为左边压到 $\phi$ 的一次标量正能谱后，与 $\phi$ 本身的真空点值之比在 Lorentz 群与正伸缩下不变。具体而言，在[标量谱](../coboundary/parabola.md#结论)的任意紧内段上，点值压缩是局部平方可积函数，Lorentz 群及伸缩在正质量锥内传递，故取同一常数。一次空间没有锥壁的谱。取类空分离的实测试给实数。这一步不要求 $Z_t$ 保持一次空间或只把原磁点乘常数。

## 结论

$c(0)=1$，且对
$$
      K_\ell(s)=\frac{\sin(\pi\ell)}
                     {2(\cosh(\pi s)+\cos(\pi\ell))},\qquad
         0<\ell=\Delta-\tfrac12<\tfrac14 ,
$$
有
$$
 \boxed{\qquad
      c'(0)=\tfrac14 D(i(1+\ell))
                   =-\tfrac14\int_{\mathbb R}K_\ell(s)\rho(s)\,ds .
       \qquad}                                                       \tag{1}
$$
$K_\ell$ 严格正，积分为 $\ell$。故 $|c'(0)|\le K\ell/2$。

特别地，若 $c'(0)\ge0$ 且压到第一分量后[曲率亏损](radial.md#质量变量的两个乘子)非负，即 $\mathcal V[f]\ge0$ 对每枚紧质量窗成立，则全部磁矩共形。这是与[全空间的反向单侧曲率检验](curvature.md)不同的一侧，不要求正振子或弱交换子常数有特定大小，也不需原格压强上界。二者尚未从 W 得出。

## 在分布向量上求导

在质量空间 $\mathcal K$ 记 $\gamma$ 为常函数 $1$ 经一次嵌入 $I$ 得到的广义向量，按[磁点标签](../copy/oscillator.md)解释为 $\operatorname{Dom}\mathsf M$ 的连续读数。取 $f$ 为正质量紧段上的光滑窗，令 $v=If$，则
$$
                    \langle Z_{-t}v,\gamma\rangle
                           =c(t)\langle v,\gamma\rangle .            \tag{2}
$$
事实上 $Z_t$ 在 $p,k$ 两因子上恒等，$\phi(0)\Omega$ 在 $p,k,m$ 写为常数。可先在 $p,k$ 上乘固定紧支光滑测试，把两因子约去。$Z_t$ 作用于广义向量由[质量图界 (1)](radial.md)合法。

在 (2) 左侧对 $t$ 求导时先截 $\mathsf M\le L$，用 $v\in\operatorname{Dom}A$ 有普通的强导数。对 $L$ 充分大，$\gamma$ 在 $[L,2L)$ 上的范数为 $C_\ell L^\ell$，而 $Z_{-t}v$ 在该段的范数由[远带估计 (6)](radial.md#取得第二个带宽)至多为 $C_f |t|/L$。相乘后除以 $|t|$ 在二进各段可和，故导数可以去截断。取 $\langle v,\gamma\rangle\ne0$ 得
$$
          c'(0)\langle v,\gamma\rangle
                                =-i\langle A v,\gamma\rangle .
$$
右端按频带绝对求和，不要求 $Av\in\operatorname{Dom}\mathsf M$。

在 $r=\log m$ 表示，$\gamma$ 对应 $e^{\ell r}$。由[一次项 (3)](radial.md#质量变量的两个乘子)，$TI^*Av$ 是 $a(-i\partial_r)Tf$，$a$ 在 $|\Im z|<1$ 全纯且在严格内带多项式增长。因 $Tf$ 光滑紧支，可以在 Fourier 逆变换中移动积分线，输出按 $e^{-\beta|r|}$ 衰减，任取 $\ell<\beta<1$。由实轴 $a$ 为实数，
$$
         \langle Av,\gamma\rangle=a(-i\ell)\langle v,\gamma\rangle.
$$
$\nu=1-\ell$，$D$ 为偶。由 $D(z)=(z^2+\nu^2)b_o(z)$ 在 $|\Im z|<1$ 的等式，$D(i\nu)=0$。这里 $b_o(z)=1-\langle u(\bar z+i),u(z+i)\rangle$ 在此带内有界全纯。代入 $a(-i\ell)$ 给 (1) 第一个等号。

## 曲率的正权重

用[分布恒等式 (3)](radial.md#质量变量的两个乘子)中的卷积核，有
$$
 \begin{aligned}
     D(i(1+\ell))-D(i\nu)
       &=\big\langle\check D(x),
            \cosh((1+\ell)x)-\cosh((1-\ell)x)\big\rangle\\
       &=-\left\langle\check\rho(x),
                           \frac{\sinh(\ell x)}{\sinh x}\right\rangle .
 \end{aligned}
$$
这里尖括号是分布作用。前式的无穷远由 $|\Im z|<2$ 所用指数尾保证，后式的比在零取 $\ell$，是 Schwartz 函数。这个恒等式在零附近也是按光滑乘子的准确等式，不丢弃原点分布。直接积分得
$$
       \frac1{2\pi}\int_{\mathbb R} e^{isx}
                              \frac{\sinh(\ell x)}{\sinh x}\,dx
                        =K_\ell(s) .
$$
例如在正轴展开成 $e^{-(2n+1-\ell)x}-e^{-(2n+1+\ell)x}$ 的和，乘 $\cos(sx)$ 的实积分可按绝对支配逐项进行。两项积分之差为 $\Re((2n+1-\ell-is)^{-1}-(2n+1+\ell-is)^{-1})$。按 $\pi\cot(\pi z)$ 的成对部分分式求和得上式。取零处的逆变换给总质量。这就证明 (1)。

若 $\mathcal V\ge0$，则 $\rho\ge0$ 几乎处处。$c'(0)\ge0$ 使 $\rho=0$。故 $(1-\cosh(2x))\check D=0$，$\check D$ 只可能是原点质量和它的一阶导数的线性组合，偶性给 $D$ 为常数。由 $D(i\nu)=0$ 得 $D=0$，于是 $u(i)$ 已为单位向量，按[质量差与逐频下界](../atlas/lower.md)得到共形。
