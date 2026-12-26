# 真实未移心标签的有限传播与导数

**研究推导，待复核。** 本页为[真实活动积分的光滑误差](smooth.md)准备几何和确定性估计。固定允许的 GG 参数及窗口常数 $K'$，在高度 $h$ 停止，$a_j=d5^{-j}$，$g_j=e\sqrt{a_j}$，$\ell_j=-\log g_j$，$h\le j\le N$。为叙述方便仍使用原高度号。几何按[重新选定的高处窗口](window.md#标记盒的重新构造)取，铺分半径 $r_j$ 在 $K'\ell_j$ 与 $2K'\ell_j$ 之间，$r_h=r_{h+1}$。取 $h$ 充分大。可以用[固定 $B$ 的大正质量轨道](../convex/action.md#任意固定的质量增量与锐窗)，不要求末层配平。

## 初始条件和记号

固定一份合法区域族 $\sigma$ 与保留数据 $w$，记
$R_j=\mathrm{RR}(\sigma,j)$，$H_j=\mathrm{HO}(\sigma,j)$，后者在高度 $j+1$。取真实活动积分的起始配置 $y$，满足[单点系统的 `Adm` 与 `RefU`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L163-L194)。改变一处或两处实际粗坐标，记位置集为 $D$，键按起点计。只要求

* $D$ 到 $R_h$ 的格距离大于 $C_0 r_h$，且在 $D$ 的 $C_0r_h$ 邻域内有一套小规范，复标量 $Z_h$ 和实键角 $A_h$ 满足
  $$
                  |Z_h|+|A_h|/g_h\le C_1\ell_h^p,\qquad p\le 8.
  \tag{1}
  $$
  $C_0$ 为下文所需的固定大数。相距远时两处可用分开的规范。只给面主角上界 $C_1 g_h\ell_h^p$、$p\le7$ 时，先按[径向规范](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L50-L55)展开即有 (1)，常数可依赖固定 $K'$。
