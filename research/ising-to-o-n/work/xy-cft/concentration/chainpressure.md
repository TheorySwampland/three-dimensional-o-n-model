# 单向正场沿任意增序的真角得分与平方 Hellinger 之和

**格点推导，待复核。** 三维最近邻零场自由 XY 于 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。取有限原格子图，可删弱边。给固定第一色正场，允许对每个位置分别单调增大，直至硬钉。下文在一次参考测度上同时控制全部场值，再给出以真实边缘积分的弱二阶得分界。

## 一个可加的场参数

读 $P$ 上所有真角，取 $P\subset A$，正场 $h$ 支在 $A$ 外。例子为 $P=Q_r,\ A=Q_{2r}$ 与场支在 $Q_{4r}$ 外，或反过来 $P=Q_{4r}^c,\ A=Q_{2r}^c$ 与场支在 $Q_r$ 内。只要求 $A$ 中 $P$ 与内沿之间有固定正比例的完整立方环带，并有 $T(A,\operatorname{supp}h)\le S$。取一条任意逐点非减的非负场链，用 $p_h$ 表 $P$ 上真角律。以下常数可依赖 $S$ 和几何，不随场值及链长变化。

以 $a_h(\theta)$ 记在 $A$ 上的**整张**角表密度，取全部角等于 $\theta$ 时的值。置
$$
       u(h)=\log\frac{a_h(0)}{a_0(0)},\qquad
       v(h)=\log\frac{a_0(\pi/2)}{a_h(\pi/2)},\qquad
                              t(h)=u(h)+v(h).
