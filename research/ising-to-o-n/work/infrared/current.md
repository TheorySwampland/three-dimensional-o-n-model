# 从纵向一条直线估计全部横向电流谱

## 结论

在边长 $n\ge4$ 的偶数周期立方体上取三维、零场、最近邻铁磁 XY。$\beta$ 固定为正数。用 $I_i(z)$ 记 Fourier 整数流从 $z$ 到 $z+e_i$ 的净量，$i=0,1,2$，分布见[环面绕数](../continuity/winding.md)。记

$$
L_n(t)=\mathbb E[I_0(0)I_0(t e_0)],\qquad d_n(t)=\min_{j\in\mathbb Z}|t+jn|.
$$

只考察同一条直线上平行的两个边。特别地，在 $t\ne0$ 时，

$$
L_n(t)=-\beta^2\left\langle
  \sin(\theta_0-\theta_{e_0})\sin(\theta_{te_0}-\theta_{(t+1)e_0})
  \right\rangle .
$$

取环面频率 $k=(\omega,p,q)$，每个分量取 $[-\pi,\pi]$ 中代表。采用边中点的 Fourier 约定

$$
K_{ij}(k)=n^{-3}\mathbb E\left[
  \sum_z I_i(z)e^{\mathrm ik\cdot(z+e_i/2)}
  \overline{\sum_w I_j(w)e^{\mathrm ik\cdot(w+e_j/2)}}\right].
$$

定义两个有限尺度量

$$
M_n=\max_{a=2\pi j/n,\ 1\le j\le n/2}\frac{K_{00}(0,a,a)}a ,
\qquad
D_n=\max_{1\le t\le n/2}t^4 L_n(t).
$$

**定理。** 一致地有 $L_n(t)\ge0$ 以及

$$
 M_n\le C(\beta+D_n),\qquad
 K_{00}(0,p,q)\le M_n\max(|p|,|q|,2\pi/n).                                   \tag{1}
$$

因此[一个横向正弦电流](../continuity/wave.md)的方差与绕数方差均满足

$$
\operatorname{Var}J_n=\tfrac n4 K_{00}(0,2\pi/n,2\pi/n)\le\tfrac\pi2 M_n,
\qquad
\operatorname{Var}W_n=nK_{00}(0,0,0)\le 2\pi M_n.                              \tag{2}
$$

要统一控制方差，足以对上述单线读数证明 $L_n(t)\lesssim t^{-4}$，甚至只需控制下文的四阶差分。这是充分条件，尚未在临界点证明。由[带限电流的提升](sharpness/amplification.md)，若正弦模方差有界，还可得到全部固定指数矩。

## 两种正性

对每条边加实相位，取负对数配分函数在零的 Hessian。Fourier 流和自旋两种展开给出同一矩阵

$$
 K_{ij}(k)=\beta\langle\cos(\theta_0-\theta_{e_i})\rangle\delta_{ij}
              -\widehat C_{ij}(k),                                          \tag{3}
$$

其中 $C$ 是实自旋电流 $\beta\sin(\theta_z-\theta_{z+e_i})$ 的协方差。故 $0\le K(k)\le\beta\mathbf1$。整数流守恒给出

$$
\sum_i 2\sin(k_i/2)\sum_z I_i(z)e^{\mathrm ik\cdot(z+e_i/2)}=0 .             \tag{4}
$$

固定横向 $(p,q)$，记沿时间反变换为

$$
 c_t(p,q)=\frac1n\sum_\omega K_{00}(\omega,p,q)e^{-\mathrm i\omega t}.
$$

