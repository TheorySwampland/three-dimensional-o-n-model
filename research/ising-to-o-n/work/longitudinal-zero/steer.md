# 自适应横向观测产生的势与余项

沿用[转动记录的四项式](balance.md)的记号。先取有限连通三分量图，轴为 $T,Y,Z$，只有 $T$ 轴上的非负场 $h$，且 $h$ 不恒为零。令
$$
      G=\sum_i h_i\lambda_i Z_i,\qquad
      \Gamma=\tfrac12\sum_{ij}h_i h_j K_{ij}(\lambda_i-\lambda_j)^2.
$$
给定所有 $Z$ 坐标后的三个量为
$$
      m_i=\mathbb E[T_i\mid Z],\qquad
      M_{ij}=\mathbb E[T_iT_j-Y_iY_j\mid Z],\qquad
      D=mm^{\mathsf T}-M .
$$

## 结论

存在只读 $Z$ 的实点权 $w_i$ 和向量 $g$ 满足
$$
 \boxed{\begin{aligned}
   &\sum_i h_i(\lambda_i-w_i)Z_i +m^{\mathsf T}g=0\quad\text{几乎处处},\\
   &\mathbb E\left[\sum_i h_i m_i(\lambda_i-w_i)^2
                   +\sum_{i<j} J_{ij}M_{ij}(w_i-w_j)^2
                   +g^{\mathsf T}Dg\right]\le\Gamma .
 \end{aligned}}                                                       \tag{1}
$$
置 $B=Dg$。对任意在闭立方体上光滑的 $\phi(Z)$，有
$$
 \boxed{\begin{aligned}
      \mathbb E[G\phi]
          &=\mathbb E\sum_j m_j w_j\partial_j\phi ,\\
      \mathbb E[(m_iG+B_i)\phi]
          &=\mathbb E\sum_j M_{ij} w_j\partial_j\phi .
 \end{aligned}}                                                       \tag{2}
$$
特别，$m_i w_i$ 的期望正是 $(K(h\lambda))_i$，且 $\mathbb E B_i=0$。这些等式不是预先指定 $w_i$ 为某个条件响应的比值。

例如 $h=b(L+R)$，$L,R$ 不交支撑，在两端分别取 $\lambda=0,1$。记
$$
 I_{ij}=J_{ij}\mathbb E[(Y_iZ_j-Z_iY_j)(L\cdot Y)(R\cdot Z)] .
$$
由 (2) 第二行用 $\phi=Z_j$ 并交换 $i,j$ 得
$$
 \boxed{\quad b^2 I_{ij}=J_{ij}\mathbb E\big[
         M_{ij}(w_j-w_i)+Z_i B_j-Z_j B_i\big].\quad}                  \tag{3}
$$
事实上 $(H\cdot Y)Y_i$ 对给定 $Z$ 的期望为 $m_i$，这里 $H=h$，由 $T,Y$ 整体转动即得。$(R\cdot Y)(R\cdot Z)$ 与反对称量的配对在交换 $Y,Z$ 后为零。这证明 (3)。在实际柱上，第一项因 (1) 有所需的能量界。第二项是这里留下的一个带符号项。

## 两个严格性事实

记 $z_i$ 为给定的 $Z_i$ 值，$r_i=\sqrt{1-z_i^2}$。在开立方体内，条件图是各点半径 $r_i$ 的铁磁圆周，场为 $h_i T_i$。$m_i,M_{ij}$ 都严格正，因在圆周荷展开中能从每点接一条路到场。两条路同时接到场允许重合，故 $M_{ii}$ 也严格正。下文需要 $D$ 几乎处处正定。

取 $r_i^2=\epsilon^{a_i}$，正数 $a_i$ 在有理数上独立。给每条从 $i$ 到任一正场点的路收取所经过各点的 $a$ 之和，计入两端。最便宜的路 $\pi_i$ 唯一。事实上从任何点开始的最短余路的值沿路严格减小，相邻选择若平手则两条候选余路所过点集相同。首点都应是该点集中最短余路值最大的点，故也相同。各 $\pi_i$ 相遇后余下部分重合。

