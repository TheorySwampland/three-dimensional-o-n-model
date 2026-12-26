# XY 角流在全部方向共用一份正质量测度

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$，全格自由态。沿用[角流的整个矩阵](tensor.md)的 $K_{ij}(z)$、$c(t)=\widehat K_{11}(0,t,0)$、$P(k)$ 及 $0<\gamma<d/2$，以 $r=|z|_2$ 表示两键中点距离。记 $Y_a(z)=e^{-ar}/(4\pi r)$。则存在一份固定的有限正测度 $\sigma$ 于 $[0,1]$，使
$$
    \boxed{\quad
       K_{ij}(z)=\int_{[0,1]}
             (\partial_i\partial_j-\delta_{ij}\Delta)Y_a(z)\,d\sigma(a)
                      + O_\gamma(r^{-4-\gamma}).
    \quad}                                                         \tag{1}
$$
对任意固定 $m$ 阶格点差分，误差多付 $r^{-m}$。主项中取连续偏导。测度在原点没有原子。该结论复用[角流质量测度](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md)的实谱表示，只取它的固定低质量部分，无须为每个缩放半径另选子列。

## 取质量

以 $x(t)=2-2\cos t$。由[轴向实谱式 (1)](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度)，有正测度 $\lambda$ 使
$$
               c(t)=\int_{[0,\infty)}
                      \frac{x(t)}{x(t)+a^2}\,d\lambda(a),
           \qquad \int (1+a^2)^{-1}d\lambda(a)<\infty.
$$
这里把原式的质量平方改成质量参数。该表示只需实转移、非零动量处的连续性与横向反射符号，不需要临界下界。也可直接在第二坐标作时间，$c$ 的第 $n\ge1$ 个 Fourier 系数为非正，因为它来自负的切向自配对。先把另外两坐标在大方形内按体积平方根归一后加总，取极限就得到这些系数的相反数为 $[0,1]$ 上的正矩列。细说此步，在有限方形各取 $v\,d\mu(v)$ 的极限，其中 $\mu$ 是该向量的谱测度。由于时间零的切向总和也由[绝对可和性 (1)](tensor.md)控制，可以改取 $d\mu(v)$ 的弱极限。其余正时间系数按 $\int v^n d\mu$ 计算。绝对可和保证 $\int v/(1-v)\,d\mu<\infty$。由梯度零模与连续性 $c(0)=0$，故
$$
  c(t)=2\int\sum_{n\ge1}v^n(1-\cos(nt))\,d\mu(v)
      =\int_{(0,1)}\frac{1+v}{1-v}\,
                        \frac{x(t)}{x(t)+(1-v)^2/v}\,d\mu(v).
$$
时间零的单边接触项只影响常数项。取 $\sigma$ 为 $\lambda$ 在 $[0,1]$ 的限制即得所需质量。$c(0)=0$ 也排除 $a=0$ 的原子。

## 逆变换

在 $0<r_0=|k|<1$ 上，一致于方向并允许任意固定阶导数，
$$
 \partial^m\left[
   c(r_0)P(k)-
     \int_{[0,1]}\frac{r_0^2 I-kk^{\mathsf T}}{r_0^2+a^2}
                            \,d\sigma(a)\right]
                             =O_m(r_0^{2-m}).
$$
$a>1$ 的部分直接用加权总量估计。对 $a\le1$，分式之差在 $r_0$ 阶的频率环内分子为 $a^2 O(r_0^4)$，分母至少 $c(r_0^2+a^2)^2$，对缩放变量的任意固定阶导数仍可用同一界，约去后为 $O_m(r_0^2)$。故[角流矩阵的估计 (2)](tensor.md)把整个谱的误差控制到 $O_{m,\gamma}(r_0^{1+\gamma-m})$。

乘原点附近为一的光滑截断，分二进频率环。对能量量级 $t$，取 $m$ 次格差再作 $l$ 次分部，误差付 $C_l t^{4+\gamma+m}(1+t r)^{-l}$，求和即为所需。截断外环面项光滑，用键中点的相位与 Fourier 配对中的相位相消，仍可任意次分部。连续核截断外的乘子有任意高阶可积导数，故远处也付任意负幂。由 $Y_a$ 的 Fourier 变换为 $(|k|^2+a^2)^{-1}$ 得 (1)。

## 每个方向上的符号与相对误差

记 $\omega=z/r$，设
$$
 \begin{aligned}
      B(r)&=\frac1{2\pi r^3}\int(1+a r)e^{-ar}\,d\sigma(a),\\
      C(r)&=\frac1{4\pi r^3}\int(1+a r+a^2 r^2)e^{-ar}\,d\sigma(a).
 \end{aligned}
$$
主项恰为
$$
             B(r)\omega\omega^{\mathsf T}
                  -C(r)(I-\omega\omega^{\mathsf T}),\qquad
                 C(r)\ge B(r)/2,\quad
                 C(r)=-B(r)-r B'(r)/2 .
$$
这给出了实际方向的公式，而非只在法向或切向的轴值上读出系数。

再取 $\beta_\chi\le\beta\le\beta_c$。由[闭区间内的法向下界 (2)](power.md#用正转移控制一束平行角流)及 (1)，任一 $\epsilon>0$ 有 $B(r)\ge c_\epsilon r^{-4-\epsilon}$，先在整数上应用后用不增性。因而任意大整数位移 $x$ 上，取各自起点差均为 $x$ 的九个矩阵元，可把公式中的九个中点位移都换成 $x$，仍付 $O_\gamma(|x|^{-4-\gamma})$ 的误差。事实上所用连续核的一阶导数是同一 $O(|x|^{-4-d'})$，可以取 $\gamma<d'<d$，因为 $B(r/2)\lesssim r^{-3-d'}$ 由轴值、(1) 和不增性即可，积分中额外的多项式由指数吸收。故在**每个**这样的位移，实矩阵的最小奇异值至少为 $c B(|x|)$，对称部有一个正方向、两个负方向。误差除以 $B$ 至多为 $O_\gamma(|x|^{-\gamma/2})$。这里没有要求每个单独矩阵元都远离零。

对每条定向键 $e$ 及给定远点，能在该点选一条格边 $f$，使[两键传递](transfer.md)中的 $|\pi(S_e S_f)|\gtrsim B(|x|)$。这也给出任意 Gibbs 态中的 $V_f\gtrsim B(|x|)^2 V_e$。尚需更强的传递或额外刚性来排除指定点的亏量。
