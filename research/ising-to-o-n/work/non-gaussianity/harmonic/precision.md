# 看过任意固定精度的全部余报告后，主磁亏损保留首项

**研究推导，待复核。** 使用[低模给定后的短展开](short.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。$M$ 为方差单位的 $N$ 维主模式，$X=P Y$ 为其余全部磁读数，$\eta^4=1-\mathbb E (M^1)^4/3$。

## 结论

$T>0$ 任意固定，给出报告
$$
                     W=\sqrt T X+Z,
$$
其中 $Z$ 为余空间独立标准实高斯。对 $\mathcal H_k$ 取标准 $N$ 维高斯的 $k$ 阶 Hermite 张量，由 $e^{t\cdot M-|t|^2/2}$ 的原点导数定义。对每个固定 $k\ge1$ 和 $1\le p<\infty$，有 $a>0$ 满足
$$
   \boxed{\qquad
       \left\|\mathbb E[\mathcal H_k(M)\mid W]-\mathbb E\mathcal H_k(M)
                          \right\|_{L^p(\mathrm{HS})}
                              \le C_{p,k,T}\eta^{k+a}.
                \qquad}                                            \tag{1}
$$
任意仅以 $W$ 及独立随机数产生的报告也适用，包括[有限步自适应方案](../fock/renyi.md#由各组条件密度合成)，只须总精度矩阵至多 $T P$。这是在真实报告律下的估计，常数和正幂允许依赖 $T$。

所以任何固定实单位色 $b$ 满足
$$
 \boxed{\quad
   \begin{aligned}
     \mathbb E[b\cdot M\mid W]&=O_{L^p}(\eta^{1+a}),\\
     \operatorname{Var}(b\cdot M\mid W)&=1+O_{L^p}(\eta^{2+a}),\\
     \operatorname{cum}_4(b\cdot M\mid W)&=-3\eta^4+O_{L^p}(\eta^{4+a}).
   \end{aligned}
    \quad}                                                         \tag{2}
$$
同样，每个固定 $k\ge3$ 的条件累积量张量与原累积量张量相差 $O_{L^p}(\eta^{k+a})$。确实 $\eta^{-k}\mathbb E\mathcal H_k(M)$ 是当下主磁根剖面 $l_R$ 的 $k$ 阶原点导数，按[根乘积](../continuation/response/ising.md#固定空间分块的双层窗口)在复紧集有界。对数级数在每个固定阶只是相应次数的有限多项式，对 (1) 取较高 $p$ 再用 Hölder 即可。

这里允许 $T$ 超过平方密度方法的范围。下面只在较低次数用二阶范数，余下的次数利用报告在稍高精度时的一项弱正矩。

## 复时间的高斯平滑

先给出一个与维数无关的估计。令 $P_t$ 为标准实高斯测度 $\gamma$ 下相关系数 $e^{-t}$ 的 Ornstein–Uhlenbeck 算子。对 $1<q<2$，$t>0$ 均固定，若 $f\in L^q(d\gamma)$ 与总次数至多 $J$ 的每个多项式正交，则
$$
                    \|P_t f\|_q\le C e^{-cJ}\|f\|_q .              \tag{3}
$$
其中 $c>0$ 仅随 $t,q$ 改变。先证多项式情形。写 $N_0$ 为在 $j$ 次 Hermite 空间上等于 $j$ 的算子，则 $P_z=e^{-zN_0}$ 在多项式上逐次定义。存在 $\theta_q>0$，使
$$
                    \|P_z f\|_q\le\|f\|_q
                           \qquad(|\arg z|\le\theta_q).
$$
沿 $z=s e^{\mathrm i\theta}$ 微分
$\int(|P_z f|^2+\epsilon)^{q/2}d\gamma$，再对 $N_0=-\Delta+x\cdot\nabla$ 分部积分。在每一点转动相位使 $P_z f$ 的值为非负实数 $r$，相同相位乘在某个偏导上使它写作 $a+\mathrm i b$。该坐标的贡献是
$$
        -q(r^2+\epsilon)^{(q-2)/2}
          \Re\left(e^{\mathrm i\theta}
                  \big(\lambda a^2+b^2+\mathrm i(\lambda-1)ab\big)\right),
          \qquad \lambda=1+(q-2)\frac{r^2}{r^2+\epsilon}\in[q-1,1].
$$
因 $|(\lambda-1)ab|\le(2-q)(\lambda a^2+b^2)/(2\sqrt{q-1})$，角度取小即导数非正。送 $\epsilon$ 到零。

取 $s_*>0$ 使 $P_{s_*}:L^q\to L^2$ 收缩，由[超收缩](../transport/density.md#把分母从匹配高斯换成真报告)。则在直线 $\Re z=s_*+1+t$ 上，先作 $P_{s_*}$，再按各次数取二阶范数，得 $\|P_z f\|_q\le e^{-J}\|f\|_q$。取左边为 $\Re z=t/2$、右边为该直线、上下边为 $\Im z=\pm b_0$ 的矩形，$b_0$ 足够小使矩形在上述扇形内。令 $c_*=\pi/(2b_0)$。实调和函数
$$
   H(z)=\frac{\sinh(c_*(\Re z-t/2))\cos(c_*\Im z)}
                          {\sinh(c_*(s_*+1+t/2))}
$$
在右边不超过一，在其它边为零，且 $H(t)>0$。对 $\log(\|P_z f\|_q/\|f\|_q)+J H(z)$ 用最大值原理即得 (3)。最后用多项式在 $L^q$ 中的稠密性，逼近时减去有限个低阶 Hermite 投影，便可处理一般 $f$。

## 在高模式上截断次数

证明 (1)，可取 $p\ge2$。沿用[低报告值](short.md#切分和结论)的 $A,U,x,\Sigma,\rho,g_x,J_{j,x}^\omega$，其中 $\rho$ 已含 $\eta^{-k}$。低模噪声固定在精度 $T$，高模精度记为 $t$。对于 $\omega=1,\rho$，置
$$
      f_{t,x}^\omega(w)=
          \mathbb E\left[\omega\,g_x
                  e^{\sqrt t\langle w,U\rangle-t\|U\|^2/2}\right].
$$
积分的参考测度是低部 $\varphi_\Sigma(x)dx$ 和高部标准噪声 $d\gamma(w)$。于是 $f_{T,x}^1$ 是实际报告密度，而 $\mathbb E[\rho\mid W]$ 是 $f_{T,x}^\rho/f_{T,x}^1$。

先设
$$
             r_0=2(2p-1),\qquad T_1=2(1+r_0)T,\qquad T_2=2T_1 .
$$
对给定固定 $B<\infty$，只看 $|x|\le B\sqrt{b_\eta}$，其中 $b_\eta=\log(1/\eta)$。有某个固定 $1<q<2$ 和 $C_*<\infty$，使
$$
                    \|f_{T_2,x}^\omega\|_{L^q(\gamma)}
                               \le C\eta^{-C_*}.                   \tag{4}
$$
事实上 $0\le g_x\le C_\delta \eta^{-B^2/2}$。不加低部权的高部密度 $L$ 在标准噪声下有 $1+\epsilon_0$ 阶统一界，由[全盒报告的似然正矩 (2)](../fock/renyi.md#尺度和结论)并把观测投影到高部即可。该文全盒单位与本页的主特征值单位相差有界倍数。对 $q>1$ 足够近一，
$$
       \int |L\,\mathbb E(\rho\mid W_{\rm high})|^q d\gamma
           \le (\mathbb E|\rho|^{2q})^{1/2}
                            \left(\int L^{2q-1}d\gamma\right)^{1/2}
                           \lesssim \eta^{-kq} .
$$
式中 $W_{\rm high}$ 是精度 $T_2$ 的高模报告。可将 $\rho$ 换成 $|\rho|$ 或一，得 (4)。$q,C_*$ 无须依赖 $\delta$。

以下可取任意固定小的 $\epsilon>0$，再选 $\delta$ 足够小。对正整数 $J=\lfloor J_* b_\eta\rfloor$，将 $f_{t,x}^\omega$ 的次数至多 $J$ 部分记为 $P_{t,x}^\omega$，余项记作 $R_{t,x}^\omega$，这里指 $w$ 上的 Hermite 展开。固定格距时均在二阶范数下存在。对 $t\le T_2$，由[短展开 (1)](short.md#切分和结论)及超收缩，
$$
 \begin{aligned}
   \|P_{t,x}^\omega\|_{4p}
      &\le\sum_{j\le J} ((4p-1)t)^{j/2}\|J_{j,x}^\omega\|_{\rm F},\\
   \|P_{t,x}^1\|_{4p}&\le C e^{\epsilon|x|^2},\\
   \|P_{t,x}^\rho\|_{4p}
      &\le C e^{\epsilon|x|^2}
        \begin{cases}
                \eta^a,& |x|\le\alpha\sqrt{b_\eta},\\
                b_\eta^C,&\text{其余 }x .
        \end{cases}                                                \tag{5}
 \end{aligned}
$$
确实第 $j$ 部分的二阶范数是 $t^{j/2}\|J_{j,x}^\omega\|_{\rm F}$。$\delta$ 只须使短展开中 $L$ 足以压住 $((4p-1)T_2)^{j/2}$，与 $J_*$ 无关。

给任意固定 $D_*>0$，选 $J_*$ 充分大，得
$$
       \sup_{t=T,T_1}\|R_{t,x}^\omega\|_{L^1(\gamma)}
                                   \le C\eta^{D_*} .                \tag{6}
$$
由 (4)–(5)，在 $T_2$ 时这些余项的 $q$ 阶范数至多 $C\eta^{-C'}$，$C'$ 可不依赖 $J_*$。每个 $R_{t,x}^\omega$ 正是对 $R_{T_2,x}^\omega$ 作时间 $\frac12\log(T_2/t)$ 的高斯平滑，故用 (3) 即得。这里只在高部作平滑，低部的 $x$ 一直固定。

## 高精度上的负矩

对固定 $x$，令 $L_1=f_{T_1,x}^1$，$m_x=\int L_1d\gamma=J_{0,x}^1\ge c$。有
$$
       \int\sqrt{L_1}\,d\gamma\ge c'e^{-\epsilon|x|^2}.
$$
确实对 $K=C_0 e^{2\epsilon |x|^2}$，用 (5)–(6)，
$$
     \int_{\{L_1>K\}} L_1\,d\gamma
          \le C e^{\epsilon |x|^2}\sqrt{m_x/K}+C\eta^{D_*}
          \le m_x/2
$$
只须 $C_0$ 充分大、格距充分小。余下部分用 $\sqrt{L_1}\ge L_1/\sqrt K$。由[反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)，因 $T/T_1=1/(2(1+r_0))$，有
$$
                 \int(f_{T,x}^1)^{-r_0}d\gamma
                              \le C e^{2 r_0\epsilon |x|^2}.
                                                                    \tag{7}
$$
此处负矩对固定 $x$ 的增长率可任意小，重要的是先用与 $x$ 的低模式协方差匹配的参考密度。

## 真实报告下的条件矩

设 $\mathcal D=\{|x|\le B\sqrt{b_\eta}\}$。只考虑此区时，用 (5)、(7) 得
$$
    \int_{\mathcal D}\varphi_\Sigma(x)\,dx
           \int \left|\frac{P_{T,x}^\rho}{f_{T,x}^1}\right|^{2p}
                                                     f_{T,x}^1d\gamma
          \le C\eta^{a'}
                                                                    \tag{8}
$$
某个 $a'>0$。确实内层 Cauchy 给 $\|P_{T,x}^\rho\|_{4p}^{2p}$ 乘 (7) 右边的平方根。取 $\epsilon$ 足够小使 $(2p+r_0)\epsilon<1/(4(1+T))$，于是额外指数被低模高斯吸收。$|x|>\alpha\sqrt{b_\eta}$ 的高斯尾给固定正幂，可付清对数因子。

真实报告下 $\mathbf1_{\mathcal D}R_{T,x}^\rho/f_{T,x}^1$ 的一次范数由 (6) 至多 $C\eta^{D_*}$。其 $2p$ 阶范数至多 $C\eta^{-k}$，因为整个比值 $f_{T,x}^\rho/f_{T,x}^1$ 是 $\rho$ 的条件期望，而 $\|\rho\|_{2p}\lesssim\eta^{-k}$，再用 (8)。两阶插值，$D_*>2pk$ 时已在 $p$ 阶有幂次小量。

最后 $\mathcal D$ 外的真实概率至多 $C_\delta e^{-c_T B^2 b_\eta}$，因为低报告的每个单位方向都是零场单位有号磁窗乘 $\sqrt T$ 再加标准高斯，按[实场全空间上界](residual.md#对齐后的亏损)取次高斯界并在固定维数用球面网。$c_T$ 不依赖 $\delta$。因此选定 $p,k,T$ 后，先取 $B$ 足够大，在 $\mathcal D$ 外用真实条件期望的 $2p$ 阶粗界仍有 $p$ 阶幂次增益。再按上面次序选择 $\epsilon,\delta,J_*$ 即完成 (1)。

此结论允许任意固定的 $T$，没有证明在 $T$ 随格距发散时仍能保留 (1) 的精度。
