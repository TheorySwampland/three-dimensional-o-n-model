# 让非高斯磁场与非零两流核在同一格距列复返

**条件推导，待复核。** 取三维最近邻零场余弦 XY 在 $\beta_\chi$ 的无限体积自由态。下文只加一项格点频率条件。一个充分条件是[标准柱固定端曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)的二进平均沿某列前缀有界。这一条件在临界 XY 上仍待证明。结论同时包括带接触项的完整横向二点及分离位置的实角流二点。

## 判据

取 $R=R_j=2^j$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，用下列单位
$$
\begin{aligned}
 z_x&=e^{\mathrm i\theta_x},\quad G(x)=\langle s_0\cdot s_x\rangle,
       \quad g_r=G(re_0),\quad X_R=\sum_{Q_R}G(x),\\
 \Phi_R(f)&=(R^3 X_R)^{-1/2}\sum_x f(x/R)s_x,\\
 S_j&=\sum_{Q_R} z_x,\qquad
 d_j=1-\frac{\langle|S_j|^4\rangle}{2\langle|S_j|^2\rangle^2},\\
 j_i(x)&=\beta_\chi \sin(\theta_{x+e_i}-\theta_x),\quad
 K_{il}(x)=\beta_\chi G(e_0)\delta_{il}\mathbf1_{x=0}
                             -\langle j_i(0)j_l(x)\rangle,\\
 b(R)&=\widehat K_{00}(0,1/R,0)+2-2\cos(1/R),\qquad Y_R=R b(R).
\end{aligned}
$$
$K$ 是无源整数净流的协方差，谱使用键中点。附加的 $2-2\cos(1/R)$ 仅供估计。以 $d_j$ 与 $Y_R$ 的**同一步**为条件，要求对某个 $\epsilon>0$ 和 $L<\infty$ 有
$$
 \boxed{\qquad
 \limsup_{n\to\infty}\frac1n\#
       \{1\le j\le n:\ d_j\ge\epsilon,\ Y_{R_j}\le L\}>0 .
 \qquad}                                                       \tag{1}
$$

