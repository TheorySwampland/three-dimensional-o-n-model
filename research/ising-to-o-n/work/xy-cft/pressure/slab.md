# 临界数量的薄层真角与中面角度

三维 $\beta_\chi$ 最近邻自由 XY，假设[非零全格距磁极限](../normalization.md)，故由[严格指数](../endpoint/strict.md)有 $1<q=2\Delta<3/2$。取[标准柱无界纪录](../charge/soft.md)，记 $T=\mathcal T_R\to\infty$，$a_R^2$ 是自由全格单分量轴二点，$\delta>0$ 是一臂增益。以下为研究推导，待复核。

## 取样表

仍取自由截面 $[-4R,4R]^2$，允许柱长取 $2k+2$，$R/2\le k\le R$，对齐端的曲率记作 $T_k^*$，有 $T\le T_k^*\le C T$，由[短柱比较](strength.md#同一批较短柱)。记 $J$ 为真中面，$H=(T_k^*)^{-1/2}\mathbb E[F\mid J]$ 与[中面角似然](orbit.md)相同。置
$$
       N=\lfloor c_0/a_R^2\rfloor,\qquad
       b=\lfloor\sqrt R\rfloor,\qquad
       l=(R^2 b/N)^{1/3} .
$$
$c_0>0$ 充分小。在距离中面不超过 $b$ 层的薄层内取任一相互距离至少 $l$ 的点表 $S$。可取 $\asymp N$ 个点，因 $1\ll l\ll b$。给出 $S$ 的全部真角。这个数量正使 $N a_R^2$ 有固定正极限，即取样噪声和宏观面磁窗处在同阶。

**结论。** 对所有 $k$，若共同转角 $\alpha=O(1/\sqrt T)$，则
$$
                   \|\mathcal L_\alpha(s_S)-\mathcal L_0(s_S)\|_{\rm TV}
                                                         \to0 .      \tag{1}
$$
在比例趋于一的一批 $k$ 上，给定这张表，整条中面似然的条件律依概率弱收敛到[原正态路径](orbit.md#结论)。特别有
$$
                      \|\mathbb E[H\mid s_S]\|_2\to0.               \tag{2}
$$
上面的结论均对允许的点表一致。后一个结论要把附近各层所见的两端响应归并到同一个中面，不能只用 (1) 而预设该步。

在单层真中面上，令 $\gamma=(1-2\delta)_+$。若
$$
                    q<(4q-\gamma)(1-q/2),                            \tag{3}
$$
则也可改用点距 $R/\sqrt N$，且此时所有 $k$ 都有 (2)。例如 $q\le(7+\sqrt{17})/8$ 一定满足 (3)。对一般 $q$，若改取 $N=\lfloor R^d\rfloor$ 而仍用这个单层间距，则只须
$$
             d<\min\left(q,\frac{2(4q-\gamma)}{4q+2-\gamma}\right).   \tag{4}
$$
$0<d<q$ 时允许 $N a_R^2$ 趋零。这加强了[先前平面表](table.md#超过直接平方和的范围)中不区分 $T$ 增长速度的指数范围。

## 薄层上的信息估计

对取样表用[带独立高斯方差的提升](harmonic.md)。$G$ 是删端撤场图上的零对角点积核，$\mathbf m$ 为两端对齐时的磁化。取
$$
           \lambda=R^\epsilon C a_l^2\min(T,l)^{1-\delta},
$$
$\epsilon>0$ 充分小，$a_l$ 向下取整。由[局部条件](lift.md#一个局部条件)及[一臂界](../charge/soft.md)，这个选择比所需的 $w^2$ 至少大 $R^\epsilon$ 倍。确实在半径 $c l$ 的局部盒使用一臂，所需尺度的曲率至多 $C\min(T,l)$，由纪录及线性插值。$\lambda$ 按正幂趋零，因 $a_l^2=l^{-q+o(1)}$，$l$ 至少按固定正幂增长。

按 $1/N$ 给每点质量，位置按 $R$ 缩小。一切半径不小于 $l/R$ 的球质量至多 $C r^2$，且在 $r\le b/R$ 时至多 $C(R/b)r^3$。取 $q<p<3/2$。由[二点幂界](../normalization.md#由格点直接取低维磁迹)，$G_{ij}\le C a_R^2 r^{-p}$ 当两点距为 $r>0$。于是
$$
 \begin{aligned}
    \max_i\sum_j G_{ij}&\le C N a_R^2,\\
    \operatorname{Tr}G^4&\le C(N a_R^2)^4,\\
    \operatorname{Tr}G^2&\le C (N a_R^2)^2(R/b)^{2p-2},\\
    \|\mathbf m\|_2^2&\le C N a_R^2 T^{1-\delta}.
 \end{aligned}                                                       \tag{5}
$$
四步的行和估计可先作两次卷积，其核至多为 $C(r+l/R)^{2-2p}$，平方可积因 $p<3/2$。二步迹在 $b/R$ 以上用平面球质量，以下用体积球质量，因 $2p<3$，主档为 $b/R$。最后一行用距离端面 $cR$ 的一臂上界。

$N a_R^2$ 充分小，因此可用[完整真角的信息界 (1)](harmonic.md)。其中
$$
    \lambda^2\operatorname{Tr}G^2/T
        \le C R^{2\epsilon}\, l^{-2q+\gamma+o(1)} R^{p-1} .
$$
因 $l=R^{(5/2-q)/3+o(1)}$，
$$
              (2q-\gamma)(5/2-q)/3>q-1 .
$$
事实上把 $\gamma$ 放大成一后，移项乘三仍余 $-2q^2+3q+1/2>0$。取 $p$ 充分靠近 $q$、$\epsilon$ 充分小，右端按正幂趋零。故整表角度近似律的旋转 Fisher 为 $o(T)$，且总变差误差伸缩指数小，得 (1)。

单层时 $l=R/\sqrt N$。前两行和末行不变，第三行改用环壳求和
$\operatorname{Tr}G^2\le C N a_l^4$，只需二点随半径的幂次大于一。于是
$$
           \lambda^2\operatorname{Tr}G^2/T
                   \le C R^{2\epsilon} N l^{-4q+\gamma+o(1)} .
$$
(3) 或 (4) 恰好允许适当的 $\epsilon$。此时 $S\subset J$，所以 (1) 直接给[条件正态路径](orbit.md#三高斯报告不能检出这一模式)，不要求再选长度。

## 薄层的两端得分

记 $K$ 为[层转移核](../../lee/spectrum.md#传递算子)，$Z_d=K^d(\mathbf0,\mathbf0)$，$\psi_s=K^{s+1}(\mathbf0,\cdot)/\sqrt{Z_{2s+2}}$，$\|\psi_s\|_2=1$。层角的共同旋转导数记作 $\partial$，正负号取使左端得分为 $\partial\log\psi_s$ 的约定。谱表示及[对齐配分 (3)–(4)](../../lee/spectrum.md#对齐边界的精确归一化)给
$$
           0\le f(d)=\log Z_d-d\log\lambda_0-2\log\psi_{\rm vac}(\mathbf0)
                              \le C T
$$
在当前截面 $d$ 与 $R$ 同阶时成立，$\psi_{\rm vac}$ 是单位真空向量。且 $f$ 递减、凸，故在稍小的长度区间，逐步降幅至多 $C T/R$。

置 $\psi_-=\psi_{k-b},\psi_+=\psi_{k+b}$，$a=\langle\psi_-,\psi_+\rangle$。有
$$
      -2\log a=f(2k+2-2b)+f(2k+2+2b)-2f(2k+2).
$$
对 $k$ 平均，右边至多 $C T b^2/R^2$，因同一二阶差分的和在两端只剩宽 $2b$ 的一阶差分，亦可把右侧写成至多 $4b^2$ 个非负二阶差分的和后望远镜。这个量为 $o(1)$，用到了[起点零刚度](../../continuity/onset.md)的 $T=o(R)$。另由 $T_k^*$ 长度单调，其两侧 $b$ 步之差对 $k$ 的平均至多 $C T b/R$。因此可取比例趋于一的 $k$，使
$$
            a=1-o(1),\qquad T_{k-b}^*-T_{k+b}^*=o(T).
$$
由两个半柱相接及角微分，
$$
    \|\psi_--\psi_+\|_2^2=2-2a,\qquad
    \|\partial\psi_--\partial\psi_+\|_2^2
         =T_{k-b}^*+T_{k+b}^*-2aT_k^*=o(T).
$$

在 $J$ 左边 $b$ 层的真层 $J_-$ 上，密度恰为 $\psi_-\psi_+/a$。两端预测 $F_-,G_-$ 分别为 $\partial\log\psi_-$ 和 $\partial\log\psi_+$。故
$$
  a\,\mathbb E|F_--G_-|
      \le\|\partial\psi_--\partial\psi_+\|_2
            +\|\partial\psi_+\|_2\|\psi_--\psi_+\|_2=o(\sqrt T).
$$
[单侧真记录的次高斯界](visible.md#单侧真记录的角信息)使这个差在二阶范数也为 $o(\sqrt T)$。又 $\mathbb E F_-G_-=T_k^*$，所以 $\mathbb E F_-^2=T_k^*+o(T)$。因 $J_-$ 分隔左端和 $J$，条件预测的正交等式给
$$
              \|F_--\mathbb E[F\mid J]\|_2=o(\sqrt T).
$$
同理对右边 $b$ 层 $J_+$ 上的 $G_+$ 成立。给定整个薄层 $\mathcal H$ 时两端预测恰为 $F_-,G_+$，故
$$
      \|\mathbb E[F+G\mid\mathcal H]-\mathbb E[F+G\mid J]\|_2
                                                           =o(\sqrt T).
                                                                    \tag{6}
$$

## 补足局部似然

对所有共同角，由旋转协变性 (6) 给定 $J$ 后薄层条件试验的平均 Fisher 为 $o(T)$，即 (6) 的左侧平方。若 $|\alpha|\le C/\sqrt T$，则相应的平均条件总变差趋零，这里平均取零角中面律。确实在到 $\alpha$ 的路径上积分条件角导数绝对值，改变中面边缘所付的平方密度矩有固定上界，由[任意边界角比较](longitudinal.md#一项检验决定整条局部似然)可将任意中间角的中面律与零角互换。故每个中间角用 Cauchy 所付 $o(\sqrt T)$ 对整个长度积分为 $o(1)$。

于是薄层整体在共同局部转角下的似然，与只用中面似然重加权相比，$L^1$ 差为 $o(1)$。结合 (1)，对每个固定实数 $h$ 有
$$
           \mathbb E|\mathbb E[Q_{T_k^*}(h)^2\mid s_S]-1|\to0 .
$$
最后按[高斯指数矩的唯一性](orbit.md#三高斯报告不能检出这一模式)得到条件正态路径。零点导数平方的一致可积性给 (2)。上面的薄层替换实际也适用于 $b=o(R/\sqrt T)$ 的任意宽度，且不要求薄层上的读数是格点真值。
