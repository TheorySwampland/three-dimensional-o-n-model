# 深 Higgs 窗中按物理长度计的贯穿代价

**研究推导，待复核。** 取[同一反项下的深 Higgs 族](../diagonal/range.md#结论与量词)。先在零增量写证明。固定 $\kappa>0$ 及共同的小 $d>0$，$E=e\sqrt d=e^{-\ell}$，$\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，最粗环面边长 $M$，最细边长 $n=5^NM$。$K\in\mathbb Z^3$ 是[真实曲率的三个整数周期](../diagonal/winding.md)，$X=*F_N/(2\pi)$，每个方向所有平行面求和为 $nK_i$。不冻结标量，不限制周期。这里 $\ell$ 是固定电荷的参数，不能替换为 $-\log g_N$。

## 结论

存在 $c>0$，$\ell$ 充分大后，对 $N\ge1$ 及每层所有充分大的共同容许环面，要求 $M$ 再为一个固定偶数的倍数，有
$$
  \boxed{\quad
   \mathbb E\left[e^{c\ell^{13}M\|K\|_1}
                          \mathbf1_{\{K\ne0\}}\right]
                                  \le e^{-c\ell^{13}M}.
  \quad}                                                          \tag{1}
$$
$c$ 和 $\ell$ 的门槛都不依赖 $N$。于是[常源压强](../diagonal/bias.md#结论)在物理源 $|H|_\infty\le c\ell^{13}/d$ 时为零。由[周期配分的质量序](../diagonal/winding.md#有限格结论)，可降至任意更小的质量。对更一般的深 Higgs 窗见末节。式 (1) 加强[固定层的指数尾](../diagonal/meissner.md#结论)，其用途是[外荷的线性下界](tension.md)。

利用末层真实标量相位，把曲率中的整数部分搬到物理粗格。在无荷真空只需估计不良粗键的同时概率。先在有符号展开上估计**全体**不良粗键的指数矩，回到真实律后再作棋盘。这样无须在每一枚最细面上引入标记。幂 $13$ 来自已给的窗口和铺分大小，不是预言的物理渐近。

## 有符号展开中被移除的末层站点

用[末层密度及参数](../gauge/coarse.md#末层的输入)，$P=\ell^4$，$\ell_j=\ell+j\log(5)/2$。令 $Z$ 为真配分，$w_\sigma$ 是无标记分离族 $\sigma$ 的末层有符号密度，$R_\sigma$ 为源码 $\mathrm{RR}(\mathrm{famS}(\sigma),0)$。这份移除集不包括仅因末层标签失败而产生的扩大区。则
$$
     Z^{-1}\sum_\sigma e^{c\ell^{13}|R_\sigma|}
                                 \int |w_\sigma|\le e^{CM^3}.     \tag{2}
$$
说明指数中可保留的余量。沿用[保留区总量证明](../diagonal/history.md#保留区与有符号权重的总量)，对每一族直接停在[未对形状求和的钉扎质量界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L120-L139)。外部 Gaussian 的缩放因子取一。有
$$
       Z^{-1}\int |w_\sigma|
          \le \exp\{CM^3-G(\sigma)+C_t^{12}\mathrm{costF}(\sigma)\}.
                                                                    \tag{3}
$$
$C_t$ 是固定类常数。$G$ 是[违反源和失败标签的得益](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L67-L80)中不含连续坐标的部分。式 (3) 只用了窗口内的余项、钉扎高斯和[真分母下界](../gauge/coarse.md#分母)。

每个分量取其 $\mathrm{datS}$，合成全族的数据集。无标记时只有高度 $j=1,\ldots,N$ 的步数据与最粗失败标签。记其数目为 $u_j,v$。不同分量没有共同数据，因为[各数据的足迹并为分量的站集](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDatProof.lean#L263-L279)，每个足迹非空，分量站集相隔大于连接半径 $r$。给定数据集也唯一确定原族。确实将两足迹距离至多 $r$ 的数据连接，各分量内部按[数据连通性与单射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDatProof.lean#L477-L534)连通且可恢复其结构，不同分量间没有这样的边。

由[族的逐项代价](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriB.lean#L24-L105)和[族的得益](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriB.lean#L175-L196)，有
$$
 \begin{aligned}
 G(\sigma)&\ge c_1\big(\sum_j\ell_j^{16}u_j+\ell^8v\big),\\
 \mathrm{costF}(\sigma)&\le C_1\big(\sum_j\ell_j^{11}u_j+\ell^4v\big),
       & |R_\sigma|&\le \sum_{\text{数据 }D} c_N(D,0).
 \end{aligned}                                                      \tag{4}
$$
这里 $c_N(D,0)$ 是 $\mathrm{cN}$ 的末层值，非负整数。第二式逐数据使用[步数据的上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L141-L175)与[标签的上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L227-L246)。特别每项 $\mathrm{cst}(D)\ge P^2 c_N(D,0)=\ell^8 c_N(D,0)$，故末层失败标签的 $c_N(D,0)$ 在 $\ell$ 充分大后必为零。于是
$$
        \ell^{13}|R_\sigma|\le C\ell^5\sum_j \ell_j^{11}u_j
                              \le C\sum_j\ell_j^{16}u_j .          \tag{5}
$$
取 (2) 中 $c$ 充分小，合并 (3)–(5) 仍保留第一行得益的一半。可选择的步数据至多 $17 M^3 125^j$，来自两份违反或领头标签及另一次站点标签，见[计数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriE.lean#L51-L73)。末层标签至多 $4M^3$。将数据集放宽至任意子集，乘积和的对数至多
$$
             C M^3\left(e^{-c'\ell^8}
                        +\sum_{j\ge1}125^j e^{-c'\ell_j^{16}}\right),
$$
即得 (2)。这一步只重用形状上界前的估计，未把 $\ell$ 依赖的指数塞入必须预先固定的气体参数。

## 真实增广律的大角键

按[正律上的末层读数](../diagonal/witness.md#正律上的径向读数)逐步作实际圆周键平均及复标量平均，噪声相互独立，仍以高度 $0$ 表末层。从末层标量 $Z_0$ 读出站相位，使其变为非负实数，在这一规范下记末层键主角为 $a_l$。标量等于零的事件可按零概率删去。置
$$
                  B=\#\{l:|a_l|\ge 1/4\}.
$$
有
$$
                      \mathbb E e^{c\ell^{13}B}\le e^{C M^3}.      \tag{6}
$$
确实 $e^{c\ell^{13}B}$ 是有限体积中有界可测的末层规范不变读数，故可直接乘入同一份有符号展开。下面验证在 $w_\sigma$ 的非零处，这些大角键必碰到 $R_\sigma$。

用 $R'$ 表所有 $\mathrm{ovR}(0,c)$ 的并，含移除站及失败标签的邻域。其外每个站点的模长标签及发出键的角标签绝对值都至多 $P$。这是[保留窗和未占标签的窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L112-L131)，使用[末层标签取值](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L52-L60)。故此处模长为 $d/E+O(P)$，发出键的主角至多 $EP$。在 $R'$ 内使用[末层的 $\mathrm{OKz}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L148-L153)。解释为何可用此条件。在非空族上对[分量点态界及保留因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L82-L113)把 $\mathrm{WW}$ 外的实标签取零，移除标签仍由分量变量给出。左边的每个因子只读本分量标签和本分量变量，未变且严格正，右边的 $\mathrm{kepF}$ 含 $\mathrm{OKz}$ 指示。因[扩大宽度 $\rho_w=4r$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L80-L85)，$R'$ 上站点及一切碰到 $R'$ 的键和端点都在 $\mathrm{WW}$ 内，所得条件即实际末层条件。空族只有窗内标签。

由[深处的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L30-L42)，$\mathrm{dpS}(\sigma,0)\subset R_\sigma$。对不在深处的 $R'$ 内站点及不碰深处的相邻键，[站点和协变差条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L24-L39)给
$$
       \big||Z_0(x)|-d/E\big|\le C\ell_1^8/d,\qquad
       \left||Z_0(x)|-e^{ia_l}|Z_0(y)|\right|\le C\ell_1^8 .
$$
这里 $\sqrt E\le d$，$l=xy$。两端模长至少 $d/(2E)$，所以 $|1-e^{ia_l}|\le C_d E\ell_1^8$。这说明 $B\le6|R_\sigma|$，由 (2) 对分量积分取模即得 (6)。不能把所有失败标签都当作大角，(5) 没有给它们相同的指数。

对任意不同的末层键 $l_1,\dots,l_k$，还有
$$
      \mathbb P\big(|a_{l_j}|\ge 1/4\ \forall j\big)
                                  \le e^{-c'\ell^{13}k}.           \tag{7}
$$
证明用[原站点面的反射棋盘](../diagonal/guard.md#反射复制)。每枚键及两端标量在原格仅用相邻两个最粗块和其中的各层噪声。取边长 $4\cdot 5^N$ 格步的棋盘，$8\mid M$，按方向和键起点模 $4$ 的三个坐标分类。对同一类平移棋盘，使每枚所选键的全部读数严格内置于各自胞，且一胞至多一枚。逐胞独立噪声可以先积分，得到非负的真空胞函数。反射复制到全部胞后，只看三坐标奇偶都与原字母相同的胞，有至少 $M^3/(8\cdot4^3)$ 枚**同向**原网格的大角键。其噪声在不同胞间可取为原全格噪声，因支撑不交，其余指示可全舍去。这一事件由 (6) 至多为 $\exp(-c''\ell^{13}M^3)$，$\ell$ 足够大。于是每枚原字母开全胞数次根后付 $\exp(-c'''\ell^{13})$。在有限多类中只取所选键数最多的一类即得 (7)。若恰需两种镜向的字母，也可将棋盘奇偶一并分类。整个论证不需要粗化路径本身具有反射协变性。

## 真实粗曲率的整数部分

令 $F_j$ 为弧度单位的真粗面，$\widetilde U_0$ 为[按真实填面提升的理想末层键](../guard/half.md#实面提升与角字符)。在**同一实际**末层标量相位规范中，记其主角为 $\widetilde a$。理想环量等于 $\exp(i F_0)$，故
$$
                n_0=(F_0-d_{\rm lat}\widetilde a)/(2\pi)
                   \quad\text{为闭的整数二上链}.                  \tag{8}
$$
逐层真实面平均保持所有截面的周期，见[各偏移的截面和](../diagonal/zero.md#条件积分中周期的位置)。实外差分的周期为零，故 $n_0$ 的周期仍为 $K$。这里不对粗化的每一面擅取主支。

给定一组不同的末层面 $A$，有
$$
       \mathbb P(n_0(p)\ne0\ \forall p\in A)
                                  \le e^{-c\ell^{13}|A|}.          \tag{9}
$$
在一枚面附近取固定数个最粗格步的扩大。若其中各高度的真面弧度均至多 $1/100$，则该面周围的理想键等于实际键，由[小圈比较](../guard/half.md#实面提升与角字符)。若四边又都不是大角键，则 (8) 只能为零。从 $A$ 中取正比例个扩大后相隔足够远的面。对选出的每一面，指明一枚大角键或某高度的真面超界。前者由 (7) 控制。后者对 $k$ 个分离盒同时发生的概率至多
$$
         \left(C\sum_{j=0}^N 125^j e^{-c/g_j^2}\right)^k
                                           \le e^{-c' k/E^2}.
$$
因为 $F_j/g_j$ 拉回最细面为范数至多一的线性表，所选不同盒的拉回支撑互离，可把它们带符号相加，作一次 Maxwell 次高斯估计，再对位置和高度求并，见[同时真面尾](../guard/sparse.md#分离与固定基线的守卫)。在两类见证中取较多的一类，有限选择的指数代价被吸收，即得 (9)。

由 $|n_0(p)|\le2+|F_0(p)|/(2\pi)$，还有
$$
  \mathbb E\left[
       \mathbf1_{\{n_0(p)\ne0\ \forall p\in A\}}\,
         e^{u\sum_{p\in A}|n_0(p)|}\right]\le e^{-c'\ell^{13}|A|},
                   \qquad u=c''\ell^{13}.                           \tag{10}
$$
对指示与指数用 Cauchy–Schwarz，后者取平方后对各符号求和，由真面平均收缩和次高斯给 $\exp[(\log2+4u+C E^2u^2)|A|]$。以 (9) 固定充分小 $c''>0$ 即可。

## 非零周期分量

在末层对偶格上，$*n_0$ 是无源整数流。把其非零边集按共端点分连通分量，每一份仍无源。只取周期向量非零的分量，边集之并记为 $A$。每一份至少有 $M$ 条边，因在某方向每一截面都须有非零通量。并且
$$
                    M\|K\|_1\le\sum_{p\in A}|n_0(p)|.
$$
$K\ne0$ 时 $A$ 非空。在 (10) 对所有候选分量族求和，不再要求它们是完整分量。一份长度 $l$ 的连通边集至多 $3M^3 C^l$ 种，在有界度的边邻接图上取生成树往返遍历即可。按分量数求和，以有序族放大，故上界为
$$
          \sum_{j\ge1}
             \left(3M^3\sum_{l\ge M} C^l e^{-c'\ell^{13}l}\right)^j
                                \le e^{-c'''\ell^{13}M}.
$$
缩小常数即得 (1)。同时对实外源 $H$ 及复源的实部在所述范围内，绕数指数与一之差的期望绝对值至多 $2e^{-c\ell^{13}M}$。使用恒源压强时，沿共同容许倍数读出零值，再由[压强存在性](../diagonal/bias.md#同一周期表的平移拼接)应用于固定层冻结中心。

## 更换末层物理单位

固定 $t_+<4\kappa$，按[停在较细高度](../diagonal/segment.md#停在较细高度)，对 $t\le t_+$ 取
$$
 \lambda=\sqrt{1-t/(4\kappa)},\quad
 i=\max(0,\lceil\log_5\lambda\rceil),\quad
 d_i=d5^{-i},\qquad \ell_i=\ell+(i/2)\log5 .
$$
末层真空参数换成 $\lambda d_i$，处在同一个正紧区间，最细电荷不变。对 $N>i$ 和每层充分大共同容许环面，(1) 以 $5^iM,\ell_i$ 代替 $M,\ell$，可用同一个 $c$。这里 $\ell$ 门槛允许依赖 $t_+$，只需[共同门槛](../diagonal/uniform.md#要用的结论)中同一组末层估计。物理常源的范围相应为 $c\ell_i^{13}/d_i$。证明先用随体积的原中心，加上该重标后的固定质量。在[中心稳定开区间](../diagonal/range.md#结论与量词)中允许小的常数进一步改变，所有末层估计不变，故每个固定 $N$ 可直接改用冻结中心。也可把质量往上略增再用周期配分序。所有极限仍是逐层先送体积，没有按外源或按要测量的整数荷选择不同的反项。
