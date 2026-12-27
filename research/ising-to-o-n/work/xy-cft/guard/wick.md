# 固定精度高斯表上的准确六字补全

**固定共形聚点上的推导和条件判据，待复核。** 用[消矩表 R44](../relative/difference.md)和[六张表 Wf69](../weakform/six.md)。报告只读固定有限组线性磁窗，每格有限三角多项式，各概率有共同正底。共同前缀按七张表选择，所需局部试验只用固定有限数目的坐标。以下将 G28 中的起始噪声取成任意充分小的**固定常数**，准确保持真实五字上的交错密度。六字在给定新的高斯表后可以相关。

## 真实六字的正核

记 $U=B_{20N}$，$S_i$ 为 $i$ 格上的全部线性磁窗，$S=(S_i)_{i\in U}$，固定位数乘 $|U|$ 为 $m$。在 $y\in\mathbb R^m$ 上写
$$
          p_x(y)=\prod_{i\in U} T_{x_i}(y_i),\qquad
          \mu_l=E[p(S)^{\otimes l}] .
$$
$x$ 是一张整表，$\mu_l$ 为实际 $l$ 张表的边缘。取固定 $\sigma>0$ 足够小，$Y=S+\sigma Z$，$Z$ 为独立标准高斯，$\mu=\mathcal L(Y)$。记
$$
     \mathcal D_\sigma=\exp(-\sigma^2\Delta_y/2),\qquad
     K_l(y;\mathbf x)=
          \mathcal D_\sigma\prod_{j=1}^l p_{x_j}(y)
                    =\prod_{i\in U} \mathcal D_{\sigma,i}
                               \prod_{j=1}^l T_{x_{j,i}}(y_i).
                                                                    \tag{1}
$$
这里只在有限三角多项式上逐频率乘 $e^{\sigma^2|k|^2/2}$，$\mathcal D_{\sigma,i}$ 只做一个格位。每个因子在 $\sigma=0$ 时至少 $\kappa^l$，$\kappa$ 为单字正底。每个有限频率的乘数在零连续，故可使全部 $l\le6$、每个格位因子至少 $\kappa^l/2$，选择与 $N$ 无关。对任意一张表求和恢复 $K_{l-1}$，$K_0=1$。各张表可交换，且
$$
             E_Z K_l(S+\sigma Z;\mathbf x)
                               =\prod_{j=1}^l p_{x_j}(S).
$$
特别在 $\mu$ 下以 $K_l$ 抽样准确得到 $\mu_l$。

