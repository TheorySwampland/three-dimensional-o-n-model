# 用有序点场在大方片中制备近乎确定的磁荷

**研究定理，推导待复核。** 在[宏观实时间单极乘积](orderedpower.md)的固定单侧连续理论上，$b\ne0$ 为平台子群内的任意整数，$\lambda$ 是[共同横向系数](transverse.md#结论)。在物理空间取边长 $R$ 的方片，$S=(-1/2,1/2)^2$。全体整数扇区直和上有真实能量 $H$ 及磁荷 $\boldsymbol Q$，$K=RH$。下文每一份操作都先作在给定连续理论中，不在移动的格距上直接读。

## 结论

存在两项局部制备 $C_R,N_R$，$C_R$ 升荷 $b$，$N_R$ 保荷，满足
$$
 \boxed{\begin{aligned}
       C_R^* C_R+N_R^*N_R&=1,\\
       \|N_R\Omega\|^2&=o(R^{-1}),\\
       \lim_{R\to\infty}
       R^2\big(\|H^{1/2}C_R\Omega\|^2+\|H^{1/2}N_R\Omega\|^2\big)
                         &=\tfrac12 b^2\lambda .
 \end{aligned}}                                                     \tag{1}
$$
两项均有有界的实时间导数，并且 $\|C_R\Omega-\psi_b\|\to0$，其中 $\psi_b$ 是[荷 $b$ 的零能单位向量](photon.md#一枚磁通与远处的反荷)。

可取两项都在
$\mathfrak F((-\delta_R R,\delta_R R)\times R S_{\eta_R})$，
$S_\eta=(-1/2+\eta,1/2-\eta)^2$，$0<\delta_R<\eta_R\downarrow0$。因此在 $R\mathbb Z^2$ 的不同格点平移后，互相有正的类空余量。对每份覆盖测试，真实磁通酉群在两项上分别实现 $b$ 与零的相位。特别可按[分离通道公式](kraus.md#结论)同时制备任意有限个副本。

## 任意开盒中的涂抹闭包

这里 $\mathfrak F(O)$ 仍按[内置双锥生成](strong.md#结论)。若一枚涂抹场 $B$ 的测试紧支于 $O$，则其在 $\mathcal E$ 上的闭包从属于 $\mathfrak F(O)$，即使支撑没有落在同一只内置双锥。给出域的说明。

作有限的 Gevrey 分割，将 $B$ 写成若干双锥内的 $B_i$ 之和，使所有小时间平移仍在所选双锥中。令 $X$ 是 $\mathfrak F(O)'$ 的酉元。它分别交织每个 $B_i(s)$ 的闭包，所以对 $v\in\mathcal E$、$|s|$ 充分小，有
$$
      Xv\in\operatorname{Dom}\big(\overline{B(s)^\natural}\big)^*,
         \qquad
      \big(\overline{B(s)^\natural}\big)^* Xv=X B(s)v .
$$
确实和 $\mathcal E$ 中测试向量配对后逐项相加即可。按[时间卷积伴随 (2)](strong.md#在平移后取伴随)，以小时间近似单位卷积 $Xv$ 后在 $\mathcal E$，其 $B$ 像趋于 $X B v$。用闭性和核心得 $X$ 交织 $\bar B$，也可取 $X^*$。这证明所述从属。对指定净荷的有限多项式同样成立，分配展开之后可在各个小锥内逐个因子把 $X$ 穿过去，因输入都是原域内向量或其 $X$ 像。

## 单点场的有界变换

先固定实光滑非负积分一的时间窗 $g$ 及空间窗 $h$，时间 Gevrey 阶 $\beta$，空间支在 $S_\eta$ 内，时间支在 $(-\delta/2,\delta/2)$，$0<\delta<\eta$。令 $A$ 为归一的带荷涂抹
$$
     A=\frac1{a_b}\int g(u) h(x)\mathcal M_b(Ru,Rx)\,du\,d^2 x ,
$$
取闭包。按局部支撑，以下两只收缩中只用 $B$ 作操作，$B_0$ 用于估计，
$$
      B=2 A(1+A^* A)^{-1},\qquad
      B_0=Z_b^* B=2 X(1+X^*X)^{-1},\quad X=Z_b^* A .
$$
$Z_b$ 是[中心酉元](shifted.md#中心酉元的相位)，与平移及所有涂抹闭包交换。$B$ 属于所取开盒的局部场代数，覆盖荷的相位关系由 $A$ 的闭图传递。

在共同域写 $X=1+F$，$F=F_{b,R}(g\otimes h)/a_b$，$D=(F-F^\natural)/2$。以 $O_s=\alpha_{Rs}(O)$ 表物理时间平移 $Rs$。对 $s,v$ 在给定紧段，以下估计一致，
$$
 \begin{aligned}
     B_{0,s}\Omega&=\Omega+D_s\Omega+o(R^{-1/2}),\\
     B_{0,s}^*\Omega&=\Omega-D_s\Omega+o(R^{-1/2}),\\
     (B_{0,s}^*-1)D_v\Omega&=o(R^{-1/2}).
 \end{aligned}                                                       \tag{2}
$$
确实写 $L=X^*X-1$，在 $\mathcal E$ 上是 $F+F^\natural+F^\natural F$。在该域可精确展开
$$
          B_0 u=Xu-\tfrac12 X L u+\tfrac14 B_0 L^2 u .
$$
只用标量恒等式 $2/(2+z)=1-z/2+z^2/(2(2+z))$。最后一项由收缩性，含至少两份中心化因子的各项均为[高阶小量 (1)](orderedpower.md#结论)。对 $B_0^*=2X^*(1+XX^*)^{-1}$ 同样展开。在 $\mathcal E$ 上，形式伴随属于 $X^*$ 的限制，不需假定其闭包已为整个伴随。因此输入除 $\Omega$ 外也可用 $D_v\Omega$，此时只需保留零次项。

## 平滑列及补项

取实非负积分一的光滑平均 $k$，支在 $(-\delta/2,\delta/2)$ 内。置
$$
     B'=\int k(s)B_s\,ds,\qquad Y=1-(B')^*B',
                        \qquad D'=\int k(s)D_s\,ds .
$$
$0\le Y\le1$。对每个固定阶数 $j$，有
$$
 \begin{aligned}
  \|(1+K)^j(B'\Omega-Z_b(\Omega+D'\Omega))\|
                                  &=o(R^{-1/2}),\\
  \|(1+K)^j Y\Omega\|             &=o(R^{-1/2}).
 \end{aligned}                                                       \tag{3}
$$
第一式用时间平移对 $\Omega$ 上的作用，$K$ 的幂只把 $k$ 换成其导数乘常数。第二式由 (2) 给
$$
    B_s^* B_v\Omega
       =B_{0,s}^* B_{0,v}\Omega
       =\Omega+(D_v-D_s)\Omega+o(R^{-1/2}).
$$
将两变量同时平移后仍用同一份平均，线性差逐个平移值都抵消。取任意阶共同平移导数时只须在 $k(s)k(v)$ 上求导，因此同一抵消和小量足够。

按[平滑收缩的保幺补全](../match/instrument.md#完成一个收缩列)，取
$$
                   C_R=B'(1+Y)^{1/2},\qquad N_R=Y .
$$
所需支撑、荷数及保幺性都由定义成立。在 $K$ 时间下 $B'$ 及 $Y$ 有一致有界的导数，$z\mapsto(1+z)^{1/2}$ 在谱的一份固定邻域全纯。令 $M=B'(1+\sqrt{1+Y})^{-1}$，它及其一阶导数有同样的界。因 $C_R-B'=MY$，(3) 在 $j=0,1$ 仍适用于 $C_R$。

$\|D'\Omega\|=O(R^{-1/2})$，$Z_b\Omega=\psi_b$ 能量为零，且 $D'=D_R((k*g)\otimes h)$ 用[横向腿](orderedpower.md#结论)的符号。故
$$
      C_R\Omega=\psi_b+Z_bD'\Omega+o(R^{-1/2})
                \quad\text{于 }(1+K)^{1/2}\text{ 图范数},
$$
并有 $\|N_R\Omega\|^2=o(R^{-1})$。由该处 (2)，
$$
       \lim_{R\to\infty} R^2\sum_{W=C_R,N_R}
                       \|H^{1/2} W\Omega\|^2
           =\frac{b^2\lambda}2\int
              |\widehat k(|p|)\widehat g(|p|)\widehat h(p)|^2
                                       \frac{d^2p}{(2\pi)^2}.       \tag{4}
$$
固定 $h$ 送两个时间窗趋于点，积分趋于 $\|h\|_2^2$。再令 $h$ 在二范数中趋于 $\mathbf1_S$。按 (3)–(4) 逐个固定窗取充分大的 $R$ 下限，随后阶梯选窗即可得 (1)，包含失败概率的小量及 $\psi_b$ 的范数逼近。
