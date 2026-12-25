# 不要求幺正轨道的模能量下界

**研究推导，待复核。** 这是[一次磁向量的角均值](../equality/mean.md)在二点尚未定标为纯幂时所用的变分估计。两个边界的二次误差都保留，且与模群本身无关。

## 命题

设 $E$ 为复 Hilbert 空间的标准实子空间，$S$ 为 Tomita 算子，$\delta=S^*S$，内积第二槽线性。取向量值全纯曲线 $x(z)$ 于带 $0<\Im z<\pi$，连续至闭带，满足

* $x(t)\in E$ 对实 $t$ 成立，在原点附近底边曲线二次连续可微。
* 在闭带上 $\|x(t+iv)\|\le C e^{\kappa|t|}$，某个 $\kappa<1/2$。常数允许依赖整条曲线。

记 $x=x(0)$。则有
$$
 \begin{aligned}
 k_E(x)&=-\frac1{2\pi}\langle x,\log\delta\,x\rangle\\
 &\ge \Im\langle x,x'(0)\rangle
     +\frac1{8\pi}\operatorname{pv}\int_{\mathbb R}
         \frac{\|x\|^2-\|x(t)\|^2}{\sinh^2(t/2)}\,dt\\
 &\hspace{24mm}
     +\frac1{8\pi}\int_{\mathbb R}
         \frac{\|x\|^2-\|x(t+i\pi)\|^2}{\cosh^2(t/2)}\,dt .             \tag{1}
 \end{aligned}
$$
左侧允许为正无穷，负部由 $\|Sx\|^2=\|x\|^2$ 控制。底边取对称主值。若为真正的模轨道 $x(t)=\delta^{-it/(2\pi)}x$ 且导数存在，两积分为零，取等。关键是对其他轨道仍有 (1)。

## 按谱参数取图上的试向量

令 $r=e^{2\pi l}$，$m(l)=(1+r)^{-1}$，定义
$$
 b_l=\frac12x+\frac{i}{4\pi}\operatorname{pv}
                  \int e^{ilt}\frac{x(t)}{\sinh(t/2)}\,dt,
 \qquad a_l=x-b_l .
$$
底边在 $E$ 中，所以在 $S$ 的图范数下也可取主值，$Sa_l=b_{-l}$。将 $(a_l,b_{-l})/r$ 代入
$$
 \langle x,(r+\delta)^{-1}x\rangle=
 \sup_{v\in\operatorname{Dom}S}
       \{2\Re\langle x,v\rangle-r\|v\|^2-\|Sv\|^2\}.
$$
减去 $\|x\|^2/(1+r)$，用 $dr/(2\pi)=r\,dl$ 积分，得
$$
 k_E(x)\ \ge\int_{\mathbb R}
       [m(l)\|x\|^2-\|b_l\|^2-e^{-2\pi l}\|b_{-l}\|^2]\,dl.             \tag{2}
$$
先在有限对称区间上积分即可。对左侧用谱分解，各谱值与 $1$ 比较后符号固定。右侧的极限如下计算。

沿带将积分路径移到上边。原点处从带内绕过的小半圆给 $-2\pi i x$，故
$$
     b_l=\frac{e^{-\pi l}}{4\pi}
         \int e^{ilt}\frac{x(t+i\pi)}{\cosh(t/2)}\,dt .
$$
可先用矩形和距底边正高的路径，利用闭带增长及底边的局部连续性作变形。由 Plancherel，
$$
  \int e^{-2\pi l}\|b_{-l}\|^2dl
        =\frac1{8\pi}\int\frac{\|x(t+i\pi)\|^2}{\cosh^2(t/2)}\,dt .      \tag{3}
$$

## 底边的导数项

Fourier 变换约定 $\widehat u(l)=\int e^{ilt}u(t)\,dt$。常向量曲线给 $b_l=m(l)x$，可由上边式和 $\widehat{\operatorname{sech}(t/2)}(l)=2\pi/\cosh(\pi l)$ 直接算得。写
$$
  b_l=m(l)x+d_l,\qquad d_l=\frac{i}{4\pi}\widehat u(l),\qquad
  u(t)=\frac{x(t)-x}{\sinh(t/2)}.
$$
有 $u\in L^1\cap L^2$，在零点附近连续可微，$u(0)=2x'(0)$。于是
$$
 \begin{aligned}
 \int \|d_l\|^2 dl
      &=\frac1{8\pi}\int\frac{\|x(t)-x\|^2}{\sinh^2(t/2)}dt,\\
  2\Re\int m(l)\langle x,d_l\rangle dl
      &=-\Im\langle x,x'(0)\rangle+
        \frac1{4\pi}\operatorname{pv}\int
             \frac{\Re\langle x,x(t)-x\rangle}{\sinh^2(t/2)}dt .
 \end{aligned}                                                        \tag{4}
$$
第二行用 $\widehat m(t)=\pi\delta_0(t)-i\operatorname{pv}(1/\sinh(t/2))/2$，此式也由常向量的公式作 Fourier 反演得到。对称截断下的收敛可将 $m(l)$ 分成 $\mathbf1_{l<0}$ 和一个可积函数，前者在 $u$ 上用零点附近减去常值、余项的 Riemann–Lebesgue 引理及 Dirichlet 积分。

最后 $\int(m-m^2)\,dl=1/(2\pi)$。这项乘 $\|x\|^2$ 与 (3) 组成上边积分，(4) 两行相加再取负即得导数和底边积分，证明 (1)。