* 各个实标量坐标可在一个固定长度的区间中移动，键角在 $g_h$ 乘同样的区间中移动，取两边各两单位即可。起始数据的外部约束保持。具体地，近 $D$ 的球上由 (1) 及[`MinF1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65)从共同规范的小表直接给 `Adm` 和 `RefU`，因为 $g_h\ell_h^8=o(K'^6 r_h g_h\ell_h^8)$。其余球仍用原参考，保留数据的 `OKw` 只在移除区附近读取。取 $h$ 充分大后只需在中心点验证 (1)。此处不含终点指示函数的微分。

取[原活动积分 `GG`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)中各步的**未移心**实标签 $l_j$，只要求在原窗口内。站点为二维圆盘，键为区间，半径均为 $(K')^2\ell_{j+1}^8$。组成
$$
              Y_h=y,\qquad Y_{j+1}=\mathrm{cn}_j(Y_j,w,l_j) .
$$
整个条件域与 $y$ 的上述变化无关。事实上在每一步由[全部窗口的可容许性](../diagonal/history.md#全部窗口内的小参考场)，有活动站所需的 `Rgl`，可读到最细层。该证明对任意满足上述起始条件和 `Good` 的高层数据成立。移心写法中令 $\eta=l_j-\mathrm{shf}$，则 $|\eta|\le 9(K')^2\ell_{j+1}^8/8$。这里只是核对可容许性，沿不同初值比较时固定的是 $l_j$。

## 有限传播

若两份起始配置只在 $D$ 不同，且取相同的全部标签，则在高度 $j$，两份 $Y_j$ 只在距 $D$ 至多 $C r_h$ **初始格步**的投影柱内不同。$C$ 是固定数，可在 $C_0$ 前确定。确实[`zc,tc,cnf`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L77-L102)中，活动中心只读父块半径 $r_{j+1}/10-6$ 的球。虽然临界方程在全环面上求解，输入由该球的折叠完全确定。由[`fib` 和五步相位](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L76-L133)，补齐跨面键只多读固定格步。故总扩大按高度 $h$ 的格步至多
$$
            C\sum_{i\ge h}5^{-(i-h)}(r_{i+1}+10)\le C' r_h .
\tag{2}
$$
[铺分距离](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L59)使每个 $R_j,H_j$ 均在 $R_h$ 的下方。取 $C_0$ 足够大，整个传播柱及所需余地均不遇保留站。

关于所用盒的形状，可先用一个固定倍数 $L r_h$ 的邻域包住传播柱及下文所有逐层扩大的余地。两起点相距超过 $10L r_h$ 时分别用两只盒，否则用一只较大的盒同时罩住。每只盒均留连续的立方环带，宽度为若干个 $Lr_h$。将 $C_0$ 取成这些数的固定大倍数，基础环面边长再取充分大。未假定总活动区形状规则。

## 逐层小规范

在略小的上述盒内，对每一级、每一条真实标签路径都可取实键角，使
$$
           \boxed{\quad
             \|Z_j\|_\infty+\|A_j\|_\infty/g_j
                                  \le C_{K',C_1}\ell_j^8 .
           \quad}                                                  \tag{3}
$$
这里允许逐步舍去 $C r_{j+1}$ 个父格步的边带，损失总宽度满足 (2)。实势取[局部线性延拓](lifting.md#逐层的应用)
$$
                   A_{j+1}=\mathcal E A_j+\mathcal K F_{j+1},
    \qquad  \|\mathcal E A_j\|_\infty\le\tfrac15\|A_j\|_\infty ,
\tag{4}
$$
其中 $F_{j+1}$ 是实际面主角，$\mathcal K$ 为[立方同伦](lifting.md#一步的链映射)。确实每份实际构形在所需盒的面主角由[全标签界 (5)](../diagonal/history.md#全部窗口内的小参考场)控制在 $K'^6 r_j g_j\ell_j^8$ 内，故闭性和粗细恒等式均无主支问题。可在每级将实际标量一同换到 (4) 的规范。

给出 (3) 的收缩细节。给定层 $i$ 与固定正整数 $b$，以该层的局部规范小表、外部延零求临界解。设
$M_i=\|Z_i\|_\infty+\|A_i\|_\infty/g_i$，且 $g_iM_i$ 足够小。对同一解向细处读取 $1\le u\le b$ 级，不加标签，得到的实际模长和面主角分别至多
$$
                C 5^{-u/2} M_i,\qquad C 5^{-2u} g_i M_i .
\tag{5}
$$
第一式由[小场跨级界](../diagonal/guard.md#连续若干步的标量收缩)，第二式用[`MinF4`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L100-L115)的曲率界或直接由细临界解的一阶差分按细面平均。两项的常数不依赖 $b$。这里的零标签读取是同一份全表解，不是另行假设真实折叠中心逐步完全相同。

与任一实际路径比较，在末层球内 (5) 的右端只需再加
$$
               C_{b,K'}\ell_{i+u}^8,\qquad
                     C_{b,K'} g_{i+u}\ell_{i+u}^8 .
\tag{6}
$$
按[中心与真实球内坐标的匹配](../diagonal/localize.md#球心的读数)，用父小表所给的同一参考解，对每个内部子块用相位转回参考标签，实际归一标量和实键与参考子层数据的差至多 $C g_{i+1}(K')^2\ell_{i+1}^8+C e^{-cK'\ell_i}$。只须真实输入的该球小、轴标签窗成立和远离保留站。保持参考实表再作下一步时，若上一步另有数据差 $\delta$，按[小场导数尾](../diagonal/insertion.md#定义与场界)在相同实表中只再付 $C\delta$；跨面键只读相邻块和固定的补键路径。逐步限在内缩的球并延零，始终可在当前输入的实小规范中直接比较，规范变化只旋转标签，模长界保持。此即[固定几步收缩的证明](../diagonal/guard.md#连续若干步的标量收缩)将标签上限 $\ell^2$ 换回真实最大窗口。因 $b$ 固定，指数尾可并入 (6)。起始域需扩大的格步数按 (2) 控制。这个比较只读模长和面主角，无需其每步选择的规范恰与 (4) 一致。

由 (4)，在第 $i+b$ 层有
$$
 \begin{aligned}
 \|A_{i+b}\|_\infty
      &\le 5^{-b}\|A_i\|_\infty+
            C\sum_{u=1}^b5^{-(b-u)}\|F_{i+u}\|_\infty\\
      &\le C'5^{-b}g_i M_i+C_{b,K'} g_{i+b}\ell_{i+b}^8 .
 \end{aligned}
$$
故 $M_{i+b}\le C''5^{-b/2} M_i+C_{b,K'}\ell_{i+b}^8$。固定 $b$ 使首项收缩因子至多 $1/2$，中间不足 $b$ 步照 (5)–(6) 估计。从 (1) 出发逐段归纳得到 (3)，因 $g_j\ell_j^8$ 足够小，所有使用的小球保持成立。

比较起始不同的两条路径时，(4) 是局部算子，且两份初始表可取同一站点规范。由 (2)，两条路径的实势在各个预留环带相同，原圆周键也相同。在单连通盒中从原键改到实势的规范只差共同相位，故可在每个连通环带上的一个公共点配平，使两份规范在整个该环带上一致。可把它们向盒外作相同延拓，远离这些盒处置为恒等。由此在第 $j$ 层得到**相同背景下的局部开关**：所有变动集中在 $O(r_h)$ 个初始格步的盒内，在各盒所需区域有 (3)。无须对相位的配平选择求导。规范变换为一的区域含全部保留集及其余地，故[正活动积分的规范变化](boundary.md#终点的两种读数)保持保留变量和积分值。

## 每步微分的常数

对于一份固定标签序列，实际 $\mathrm{cn}_j$ 在传播柱内的映射以
$$
                   (g_j Z_j,\text{键的局部实角})
                 \longmapsto (g_{j+1} Z_{j+1},
                                      \text{子键的局部实角})
$$
作坐标。这里始终在实际圆周键的局部弧上微分，**不**对 (4) 选出的规范求导。各个固定阶导数作为 $\ell^\infty$ 多线性算子的范数至多 $C_m$，常数与 $j,h,N$ 无关，并可独立于已取充分大的 $K'$。要点是没有每步一个 $\ell_j$ 的损失。

具体地，先在一个当前配置附近取固定站点规范把它的这一块变小。 [中心的规范协变](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L113-L132)只乘固定单位相位，键标签不变，标量标签亦可随此规范作固定旋转。沿给定小变化，折叠标量用原实坐标和共轭的独立复延拓。在距中心 $d$ 的一个输入上，径向路径长度至多 $3d$，折叠的原像在相同或更近距离。因所有径向键及面角均在小主支，求 $m$ 阶导数时该处至多付 $C_m(1+d)^m$。对折叠后的小表求解，中心块内读数及其固定阶数据导数均有至最远数据坐标的指数尾。这是[单开关与 Cauchy](../diagonal/insertion.md#定义与场界)用于子层的 `dat`、平均键和固定块的 `phs`。各阶导数的指标求和以最大距离的指数吸收上述所有路径长度和坐标个数，故界为 $C_m$。缩放回层单位时，`zc` 的输出乘 $g_{j+1}$ 后，最细单位的分母被抵消，`tc` 本来就是下一层实角。标签平移不改导数。输入 `fib` 时各自由键在相对代表上很小，树键为一；[五步相位公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L76-L133)的各对数局部在线性实角支上，补齐键只付固定常数。这里可逐点选弧，未要求跨步使用一个全局角坐标。

同理，层 $j$ 的单站折叠密度
$V_j=\mathrm{eLh}+\mathrm{wLh}$ 的至多 $m$ 阶导数界为 $C_m g_j^{-2}$，用[经典能量和相互作用的局部小球界](../convex/action.md#局部导数与纯角项)。一步实际核 $\mathrm{kerX}$ 是固定块内协变平均的模平方，导数界亦为 $C_m g_j^{-2}$。最细层的[真实局部作用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L60-L71)直接满足同一界，因所有受影响的面主角在小主支内。

因此对任意固定阶数 $m$，从 $h$ 到 $j$ 的合成导数上界可取 $C_m^{\,1+j-h}$。一阶用链式法则相乘。高一阶的递推中，该阶旧导数只乘一阶新导数，其余是更低阶旧导数的有限乘积，按阶数归纳可增大指数底数使其保持。这给出与塔深度至多指数增长的粗界，所需的更小误差在[相邻截断深度](smooth.md#逐个深度保留正积分)中取得。
