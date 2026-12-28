# 两个分位数相离时，真角样本中的所有活跃盒只有同一枚内点

**原格研究推导，待复核。** 取[同时选两份中位数](../extended/quantile.md)的实际反例列和一枚已见的三次底荷 $\chi$，用 $P$ 记真格概率。考察沿所选列
$$
                             M/N\longrightarrow\infty .
$$
下文保留原始的维数三和底能三。均用真角，未在磁聚点的角律上改条件。先送原格，再缩点和送远点。另有一次改变物理单位的极限和一次近满盒极限，都在前三步以后。用共同超滤写 $\lim$。

## 共同单位

可以在原单位外再取一列趋于无穷的固定倍率，在新单位下用两份共同正数 $T,N'$，有 $T\asymp M$，$N'/T\to0$。以下改记 $N'$ 为 $N$。取任一有理轴向立方盒 $C$，半宽 $r_C$，$v_C=|C|/8=r_C^3$。真壁写作 $S_C$。用同一份远共轭点 $Y$，取
$$
 \begin{split}
     F_C^\lambda&=\frac{v_C}{|C_\lambda|}
                       \int_{C_\lambda} E_P[Z(x)\mid S_C]\,d^3x ,
       &G_C&=v_C^{-1} E_P[Y\mid S_C],\\
     d\pi_C&= F_C^\lambda G_C\,dP,\qquad
       &g_C&=G_C/N ,
 \end{split}                                                       \tag{1}
$$
其中 $C_\lambda$ 是同心缩小 $\lambda$ 倍的盒，$Z$ 是 $\chi$ 的正点制备。$\pi_C$ 是全样本上的权，给定壁后盒内仍用原条件核。$\lambda\uparrow1$ 放在全部别的极限以后。每只固定盒有
$$
       \lim\pi_C(1)=1,\qquad
       F_C^\lambda/T\longrightarrow1\quad(\pi_C),\qquad
       \lim_{K\to\infty}\lim\pi_C\{g_C\notin[1/K,K]\}=0 .            \tag{2}
$$
最后一式可依赖盒。需同时使用多只盒时，所有 $G_C$ 用同一位置、同一份 $Y$，使嵌套条件期望在每格上精确相容。

