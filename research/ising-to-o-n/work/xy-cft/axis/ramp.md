# 几何伸缩导数与零横频磁化差

**条件推导，待复核。** 固定三维最近邻零场自由 XY 的 $\beta_\chi$。以下将[轴上几何伸缩导数的符号](../recurrent/ramp.md)接到[相邻平面磁化差](determinant.md)。两种频谱本来不同。用质量谱的一次明确加权，可把时间正能量上的条件降为平面差的实 Fourier 谱上的条件。纯幂结论**不再要求振幅返回**。只须相同的两端指数，或仅有方差归一的场形单向复返。下面的符号本身仍待证明。

## 频率权重

取一个非零磁极限，其二点无接触项。记 $\mu$ 为按[三维质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)推到质量 $m$ 后的正测度。吸收常数后，实时间正能量轴的一次磁谱密度和欧氏平面法向的差分谱分别为
$$
 \begin{aligned}
     w(E)&=\int_{[0,E]}d\mu(m),\\
     h(E)&=E^2\Phi(E^2)=\int\frac{E^2}{E^2+m^2}d\mu(m),
                        \qquad E>0 .
 \end{aligned}
$$
后者由原格 $h_{\rm lat}(\omega)=(2-2\cos\omega)F(\omega)$ 在同一格距列按比值取得，即
$$
         \frac{h_{\rm lat}(E/R)}{h_{\rm lat}(1/R)}
                    \longrightarrow\frac{h(E)}{h(1)} .
$$
这是[轴谱极限](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)的直接换元，$R$ 为逆格距。频率 $E$ 取正紧段时局部一致。上式与下文的符号检验均不依赖场的正常数倍。