用 $T_i+\mathrm iY_i$ 插入时，选定方向的箭展开每支给相应的 $J_{jk}r_jr_k/2$，场腿给 $h_j r_j/2$，各点两种荷平衡。$m_i$ 分子的最低次项就是沿 $\pi_i$ 接到场。$M_{ij}$ 分子用两枚同号插入，最低次项必用两条最低价路。因为任一可行箭表都可分成用掉两枚插入的两路及余下的圈和场间路，其余部分非空只会增加指数。两路重合的每条箭及末端场腿因指数阶乘多付 $1/2$。因此
$$
             \frac{D_{ij}}{m_i m_j}
          \longrightarrow 1-2^{-|\pi_i\cap\pi_j|}\qquad(\epsilon\downarrow0).
$$
交集计点。给每个点 $x$ 一个独立中心量，方差取 $2^{-|\pi_x|}$，沿 $\pi_i$ 求和的协方差矩阵恰为这个极限。按到根的次序，求和矩阵是对角元一的三角阵，故极限正定。由于各项在开立方体内实解析，$\det D$ 只在零测集可能为零，结合[半正定性](balance.md#实场与记录)即得所需严格性。

还会用到只依赖固定图和场的常数 $C$，
$$
 \begin{gathered}
     C^{-1}m_i m_j\le M_{ij}\le m_i m_j,\\
   \sum_i m_i^2 w_i^2\le C\left(\sum_i h_i m_i w_i^2+
                   \sum_{i<j}J_{ij}M_{ij}(w_i-w_j)^2\right).         \tag{4}
 \end{gathered}
$$
上界来自[同号荷的逐项符号](../center-plane/charge.md#全图的二阶符号)。由同样的箭分解，$m_i$ 和其所有到正场的简单路中最大的 $\prod_{x\in\pi} r_x^2$ 之比双向有界。上界可从每个存活项取出一条路的半径因子，余下半径全部改成一，系数总和有限。下界只取实现最大值的简单路。相应地对 $M_{ij}$ 只取这两条路即得下界，允许两路重合。沿 $i$ 的最大路上每个点的 $m$ 至少为 $m_i/C$，于是末点的 $h m$ 和每条边的 $J M$ 都至少为 $m_i^2/C$。沿路望远镜并用 Cauchy 即得 (4)。

## 给定记录后的非负量

使用[有限记录](balance.md#实场与记录)的 $v_k,w_i$ 及 $g,R$，暂时允许 $w_i$ 读记录。将该文 (3) 右边期望内的四项和记为 $\mathcal E$，故
$$
       \mathbb E\mathcal E=\Gamma+\mathbb E R^2 .
$$
关键是对给定全部记录 $\mathcal O$ 有
$$
 \boxed{\qquad
         \mathbb E[\mathcal E\mid\mathcal O]
                     -\operatorname{Var}(R\mid\mathcal O)\ge0 .
          \qquad}                                                     \tag{5}
$$
在原来的改轴试验中先固定记录。对任意 $\delta$，新后验的线性场在 $T$ 轴仍为 $h$，其余似然的线性和负半定二次项都在 $Y,Z$ 平面。由[实场协方差界](../continuity/real-wick.md#被标记的一条路)及 $|h_i(\cos(\delta\lambda_i)e_Y+\sin(\delta\lambda_i)e_Z)|=h_i$，
$$
          \operatorname{Var}_{\delta}(F_\delta\mid\mathcal O)
          \le h^{\mathsf T} K^\circ_\delta h
          = \mathbb E_\delta(h\cdot T\mid\mathcal O).
$$
最后一个等号按单个 $T$ 标号接到 $T$ 场展开，沿路不能接似然的二次项。零角时等号成立，因为 $Y$ 无场且无二次项。对右减左取二次系数。沿用[两次分部](balance.md#两次分部积分)，把 $h\cdot T$ 与 $F_0^2$ 写在同一个差内，先前由整体记录平均消去的项这次直接抵消。未归一的差在零点及一阶都为零，除以记录配分时无其它项。条件均值平方的二次系数为 $\mathbb E[R\mid\mathcal O]^2$。因而所得系数恰是 (5)。

### 保留每一个场点的误差

先假定每点 $h_i>0$。对每个 $\delta$，置
$$
 L_i^\delta=\operatorname{Cov}_\delta(s_i,F_\delta\mid\mathcal O),
 \qquad m_i^\delta=\mathbb E_\delta(T_i\mid\mathcal O),\qquad
 e_i^\delta=\cos(\delta\lambda_i)e_Y+\sin(\delta\lambda_i)e_Z .
$$
实场上界给 $|L_i^\delta|\le m_i^\delta$，从而
$$
 m_i^\delta-e_i^\delta\cdot L_i^\delta
       \ge\frac{|L_i^\delta-m_i^\delta e_i^\delta|^2}{2m_i^\delta}.
$$
只需在零角附近使用，零处的 $m_i^\delta$ 严格正。左边乘以 $h_i$ 求和，就是上节所用的条件差。

写
$$
 I_j=\sum_{k:i(k)=j}v_k B_k,\quad U=G-\sum_jm_j I_j,\quad
 X=\mathbb E[U\mid\mathcal O],\quad
 A_i=\mathbb E[m_i G-\sum_j M_{ij} I_j\mid\mathcal O],\quad
 \widehat m_i=\mathbb E[m_i\mid\mathcal O] .
$$
在 $w=0$ 的坐标中直接取一阶导数，$L_i^\delta$ 在 $T$ 方向的导数为 $A_i-\widehat m_i X$，在 $Z$ 方向的导数为 $\operatorname{Cov}(U,Z_i\mid\mathcal O)$。确实，后一式在给定 $Z$ 后只用 $\mathbb E[F_0Y_j\mid Z]=m_j$，前一式用 $\mathbb E[T_i F_0 Y_j\mid Z]=M_{ij}$。因此二次系数给出
$$
  \sum_i\frac{h_i}{2\widehat m_i}\left[
       (A_i-\widehat m_i X)^2+
       \big(\operatorname{Cov}(U,Z_i\mid\mathcal O)
                         -\lambda_i\widehat m_i\big)^2\right]
       \le\mathbb E[\mathcal E\mid\mathcal O]
                            -\operatorname{Var}(R\mid\mathcal O).    \tag{6}
$$
这也适用于每个记录初段，其右端平均为 $\Gamma+\mathbb E X^2$，与终端坐标的选择无关。

## 令一阶记录响应趋于零

对 $T_*>0$，按固定顺序每点轮流做精度 $\tau=T_*/n$ 的记录，共 $n$ 轮。下一次读 $i$ 时，使用此前记录对应的 $U,\widehat m_i$，取
$$
             v=\frac{\operatorname{Cov}(U,Z_i\mid\text{过去})}
                         {\widehat m_i} .                              \tag{7}
$$
这些控制在每个固定的有限试验中至多按各记录的多项式增长。确实 $\widehat m_i$ 可由给定邻点后的正场单点比较，或直接用 (4) 证明中长度为零的路，下界为 $c\mathbb E[1-Z_i^2\mid\text{过去}]$。$Z$ 的后验是先验均匀立方体乘有固定上下界的球面相互作用积分，再乘
$\prod_i \exp(o_i Z_i-t_i Z_i^2/2)$，其中 $o_i,t_i$ 是累计记录和累计精度。$t_i\le T_*$，故该下界至少为 $c_{T_*}/(1+|o_i|)$，由单变量指数密度积分即可。逐步代入 (7) 得到多项式界。各记录有全部矩。有限次公式因此可逐项由截断控制取极限，条件公式亦可对每份固定记录直接使用。

(7) 使 $X$ 一步后增量的一阶项恰为零。由 (6) 及 $0< m_i\le1$，
$$
             \mathbb E[m_i v^2]\le C(1+\mathbb E X^2) .
$$
常数可依赖固定图、$h,\lambda$。每增加一步，$U$ 多出 $-m_i v B_k$，给定真实自旋后这些增量为鞅差。$X$ 是 $U$ 的条件均值。因此 $\mathbb E U^2$ 一步的增加至多为 $C\tau(1+\mathbb E U^2)$，在固定 $T_*$ 下一致有界。

若新记录为 $\sqrt\tau\,y$，则似然因子是 $e^{\sqrt\tau y Z_i-\tau Z_i^2/2}$，新 $U$ 还要减去 $m_i v(\sqrt\tau y-\tau Z_i)$。把分子分母按 $\sqrt\tau$ 展开，一次项由 (7) 消掉。因此在 $\tau\le1$ 时，$X$ 的一步增量绝对值至多为
$$
  C\tau(1+y^2)e^{C\sqrt\tau|y|+C\tau}
     \left(\mathbb E[|U|\mid\text{过去}]+\widehat m_i|v|\right).
$$
用新记录的条件高斯混合律和上面的二阶界，得增量二阶矩至多为 $C_{T_*}\tau^2$。由[记录鞅](balance.md#恒等式)，$X$ 初值零，各步增量正交。于是可令 $T_*\to\infty$，每次取充分大的 $n$，使所有初段都有 $\mathbb E X^2=o(1)$。再用 (6)，沿这批试验
$$
  \sup_{k}\mathbb E[m_{i(k)}v_k^2]
       +\sup_{i}\mathbb E A_i^2\le C .                              \tag{8}
$$
这里不再有随 $T_*$ 增大的常数。

## 终端的选择

取 $w_i$ 为各点用过的 $v_k$ 的时间平均，即 $w_i=T_*^{-1}\sum_{k:i(k)=i}\tau v_k$。于是
$$
       g_i=c_i(w)-\psi_i,\qquad
       \psi_i=\sum_{k:i(k)=i}(v_k-w_i)O_k
$$
中 $\psi_i$ 完全由记录确定。只需考虑 $\Gamma>0$，否则正场支撑上的 $\lambda$ 相同，取 $w$ 为该常数、$g=0$ 就能由整体转动得到结论。

$Z$ 的条件律集中在累计记录除以 $T_*$ 所得的向量附近。这是因为其密度为原始 $Z$ 密度乘上方差 $1/T_*$ 的高斯核再归一。累计记录除以 $T_*$ 趋于真实 $Z$，由高斯误差立即得到。对开立方体内任一使 $D$ 正定的紧集，在累计记录除以 $T_*$ 落在该集内时，有
$$
 \begin{aligned}
 \mathbb E[\mathcal E\mid\mathcal O]&\ge c(1+|w|^2+|\psi|^2),\\
 \operatorname{Var}(R\mid\mathcal O)&\le
                          o(1)(1+|w|^2+|\psi|^2) .
 \end{aligned}                                                        \tag{9}
$$
第一式先在稍大的紧邻域中计算前三个空间项，即端点项、边项和 $D$ 项。端点及边项控制 $1+|w|^2$，因边上的 $J M$ 与场点的 $h m$ 在那里有正下界，且正场支撑上的 $\lambda$ 非常数。$D$ 项控制 $|c(w)-\psi|^2$，而 $|c(w)|\le C|w|$。该邻域的后验概率趋一。第二式因为 $R$ 是 $1,w,\psi$ 的线性组合，系数都是 $Z$ 的有界连续函数，故这些系数的条件方差一致趋零。

让紧集充分缓慢地穷竭上述满测集，可取记录事件 $\mathcal A$，$\Pr(\mathcal A)\to1$，在其上 (9) 第二行至多为第一行的 $o(1)$ 倍。由 (5) 的非负性，
$$
 \begin{aligned}
  (1-o(1))\mathbb E[\mathbf1_{\mathcal A}\mathcal E]
  &\le \mathbb E\big[\mathbb E(\mathcal E\mid\mathcal O)
                                -\operatorname{Var}(R\mid\mathcal O)\big]\\
  &=\Gamma+\mathbb E\big[\mathbb E(R\mid\mathcal O)^2\big].
 \end{aligned}
$$
结合 $\mathbb E X^2=o(1)$ 和 (9)，有
$$
      \mathbb E[\mathbf1_{\mathcal A}\mathcal E]\le\Gamma+o(1),
          \qquad \mathbb E[\mathbf1_{\mathcal A}R^2]=o(1) .           \tag{10}
$$
这里无需对被排除记录上的 $\psi$ 作二阶估计。

## 传回自旋

将 $w,g$ 乘 $\mathbf1_{\mathcal A}$，再条件于真实 $Z$ 取期望，记为 $\bar w,\bar g$。按 Jensen，(10) 给出 (1) 的能量上界加 $o(1)$。在坏记录上额外的端点项是一致有界的已知读数乘趋于零的概率。由 (4)，各 $m_i\bar w_i$ 在 $L^2$ 有界，$D^{1/2}\bar g$ 亦然。取共同弱极限，由 $m_i>0$ 和 $D\succ0$ 几乎处处，定义 $w,g$ 为除回相应权的结果。能量界由弱下半连续性得到。具体可在上述紧集上逐次用无权弱极限，再单调穷竭。由 (10) 同样先在紧集传递 $R=0$ 的极限，得到 (1) 首行。

最后验证 (2)。在[有限记录的鞅](balance.md#恒等式)里以
$$
             \phi_*=\phi\!\left(\left(
                       \sum_{k:i(k)=j}O_k/T_*\right)_j\right)
$$
作测试，其中 $\phi$ 先光滑有界延拓到整个欧氏空间。由 (8)，各 $A_i$ 和 $\sqrt{m_i}w_i$ 都在 $L^2$ 一致有界，故乘有界测试时可以丢掉 $\mathcal A$ 以外的部分，代价为 $o(1)$。又因累计噪声除以 $T_*$ 趋于零，可以把 $\phi_*$ 及同样读出的各一阶偏导换成 $\phi(Z)$ 及原偏导。对 $A_i$ 在 $\mathcal A$ 上用[记录鞅 (4)](balance.md#恒等式)及 (10)，得
$$
             \lim \mathbb E[A_i\phi_*]=-\mathbb E[(Dg)_i\phi(Z)] .
$$
其中 $|(D\bar g)_i|^2\le D_{ii}\,\bar g^\top D\bar g$，故原弱极限也控制这项。

在 $X,A_i$ 的原定义中同样乘上 $\phi_*$。每次 $v_k$ 不依赖当步的新噪声，$m_j,M_{ij}$ 只依赖真实自旋。对 $B_k$ 高斯分部，将每个 $v_k B_k$ 换成 $v_k\tau/T_*$ 乘相应的测试偏导，按点求和恰为 $w_j$。再用 $X\to0$ 及上述极限，就得到 (2)。这一步先给定真实自旋再作分部，所以无需控制可预见规则对于过去记录的导数。

## 允许无场点

对有零坐标的 $h$，先令 $h^\epsilon=h+\epsilon\mathbf1$。取 $\lambda$ 在全图上的任一固定有界延拓。$Z$ 的边缘密度随 $\epsilon\to0$ 一致收敛，相对于立方体均匀概率有共同正上下界，条件矩也一致收敛。对上述解取极限时，(4) 的常数可以统一。事实上将最大路改为最大化
$$
                 h_x^\epsilon \prod_{y\in\pi}r_y^2
$$
的路，$x$ 是末点。箭分解上、下界仍各自一致，因除去被选路的场因子后剩余的场系数只须用固定上界控制。沿这样的路每个点的 $m_j^\epsilon$ 至少是 $m_i^\epsilon$ 的固定正倍数，末点的 $h_x^\epsilon$ 也是。因此与 (4) 同样得到 $m_i^\epsilon w_i$ 的一致 $L^2$ 上界。再对 $m_i^\epsilon w_i,(D^\epsilon)^{1/2}g$ 取 $L^2$ 弱极限。第一节的严格性允许在内紧集逐一识别 $w,g$，能量界由下半连续性得到。式 (2) 中 $M_{ij}^\epsilon/m_j^\epsilon$ 逐点收敛且模至多一，$D^\epsilon$ 的平方根亦有界，故两式同时传递。由此得到所述的任意非负场版本。

## 原柱的读法

当 $N\ge5$，在[实际柱的旋转](../infrared/hodge.md#两个不同平面的整体旋转)中把两端方向都取 $a e_X+b e_T$，中段仍沿 $X$。这一改动用的是相同的角容量与横向协方差上界。给定 $T,Y,Z$ 三维子空间以外的坐标，在剩余子空间内半径为 $r_i^*>0$，边权变为 $J_{ij}r_i^*r_j^*$，$h_i=b r_i^*(L_i+R_i)$，可逐个条件图使用 (1)–(3)。也可直接用于[两端同向的条件样本](../infrared/radius.md#再次取条件和只保留远处半径)。读回原坐标时把 $m_i,B_i,Z_i$ 各乘回 $r_i^*$，$M_{ij}$ 乘 $r_i^*r_j^*$。$\Gamma$ 的条件平均恰为 $b^2\gamma$。

为避免条件解选择的问题，可把每个条件图的 $Z$ 坐标都写成三分量单位自旋上的坐标，未知量取 $m_iw_i,D^{1/2}g$，使用立方体均匀概率的可分实 $L^2$ 空间。在满足 (1)–(2) 的解中作选择。具体地，能量只须在开立方体的内紧集积分并逐次穷竭，(1) 首行可乘 $\sqrt{\det D}$ 后与可数稠密的连续测试配对；(2) 只用有理多项式测试及其导数一致逼近。对固定图参数这些都是弱闭的凸约束。能量次水平的范数上界由 (4) 给出，可先把条件参数限于 $r_i^*\ge1/k$ 的紧集，使其一致。亦可把能量的内紧集取为 $|z_i|\le1-1/j$，其中系数 $m_i^{-1}$ 一致有界，而 $D^{1/2}g$ 本身就是未知量。$M_{ij}/m_j$ 在开立方体内连续有界，$\sqrt{\det D}\,D^{-1/2}$ 的连续延拓取 $(\operatorname{adj}D)^{1/2}$。由支配收敛，这些约束的图在参数与弱闭球的乘积上闭。因弱闭球紧且度量化，对任何闭子集测试是否有可行点是闭条件。逐次用直径趋于零的有限闭覆盖并选首个仍可行的部分，便得到可测选择。最后令 $k$ 递增覆盖所有正半径表。

取任一在两端为零和一、中段变化、斜率 $O(1/n)$ 的逐层函数 $f$。由 (3) 及[逐层守恒](../ising-ii/prism/flow.md#二阶支配)，有
$$
 \begin{aligned}
 b^2\gamma
   =\mathbb E\sum_{i<j} J_{ij}(f_j-f_i)
           \left[M_{ij}(w_j-w_i)+Z_i B_j-Z_j B_i\right] .
 \end{aligned}
$$
在显著传输的样本上，第一项用 (1) 及 $\mathbb E M_{ij}\le\mathbb E T_i$，其绝对值至多为 $C\gamma/\sqrt{b_n}$。因此只余第二项。由 (1) 有 $B^\top D^{-1}B=g^\top Dg$ 的能量控制，这里在条件三分量图的原坐标中读逆阵；直接用它对第二项作 Cauchy 会回到[四项式末节](balance.md#角流试验)的 $c(f)^\top D c(f)$。目前未控制该量的总和。