核实这次换单位。沿[中位数的离散时刻 (7)](../extended/quantile.md#一个长块和一个中间位置)取充分大的整数 $B$ 作倍率，固定整数 $j$ 后取
$$
                    d_j=\lim\big(\log n(t_{i_0+j})-
                                             \log n(t_{i_0})\big).
$$
有 $|d_j|\le C(1+|j|)$，$d_{j+1}-d_j\ge-C$，故在 $[0,4J]$ 上总变差至多 $C'J$。如该页区间选取法，可在 $j\in[J,2J]$ 选一列位置，使到两边各 $J/2$ 步的任一增量均满足 $|d_{j+k}-d_j|\le C''(1+|k|)$。取 $B^j$ 作新单位，$N'=n(t_{i_0+j})$。对每一固定 $j$，这只把旧 $N$ 乘有限正数，故外层送 $j$ 时仍有 $N'/M\to0$。按该页[两个尾界](../extended/quantile.md#两种尾)，新单位下中心两端律的 $G_C/N'$ 在每只固定同心立方盒上仍紧且紧离零。非 $B$ 整数幂半径由该页 (4) 在两侧各留一个任意大的固定倍率，再如原文估尾。中心平移只改远点相对位置，在送远的极限不变，见[外点的强对偶](../pairball/exterior.md#作为内壁上的强对偶界)。这次 $j$ 的选择不改变中心端共同归一。由[截幅逆矩 (8)](../extended/quantile.md#可直接进入近满盒的平均)和[近满盒集中 (2)](../pulse/cube.md#结论)，取 $T=M/a_*$，得 (2) 的第二项。

对 $x$ 在 $C$ 的紧内盒，选以 $x$ 为心的一小一大两只立方盒 $A\Subset C\Subset D$，半宽可不随 $x$ 变。用联合正权 $Z(x)Y\,dP$。消去一端和条件期望给
$$
              E[G_A/G_C]\le v_C/v_A+o(1),\qquad
              E[G_C/G_D]\le v_D/v_C+o(1).
$$
这里期望带所写正权，零分母的商按零，正权不见零分母。于是 $G_C/N'$ 在各严格内点的两端律下也紧且紧离零，紧内盒上一致。取平均时删去近边薄层只损失其相对体积，因两点总配对趋一且对紧位置一致。由真壁分隔这就是 (2) 末项。下文只需可数多个位置和有限次近似，格坐标和体积取整同[母盒铺盒](../pulse/cube.md#把小盒铺至母盒的大部分)。

## 真律放大与活跃事件

记
$$
        D_C=\{|F_C^\lambda/T-1|\le 1/2\},\qquad
        H_C=\{D_C=1,\quad 0<g_C<\infty\}.
$$
$D_C$ 为原格事件，亦以 $D_C$ 记其指标。$H_C$ 在极限记录上定义。将所有 $(D_C,g_C)$ 记在可数乘积空间 $\big(\{0,1\}\times[0,\infty]\big)^{\mathscr C}$，$\mathscr C$ 是有理立方盒族。可再添可数个有界真格读数，各自注明支撑。存在 $\sigma$ 有限测度 $\nu$，支在 $\bigcup_C H_C$，在每个 $H_C$ 上与 $\pi_C$ 的联合弱极限 $\bar\pi_C$ 等价，且
$$
              \boxed{\qquad d\bar\pi_C=\mathbf1_{H_C}g_C\,d\nu .
                     \qquad}                                      \tag{3}
$$
$\bar\pi_C$ 是概率。这里 $\nu$ 只在上述部分读作 $TN\,P$ 的极限，未断言 $TN P(D_C)$ 有界。

为此用 $w_C=D_Cg_C/(1+g_C)$。由 (2)，$TN w_C\,dP$ 的弱极限为 $d\tau_C=(1+g_C)^{-1}d\bar\pi_C$，因 $D_C$ 内 $T/F_C^\lambda\le2$ 且依概率趋一。故 $\tau_C$ 支在 $H_C$。对任意 $A,C$ 有 $w_A\,d\tau_C=w_C\,d\tau_A$，两边都是 $\lim TN w_A w_C\,dP$。在 $H_C$ 上除以 $w_C$ 即得可相容拼合的 (3)。每块再截 $1/K\le g_C\le K$ 后质量有限。

## 已有一只母盒

对每一对 $A\Subset C$，有
$$
       \boxed{\qquad
                \bar\pi_C(H_A)=v_A/v_C,\qquad
                \bar\pi_C(D_A=1,\ H_A^c)=0 .
               \qquad}                                             \tag{4}
$$
先由 (2) 写
$$
 \pi_C(D_A)
     = E_P[T D_C D_A G_C]+o(1)
     = E_P[D_C D_A F_A^\lambda G_C]+o(1) .
$$
第一处误差用 $\pi_C$ 的集中。第二处可先在差的绝对值中去掉 $D_C$，将 $G_C$ 换回 $Y/v_C$，再换为 $(v_A/v_C)G_A$，故按 $\pi_A$ 在 $D_A$ 上的集中趋零。右端的 $D_A$ 可同理撤去。剩下
$$
           E_P[D_C F_A^\lambda G_C]
               = \frac{v_A}{v_C |A_\lambda|}
                        \int_{A_\lambda} E_P[Z(x)Y D_C]\,d^3x .
$$
这趋于 $v_A/v_C$。去掉 $D_C$ 时的损失至多 $(v_A/v_C)(|C_\lambda|/|A_\lambda|)\pi_C(D_C^c)$，因为最终 $A_\lambda\subset C_\lambda$。总质量按分离两端的归一。保留任意 $g_A$ 的尾事件时，在第一次替换后直接去掉 $D_C$，以 $T D_A\le2F_A^\lambda$ 上盖，得到 $(2v_A/v_C)\pi_A$ 对应尾的上界，故 (4) 成立。

若 $A,B$ 闭包互离，
$$
          \nu\{D_A=D_B=1\}=0 .                                     \tag{5}
$$
确实 $T^2 P(D_A D_B)\le4 E_P[F_A^\lambda F_B^\lambda]\le C_{A,B}$，按[分离盒配对](../pulse/shape.md#分离的长方体检验)把两内点还原后有正距。换成 $TN$ 的倍率趋零。对每个 $\tau_C$ 使用 $w_C\le1$ 即得。这里正用 $N/T\to0$，没有给 $T^2P$ 下的同一结论。

## 一枚实际位置

有可测的 $X\in\mathbb R^3$，在 $\nu$ 几乎每个样本上，
$$
    \boxed{\begin{gathered}
      H_C\ \Longrightarrow\ X\in C^\circ,\qquad
           \bar\pi_C(X\in dx)=\mathbf1_{C^\circ}(x)\,d^3x/|C|,\\
      H_C,\ A\Subset C\ \Longrightarrow\
             \mathbf1_{H_A}=D_A=\mathbf1_{\{X\in A^\circ\}} .
    \end{gathered}}                                                 \tag{6}
$$
先在 $\bar\pi_C$ 下，由 (4)–(5)，在 $C^\circ$ 内若干闭包互离的有理小立方盒中，命中一只的概率恰为总相对体积。选第 $n$ 批最大边长不超过 $2^{-n}$，漏体积比例不超过 $2^{-n}$。几乎处处最终每一批都有命中。各批所中盒的闭包两两相交，故中心是 Cauchy 列。由这些中心的体积 Riemann 和，极限 $X$ 在 $C$ 内均匀，亦不碰任何有理盒边。对任一固定 $A\Subset C$，若 $D_A=1$，则 $X\in\overline A$，仍用 (5)。由 (4) 与均匀分布可反推等号。最后由 (3) 换到 $\nu$ 的各块。若两只母盒同时命中，两批任意细的命中子盒仍两两不分离，故所得点相同。依固定枚举取第一只母盒即给可测选择。对所有有理盒的结论可以同时用。

更一般地，在 $\nu$ 下即使只知 $D_A=1$，也必有 $X\in A^\circ$，因为可在任一活跃母盒中取趋于 $X$ 的子盒。尚未得到反向的全域命题。每个样本的活跃盒族在含 $X$ 的盒中向下封闭，本文只对严格包含作此断言。活跃盒在某次扩大后消失的可能性留在[向外的预测](occupancy.md)。
