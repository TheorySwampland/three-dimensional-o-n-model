# 正场白噪声尺度上的磁窗与净流混合压强

**研究推导，待复核。** 沿[正场净流白噪声](mist.md)，标准柱曲率有界，$h=H_s$，$s,L\to\infty$，$L/s,Lm_T(h)\to\infty$。记第一轴均值 $M=M(h)$，$\chi=M/h$，并记
$$
             b(h)=\frac{1}{\chi}
               \sum_x\operatorname{Cov}_h(\cos\theta_0,\cos\theta_x)
                 \in[0,1] .
$$
在原格先送自由体积。对光滑紧支磁窗 $f,g$ 和普通边的光滑紧支向量窗 $F$，令
$$
       d=\frac1{\sqrt{\chi L^3}},\qquad
       A_i(x)=\frac{\sqrt s}{L^{3/2}}F_i((x+e_i/2)/L).
$$
这些测试可以取固定有限张测试的复线性组合。记 $\mathcal Z_L(f,g,F)$ 为用下述作用计算配分后，除以原齐次场无偏移配分的比值，
$$
 \sum_{x,i}\beta_\chi\cos(\theta_{x+e_i}-\theta_x-\mathrm i A_i(x))
        +\sum_x h\cos\theta_x
        +d\sum_x [f(x/L)(\cos\theta_x-M)+g(x/L)\sin\theta_x].
$$
则关于任意固定有限组复参数在紧集上一致，
$$
       \boxed{\quad
       \mathcal Z_L(f,g,F)
         =\exp\left\{\frac12
             \int [ b(h) f^2+g^2+s\rho(h) F\cdot F ]\right\}+o(1) .
        \quad}                                                       \tag{1}
$$
因此在这份标度下，包括同边项的净流响应和中心磁响应在全部混合阶分解。单取磁窗，其余条件中只需 $L/s\to\infty$。这里联合源是角积分给出的生成函数，不要求在格点上把实际角和 Fourier 整数流耦合为同一个正概率律。

## 先看磁窗

注意 $hM\asymp s^{-3}$、$d/h=(L^3hM)^{-1/2}\to0$。先在 $h$ 上作强度为 $z h(f,g)$ 的扰动。按[锥管无零点和有限区域估计](../../../ising-to-o-n/work/continuity/weak-profile.md)，有限自由图的中心化生成函数在一个固定小复圆盘上有解析对数。其模有
$$
                 |\log\mathcal Z_L(z h f/d,z h g/d,0)|
                                      \le C L^3 hM
$$
于略小的盘内。具体先取实部上界。对指数取模，得到实场向量，按各点模长放到第一轴只增配分。改动仅在支撑内，沿磁场变化积分，每格至多付 $C h M(C h)\le C' hM$，因磁化的增边比较和 $M(h)/h$ 递减。中心补偿同阶。再用圆盘的实部估计，从原点取零的分支得到所述模界。给定 $s,L$ 时可送自由极限，由 Hurwitz 或这些界即可。取 $z=d/h$，三阶以上总和为 $O((L^3 hM)^{-1/2})$，一阶已消失。

按[纵向与横向核](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，纵色连通核逐点非负且由 $K_h$ 上盖。纵横交叉为零。由 $h\chi=M$ 及 $s\rho(h)\le C$，
$$
           \chi^{-1}\sum_x |x|^2 K_h(0,x)
                               =6\rho(h)/(hM)\le C s^2 .
$$
故按 $L$ 缩放后两份位移测度只留在零点，质量分别为 $b(h),1$。将 Riemann 和代入二次项即得无流的 (1)。

## 实源移角

写 $f_x=f(x/L), g_x=g(x/L)$。对于实磁测试，令
$$
          (h+d f_x,d g_x)=r_x(\cos\phi_x,\sin\phi_x),
                              \qquad |\phi_x|<\pi/2.
$$
有 $h_-\le r_x\le h_+$，$h_\pm=h(1\pm C d/h)$。把相位移到普通边可得
$$
       \frac{\mathcal Z_L(f,g,F)}{\mathcal Z_L(f,g,0)}
                    =E_r\exp\{(A+\mathrm i\nabla\phi)\cdot I\}.
$$
其中 $E_r$ 是各站磁场均已对齐的净流律。正负号由普通边取终点减起点确定。$|\nabla\phi|\le C(d/h)/L$，其 $j$ 阶差分另付 $C_j L^{-j}$。相对尺度 $\sqrt s/L^{3/2}$，该振幅为 $O(s/L)$。由[局部矩 (3)–(4)](mist.md#局部矩)的分块估计，任一固定倍的 $(\nabla\phi)\cdot I$ 都在二阶趋零且有一致指数矩。该估计允许 $r_x\le2H_s$，也可直接以 $2H_s$ 作纯虚偏移增边。因此 Cauchy 给
$$
           E_r\exp\{(A+\mathrm i\nabla\phi)\cdot I\}
                       =E_r e^{A\cdot I}+o(1)
$$
于实 $F$ 的紧参数集上。

用[增场比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，末项夹在 $E_{h_-} e^{A\cdot I}$ 与 $E_{h_+} e^{A\cdot I}$ 之间。[净流极限](mist.md)的证明对 $h_\pm$ 不变，因其局部矩只需场强至多 $2H_s$，[真实指数质量比较](../../../ising-to-o-n/work/large-charge/clock.md)给 $m_T(h_-)\ge(h_-/h)m_T(h)$。另由[刚度随场单调](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)且 $\rho(h)/h^2$ 随场不增，$s(\rho(h_\pm)-\rho(h))\to0$。所以 (1) 对实参数成立。

## 复参数

在任一固定复参数紧集上取充分大 $L/s$，逐点用趋于 $h$ 的平方根分支取 $r_x$，用小角分支取 $\phi_x$。有限图的移角计算仍由解析延拓成立。把所有 Fourier 系数逐项取模，磁场边系数按绝对幂次展开即可，故
$$
   |\mathcal Z_L(f,g,F)|
       \le e^{-d M\sum_x\Re f_x}
          \frac{Z(|r|,0)}{Z(h,0)}
              E_{|r|}e^{(\Re A-\nabla\Im\phi)\cdot I}.
$$
最后一因子由同样的局部矩估计一致有界。因
$$
               |r_x|-h=d\Re f_x+O(d^2/h)
$$
且改动仅在 $O(L^3)$ 个点，首两因子的中心化误差至多 $O(L^3Md^2/h)=O(1)$。对 $(|r|-h)/d$ 用磁窗的圆盘估计，给出余项的统一上界。这里只需表一致有界及紧支，二次项由连通核的绝对行和上界即可。中心化均取送自由极限后的 $M$，有界性也只要求在该极限上。于是得到联合正规族，按子列先固定 $b(h),s\rho(h)$ 的聚点，用实参数唯一性即得全部复参数的 (1)。
