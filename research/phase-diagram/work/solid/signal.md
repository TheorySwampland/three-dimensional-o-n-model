# 任意外荷和逐份方向记录下的相位模界

研究推导，待复核。续[符号记录](binary.md)与[高斯方向](gaussian.md)。证明两类逐份上界。一类用于任意相位，包括绕孔奇偶，另一类给每份记录上的整个净流协方差矩阵下界。允许所有键同时读取，允许挑选任意小概率的记录。

## 结论

有限连通零场铁磁 XY 图，$0<J_e\le B$。物理流的净数为 $I$，外荷为任意中性整数表 $p$。对实相位 $A$ 和对称矩阵序，记
$$
          D_J(A)=\mathbb E_0 e^{\mathrm i A\cdot I}>0,\qquad
                       \mathcal C_J=\mathbb E_0 II^{\mathsf T}.
$$
下标 $\ell$ 表在每条键的 Bessel 权上另乘
$\prod_j\operatorname{sech}(\ell_{ej} I_e)$ 后按真空归一。每条键可给任意有限多个方向符号，给定 $I$ 后条件独立，
$$
         \Pr(Y_{ej}=y\mid I)
                =\frac{\exp(\ell_{ej} y I_e)}
                              {2\cosh(\ell_{ej} I_e)},\qquad
                       y=\pm1,\quad 0\le\ell_{ej}\le1.
$$
取 $\lambda_e=\sum_j\ell_{ej}$、$b_e=\sum_j\ell_{ej}^2$。存在只依赖 $B$ 的 $c,C>0$，对每份记录都有
$$
 \boxed{\begin{aligned}
    |\mathbb E_p[e^{\mathrm i A\cdot I}\mid Y]|
       &\le D_{J,\ell}(A)\le D_{J\exp(-C\lambda)}(A),\\
    \operatorname{Cov}_p(I\mid Y)
       &\succeq\mathcal C_{J,\ell}\succeq\mathcal C_{J\exp(-C\lambda)} .
 \end{aligned}}                                                     \tag{1}
$$
指数按键取。中间量还有另一侧的比较
$$
        D_{J\exp(-c b)}(A)\le D_{J,\ell}(A),\qquad
               \mathcal C_{J\exp(-c b)}\succeq\mathcal C_{J,\ell}.
                                                                    \tag{2}
$$
特别地，第一行的第一步和第二行的第一步允许把 $\sum_j \ell_{ej}Y_{ej}$ 换成**任意**实偏移 $h_e$。此时左侧直接按外荷 $p$、权另乘 $e^{h\cdot I}\prod_{ej}\operatorname{sech}(\ell_{ej}I_e)$ 的净流律计算。即使完全不加阻尼，改变外荷和加任意实偏移也不会使净流线性统计量的方差小于原真空方差。

若下一次读哪一条键及其精度由此前符号和独立随机数决定，则对每条终止的记录，上述结论沿该记录实际用过的各参数成立。若各键精度总和有确定上界，(1) 最右侧可以用该上界，进一步忘掉部分记录仍成立。前者因给定具体历史时，观测核中选择下一步的额外因子不依赖流。后者用三角不等式及条件方差公式。

## 固定任意实偏移