也可直接用[I39 的高斯分箱](../interior/ladder.md#理想字母与用作标记的读数)及有限次正向重启。条件于所有私有高度，每格各份原始生成行可写为 $A_j S_i+G_j$，$G_j$ 标准高斯，$A_j$ 范数一致有界。为读 $l$ 份，令 $A$ 为竖排 $A_j$，给定 $Y_i$ 后用 $A Y_i$ 加协方差 $I-\sigma^2 A A^*$ 的联合高斯。取 $\sigma$ 使该阵至少为 $I/2$。给定真场再积掉 $Z_i$ 后，恢复各份独立的原行。独立全支撑混入和逐胞有限次重启可以接在这批行之后。对下节含导数的式子，在第 $j$ 份的均值 $A_j y$ 上独立引入平移 $A_j u_j$，再对 $u_j$ 作相应方向导数。这样外微分和积分换序均可直接用高斯密度，不需对分箱指标求导。该版本取纯高斯分箱配正底及其有限次重启即可。

## 一枚共闭四向量

写 $p_j=p_{x_j}$，$\mathcal D_\sigma$ 对形式逐系数使用，$d_y$ 为实向量空间中的外微分。置
$$
    A_l(y;\mathbf x)=\mathcal D_\sigma
             \sum_{j=1}^l(-1)^{j-1}p_j\,
                    d_y p_1\wedge\cdots\widehat{d_y p_j}
                                      \cdots\wedge d_y p_l .
$$
有
$$
 \boxed{\quad
      \sum_{x_6}A_6=-\tfrac15 d_y A_5,\qquad
      |A_l|+|d_y A_l|\le C N^C K_l,\quad l=5,6 .
       \quad}                                                       \tag{2}
$$
第一式按 $x_6$ 求和仅第六项保留，负号是 $(-1)^5$。每个被求导的槽只改一个格位因子，有导数的位置不超过六个，故按 (1) 的正底估计即可。独立引入 $u_j$ 的版本中，$d_y$ 是全体 $d_{u_j}$ 之和，同槽的二阶导数被外积消掉。对任意被求导行只用高斯密度相应导数的一阶绝对矩，故 (2) 同样成立。

用 Wf69 的 $\xi=D\wedge P_1\wedge P_2\wedge P_3$。$J$ 以半径 $C N$ 外的[球面代表](../oddgain/fixed.md) $Z_\infty$ 给出，置
$$
          V(y)=E[Z_\infty\,\bigwedge\nolimits^4(d_\Phi S)\xi
                                                   \mid Y=y] .
$$
$d_\Phi$ 指沿真场共形变换的微分。实磁窗及其四个方向的速度有各固定阶矩，故 $\|V\|_{L^a(\mu)}\le C_a N^C$，$a<\infty$。对每个紧支光滑三形式 $\eta$，
$$
       \int \langle V,d_y\eta\rangle\,d\mu=0,\qquad
       a(\mathbf x)\mu_5(\mathbf x)
                     =\tfrac15\int\langle V,A_5(\cdot;\mathbf x)\rangle
                                                                    d\mu .
                                                                    \tag{3}
$$
这里 $a$ 为 Wf69 (1) 的密度。第一式把 $\eta(S+\sigma Z)$ 拉回真场，对固定 $Z$ 用[李代数边界](../weakform/tetrahedron.md#读数和转移公式)，$d_\Phi Y=d_\Phi S$。第二式在给定真场后算高斯卷积，恢复未作 $\mathcal D_\sigma$ 前的交错项，再用 Wf69 的交错性使五项相等。以上对所有给定 $N$ 都是准确等式。

## 用于消漂移的充分条件

令 $p_*=s/(s-1)$ 同 Wf69。若沿一列 $N\to\infty$ 有五向量 $B$ 满足
$$
 \begin{gathered}
       \int\langle V,\eta\rangle\,d\mu
                   =\int\langle B,d_y\eta\rangle\,d\mu ,
       \qquad
       \|B\|_{L^t(\mu)}\le e^{o(N)},\quad t>p_* ,                   \tag{4}
 \end{gathered}
$$
其中 $\eta$ 遍历光滑紧支四形式，则 $J(H)=0$。允许第一式左边的 $V$ 换成 $V+e$，$\|e\|_{L^{p_*}(\mu)}=O_K(N^{-K})$ 对任意固定 $K$ 成立。确实取
$$
       b(\mathbf x)\mu_6(\mathbf x)
                =-\int\langle B,A_6(\cdot;\mathbf x)\rangle\,d\mu.
$$
由 (1)–(2)，$\|b\|_{t,\mu_6}\le C N^C\|B\|_{t,\mu}$。求第六字的边缘，代 (2)–(4)，即得 $a$，有余项时至多 $C N^C\|e\|_{p_*,\mu}$。把 $A_5$ 用于 (4) 可先乘大球截断再放开，因 (2) 有界。$b$ 交错，故可用 Wf69。还可只要求 $B$ 的范数为
$$
             \big\|E[|B(Y)|\mid\mathbf x]\big\|_{t,\mu_6}
                            \le e^{o(N)}
$$
于 $K_6$ 的真实抽样中，证明未变。

## 一张更精细的白表

$S$ 的线性读数可写成 $A X$，$X$ 是各格预选有限组实正交归一光滑磁窗的读数，正交按普通 $L^2(dx)$，包含两色。因格位内支，$A$ 是固定大小的逐格分块阵。可在每格加入任意其它正交光滑窗。令 $Y'=X+\sigma'Z'$，$\sigma'>0$ 充分小而固定。用
$$
         Y=A Y'+W,\qquad
      W\ \text{独立，协方差为}\ \sigma^2 I-(\sigma')^2 A A^* .
$$
这给出从固定精度白表的有限投影生成 $Y$ 的核。把 $V$ 的定义换成 $V'$，用 $X$ 及 $Y'$。若 (4) 在较细的表上成立，则按该核投影，取
$$
        B(Y)=E[(\bigwedge\nolimits^5 A) B'(Y')\mid Y].
$$
对每份 $W$ 先把测试形式拉到 $AY'+W$，使用链式公式和 $d_\Phi S=A\,d_\Phi X$，再积分 $W$ 即得 (4)，费用至多固定倍。非紧支拉回可用普通截断处理。这里精细表的窗可随 $N$ 增长，只要求每个 $N$ 有限。若有余项，其四次外幂代价同样只付固定倍。

## 在 G28 取固定噪声

取 (1) 所用的 $S,\sigma$，仍可用[G28 的凸输运检验](volume.md#条件)。在该文 (1)、(3) 中将 $p(y)^{\otimes6}$ 换成 $K_6(y)$，只令 $\theta=e^{-N^{1/3}}$ 趋零。各 $S_i$ 有共同平方指数矩，故凸输运的增长与体积公式仍可用。将该文 (4) 中的 $\alpha_6$ 改为 $A_6$ 沿 $y_t$ 的拉回。(2) 的外微分关系与 (3) 使 (5) **准确等于** $a\mu_5$，终点的拉回仍为零。对真窗取紧截断后可用常规微分，放开时只需一阶速度的有限矩和 $DF_\theta,DG_\theta$ 的有限上界。故检验 (2) 仍只要求投在六字上的体积有指定弱矩。现在各格噪声在全部尺度共用一个正下界。

本页的消漂移条件只需对一枚实际 $V$ 构造五向量，并未断言整个高斯表的微分复形有统一 Hodge 谱隙。即使各格的噪声固定，(4) 或 G28 的投影矩仍需证明。