对实窗 $k\in C_c^\infty((0,\infty))$ 写 $f(E)=\int k(t)e^{itE}dt$，置
$$
              I_h(k)=\int_0^\infty E h(E)
                           \Im(\overline{f(E)}f'(E))dE .
$$
[正时间轴检验](../recurrent/ramp.md#结论)用的是 $I_w(k)$。因为
$$
            h(E)=\int_0^\infty\frac{2u}{(1+u^2)^2}w(Eu)\,du ,         \tag{1}
$$
对所有实正时间窗的 $I_w\ge0$ 蕴含对所有这些窗的
$$
                         \boxed{\quad I_h(k)\ge0.\quad}              \tag{2}
$$
确实，(1) 交换两个正积分即可。再令 $v=Eu$ 及 $f_u(v)=f(v/u)$，(2) 左侧是相应 $I_w$ 以 $2\,du/(1+u^2)^2$ 积分。绝对收敛由 $h(E)\le h(1)\max(1,E^2)$ 保证。

本页假设 (2)。以下任一条件足以推出 $\Phi(x)=C x^{-p/2}$。

* 两端有同一指数 $h(E)=E^{2-p+o(1)}$。特别可取[双向严格指数](../../non-gaussianity/recurrence/strict.md)的原非高斯场。此处 $1<p<2$ 时，$w(E)=E^{2-p+o(1)}$，由 (1) 即得 $h$ 的同式。
* 有一列 $s_j$，$|s_j|\to\infty$，使 $h(e^{s_j}E)/h(e^{s_j})\to h(E)/h(1)$。这只要求二点的归一形状返回一次，极限指数 $p$ 由证明给出。场律复返且二点无接触时，按[谱的恢复](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)即有这条条件。

## 半平面因子

写
$$
        L(t)=\log h(e^t),\quad m_0(t)=t+L(t),\quad
        K(t)=\log\coth(|t|/2).
$$
$0\le L'\le2$，且 $L$ 的一切正阶导数有界。对单个核 $1/(1+m^2e^{-2t})$ 的各阶导数均受原核固定倍数控制，先积分再取对数即得。对 $\Im z>0$ 令
$$
     O(z)=\exp\left\{-\frac{i}{2\pi}\int_\mathbb R
            \left(\frac1{u-z}-\frac{u}{1+u^2}\right)
                                  m_0(\log|u|)du\right\}.
$$
实部的 Poisson 积分给 $|O(E)|^2=E h(E)$，$O(-\bar z)=\overline{O(z)}$。取上述对数固定的辐角，在正实轴写 $\theta(t)=\arg O(e^t)$。合并正负实轴，再用 $\partial_u\log|(u-E)/(u+E)|=2E/(u^2-E^2)$ 分部得
$$
           \theta(t)=-\frac1{2\pi}\int_\mathbb R
                         K(v)m_0'(t+v)dv .                            \tag{3}
$$
对 $u=E$ 的对数奇点，左右去掉相同长度小段，分部的两个边界项之差为 $O(\delta|\log\delta|)$。$K$ 可积且有指数尾，故 $\theta$ 及各阶导数有界。特别 $O$ 的实轴边值在零点外光滑。由 $m_0$ 一致 Lipschitz 及下上半轴的 Poisson 积分换元，有
$$
       \big|2\log|O(z)|-m_0(\log|z|)\big|\le C .
$$
这里用 $\log|u|$ 的绝对值对上半单位圆弧对应的 Poisson 核有一致积分界。故 $O$ 及倒数至多在零点和无穷有多项式增长。

给定 $T\ge1$ 和 $a\in\mathbb R$，考虑
$$
     G_{T,a}(z)=\exp[-(\log(-iz)-a)^2/T^2],
$$
其中 $\log$ 在右半平面取主值。允许 $G$ 为这些函数的有限实线性组合。则 $f=G/O$ 在实轴是 Schwartz 函数，$f(-E)=\overline{f(E)}$，其逆变换是实过去或未来两个方向中指定的**未来窗**。具体地，在对数坐标上 (3) 给任意阶导数的界，$G$ 在零点和无穷压过任意幂，得到实轴 Schwartz 性。在上半平面内，$G/O$ 一致快于任意幂衰减，逆变换积分对负时间可向上移线到零。所得窗在时间零平坦。故可在时间正半轴平滑截掉零点和无穷，在 Schwartz 拓扑用 (2) 允许的窗逼近。令 $Y(t)=G(e^t)$，则 (2) 化为
$$
       J(Y)=\int_\mathbb R
                [\Im(\overline Y Y')-\theta'(t)|Y|^2]dt\ \ge0.       \tag{4}
$$
也可直接只要求这些测试的 (4)，所需的 $h$ 本身由原格正实频率读数确定。

## 宽窗与一枚窄窗

写 $Y_T(t)=G_{T,0}(e^t)$，$P_a(t)=G_{1,a}(e^t)$。有
$$
      J(Y_T)=\frac{\pi}{T^2}\int |Y_T|^2dt
                         +\int \theta(t)(|Y_T|^2)'dt=O(1) .          \tag{5}
$$
第一项为 $O(1/T)$，第二项由 $\theta$ 有界。在两端指数相同的条件下，置 $U(t)=m_0(t)-(3-p)t=o(|t|)$，则第二项等于
$$
          \frac1{2\pi}\int (K*U)(t)(|Y_T|^2)''dt=o(1),
$$
因为 (3) 的常数部分消失，$K*U=o(|t|)$，再以 $t/T$ 换元。至此只用了两端指数相同，没有振幅取列。

以 $J(Y,P)$ 表示实极化。分部后令 $T\to\infty$，
$$
        J(Y_T,P_a)\longrightarrow
                          -(\theta'*\rho)(a),\qquad
        \rho(t)=e^{\pi^2/4-t^2}\cos(\pi t).                           \tag{6}
$$
确实两项含一阶导数的极化合为 $\int\Im(\overline{P_a}Y_T')dt$，极限为零，另项用有界支配。由 (4) 的 Cauchy–Schwarz 不等式，在第一种条件下，(5) 已给 $\theta'*\rho=0$。这段只检验 $Y_T+\lambda P_a$，不用一整套交叉的窄窗。

在第二种条件下，可以不知任何两端指数。对有限组满足相互距离至少一的 $a_j$，窄窗有
$$
                J\left(\sum c_jP_{a_j}\right)\le C\sum c_j^2.
$$
只需用 $\theta'$ 有界以及高斯窗和一阶导数的内积绝对值至多 $C e^{-|a_j-a_k|^2/4}$。对 (5) 及此式用 (4) 的 Cauchy–Schwarz，再送 $T\to\infty$，得
$$
                     \sum_j |(\theta'*\rho)(a_j)|^2\le C .
$$
所以 $\theta'*\rho$ 在任一无穷端均趋零。另一方面，若 $L(t+s_j)-L(s_j)\to L(t)-L(0)$，由一致导数界，正阶导数在每一紧段也收敛。经 (3) 和 (6)，$\theta'*\rho$ 复返，故必恒为零。

最后 $\rho$ 的 Fourier 变换为两个严格正高斯函数之和。由
$$
            K(v)=2\sum_{\substack{n\ge1\\ n\text{ 奇}}}
                               \frac{e^{-n|v|}}{n}
$$
可知其 Fourier 变换为 $\sum_{n\ {\rm 奇}}4/(n^2+\xi^2)>0$。在温和分布上逐个紧频段除去两个光滑乘子，(3) 给 $L''=0$。于是 $h(E)=c E^{2-p}$，$0\le p\le2$。无接触排除 $p=0$，有指定两端指数时只能是该指数。在原非高斯严格指数的样本上，旋转和 Laplace 变换给 $G(x)=C |x|^{p-3}$。

本页没有由协方差正定性推出 (4)。额外要求的是实时间几何伸缩的一侧符号。若只测 (4) 的指定试窗，它已经把 [Toeplitz 行列式](determinant.md) 所用的零横频数据与[磁腿角比较](../recurrent/derivative.md)相接，仍未取得全磁词的伸缩下界。
