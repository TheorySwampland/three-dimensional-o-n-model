# 一阶同心环展开与单色累积量

**研究推导，待复核。** 取[两套同心环](annulus.md)的场 $P$、维三方向 $z$、$X=cX^0$、$\delta$、$h,\dot h,\tau=3-h$。用[一扇固定正窗 (1)](../hitting/frequency.md#固定窗)的记号，球 $U,V$ 取在对数半径 $J=(0.65,0.73)$ 内。$v\in V$ 固定。置
$$
   M(x)=\frac{E[X(x)e^{X(B)}]}{E e^{X(B)}},\qquad x_n=e^{-n}v ,
$$
其中 $B$ 在外部 $t<n_0-2$ 有固定有界紧支非负源，内部在各 $t\in n+J$ 有
$$
    B(e^{-n}x)=G_n(x)=\sum_{j\ge1}a_j
                  \big(2+e^{\mathrm i n\theta_j}+e^{-\mathrm i n\theta_j}\big)g_j(x),
                        \qquad n\ge n_0 .
$$
$g_j$ 支于 $U$，$0\le g_j\le1$，每一测试重复无穷次，对应角稠密，所有角模 $2\pi$ 有理无关。调制系数、近共振下界及测试稠密性均照所引页。以下给 $\delta M(x_n)$ 的次序判定所需的最早频率项。

## 结论

在任意固定指数截止前，$\delta M(x_n)$ 有与[原名次展开](../hitting/frequency.md#展开和频率)相同类型的展开，由下列项组成，
$$
       e^{-(d+k\tau-h)n} e^{\mathrm i n m\cdot\theta} P_{d,k,m}(n),
       \qquad d\in\operatorname{spec}D,\quad k\ge |m|,\quad
              |m|=\sum_j|m_j| .
                                                                     \tag{1}
$$
系数是有共同次数上界的多项式，在各固定层绝对求和，$m$ 为有限支撑整数列。$d=k=0$ 的项消失。截止选在这些指数之外时，余项为该截止的指数小量。

固定 $I$ 为 $k\ge1$ 枚互异编号，$m=\mathbf1_I$。在此频率的最早可能阶 $k\tau-h$，$M(x_n)$ 的系数记为 $A_I$，没有 $n$ 的正幂。则
$$
   \boxed{\qquad
      \delta M(x_n)\text{ 在同阶同频率的多项式}
                   =(k+1)n\dot h\, A_I+D_I .
         \qquad}                                                    \tag{2}
$$
当 $\dot h=0$ 时，若存在常数 $b$ 使对每组 $I$ 都有 $D_I=b A_I$，则
$$
       \boxed{\quad
          \delta\operatorname{cum}(X(v),X(g_1),\ldots,X(g_k))
           =b\,\operatorname{cum}(X(v),X(g_1),\ldots,X(g_k)).
                          \quad}                                    \tag{3}
$$
(3) 中 $g_1,\ldots,g_k$ 任取支于 $U$ 的光滑实窗，允许重复。$\delta$ 包括磁单位的变化。

## 外部状态

固定 $a=0,1$，省去帽标，使用[保留左右真空 (4)](annulus.md#保留左右真空的坐标)的双数算子。用 $\mathbf v_n$ 记外端传到第 $n$ 片前的向量，一开始在分母除去该套计算出的整份配分，含该套的一次变分。配分常数项严格正。由[乘积的收敛](annulus.md#相乘时的收敛)，$\mathbf v_n$ 在所有固定有限矩一致有界，且
$$
             \mathbf v_{n+1}
               =\mathbf K(e^{-n\boldsymbol\tau}G_n)\mathbf v_n,
           \qquad E\mathbf v_n\longrightarrow1.                     \tag{4}
$$
确实左端配 $E$ 就是略去 $n$ 起各小窗、保留全部内空步对分子的贡献。送 $n$ 至无穷即得到此前所用的分母。取任一 $q>p>1$ 及固定 $l$，可将右边截为
$$
       \mathbf T\mathbf v_n+
       \sum_{j=1}^l\frac{e^{-jn\boldsymbol\tau}}{j!}
                   \mathbf K_{X(G_n)^j}\mathbf v_n
        +O_{L^p}\big((1+n)e^{-(l+1)n\tau}\big).
                                                                     \tag{5}
$$
这里 $\boldsymbol\tau=\tau-\xi\dot h_a$，$\dot h_0=\dot h,\dot h_1=0$，$\xi^2=0$。以任一固定 $L^q$ 界给 (5) 即可。

先展开 $\mathbf v_n$ 的普通项，再展开一次项。依[线性递推](../hitting/frequency.md#一次线性递推)的做法，指数为 $d+k\tau$，频率长度至多 $k$。说明为何一次项不需增设谱输入。写 $\mathbf T=T+\xi C$。一次项的线性递推主项仍为 $T$，不带小因子的外项 $C[\xi^0]\mathbf v_n$ 已有全部普通展开，$C1=0$。其余各项至少多一个 $\tau$，可以每次把截止提高少于 $\tau$。每次只需在旧余量中保留严格的指数余量来吸收次数多项式。在 $L^p$ 的固定谱带以上用[高带收缩 (2)](../multiplication/weak.md#固定带以上的预测)，有限低带则在 $\zeta=e^{-(d+k\tau)+\mathrm i m\cdot\theta}$ 上解
$$
                 (\zeta-T)Q(n)+\zeta(Q(n+1)-Q(n))=P(n).
$$
当 $\zeta$ 碰到谱时 $m=0$，在相应层作差分求和，只多一次幂。其余每次解只损失固定次 $|1-e^{\mathrm i m\cdot\theta}|^{-1}$。因调制系数满足[近共振求和 (4)](../hitting/frequency.md#展开和频率)，卷积及有限次求解都保留该求和。每次调用 (5) 或 $C$ 只需把输入矩阶提高到另一固定有限数。每个截止的次数和操作次数都有限。齐次余项给频率零的普通谱项，指数零系数由 (4) 固定为 $1$，一次项为零。

读探针时，第 $n$ 步用 $\mathbf K_v(e^{-n\boldsymbol\tau}G_n)$，之后乘入各后续环，左端配 $E$，最后乘 $e^{n(h+\xi\dot h_a)}$。内端各环相对于 $n$ 的振幅为 $e^{-j\boldsymbol\tau} G_{n+j}$，$j\ge1$。把共同因子 $e^{-n\boldsymbol\tau}$ 拿作复变量，按[乘积收敛](annulus.md#相乘时的收敛)可在零处一致展开。固定次系数按插入环号求和绝对收敛，因每个已选环付 $O((1+j)e^{-j\tau})$，中间空步用 (5) 的空步版即[两侧真空 (5)](annulus.md#保留左右真空的坐标)。这给 (1)，双数一次项取两套之和。$d=k=0$ 时首项为零，因为 $X(v)$ 为奇，真空及空步变分都为偶。

## 变分后的常数项

取复参数 $\zeta_j$，先不赋双数一次项。对 $J'\subseteq I$ 记 $\zeta_{J'}=\prod_{j\in J'}\zeta_j$，且
$$
         \mathbf K_{J'}=\mathbf K_{\prod_{j\in J'}X(g_j)},\qquad
         \mathbf K_{v,J'}=\mathbf K_{X(v)\prod_{j\in J'}X(g_j)}.
$$
定义
$$
 \begin{aligned}
        \mathbf V_\varnothing&=1,\\
        \mathbf V_{J'}&=(\zeta_{J'}-\mathbf T)^{-1}
              \sum_{\varnothing\ne A\subseteq J'}
                       \mathbf K_A\mathbf V_{J'\setminus A}
                    \qquad(J'\ne\varnothing).
 \end{aligned}                                                       \tag{6}
$$
对 $C'\subseteq I$ 定义内端泛函 $\mathbf L_{C'}(w)$。$C'=\varnothing$ 时取 $Ew$。否则遍历所有整数 $\ell_j\ge1$，$j\in C'$，令 $A_d=\{j\in C':\ell_j=d\}$，$l=\max_{C'}\ell_j$。置
$$
   \mathbf L_{C'}(w)=
      \sum_{\ell}\left(\prod_{j\in C'}\zeta_j^{\ell_j}\right)
                    E\,\mathbf K_{A_l}\cdots\mathbf K_{A_1}w,\qquad
   \boldsymbol\Psi_I(\zeta)=
      \sum_{J'\sqcup A\sqcup C'=I}
           \mathbf L_{C'}(\mathbf K_{v,A}\mathbf V_{J'}).
                                                                     \tag{7}
$$
空档按 $\mathbf K_\varnothing=\mathbf T$。由空步界及每一插入对任意 $L^q\to L^p$、$q>p>1$ 的界，内端级数在 $|\zeta_j|<1$ 局部绝对收敛。预解式按
$$
           (\zeta-\mathbf T)^{-1}
             =(\zeta-T)^{-1}+
                  \xi(\zeta-T)^{-1}C(\zeta-T)^{-1}
$$
使用。普通预解式在 $\zeta\ne0$ 于每个 $L^p$ 亚纯，因高带先用幂级数，低带有限，见上节。故 (6)–(7) 在 $0<|\zeta_j|<1$ 上亚纯，可能的极面仍只在 $\zeta_{J'}=e^{-d}$。

对 $m=\mathbf1_I$ 在 (1) 的最早阶，要从真空起恰用全部编号各一次并取正号。由 (5) 的归纳，最早项的整个式子为
$$
       \Big(\prod_{j\in I}a_j\Big)
         e^{n(h+\xi\dot h_a)}
                \Big(\prod_{j\in I}\boldsymbol\zeta_j\Big)^n
                            \boldsymbol\Psi_I(\boldsymbol\zeta),
        \qquad
        \boldsymbol\zeta_j=e^{-\tau+\mathrm i\theta_j}(1+\xi\dot h_a).
                                                                     \tag{8}
$$
确实在每次新添非空编号集 $A$ 时，指数展开的 $|A|!$ 与排列抵消，外端方程是 (6)，内端各编号落在探针步或较内的指定步给 (7)。中间任何非空子集的角和都不是零模 $2\pi$，所以解预解式时无需差分求和。将 $\boldsymbol\zeta_j$ 的一次项纳入 (6)，已经包含 (5) 中振幅的 $n$ 因子。由非共振的多项式解唯一性，没有其它 $n$ 幂。两套的普通项是同一个实际 $M(x_n)$，故对应 $A_I$ 相同。取一次项相加，(8) 中只在第零套有显式指数变化，给 (2)。

设 $\dot h=0$。按每个固定窗的不同编号改变 $\theta_j$，角在圆上稠密。去掉共同非零因子 $\prod a_j$，$D_I=b A_I$ 意即
$$
             \sum_{a=0,1}[\xi]\boldsymbol\Psi_I^{(a)}
                         =b[\xi^0]\boldsymbol\Psi_I^{(0)} .
                                                                     \tag{9}
$$
这在各参数模为 $e^{-\tau}$ 的一小片避极面处由连续性成立，逐变量解析延拓给整个乘积域的亚纯等式。

在 $e^{-h/k}<|\zeta_j|<1$ 的环域取 Laurent 常数项。所有非空子集参数都在 $e^{-h}<|\zeta_{J'}|<1$。由于 (4) 的真空不变，
$$
       (\zeta-\mathbf T)^{-1}
                =-\sum_{\ell\ge0}\zeta^\ell\Pi
                         +\sum_{\ell\ge0}
                            \zeta^{-\ell-1}\mathbf T^\ell(1-\Pi).
$$
由 (5) 的空步版两行均局部绝对收敛。对任一互异编号组，(6) 中最外一步选入的 $A$ 只在该预解式中出现，取常数项必须先取 $-\Pi$。故 $[\zeta^0]\mathbf V_{J'}=c_{J'}1$，其中
$$
      c_\varnothing=1,\qquad
      c_{J'}=-\sum_{\varnothing\ne A\subseteq J'}
                        (E\mathbf K_A1)c_{J'\setminus A}.
$$
(7) 中内端若非空就有只出现正幂的变量。最终
$$
        [\zeta^0]\boldsymbol\Psi_I=
                \sum_{J'\subseteq I} c_{J'} E\mathbf K_{v,I\setminus J'}1 .
$$
这正是以各份 $E\mathbf K_A1$ 和 $E\mathbf K_{v,A}1$ 为矩时，带一枚探针的连通系数，因 $c_{J'}$ 给指数生成函数倒数的系数。其普通项即普通累积量。两套的一次项相加，按[单环真空矩 (6)](annulus.md#保留左右真空的坐标)，遍历全部 $Z$ 位置且恰扣一次参考项，故给所需 $\delta$ 变分。在 (9) 取常数项即得 (3)。按窗的稠密性及线性恢复任意光滑窗，(2) 的单环算子界已给每阶所需的连续性。
