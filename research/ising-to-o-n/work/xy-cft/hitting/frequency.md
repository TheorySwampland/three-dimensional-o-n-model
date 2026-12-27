# 一扇固定正窗内的不同频率

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取任一[伸缩不动磁聚点](../comparison/fixed.md#从直臂到共形不动场)的第一实色 $X$，允许任意固定正的场单位。写
$$
             E[X(x)X(y)]=C_X|x-y|^{-2h},\qquad
                       \tau=3-h,\qquad 1/2<h<3/4 .
$$
用[球面芽的分隔及径向等距](../multiplication/germ.md#共形时传到能量)、[全尺度有限带](../multiplication/uniform.md#结论)及[每个有限带的真球矩 (2)](../oddgain/fixed.md#有限带在真球上的矩)。本页取实指数，未使用首根单性。

在越来越小的同心环上，以不同频率调制同一扇非负窗。对该窗下的一腿磁化，每个指定频率和第一次可能出现的系数，可由离散径向演化精确计算。把各频率的参数延到复域，取一圈上的常数项，就得到未加场的连通磁矩。以下只对每个固定次数分别作延拓。

## 固定窗

置 $S=\{e^{-1}<|x|<1\}$，取非空开球 $U,V\Subset S$，闭包互离。取可数个非零 $0\le g_j\le1$，均为紧支于 $U$ 的光滑窗。可以从一列一致稠密的此类测试取值，使每一扇都重复无穷多次。选 $\theta_j\in(0,2\pi)$ 满足以下两项。

* $1,\theta_1/(2\pi),\theta_2/(2\pi),\ldots$ 在有理数上线性无关。
* 对每一扇重复测试，其所有角稠密于 $(0,2\pi)$。

可按一列有理子区间逐项避开此前的可数张成。对有限支撑整列 $m=(m_j)$ 写 $|m|=\sum_j|m_j|,\ J(m)=\max\operatorname{supp}m$，$J(0)=0$。置 $b_0=0$，取递增的 $b_j\ge j$，足够大使
$$
          |1-e^{\mathrm i m\cdot\theta}|\ge e^{-b_j}
          \qquad(0<|m|\le j,\ J(m)\le j).
$$
每步只有有限个条件。令 $a_j=c_* e^{-b_j^2}$，$c_*>0$ 可任意小。固定非负整数 $n_0$。对一扇有界、非负、紧支窗 $B$，要求
$$
       B(e^{-n}x)=\sum_{j\ge1}a_j
           (2+e^{\mathrm i n\theta_j}+e^{-\mathrm i n\theta_j})g_j(x)
                       \quad(x\in S,\ n\ge n_0).                  \tag{1}
$$
其余位置任取符合条件的窗，球界上数值无关。令
$$
          Z=E e^{X(B)},\qquad
          M(x)=Z^{-1} E[X(x)e^{X(B)}] .
$$
$M$ 是连续函数，点腿与指数按[一枚点腿的积分](response.md#连续性及恢复场律)定义。对实光滑 $f$ 支于 $V$，令
$$
     X_n(f)= e^{n\tau}X(f(e^n\cdot)),\qquad
     W_n(f)= Z^{-1}E[X_n(f)e^{X(B)}]
             = e^{-nh}\int f(x) M(e^{-n}x)\,dx .
$$
$X_n(f)$ 按伸缩具有与 $X(f)$ 相同的分布。

## 球面推进

记 $\mathcal G_n$ 为半径 $e^{-n}$ 的球面芽。所有 $\mathcal G_n$ 的普通 $L^p$ 以伸缩识别到 $\mathcal G_0$。用 $D$ 表径向能量，$T=e^{-D}$ 是从 $\mathcal G_0$ 预测到 $\mathcal G_1$ 的算子，常数为唯一真空，余谱能量至少 $h$。对 $\mathcal G_0$ 的变量 $v$ 与有限个窗，记
$$
       K(g_1,\ldots,g_k)v
          =E[v\prod_{\ell=1}^k X(g_\ell)\mid\mathcal G_1],
                 \qquad K(\varnothing)=T .
$$
右侧拉回 $\mathcal G_0$。这里允许重复窗。对 $1\le p<\infty$，$K$ 从 $L^{2p}$ 到 $L^p$ 有界，常数只依赖 $p,k,C_X,h$ 和窗的一致界，由条件收缩、Hölder 及 Wick 即得。

设
$$
   v_n=Z^{-1}E[\exp X(B\mathbf1_{\{|x|>e^{-n}\}})\mid\mathcal G_n],
                    \qquad G_n(x)=B(e^{-n}x)\mathbf1_S(x).
$$
$v_n$ 在每个固定 $L^p$ 中一致有界。给定 $\mathcal G_n$ 后外端与内环及 $\mathcal G_{n+1}$ 独立。因球面无磁窗接触，界面薄层可用二阶删去。对任意固定 $q$，由 (1) 逐环推进得
$$
 v_{n+1}=T v_n+
    \sum_{k=1}^{q}\frac{e^{-k\tau n}}{k!}\, K(G_n,\ldots,G_n)v_n
                +O_{L^p}(e^{-(q+1)\tau n}).                        \tag{2}
$$
Taylor 余项直接用 $X(G_n)$ 的共同指数矩和 $v_n$ 的矩。这里不要求 $K(g)$ 在未提高输入矩的 $L^2$ 上有界。

## 展开和频率

记 $\Sigma=\operatorname{spec}D+\tau\mathbb Z_{\ge0}$，在有界区间有限。对任意 $L>0$ 不在 $\Sigma$ 中，均有
$$
   v_n=\sum_{\gamma\in\Sigma,\ \gamma<L}e^{-\gamma n}
        \sum_{|m|\le\lfloor \gamma/\tau\rfloor}
             e^{\mathrm i n m\cdot\theta} P_{\gamma,m}(n)
                    +O_{L^p}(e^{-Ln}) .                           \tag{3}
$$
$P_{\gamma,m}$ 为次数有共同上界的向量多项式，次数上界可依赖 $L$。同样的展开适用于 $W_n(f)$，用标量多项式。对 $v_n$ 的常数项有 $P_{0,0}=1$。对每个固定指数和多项式次数，系数 $v_m$ 满足
$$
             \sum_m e^{A b_{J(m)}}\|v_m\|_p<\infty
             \qquad(A>0,\quad 1\le p<\infty).                     \tag{4}
$$
系数由序列唯一决定。先乘最慢尺度的指数补偿及最高次数的反幂，再乘任一频率的共轭作整数 Cesàro 平均。由绝对收敛和有理无关性读出这一层的每一系数，逐次扣除即可。

### 一次线性递推

先记下 (2) 的线性部分。对任意 $p\ge2$，能量阈值 $H>0$，有
$$
    \|T^j\mathbf1_{D>H}v\|_p
          \le C_{H,p}e^{-\epsilon_p H j}\|v\|_{2p},
                  \qquad \epsilon_p>0 .                            \tag{5}
$$
在 $L^2$ 中用谱定理，在 $L^{2p}$ 中用 Markov 收缩及有限带投影的有界性，再插值。后者来自每个有限带在任意有限阶的真球矩界。故在任意 $\zeta\ne0$ 的紧环上，预解式 $(\zeta-T)^{-1}$ 从 $L^{2p}$ 到 $L^p$ 亚纯，只有有限个单极点。事实上取 $H$ 使 $e^{-\epsilon_p H}<\inf|\zeta|$，高带用
$\sum_{j\ge0}\zeta^{-j-1}T^j\mathbf1_{D>H}$，余下有限带逐项求逆。只需对全体有限阶矩都有限的输入使用这些式子。

若 $v_{n+1}=T v_n+g_n$，且 $g_n$ 已有 (3)–(4) 的展开，先对每一项 $\zeta^n P(n)$ 求特解 $\zeta^n Q(n)$。这里 $\zeta=e^{-\gamma+\mathrm i m\cdot\theta}$。方程是
$$
      (\zeta-T)Q(n)+\zeta(Q(n+1)-Q(n))=P(n).
$$
在可逆部分按多项式次数从高往低求解。若 $\zeta$ 在谱上，只可能 $m=0$，在该特征空间对差分作多项式求和。次数至多增加一。对固定 $\gamma$ 和次数，求解至多损失固定次
$|1-e^{\mathrm i m\cdot\theta}|^{-1}$，来自有限低带的分母。$m\ne0$ 时 (4) 吸收此损失，因为 $|m|$ 有界，对 $J(m)<|m|$ 的有限例外也有共同界。多次用预解式只须逐次增大输入矩阶。

减去所有这些特解后，余序列的递推外项为 $O_{L^p}(e^{-Ln})$。能量 $d<L$ 的每一项乘 $e^{dn}$ 后相邻差可和，故给齐次项 $e^{-dn}c_d$ 加所需误差。对 $d>L$，先把有限中带按几何级数求和，再在高带用 (5) 并取 $\epsilon_p H>L$，初值及外项的卷积均为 $O_{L^p}(e^{-Ln})$。所有次数均固定，$p<2$ 用 $p=2$ 即可。

### 提高截止

在 (2) 中从 $v_n=O_{L^p}(1)$ 开始，已知到 $L_0$ 时，取 $L_0<L<L_0+\tau,\ L\notin\Sigma$。将 (2) 中除 $T v_n$ 外的项展开到 $L$，令 $(q+1)\tau>L$ 即够。每个 $G_n$ 的频率长度至多一，(1) 在窗的一致范数中满足 (4)。卷积保留 (4)，因 $b_{J(m+m')}\le b_{J(m)}+b_{J(m')}$。指数增加 $k\tau$ 至少支付新增的频率长度 $k$。用上节的线性递推即可提高到 $L$，新增齐次项的频率为零。有限次到达任意指定截止。由 $E v_n\to1$ 和真空单一，$P_{0,0}=1$。

给定 $\mathcal G_n$，内端仍用原场预测。用拉回至 $\mathcal G_0$ 的 $v_n$，精确有
$$
       W_n(f)=E\left[
         v_n X(f)\exp\left\{ e^{-\tau n}
                   \sum_{j\ge0} e^{-\tau j} X_j(G_{n+j})\right\}\right].
                                                                    \tag{6}
$$
和式为固定有界窗的一枚读数，具有共同指数矩，且按每个固定 $L^p$ 满足 (4)。展开指数再代 (3)，即得 $W_n(f)$ 的结论。

## 指定频率和的最早项

取非空的有限编号集 $I$，$k=|I|$，窗可以重复但编号互异。在 $W_n(f)$ 中取频率 $\sum_{j\in I}\theta_j$。由 (3)，最早可能是 $e^{-k\tau n}$。这一阶的系数没有 $n$ 的正次幂，恰为
$$
            \boxed{\quad
             \big(\prod_{j\in I} a_j\big)\,
                    \Psi_I((e^{-\tau+\mathrm i\theta_j})_{j\in I};f).
                 \quad}                                            \tag{7}
$$
定义复参数 $z_j$，写 $z_J=\prod_{j\in J}z_j$，$K_J=K((g_j)_{j\in J})$。用以下递推及外端配对，
$$
 \begin{aligned}
       V_\varnothing &=1,\qquad
       V_J=(z_J-T)^{-1}
                       \sum_{\varnothing\ne A\subseteq J} K_A V_{J\setminus A},\\
       L_j(z_j)&=\sum_{\ell\ge0}z_j^\ell X_\ell(g_j),\\
       \Psi_I(z;f)&=
             \sum_{J\subseteq I} E\left[
                V_J X(f)\prod_{j\in I\setminus J}L_j(z_j)\right].
 \end{aligned}                                                      \tag{8}
$$
第一行递推只对 $J\ne\varnothing$ 使用，$V_J$ 是球面芽的复变量。

确实长度为 $k$ 的这个频率在 $k\tau$ 只能从真空起，恰用 $k$ 次正向的指定标签。中间非空子集频率始终非零，不能碰到谱上的正实数，故递推中没有次数增长。若最后一次用到 $A$，Taylor 的阶乘正由不同编号的排列数抵消，(2) 就给出第一行。其余标签由 (6) 给出第二、三行。$V_J$ 也只依赖 $J$ 中的窗与复参数，不依赖未选标签或大球外的窗。

### 常数项

$\Psi_I$ 在 $0<|z_j|<1$ 的乘积域亚纯。由 (5) 及有限次递推，极点只可能在 $z_J=e^{-d}$，其中 $J$ 非空，$d\in\operatorname{spec} D$。这些超曲面局部有限。$L_j$ 在每个有限 $L^p$ 内全纯，由伸缩和幂级数绝对收敛。取 $e^{-h/k}<r<1$，各参数模长在 $r$ 附近。在所有这些圈上取 Laurent 常数项，得
$$
          \boxed{\quad
           [z^0]\Psi_I(z;f)
                    =\operatorname{cum}\big(X(f),(X(g_j))_{j\in I}\big).
                 \quad}                                            \tag{9}
$$
确实此时 $e^{-h}<|z_J|<1$ 对所有非空子集成立。真空上的预解式为 $-\sum_{\ell\ge0}z_J^\ell$，其余带为 $\sum_{\ell\ge0}z_J^{-\ell-1}T^\ell$。这些级数在所需矩阶下绝对可和，后者对有限低带和 (5) 的高带分别使用。

在 $V_J$ 的每个求和项，最外层取到非零幂时，指标 $A$ 中的任意一个变量只在这层出现，故不可能对所有变量同时取常数。逐层应用，$[z^0]V_J=c_J\mathbf1$，其中
$$
        c_\varnothing=1,\qquad
        c_J=-\sum_{\varnothing\ne A\subseteq J}
                        E\big[\prod_{j\in A}X(g_j)\big]\,c_{J\setminus A}.
$$
将 (8) 末行中的 $L_j$ 换成 $X(g_j)$，$V_J$ 换成 $c_J$ 即是常数项。此处两组变量不相交。这正是
$$
      \frac{E[X(f)\exp(\sum_{j\in I} t_j X(g_j))]}
                 {E\exp(\sum_{j\in I} t_j X(g_j))}
$$
的 $\prod t_j$ 系数，因 $c_J$ 给出分母倒数的相应系数。于是 (9) 成立。

### 在同一张表上改变复参数

若两场有同一 $h$，且 (7) 的系数对所有互异编号取值成同一个比例，则 (9) 的连通矩亦如此。对任意固定的窗列表，每一窗有一组稠密角，故 (7) 在各 $|z_j|=e^{-\tau}$ 上给定稠密取值。取一处各非空子集角和都非零模 $2\pi$ 的小开片，避开两场全部极点。连续性给整个片，再按各变量的恒等定理及乘积域上的亚纯延拓得两份 (8) 成同一比例。取 (9) 即可。这里只需按每扇窗的副本改变编号，实际的 $B$ 一直未变。

特别，取一枚非负非零的 $f$，则 $k=1$ 时至少有某个编号使 (7) 非零。否则同一延拓会使 $E[X(f)X(g)]=0$，与严格正二点矛盾。这项对任何一份场单独成立。

## 探针位置可以固定

(3)、(6)–(9) 的探针 $f$ 还可换成 $x\in V$ 的点腿，所读左端为 $e^{-nh}M(e^{-n}x)$。各固定截止的余项及 (4) 在 $x$ 上一致。取固定充分小的 $\rho>0$，每个 $x$ 的半径 $\rho$ 球均严格留在 $S$ 内并避开 $U$。按[有限能态的真球代表](../oddgain/fixed.md#有限带在真球上的矩)，能量 $h$ 的点腿有该小球芽的读数 $\widehat X(x)$，与球外词配对时等价，且各固定阶矩一致有界。于是 (6)–(8) 中直接以 $\widehat X(x)$ 代 $X(f)$。其它读数均在小球外，包括 $v_n$ 和各 $L_j$。对外部普通二阶变量，用外部磁多项式稠密性传递球面配对。由伸缩在原尺度也可作相同替换。这些公式中的系数对 $x$ 连续，因 $\widehat X(x)$ 是同一真球读数的平移，平移在普通各有限 $L^p$ 强连续，可先对有界连续窗柱验证再逼近。
