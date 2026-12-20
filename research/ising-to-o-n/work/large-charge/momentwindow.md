# 一次选场同时控制全部阶数，消去固定阶能量界的对数

固定 $\beta=\beta_\chi$。对齐次纵场 $h>0$，先取全格自由极限。令
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \chi=\sum_x K_h(x)=M(h)/h,\quad M(h)=\langle\cos\theta_0\rangle_h,
$$
$$
 d_p=\left(\chi^{-1}\sum_x |x_1|^p K_h(x)\right)^{1/p},\quad
 \xi^2=d_2^2/2,\quad \rho=h^2\chi \xi^2,\quad Q=h^2\chi\xi^3.
$$
$p$ 可取任意实数 $p\ge2$。固定正场时，[吸收过程](absorption.md)保证各有限阶矩存在。记
$$
 D(h)=\inf_{2\le p<\infty}\left(\chi(d_p/p)^p\right)^{1/(p+1)}.
$$

## 一致比较

原零场柱的截面 $B_R=[-4R,4R]^2$，纵向长度 $2R+2$，侧壁自由，两端全固定为 $0,\varphi$。设 $T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$ 为转角曲率纪录。存在模型常数 $c,C>0$，使每个充分大的纪录半径都能选到一个场 $h$，满足
$$
 c T/R^3\le h\le C\sqrt T/R^2,\qquad
 T\le C R\rho(h),\qquad
 \boxed{\quad\chi\, d_p^p\ge cR(c p R)^p\quad(2\le p<\infty).\quad}       \tag{1}
$$
这里所有阶数共用同一个场，连 $c$ 也不依赖于 $p$。因此在固定充分小 $h_0>0$ 后，对所有半径都有
$$
 \boxed{\quad
 \mathcal T_R\le C\left[1+\sup_{c R^{-3}\le h\le h_0}\rho(h)D(h)\right].
 \quad}                                                               \tag{2}
$$
区间为空时取上确界为零。特别地，若 $\rho D$ 在零附近有界，则得到所求的刚度上界。阶数允许逐场选取，甚至可只要求对充分小的场，能找到一个 $p\ge2$ 满足
$$
           Q(h)\left[\frac{\chi}{\xi}
                 \left(\frac{d_p}{p\xi}\right)^p\right]^{1/(p+1)}
                     \le C.                                          \tag{3}
$$
式 (3) 就是用这个阶数估计 $\rho D$ 时得到的读数。没有假定它在临界点成立。

定义 $V_h(t)=h^2\sum_x K_h(x)(1-\cos(t x_1))$。取[保留强带 (1)–(3)](guard.md)中足够小的常数 $\epsilon$，并使之小于[单频下界 (1)](frequency.md)的常数。选择
$$
                     R^3 V_h(1/R)=\epsilon T.
$$
这一步合法。$V_h(1/R)$ 在正轴连续，由有限盒正场极限及正场紧区间上统一的指数尾可得，亦可用横向核随场下降、Ward 与 $M$ 的连续性夹逼。$h\downarrow0$ 时由 $V_h\le 2hM\le2h$ 趋零，而在 $h=\sqrt T/R^2$ 时下界已超过指定值。由此得场的范围及 $R\rho$ 界。现在强带估计给同一场对每个 $n\ge1$ 有
$$
            \sum_{|x|_\infty\ge n} K_h(x)\ge cR e^{-C n/R}.
$$
立方对称给 $3\chi d_p^p\ge n^p\sum_{|x|_\infty\ge n}K_h(x)$。取 $n=\lceil pR\rceil$，指数成本吸收到括号内便得 (1)。故 $D(h)\ge c R$。再用[全尺度正下界](../lee/series.md) $T\ge c_*$、均摊 $T\le CR$，非纪录尺度回到此前的最大纪录，即得 (2)。离零的紧场区间用 $p=2$ 即可。

## 固定阶输入下的无对数上界

假定对某个固定 $2\le p<\infty$，所有充分小场满足
$$
                 h M(h)\,d_p(h)^3\le C_p .                             \tag{4}
$$
则存在 $0<\eta<1/2$，写 $\alpha=(1-\eta)/(p+2-\eta)$，$M_R=|B_R|$，有
$$
 \boxed{\begin{aligned}
       \mathcal T_R &\le C R^\alpha,\\
       g_{\beta_\chi}(\mu)&\le C|\mu|^{3-\alpha},\\
       E_q(R)&\ge c|q|\,(|q|/M_R)^{1/(2-\alpha)}
                                  \quad (1\le |q|\le M_R).
 \end{aligned}}                                                       \tag{5}
$$
压强式取充分小的非零 $|\mu|$。常数还可依赖固定阶和假设中的界。对 $p>2$，此式依次去掉了[单个高阶矩 (4)](order.md)的 $\log^2(2R)$、$\log^2(2/|\mu|)$ 和能量中的 $\log^{-2/(2-\alpha)}(2M_R/|q|)$。$p=2$ 恢复[单频比较 (4)](frequency.md)。也可在已知 $X_j\le Cj^{2-\eta}$ 时直接使用该 $\eta$，其中 $X_j$ 是全格零场点积在半径 $j$ 的立方体中的和。

证明时在每个大纪录取 (1) 的场，写 $L=(hM(h))^{-1/3}$。由 (4) 有 $\sqrt2\,\xi=d_2\le d_p\le C L$，$\rho\le C/L$。故 $Q$ 一致有界。按[严格降幂](exponent.md)，有 $\eta>0$ 使 $X_j\le C j^{2-\eta}$。只用[临界红外界](../infrared/scale.md)则也能取 $\eta=0$。横向核至少半数质量在半径 $C L$ 的立方体内，由 $2K_h$ 不超过零场点积得到 $\chi\le C L^{2-\eta}$。现在 (1) 给
$$
        R^{p+1}\le C_p L^{p+2-\eta},\qquad T\le C R/L .
$$
消去 $L$ 即得第一式。对非纪录取此前最大值，由[主文 (7)](proof.md)左侧得第二式。最后用真实零场自由侧壁传递核的
$E_q(R)\ge|\mu q|-M_R g_{\beta_\chi}(|\mu|)$，取 $|\mu|$ 等于充分小的固定常数乘 $(|q|/M_R)^{1/(2-\alpha)}$，得到第三式。

(1)–(2) 没有使用 (4)。临界性主要用于全尺度正下界、自由态红外估计及条件性的严格降幂。即使 (4) 对某个固定阶成立，(5) 在先固定荷再送横截面趋于无穷时仍有 $R^{-\alpha/(2-\alpha)}$ 的损失。若证明 (3)，则 (2) 给统一刚度上界，同样的压强与对偶步骤可取 $\alpha=0$，此时再送整数荷趋于无穷就得到题设增益。