$$
依[已有正场的正交比较 (1)–(4)](../risk/background.md)，当 $h\le h'$ 时，
$$
       \Delta u\ge0,\qquad \Delta v\ge0,\qquad
       \Delta t\le 2\log(2)\,T(A,h'-h\mid h),\qquad
                         t(h')\le 2\log(2)\,S .                   \tag{1}
$$
这里 $\Delta$ 为后值减前值。第三项是直接对正交角的差使用该文 (1)，最后一项取起点零场。还要单独用 $a_h(0)$ 的极值性。对 $P$ 上任意完整真角，
$$
                         e^{-u(h')}p_{h'}\le e^{-u(h)}p_h .          \tag{2}
$$
先对 $A$ 应用[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)并沿新场积分，再缩到 $P$。这里 $P$ 的场外距离与 $A$ 的距离相容即可。对硬钉可将共用的已钉位置先作同一有限场逼近，增量用有限有序场逼近，最后取连续极限。

## 对所有场共用一份参考

存在与整条链无关的概率 $q$，使得以 $t=t(h)$ 编号的
$$
      g_t=e^{-u(h)}\,dp_h/dq
$$
同时满足
$$
 \boxed{\qquad
       0\le g_{t'}\le g_t\le C,\qquad
                  0\le g_t-g_{t'}\le C(t'-t),\quad t\le t'.
        \qquad}                                                     \tag{3}
$$
只对同一条链上的前后值比较。$t$ 不变的增场由此不改变所读的律。

令 $X_i=\cos\theta_i,Y_i=\sin\theta_i$。在 $A$ 给出全部 $Y$ 真值，第一色的边按 Edwards–Sokal 给出所有内部开闭，这份资料记作 $L$。活跃簇是碰 $P$ 且碰 $A$ 内沿的第一色内簇，按 $L$ 编号，数目 $M$。对任一子集 $I\subset\{1,\ldots,M\}$ 记 $m_h^I(dL)$ 为给出 $L$ 并要求 $I$ 内簇号全正的**未归一**律。由[正交端的逐项夹逼 (4)](../risk/background.md#任意带号横向真坐标)，沿 $h$ 至 $h'$ 积分，得
$$
      e^{-\Delta t}n_h^I\le n_{h'}^I\le n_h^I,\qquad
             n_h^I=e^{-u(h)}m_h^I\le m_0^\varnothing .              \tag{4}
$$
$t$ 的可加性来自此处保留两次端点压强。若每次先用 (1) 第三项估计，混合曲率之和未必等于首尾的混合曲率。

给定正号集恰为 $J$，其余接触 $P$ 的不活跃簇公平赋号，还原真角的核记 $\nu_{L,J}$。它与场无关。不活跃簇不与外部相接。容斥给
$$
    e^{-u(h)}p_h
        =\int \sum_{J\subset [M]}\nu_{L,J}
                       \sum_{I\supset J}(-1)^{|I\setminus J|}n_h^I(dL).
$$
对场的前后值相减，逐项用 (4)，费用至多 $(t'-t)q_*$，其中
$$
       q_*=\int\sum_{J\subset[M]} 2^{M-|J|}\nu_{L,J}\,
                                               m_0^\varnothing(dL).
$$
单份测度本身也由 $q_*$ 支配。其总质量 $E_0 3^M\le C$，用[截断穿越尾](../risk/truncated.md#三维的窄层)。取 $q=q_*/q_*(1)$，合并 (2) 即证 (3)。在这一步，$q$ 不是原格真实边缘。给 $P$ 作共同私有通道后，$q$ 同步推前，(3) 保持。

## 真实律加权的得分

将链在所涉区间内以 $t$ 连续参数化。例如有限多个嵌套增场可在相邻值间作线性插值，硬钉在末段逐渐增加至无穷，较早共同硬钉不变。(3) 允许在每个 $q$ 几乎处处的角表上取单调 Lipschitz 版本，先选有理参数再连续填补。记
$$
        \ell_t(x)=\partial_t\log(dp_h/dq)(x)
$$
在密度正处定义，零处置零。$u$ 是斜率介于零与一的 Lipschitz 函数。对任意实 $r\ge2$，
$$
  \boxed{\qquad
       \int p_{h(t)}\{|\ell_t|>r\}\,dt\le C r^{-2},\qquad
       \int E_{p_{h(t)}}|\ell_t|^a\,dt\le C_a,\quad 1\le a<2 .
       \qquad}                                                      \tag{5}
$$
这是按真实角与路径参数共同计量，未对每个固定参数作上确界。事实上得分为 $u'+g'_t/g_t$，故所测事件要求 $g_t\le2C/r$ 及 $g_t\le 2(-g'_t)/r$。对每个 $x$，在 $g_t\le2C/r$ 时 $-g'_t$ 的积分至多为 $2C/r$。用 $dp_h=e^u g_t\,dq$ 得 (5)。在有限场光滑段，若以 $\lambda$ 作原参数，$\dot t>0$，可等价读成
$$
     \ell_t=
       \frac{E_h[\sum_i\dot h_i X_i\mid s_P]
                    -E_h[\sum_i\dot h_i X_i]}{\dot t} .
$$

## 整条链的 Hellinger 费用

任取有序分割 $h_0\le\cdots\le h_m$，$\delta=\max_i(t(h_i)-t(h_{i-1}))$。若 $0<\delta\le1$，
$$
     \boxed{\qquad
        \sum_i\int
               (\sqrt{dp_{h_i}}-\sqrt{dp_{h_{i-1}}})^2
                           \le C\delta\log(e/\delta).
             \qquad}                                                \tag{6}
$$
固定 $x$ 写 $z_i=g_{t(h_i)}(x)$。这是非负递减数列，步长至多 $C\delta$。当 $z_{i-1}>2C\delta$ 时，
$$
      (\sqrt{z_i}-\sqrt{z_{i-1}})^2
         \le C\delta\frac{z_{i-1}-z_i}{z_{i-1}}
         \le C\delta\log(z_{i-1}/z_i).
$$
这些项相加至多 $C'\delta\log(e/\delta)$，因为最后一次的 $z_i\ge C\delta$。余下以 $z_{i-1}-z_i$ 求和即可。积分 $q$ 并放回 $e^{u/2}$ 时，再付 $C\sum(\Delta u)^2\le C'\delta$。得 (6)。按 $t$ 等分为 $m$ 步时，无论每步牵涉多少位置和纵场总量，平方 Hellinger 距离的平均至多为 $C(1+\log m)/m^2$。

若若干整层点最终全钉在第一轴，目标 $P$ 是任一侧远处的真边缘，则把所有钉扎一起均匀转角并忘掉角度，也有 (6)，因为各转角下的距离相同，混合再忘记公角只减小距离。这个末端等同于把全部钉扎点接为一枚自由角。由 (3)–(6) 未推出末端与起端互相一致绝对连续。举例说，单调 Lipschitz 密度可以在有限参数处连续降到零，(5) 尚不足以排除这一点。