按[每份真实记录](binary.md#每份真实记录)将单键 Bessel 权和所有阻尼合并成独立先验的整数高斯权 $v_e^{I_e^2}$，$0<v_e<1$。固定 $v$ 后用[有源实偏移的模界 (3)](gaussian.md#整数高斯流的实偏移)，上界为该 $v$ 的无荷无偏移相位比 $D_v(A)$。这是随 $v$ 逐键不增的函数。按真空配分乘权的 $v$ 满足格条件，见[两个平方公式](../xy/cable.md#整数高斯流的两个平方公式)。实际有源有偏移配分相对该真空配分的比随 $v$ 不减，由[未读时钟](likelihood.md#未给时钟的键)即得。因此对 $v$ 积分再用正关联，模的上界至多是 $D_{J,\ell}(A)$。无论有无偏移，配分及所有矩在有限图上有限，因单边 Bessel 系数有阶乘尾。

## 相位的单键响应

允许先加[对称相位噪声](../erosion/phase.md#有限图上的相位)，即中心高斯和独立对称 Poisson 跳及其极限。现取一份无荷无偏移真空流 $n$，期望写作 $\mathbb E$。记
$$
 \begin{aligned}
  X&=e^{\mathrm i A\cdot n},\qquad D=\mathbb E X>0,\qquad
       \rho(v)=\mathbb E\cos(v\cdot n),\\
  R(v)&=\mathbb E[X\cos(v\cdot n)]/D-\rho(v),\qquad
       r(v)=R(v)/\rho(v),\\
  Q_e&=-J_e\partial_{J_e}\log D,\qquad
       E_e=\mathbb E|n_e|-\mathbb E[X|n_e|]/D .
 \end{aligned}
$$
$X$ 乘权后无须是概率。下式均用共同相位噪声，微分时固定噪声，
$$
 \begin{aligned}
   &R(v)\ge0,\qquad Q_e\ge0,\qquad c_B Q_e\le E_e\le C_B Q_e,\\
   &|r(u+w)-r(u-w)|
      \le\sqrt{R(2u)R(2w)}/[\rho(u+w)\rho(u-w)] .
 \end{aligned}                                                       \tag{3}
$$

为证，另取独立同律的 $m$，两列净数记为 $\sigma=n+m,\ \xi=n-m$。用[共同记录的展开 (4)](../erosion/phase.md#两列定向和共同记录)。此次两列散度均为零，各列另乘 $\exp(\mathrm i A\cdot\sigma/2)$ 或 $\exp(\mathrm i A\cdot\xi/2)$。这恰好因 $X$ 而来。沿用该处的 $[\cdot]$、$C_k$、$O_v$ 及 $L_l$ 记号，但将 $L_l$ 中外荷置零并将其角变量从 $\nabla\theta+Y'$ 改为 $\nabla\theta+Y'+A/2$，所得实泛函记为 $L_l^A$，$Y'$ 为该处每列使用的随机角偏移。于是
$$
 \begin{aligned}
      Z_0^2 D&=[|L_l^A(C_k)|^2],\\
      Z_0^2 D Q_e&=[k_e|L_l^A(\sin x_e\,C_{k-\mathbf e})|^2],\\
      Z_0^2 D R(v)&=2[|L_l^A(O_v C_k)|^2].
 \end{aligned}                                                       \tag{4}
$$
确实，插入某支箭的方向号后，每列的复数因子为纯虚，因此两列乘积的负号由 $Q_e$ 定义中的负号抵消。类似地，
$$
  -2\mathbb E[X\sin(u\cdot\sigma)\sin(w\cdot\xi)]/D
        =\rho(u+w)\rho(u-w)\,[r(u+w)-r(u-w)]
$$
是正半定核，对角为 $R(2u)$。右侧展开用 $m$ 的反向对称。由 Cauchy 得到 (3) 末行。

积分 $R(t\mathbf e)/(1-\cos t)$，用周期归一测度即得 $E_e$。在 (4) 中完全沿用[单变量平移和幂级数权 (5)、(6)](../erosion/phase.md#单变量的两种平移)，给出 $E_e\le C_B Q_e$。该处平方和估计逐个 $l$ 只要求 $L_l^A$ 与 $k$ 无关。反向用[绝对净数的反向比较](binary.md#绝对净数的反向比较)中的 Bessel 微分和部分 Fourier 和上界。这里两种泛函的差换成 $\mathbb E[\cdot]-\mathbb E[X\,\cdot]/D$，其作用在 $\cos(tn_e)$ 上仍恰为 $-R(t\mathbf e)$。证明只用这个符号和矩的可积性。故 (3) 全部成立。有限噪声的极限用逐点收敛及 Bessel 支配。

## 调温和厚方环

单键 $e$ 上有 $e^{-2B}\le\rho(t\mathbf e)\le1$，来自改变一条键相位的配分比较。由 (3) 逐步使用[小角区间估计和阻尼核](binary.md#小角区间支付的比例)，得到
$$
   c_B\ell_{ej}\,Q_e\le
        \partial_{\ell_{ej}}\log D
      =\int_{\mathbb R}R(t\mathbf e)K_{\ell_{ej}}(t)\,dt
                \le C_B Q_e .
$$
令每个参数从零增到指定值，并如[阻尼与调温](binary.md#阻尼与调温)同时将该键的对数强度以 $C_B$ 或 $c_B\ell_{ej}$ 的速度恢复，即得 (1)、(2) 的相位比较。对相位取 $A=t w$，用任意实 $w$ 及
$$
      |\mathbb E e^{\mathrm i t w\cdot I}|
           =1-\tfrac12 t^2\operatorname{Var}(w\cdot I)+o(t^2)
$$
即得全部矩阵比较。

在三维最近邻[厚方环 (7)](../secondaxis/annulus.md#任意绕角)的正下密度二进尺度上，若 $\beta>\beta_\chi$，则可取固定 $\epsilon>0$ 使 $\beta e^{-C\epsilon}\ge\beta_\chi$。只要每条环内键实际精度总和不超过 $\epsilon$，对每份符号记录以及任意外荷、任意实偏移，
$$
                  |\mathbb E_p[e^{\mathrm i t W}\mid Y]|
                                    \le e^{-c(1-\cos t)}
$$
其中 $W$ 是切口净数。每份记录上猜测 $W$ 奇偶的最小错误概率至少 $(1-e^{-2c})/2$。还可给出全部环外净数，因它们只在环内引入确定外荷。此处的方向记录没有同时披露时钟。
