# 整条路径上的相位变差与逐荷能量

取[首态相位](phasejump.md)的有限连通自由截面、原传递算子 $P$、平稳链 $(\omega_j)$ 与 $m=E_1$。现在先允许任意可测函数 $g$，满足 $|g|=1$ 及整体旋转下有荷一。沿整数步长 $n$ 观察相位变差
$$
 \theta_j=\arg\{g(\omega_{jn})\overline{g(\omega_{(j-1)n})}\},
 \qquad V_{n,N}(g)=\sum_{j=1}^N|\theta_j|,\qquad -\pi<\theta_j\le\pi .
$$
这是离散观察时刻的圆上最短弧长之和。

## 无条件的路径下界

定义
$$
 B_n=\frac4\pi\sum_{q\ge1,\ q\ {\rm 奇}}\frac{1-e^{-nE_q}}{q^2}.
$$
则在任一固定截面、任意正整数 $n,N$ 及 $0<\alpha<1/\pi$ 下，
$$
 \boxed{\qquad
 \mathbb E\exp\left[-\frac{\alpha}{1-\pi\alpha}V_{n,N}(g)\right]
 \le(1-\alpha B_n)^N\le e^{-\alpha N B_n} .
 \qquad}                                                             \tag{1}
$$
因此对 $0<b<1$，
$$
 \Pr\{V_{n,N}(g)\le(1-b)NB_n\}\le \exp[-b^2 N B_n/(4\pi)] .              \tag{2}
$$
这两个结论均不要求中性隙分离。特别是 $u=nm\to0$、$N=\lfloor1/u\rfloor$ 时，任取上述读相位的方法，都有
$$
 NB_n\ge (2/\pi)\log(1/u)-C.