有 $c_t(p,q)\ge0$，包括 $t=0$。确实，写 $T$ 为沿时间方向的单步正传递算子。对穿过一层的每个时间边将卷积核 $e^{\beta\cos(\theta-\theta')}$ 的 Fourier 系数 $I_m(\beta)$ 换成 $m I_m(\beta)$，其余不动，再按 $n^{-1}e^{\mathrm i(px+qy)}$ 加权求和，得到算子 $A$。两端仍带原有半层权。对 $1\le t<n$，

$$
 c_t(p,q)=\frac{\operatorname{Tr}(A T^{t-1}A^*T^{n-t-1})}
                    {\operatorname{Tr}T^n}\ge0 .
$$

右侧为一个 Hilbert–Schmidt 范数的平方除以配分函数。对 $t=0$ 直接用流变量的模方。故 $L_n(t)=n^{-2}\sum_{p,q}c_t(p,q)\ge0$，且

$$
 0\le K_{00}(\omega,p,q)\le K_{00}(0,p,q).
$$

另一面，$K_{00}(\omega,p,q)$ 随每个 $|p|,|q|$ 单调不减。转而沿第一横向传播，(3) 中实自旋电流为层内观测。其对另两坐标的平面波为乘算子 $B$。沿第一横向相距 $r$ 的协方差即 $\operatorname{Tr}(BT^r B^* T^{n-r})/\operatorname{Tr}T^n$，此处 $T$ 改用该方向的转移。将两个本征值 $\lambda_i,\lambda_j$ 对应的项按 $r$ 与 $n-r$ 平均，所得 Fourier 和为正系数乘下式，其中 $0\le z=\min(\lambda_i,\lambda_j)/\max(\lambda_i,\lambda_j)<1$，

$$
\sum_{r=0}^{n-1}(z^r+z^{n-r})e^{\mathrm ip r}
=(1-z^n)\frac{1-z^2}{1-2z\cos p+z^2}.
$$

对相等本征值只有零频贡献。反射对称保证对 $r$ 的平均不改 Fourier 和。故实电流自相关谱单调不增，(3) 给出所称反向单调性。另一横向同理。这些坐标正性的二维先例见 [Patrascioiu–Seiler，§§4–5](https://arxiv.org/abs/hep-th/9811061)。这里只用坐标转移，不在周期立方体上假设斜面对角反射正性。

上述正性给出 (1) 的第二个不等式。将波形拆成四个 Fourier 分量，用平移与反射对称即得 (2)。

## 记录频率的高频压制

取达到 $M_n$ 的 $a$。若 $a\ge\pi/128$，则 $M_n\le128\beta/\pi$。否则令 $\omega=64a$，仍是环面频率。取 $p,q\in[a,2a]$，由单调性

$$
 K_{00}(0,p,q)\ge aM_n.
$$

另一方面，由 (4) 和三角不等式，

$$
\sqrt{K_{00}(\omega,p,q)}
\le\frac{|\sin(p/2)|\sqrt{K_{11}(\omega,p,q)}
         +|\sin(q/2)|\sqrt{K_{22}(\omega,p,q)}}{|\sin(\omega/2)|}.
$$

右侧两个自相关分别先把自身方向的频率降至零，再用 (1) 第二式的坐标置换，均至多为 $\omega M_n$。所以

$$
 K_{00}(\omega,p,q)\le4\pi^2 a^2 M_n/\omega
                    \le(\pi^2/16)a M_n .
$$

于是 $K_{00}(0,p,q)-K_{00}(\omega,p,q)\ge c K_{00}(0,p,q)$，其中 $c=1-\pi^2/16>0$。左侧等于 $\sum_t c_t(p,q)(1-\cos(\omega t))$。用 $c_t\ge0$ 及 Cauchy–Schwarz，

$$
 \sum_t c_t(p,q)(1-\cos(\omega t))^2\ge c^2 K_{00}(0,p,q)\ge c^2 a M_n.
$$

范围内频率对的数目至少是 $(na/(2\pi))^2$。对所有横向频率求平均可得

$$
 c' a^3 M_n\le \sum_t L_n(t)(1-\cos(\omega t))^2 .                            \tag{5}
$$

这一步保留了可能只在 $\omega=0$ 出现的模态。若只用一次差分，距离很小的项会给出二次幂，不能推出所需量级。

由定义，(5) 的右侧至多为

$$
 C D_n \sum_{r=1}^{n/2}r^{-4}\min\{(\omega r)^4,1\}\le C' D_n\omega^3.
$$

故 (1) 成立。也可以直接把 $D_n$ 换成
$\max_{0<\omega\le\pi/2}\omega^{-3}\sum_t L_n(t)(1-\cos(\omega t))^2$
（只在所用频率存在时取最大值）。由 (5) 还得出，若 $M_n$ 沿子列发散，则产生它的某列尺度 $\ell\asymp1/a\to\infty$ 的纵向四阶差分除以 $\ell^{-3}$ 后也发散。
