# 普通桥的任意极限占据测度都是精确维

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。以复二点归一普通桥，取两端 $a_R,b_R^{\rm end}$ 满足
$$
                a_R/R\longrightarrow a,\qquad
             b_R^{\rm end}/R\longrightarrow b,\qquad a\ne b.
$$
$b_s$ 仍表示真二荷二点平方根，正规变化指数为 $-D_2$，其中 $2\Delta<D_2\le3/2$。令 $P_R$ 是整个三维格，或一张趋于固定坐标面的格层。后一情形例如 $P_R=\{x_1=t_R\}$，$t_R/R\to t$。用 $k$ 分别表示 $3$ 或 $2$，$P$ 为缩放后对应的欧氏空间或平面。在 $R^{-1}\mathbb Z^3$ 上置
$$
     \nu_R=\frac1{R^k b_R}\sum_{x\in P_R}T_x\,\delta_{x/R},\qquad
     \widehat\nu_R=
          \frac1{R^k b_R}\sum_{x\in P_R}\mathbf1_{\{T_x>0\}}\,\delta_{x/R}.
$$
$T_x$ 是真实单份普通桥的绝对时间。

这两族随机 Radon 测度在局部弱拓扑下紧。任取其一及任一分布极限 $\nu$，几乎必然有
$$
  \boxed{\qquad
       \lim_{\epsilon\downarrow0}
       \frac{\log\nu(Q_\epsilon(z))}{\log\epsilon}
                       = k-D_2\quad\text{对 }\nu\text{ 几乎处处的 }z .
  \qquad}                                                          \tag{1}
$$
全空间时 $\nu$ 几乎必然非零。平面时，任意与该面有非空相对开交的有界开盒有正概率得到正质量。此处不要求每条桥都经过每一张平面，也未把平面极限定义为体积极限的限制。精确维只描述测度几乎处处的局部维数，尚未判定整条几何像的 Hausdorff 维数。

## 大于一次与小于一次

记 $d=k-D_2>0$。先在固定紧集内任取中心 $z\in P$。对每个固定整数 $j\ge1$ 有
$$
                 \mathbb E\nu(Q_\epsilon(z))^j
                          \le C_j\epsilon^{j d},\qquad 0<\epsilon<1 . \tag{2}
$$
在原格先取半径为 $O(\epsilon R)$ 的盒或方块。用[体积的上占据 (1)](../amplitude/occupation.md)或[格面的上占据 (3)](../arm/plane.md#面上时间的上界和尺度分离)，其归一时间的 $j$ 阶矩至多为
$$
          C_j\left(\epsilon^k b_{\lfloor\epsilon R\rfloor}/b_R\right)^j.
$$
所占不同点数也满足这一式。事实上给定步列时，已访单点的条件时间均值有一致正下界，故可用条件 Jensen。先在固定尺度送自由盒穷竭，再对每个固定 $\epsilon$ 送 $R\to\infty$。固定紧集的这类矩界给局部弱紧性。对开盒用下半连续及正规变化便得 (2)，对闭盒可略微放大。极限支在 $P$ 上。

再固定紧集 $K\subset P\setminus\{a,b\}$。取任一 $0<\alpha<D_2-2\Delta$，$k/(k+\alpha)<p<1$。在 $z\in K$ 及充分小的 $\epsilon$ 上，
$$
                \mathbb E\nu(Q_\epsilon(z))^p
                         \le C_{K,p}\epsilon^{D_2+p d}.             \tag{3}
$$
这是[普通桥的分数阶占据 (1)](mass.md#窗与端距)。具体地取 $s$ 为 $8\epsilon R$ 的相邻整数，选相应维数的格窗包含该小盒内全部位置，两外端与格窗中心的距离均与 $R$ 可比。分数矩中的额外因子 $b_L/b_s$ 在此至多为 $C_K b_R/b_s$。送 $R\to\infty$ 的过程与 (2) 相同。常数可取到端点的距离有固定下界的整个紧邻域上。

## 局部维数

在任一固定有界区域内，每档 $\epsilon=2^{-m}$ 只需 $O(\epsilon^{-k})$ 个格块覆盖 $P$。对 $0<\delta<d$，取 $j\delta>k$。由 (2) 及 Borel–Cantelli，几乎必然所有充分小格块上的质量均至多 $\epsilon^{d-\delta}$。取格块边长的固定倍数即可转到以任意点为心的盒。这还表明无原子，特别在 $a,b$ 无原子。

在 $K$ 上用边长 $\epsilon$ 的半开格块，选取所有与 $K$ 相交者。质量低于 $\epsilon^{d+\delta}$ 的块的总质量有上界
$$
             \epsilon^{(1-p)(d+\delta)}\sum_B \nu(B)^p .
$$
按 (3) 其期望至多为 $C_{K,p}\epsilon^{(1-p)\delta}$，可按档求和。故几乎必然对 $\nu$ 几乎处处的 $z\in K$，从某一档起包含 $z$ 的每个格块均有至少 $\epsilon^{d+\delta}$ 的质量。这给半径 $2\epsilon$ 盒的下界。按可数紧集穷尽及 $\delta\downarrow0$ 得 (1)。

## 非零性

在全空间取非负连续紧支函数，在 $a$ 的一个固定邻域为一。由[首达前的时间](../amplitude/first.md#首达前的时间和回头的代价)，对该函数的积分小于 $u$ 的概率，在格距极限的上极限中至多为 $C u^c$。这里首达半径取为端距和上述邻域半径中的较小者乘固定小数。对固定 $u>0$，首达估计所需下限随 $R$ 增大自动满足。用开区间及弱收敛再送 $u\downarrow0$，即得几乎必然非零。

在平面的任意相对开块内，选取与 $a,b$ 分离的较小方块。由[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)及[实际时间切口](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)，其每一格点的一访时间期望下界为 $c b_R$。这里 $b$ 正规变化且 $D_2\le3/2$，故在固定比例分离时可用该下界，见[完整窗的软端占据](../arm/transfer.md#保留软端占据)。方块上取一的连续非负测试、支撑留在原开块的一小邻域，其积分均值有统一正下界，且二阶矩有界。由一致可积性，极限中也有正均值，故有正概率得到正质量。