**结论。** 可在 (1) 的集合中取趋于无穷的 $j$，使磁场律及磁窗矩趋于一份无接触项、非高斯的极限，并同时有[单流 Ward 插入](../../../ising-to-o-n/work/ising-iii/current.md#单流与全部磁阶的共同极限)。在同一列，存在非零正测度 $\rho$ 于 $(0,\infty)$，$\int (1+M^2)^{-1}d\rho<\infty$，使
$$
\begin{aligned}
 R\widehat K(p/R)&\longrightarrow
      F(|p|)\left(I-\frac{pp^{\mathsf T}}{|p|^2}\right),\qquad
 F(u)=\int\frac{u^2}{u^2+M^2}\,d\rho(M),\\
 R^4 K_{il}(\lfloor Rx\rfloor)&\longrightarrow
      D_{il}(x)=\int(\partial_i\partial_l-\delta_{il}\Delta)
                  \frac{e^{-M|x|}}{4\pi|x|}\,d\rho(M).
\end{aligned}                                                     \tag{2}
$$
两式在各自离零紧集上一致，空间位置按相应中点差取整。第一式还给完整的二点分布，见[调温时的换算](heating.md)。第二式只在离开对角时使用，此处实角流二点是 $-D$。两个端点 $u\downarrow0,\ u\to\infty$ 都有
$$
 \boxed{\qquad
 F(u)=u^{1+o(1)},\qquad
 \rho((0,u])=u^{1+o(1)},\qquad
 D_{00}(u e_0),\ -D_{11}(u e_0)=u^{-4+o(1)} .
 \qquad}                                                       \tag{3}
$$
特别是流质量支撑下达零、上达无穷，没有零质量原子及额外的局域横向二次多项式。此处幂次指对数之比，尚没有得到 $F(u)/u$ 是常数。磁场和式 (2) 的流二点可同时取双向复返极限，过程中不需再给流乘振幅。以上没有断言全阶流矩收敛或磁场中的局域实现。

## 只测标准柱的充分条件

记 $\mathcal T_r$ 为自由侧壁、截面 $[-4r,4r]^2$、两端相距 $2r+2$ 的柱中两端固定角的相对扭转曲率。若
$$
 \boxed{\quad \liminf_{n\to\infty}
                 \frac1n\sum_{i=1}^n\mathcal T_{2^i}<\infty ,\quad} \tag{4}
$$
则有 (1)。此时还可在上述同一列保留某个 $\alpha>3/2$ 的原格估计
$$
 \frac{X_l}{X_R}\le 2^\alpha (l/R)^\alpha\quad(1\le l\le R),\qquad
 \sum_{x\in Q_R}G(x)^2\lesssim X_R^2/R^3 .                         \tag{5}
$$
因而格胞分片的磁二点在局部强 $L^2$ 收敛。若把 (4) 换成 $Y_{2^i}$ 的同式平均条件，仍有 (1)，下面用标准柱取得 (5) 的论证要另保留非高斯性。

证明先用[斜条带累计谱界 (1)](../../../ising-to-o-n/work/infrared/strip.md#结果)和[角谱的单步比较 (7)](../../../ising-to-o-n/work/ward/step.md#单步控制与泡图)，得
$$
 \sum_{i=1}^n Y_{2^i}\le C\left(1+\sum_{i=1}^n\mathcal T_{2^i}\right). \tag{6}
$$
确实 $2^{-i}$ 与 $2\pi/(16\cdot2^i)$ 相差固定倍数，先用单轴谱关于 $2-2\cos t$ 的非负、凹和递增，再用另一横向坐标的谱单调性。附加项的和有界。若已给定一列前缀上 $Y$ 的平均有界，利用[非高斯四点正下密度](../../../ising-to-o-n/work/non-gaussianity/selection/density.md#结论)和 Markov 不等式即得 (1)。实际只须在一列前缀上 $Y$ 超过某一固定门槛的比例严格小于该页的非高斯正比例。

在 (4) 下可换一种选法以叠加 (5)。按[每个前缀的磁纪录 (2)](../../../ising-to-o-n/work/xy-cft/drift/record.md#全部前缀)，有 $\gamma>0$ 使
$\max_{l\le R} X_l/l^{3/2}\gtrsim R^\gamma$。向上取二进，选 $\alpha=3/2+\gamma/2$，于是 $\log_2(X_{2^i}/2^{\alpha i})$ 的历史最大值到 $n$ 至少增长 $\gamma n/2-O(1)$。单步增量一致有界，所以刷新纪录的指标有正下密度。每个纪录都给 (5) 第一式。按[纪录的轴值比较](../../../ising-to-o-n/work/ward/density.md#磁纪录)，$g_r\asymp X_R/R^3$ 于 $r$ 为 $R$ 的任意固定正倍数时成立，且
$$
 \frac{R^3G(x)}{X_R}\lesssim
       \left(\frac R{1+|x|_\infty}\right)^{3-\alpha}
                     \quad(|x|_\infty\le R).
$$
该页只用 $X_l/X_R$ 的上界和轴向对数凸性，较大的 $\alpha$ 保留其证明。平方求和、在分离紧集上取极限给 (5) 余部及强收敛。

在 (4) 的前缀上由 (6) 删去 $\mathcal T_R+Y_R>L$ 的步，$L$ 足够大，仍留正比例纪录。取分别支在单位开盒和四倍闭盒外的两个非负非零光滑磁窗。用上述轴值下界和[两源四阶界 (4)](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，其和的同色负四阶累积量一致为正。要把这读数换成原半径的 $d_j$，可直接用任意聚点的非高斯性和[固定窗比较](../../../ising-to-o-n/work/non-gaussianity/selection/power.md#还可保留格点的两侧估计)。具体地，若 $d_j\to0$，取一份磁聚点。支在单位开盒内的任一非零非负光滑窗，其同色负四阶累积量至多 $C d_j$，因为逐元亏损非负且 $\langle|S_j|^2\rangle\lesssim R^3X_R$。这与[非高斯场的四阶判别](../../../ising-to-o-n/work/os/gaussian.md#判别)冲突。故这些纪录上有共同的正门槛。下文选列时将纪录条件也放入标志即可。

## 复返时保留流的单位

沿 (1) 中比例有正下界的一列前缀，取[双向磁场表](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#用磁场律作为表中坐标)的平移经验极限。各个指标再记录是否入选的零一标志、$Y_R\in[0,\infty]$ 以及[角流质量概率](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度) $\nu_R$ 于 $[0,\infty]$。这些新坐标仍在紧度量空间中，极限平移不变。取典型支撑表，零号标志为一，其每个基邻域在正反两个方向的返回均有正的渐近频率。存在性用逐点遍历定理，见所引双向表证明。由支撑性以一列入选的真格距实现这张表。必要时再抽子列以取得单流插入。

每个入选步都有 $g_R\gtrsim X_R/R^3$。这由[非高斯步的盒和增量 (2)](../../../ising-to-o-n/work/non-gaussianity/selection/anchor.md#两个单步增量)与外半壳的下界、轴向对数凸性得到。故[实相位下界 (1)](../../../ising-to-o-n/work/non-gaussianity/contact/phase.md#结论)给 $c\le Y_R\le L$。极限零号磁场非高斯。若其二点有质量 $a>0$ 集中在原点，令 $M(t)$ 为该二点位移测度在半径 $t$ 的盒中总质量，$M(1)=1$。沿负方向的标志返回 $k\to-\infty$，有 $M(2^{k-1})/M(2^k)\to1$，与每次标志返回都有一致正的盒和增量矛盾。因此没有这个接触项。

零号 $Y_R\to Y>0,\ \nu_R\Rightarrow\nu$。由[角流质量分解 (3)](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度)，(2) 暂时允许
$$
 F(u)=a_\infty u^2+\int_{[0,\infty)}
                  \frac{u^2}{u^2+M^2}\,d\rho(M),
 \qquad a_\infty=Y\nu(\{\infty\}),\quad
 d\rho=Y(1+M^2)d\nu\quad(M<\infty).
$$
在任何固定整数位移 $k$，表中相应的振幅为
$$
             \lim_R Y_{2^k R}=2^k F(2^{-k}).                       \tag{7}
$$
格距单位给相应的谱和分离核分别为 $2^k F(2^{-k}u)$ 及 $2^{4k}D(2^k x)$，没有额外常数。质量分解对有限非零 $u$ 及分离点的核是关于有限振幅与紧化质量概率的连续映射，紧集上一致。因此表的双向返回使磁场及这两核共同返回。

在每个标志返回 $k$，由 (7) 有 $c\le2^k F(2^{-k})\le L$。向两端相邻标志返回之间的步差都是 $o(|k|)$，因为标志返回有正的渐近频率。$F$ 不减，夹在两个相邻返回间即可得 $F(u)=u^{1+o(1)}$。从 $u\downarrow0$ 排除 $\rho(\{0\})$，从 $u\to\infty$ 排除 $a_\infty$。

## 从频率到质量和分离核

记 $A(v)=\rho((0,v])$。对 $0<w<v$，分 $M\le v$ 及其余两部分有
$$
 F(w)-2(w/v)^2 F(v)\le A(v)\le 2F(v).
$$
当 $v\to0$ 取 $w=v^{1+\delta}$，当 $v\to\infty$ 取 $w=v^{1-\delta}$，其中 $0<\delta<1$ 固定。左边减去的部分为 $o(F(w))$。送 $\delta\downarrow0$ 即得 (3) 的质量幂。由轴向 Yukawa 导数，$D_{00}(t e_0)$ 及 $-D_{11}(t e_0)$ 分别是
$$
 \frac1{2\pi t^3}\int(1+Mt)e^{-Mt}\,d\rho(M),\qquad
 \frac1{4\pi t^3}\int(1+Mt+M^2t^2)e^{-Mt}\,d\rho(M).
$$
两个积分均在 $c A(1/t)$ 与 $C F(1/t)$ 之间，给出 (3) 的最后两项。正谱和这些公式也给每个固定分离距离的严格正下界。已有[单个可见半径的质量段下界](../../../ising-to-o-n/work/non-gaussianity/contact/band.md)不要求复返。这里获得两端的幂次靠的是 (7) 对一张共同复返表成立。