$$
对每个固定 $0<c<2/\pi$，$V_{n,N}(g)< c\log(1/u)$ 的概率至多为 $C_c u^{c'}$，其中 $c'>0$ 依赖 $c$。这给出高概率下界，避免把平均变差归因于少数样本。

**证明。** 弧长函数有一致绝对收敛的 Fourier 级数
$$
 |\theta|=\frac4\pi\sum_{q\ge1,\ q\ {\rm 奇}}\frac{1-\cos(q\theta)}{q^2}
 \qquad(-\pi\le\theta\le\pi),
$$
由逐项计算 Fourier 系数可得。把 $P^n$ 的核乘上
$1-\alpha|\arg(g(\omega')\overline{g(\omega)})|$，所得算子为
$$
 L=(1-\pi\alpha/2)P^n+
 \frac{2\alpha}{\pi}\sum_{q\ge1,\ q\ {\rm 奇}}
 \frac{M_g^{-q}P^n M_g^q+M_g^q P^n M_g^{-q}}{q^2},
$$
$M_g$ 表示乘 $g$。各项均正半定并保持总荷。在中性空间，$M_g^{\pm q}$ 先将任何输入移到 $\pm q$ 空间，故 $L$ 的该块范数至多 $1-\alpha B_n$。据此
$$
 \mathbb E\prod_{j=1}^N(1-\alpha|\theta_j|)
 =\langle1,L^N 1\rangle_\pi\le (1-\alpha B_n)^N.
$$
用 $\log(1-x)\ge -x/(1-\pi\alpha)$ 于 $0\le x\le\pi\alpha$ 得 (1)。在 (1) 取 $\alpha=b/(2\pi)$ 作 Markov 比较得 (2)。

由[整数荷凸性](../lee/spectrum.md)，$E_q\ge m q$。将 $B_n$ 截至 $q\le1/u$，用 $1-e^{-uq}\ge uq-u^2 q^2/2$，正奇数的倒数和为 $\frac12\log(1/u)+O(1)$，故得对数下界。

## 近线性窗下的精确读数

这部分取一荷首态相位 $g=(\psi_1/\psi_0)/|\psi_1/\psi_0|$。沿用
$\epsilon=m/\min(1,\Delta_{0,+})$，假设有 $A\ge1,\ J\ge1$ 满足
$$
 E_q\le A m q\quad(1\le q\le J),\qquad
 \max\{1/J,\sqrt\epsilon\}\le u=nm\le1/2,\qquad N=\lfloor1/u\rfloor.
$$
则有
$$
 \boxed{\quad
 \left\|V_{n,N}(g)-
   \frac4\pi\sum_{\substack{1\le q\le 1/u\\q\ {\rm 奇}}}
                   \frac{E_q}{m q^2}\right\|_{L^2}\le C_A .
 \quad}                                                              \tag{3}
$$
此外当 $u$ 充分小时，有仅依赖 $A$ 的常数 $c_A>0$ 使
$$
 \boxed{\qquad \Pr\{\max_{1\le j\le N}|\theta_j|>c_A\}\ge c_A .\qquad} \tag{4}
$$
因此在 $\epsilon\to0$、$J\to\infty$ 时，这个相位的宏观时间步长 $m$ 趋零，取 $n=\lceil\max\{1/J,\sqrt\epsilon\}/m\rceil$ 仍有 $u\to0$，长度一的观察窗中保留非退化的角度跳变概率。任意在各原格点时刻取相同圆上值的连续插值都不可能在连续路径空间紧。

**证明。** 由[相位近似 (1)](phasejump.md)，对 $q\le 1/u$，
$$
 1-\mathbb E\cos(q\theta_1)
  = n E_q+O_A(q^2 u^2+q^2\epsilon)=nE_q+O_A(q^2 u^2).
$$
在弧长公式中，所有这些误差之和及截去的尾部均至多 $C_A u$。乘 $N$ 后得到 (3) 的均值版本，因 $|N-1/u|\le1$ 且主和至多 $C_A\log(2/u)$。

对任意有界实偶函数 $F$，将 $F(\theta_j)$ 减去平稳均值，记为 $Y_j$。一步指这里的 $n$ 层，条件均值 $H(\omega_0)=\mathbb E(Y_1\mid\omega_0)$ 为中性反射偶函数，因 $g(-\omega)=\overline{g(\omega)}$。由可逆性及 $F$ 偶性，反向条件均值相同。故
$$
 \operatorname{Cov}(Y_1,Y_{1+k})
 =\langle H,P^{(k-1)n}H\rangle_\pi
 \le e^{-(k-1)n\Delta_{0,+}}\operatorname{Var} F(\theta_1)
 \quad(k\ge1),
$$
其中 $k=1$ 取指数因子一。因 $n\Delta_{0,+}\ge u/\epsilon\ge1$，求和得
$\operatorname{Var}\sum_{j=1}^N F(\theta_j)\le C N\operatorname{Var} F(\theta_1)$。对 $F(\theta)=|\theta|$，由 $\theta^2\le C(1-\cos\theta)$ 及上式在 $q=1$ 的均值估计，右侧为 $O(1)$。这证明 (3)。

在[相位环带估计 (3)](phasejump.md)中取仅依赖 $A$ 的充分小固定半径 $a$。相应环带的概率在 $c_Au,C_Au$ 之间。以 $F$ 为该环带指示，次数和的均值至少为 $c_A$，二阶矩至多为 $C_A$，由 Cauchy 不等式得 (4)。若连续插值在 $C([0,1],S^1)$ 上紧，紧集上一致等度连续，任意长度至多 $u$ 的相位增量超过固定阈值的概率必趋零，与 (4) 矛盾。

在题设临界自由柱，若[无界纪录给出的近线性窗](../lee/spectrum.md)另有 $Rm$ 一致离零和 $\epsilon\to0$，就满足 (3)–(4) 的假设。排除这些相位跳变需要新的临界控制。仅有 (1)–(2) 对临界与有序相都成立，无从排除近线性谱。
