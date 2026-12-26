# 指定磁通值的相互作用与能量

**研究推导，待复核。** 本页的 $\delta$ 作用在一枚空间平滑的**磁通值**上。它保持总磁荷，和在时空一点改变 $dm$ 的磁单极不同。取[单读数局时](occupation.md)的 $Z=Q_b(f)$、$\sigma=c_e^2\|\nabla f\|_2^2$，$H=H_b$，$\mathcal D=\operatorname{Dom}H^{1/2}$。能量记作 $\mathcal E$。

## 二次型和尖锐常数

对每个 $x\in\mathbb R$ 有 $\mathcal D$ 上的连续非负 Hermitian 型 $d_x$，关于 $x$ 以型范数连续，且
$$
                  (\psi,P_Z(dx)\psi)=d_x[\psi]\,dx .
\tag{1}
$$
取 $d_x=\delta(Z-x)$ 的这一含义。它相对于 $\mathcal E$ 有无穷小型界。更精确地，对固定磁荷、固定 $x$，
$$
 \boxed{\qquad
   \lim_{L\to\infty}\sqrt L\,
    \sup_{0\ne\psi\in\mathcal D}
         \frac{d_x[\psi]}{\mathcal E[\psi]+L\|\psi\|^2}
                                  =\frac1{\sqrt{2\sigma}} .
       \qquad}                                                     \tag{2}
$$
上界对一切 $b,x$ 一致，下界对固定 $b$ 在紧 $x$ 集一致。

由[有限能带密度](smooth.md#结论)，先在能量谱紧支向量上取连续的交叉谱密度点值。不同能带的代表相容，因几乎处处相同且连续。对 $x$ 固定，按该半正定形式取商完备，记所得映射 $J_x$，$\|J_x\psi\|^2=d_x[\psi]$。在能带 $[0,E]$ 上有
$\|J_xP_E\|\le C(1+E)^{1/4}$。故对每个 $\beta>1/4$，
$$
          \sup_{x,b}\|J_x(1+H)^{-\beta}\|<\infty .
$$
按二进能带求几何级数即可。取 $\beta<1/2$ 便有无限小型界。截去高能带的误差关于 $x$ 一致趋零，故 $d_x$ 在 $\mathcal D$ 上按型范数连续，并在紧区间积分后给 (1)。

由 $\|(J_xe^{-tH/2})^*J_xe^{-tH/2}\|=\|D_{b,t/2}(x)\|$，
$$
   \|J_x(H+L)^{-1/2}\|^2
             \le \int_0^\infty e^{-Lt}\|D_{b,t/2}(x)\|\,dt .
\tag{3}
$$
确实先在每边 $J_x$ 处各加一个正时间，使用逆算子的 Laplace 表示和 $AA^*,A^*A$ 范数相等，再送附加时间趋零。上面的二进尾给范数收敛。由[精确短时常数](sharp.md#结论)，右边上极限为 $(1+o(1))/\sqrt{2\sigma L}$，因为对应热核系数为 $(2\pi\sigma t)^{-1/2}$。

为取下界，固定[两端留有空板的正准备](sharp.md#带荷的局部短时核) $\phi$，密度 $\rho_\phi$ 处处正。取 $a=L^{-1/2}$ 和实光滑紧支 $\chi$，$\psi_a=\chi((Z-x)/a)\phi$。按[带荷局部能量式 (3)](sharp.md#带荷的局部短时核)，
$$
 \begin{aligned}
        d_x[\psi_a]&=|\chi(0)|^2\rho_\phi(x),\\
        \|\psi_a\|^2&=a\rho_\phi(x)\|\chi\|_2^2+o(a),\\
        \mathcal E[\psi_a]&=a^{-1}\rho_\phi(x)
                             \tfrac{\sigma}{2}\|\chi'\|_2^2+o(a^{-1}).
 \end{aligned}
$$
在 (2) 中给出下界 $|\chi(0)|^2/(\|\chi\|_2^2+\sigma\|\chi'\|_2^2/2)$。按 $H^1$ 逼近 $\exp(-\sqrt{2/\sigma}|x|)$ 即取得 (2) 的右边，所有误差在紧集上一致。

## 吸引势和能量截断

对每个实数 $\lambda$，由同一型域定义自伴有下界的
$$
                           H_\lambda=H-\lambda d_x .
$$
对固定 $b$ 和 $x$，
$$
 \begin{aligned}
        \inf\operatorname{Spec} H_\lambda
                    &=-\frac{\lambda^2}{2\sigma}+o(\lambda^2)
                                          &&(\lambda\to+\infty),\\
     \sup_{\|\psi\|=1,\ \mathcal E[\psi]\le E}d_x[\psi]
                    &=(1+o(1))\sqrt{2E/\sigma} &&(E\to\infty).
 \end{aligned}                                                     \tag{4}
$$
第一式按 $\lambda\|J_x(H+L)^{-1/2}\|^2\le1$ 与 $H_\lambda\ge-L$ 的等价，直接用 (2)。第二式上界在 (2) 取 $L=E$。下界用上述指数形状近似，取 $a=((1-\delta)E)^{-1/2}$，因 $\sigma\|\chi'\|_2^2/(2\|\chi\|_2^2)$ 可任意接近一，归一后满足能量条件。先送 $E\to\infty$ 再撤去 $\delta$。这里约束平均能量，没有把试验向量当成谱严格截断的向量。加上一份固定的[平方可积静态质量](potential.md#结论)后，两式的首项仍不变，因为额外型对归一向量至多 $C\|u\|_2\sqrt{\mathcal E[\psi]}$，可在上下界中以任意小倍原能量加常数吸收。

## 板中的局时

$H_\lambda$ 在正的两端准备之间有直接的 Euclidean 读法。在宽 $t$ 板上用 $L_{0,t}^x$ 表[磁通局时](occupation.md)。以两边均为 $\phi$ 的配对为例，
$$
        (\phi,e^{-tH_\lambda}\phi)
            =(\phi,e^{-tH}\phi)\ E_{\phi,t} e^{\lambda L_{0,t}^x}.
\tag{5}
$$
$E_{\phi,t}$ 是这两个正端点之间的原概率，真空时取 $\phi=\Omega$。先用光滑紧支近似单位 $\eta_\epsilon$ 作有界势 $\eta_\epsilon(Z-x)$，按有序展开有 (5) 的平滑版本。由 (1) 的一致连续性，平滑型在 $\mathcal D$ 的型范数下趋于 $d_x$。加足够大的常数，使各型按 $\mathcal D$ 范数共同强制，逆算子之差由固定有界逆和型差控制，得范数预解收敛，进而任意固定正时间半群按范数收敛。右边用[占时矩 (3)](occupation.md#平滑近似和矩)及指数一致可积性取极限。也可在时间上分片选择不同的 $x,\lambda$，或在中间插入有界磁通乘子。

## 多于一个读数

$k\ge2$ 时，在能量谱外加空板之后仍有[连续算子密度](spectral.md)。若要求时间零对 $\mathcal D$ 的有界型 $d_z$ 在所有 $\chi(Z)\Omega$ 上给 $|\chi(z)|^2\rho(z)$，则不可能。将[命中页的调和截断](hitting.md#上界)平滑化，保留在目标点附近为一，其能量及平方范数之和趋零，而假定的读数等于固定的 $\rho(z)>0$。这个障碍只涉及直接在原型域加点值的方法。
