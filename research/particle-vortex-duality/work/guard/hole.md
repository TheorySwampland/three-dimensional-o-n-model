# 有孔区域中的正活动积分

**研究推导，待复核。** 在[有限层大正质量](../current/heavy.md#量词)的同一 GG 原格环面上，将真实增广律分成若干个非负的条件积分。每个条件积分中的活动标签都用 GG 的原宽窗。这里只借用 GG 的铺分、标签换元和已证的活动积分估计，不使用带符号的结构系数。

## 结论

固定 $\kappa,d,e$ 及配平中心。令 $a_j=d5^{-j}$、$g_j=e\sqrt{a_j}$、$\ell_j=-\log g_j$，停止高度为 $h<N$，$a=a_h$、$g=g_h$、$\ell=\ell_h$、$s=5^{N-h}$。取
$$
                  t=2Be^2/a,\qquad \mu_t-\mu_*=B/s .
$$
先固定充分大的 $B$，再取[高处重选的锐窗](../convex/action.md#任意固定的质量增量与锐窗)常数 $K'$ 充分大，最后取 $h$ 充分大。沿用该处允许的中心误差。下文将 GG 编号 $0,\ldots,N-h$ 写回 $h,\ldots,N$。$K$ 表本次的 $K'$，$p_j=\ell_j^8$，$r_j=\mathrm{rh}(j)$，$r_h=r_{h+1}$。每个 $N$ 取充分大的容许环面，所有铺分与窗口参数在抽样前选定。

在一套实际粗化网格上，$Y_j=(Z_j,U_j)$ 包括真实添加噪声的复标量和圆周键。记
$$
    y=Y_h,\quad \phi_j(p)=\arg U_j(\partial p),\qquad
    F_j=g_j X_j,\qquad
    X_j=5^{-(N-j)/2}\mathcal Q_{N-j}\mathfrak f ,
$$
$\mathfrak f$ 为动能归一的最细真曲率，$\mathcal Q$ 为[实面平均](half.md#实面提升与角字符)。令 $\chi=\psi^2$ 取光滑偶函数，$0\le\chi\le1$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零。可取 $\psi=\cos(\pi\beta/2)$，其中 $\beta$ 为取值 $[0,1]$ 的光滑偶函数，分别在上述两处为零和一。记 $\chi_p=\chi(\phi_h(p)/(g\ell^3))$。

存在如下离散变量与保留数据。

* $S$ 是一组物理边长 $d$ 的格盒。$J$ 是一组高度 $h$ 的面。$S$ 决定一个合法的 GG 区域族 $\sigma$，记 $R_j=\mathrm{RR}(\sigma,j)$，$H_j=\mathrm{HO}(\sigma,j-1)$，$D_j=\mathrm{dpS}(\sigma,j)$，$H_j$ 只用于 $j>h$。$R_N=\varnothing$。$S$ 可空，也可覆盖整个环面。
* $w$ 含所有保留复标量标签及自由键的相对角。另以 $n$ 记保留的最细面整数差额。$dw$ 用复 Lebesgue 及主角的归一 Lebesgue 乘积，$n$ 用计数测度。
* 记 $\mathcal P_D$ 为四角全在 $D_h$ 的终点面。$J\subseteq\mathcal P_D$。$S,J,n,w,y$ 的联合律相对各离散表的计数测度及 $dw\,d\mathrm{vol}(y)$ 有密度
    $$
       \boxed{\quad
         A_{S,J,n}(w,y)\ \mathcal G_\sigma(w,y)\,
           \prod_{x\notin D_h}\mathbf1_{|Z_h(x)|\le\ell^3}
           \prod_{p\notin\mathcal P_D}\chi_p .
       \quad}                                                       \tag{1}
    $$
    $d\mathrm{vol}(y)$ 为复 Lebesgue 和键 Haar。$A\ge0$ 只读 $y$ 在 $R_h$ 的 $4r_h$ 邻域内的数据，含所有归一常数。$\mathcal G_\sigma$ 恰为[未移心的活动积分 GG](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)。在其余因子为正处有 $\mathrm{Adm}$ 及 $\mathrm{IndC0}$，可按下文用 $\mathrm{IndC1}$、$\mathrm{IndC3}$。特别在孔的 $4r_h$ 邻域以外固定外围、改变内区时，只剩该积分、逐站硬圆盘与逐面光滑因子。
* 有一张实面表 $\delta_h$ 使
    $$
       \boxed{\quad
         g X_h=\phi_h+\delta_h,\qquad
             \operatorname{supp}\delta_h\subseteq\mathcal P_D .
       \quad}                                                     \tag{2}
    $$
    给定离散区域，$\delta_h$ 仅用保留角标签、$n$ 与 $U_h$ 在 $R_h$ 中的键。它不读活动标签及任何复标量。故远离孔作键的平移，真面增量恰由主值面增量给出，孔上的真面不变。

对任意固定的物理扩大宽度，记 $S^+$ 为扩大 $S$ 后触及的 $d$ 盒。对任意不同的 $k$ 个指定盒，
$$
               \mathbb P(B_1,\ldots,B_k\in S^+)\le e^{-ck\ell^3}.
                                                                     \tag{3}
$$
只需某个固定扩大就能覆盖 $R_h$ 连同其 $4r_h$ 邻域及各层保留集。此界使用[多盒守卫](sparse.md#结论)。下文的正分解不将这些守卫本身插入内区，因其会限制活动标签。

## 先在实际历史上选区域

对高度 $j$ 的站点，按各轴所在的半开 $d$ 盒归属。键、面的归属按起点，铺分胞则按其中的站点作逐站判断。以下阈值失败均用严格大于。给定实际历史，独立对每个终点面以 $\chi_p$ 为成功概率取一次 Bernoulli，失败面组成 $J$。给定历史的总概率为一，未改变原边缘。

**初始种子。** 将下列每个失败的归属盒都选入。

1. 对 $h<j\le N$，逐站检查
    $$
        W_j(x)=\mathrm{winL}(j-1,K^2 p_j,Y_j,Y_{j-1},x).
    $$
    即父块数据的 $\mathrm{Rgl}$ 和本站标量及由此出发的自由键的 $\mathrm{labLe}$。凡 $W_j(x)=0$ 即失败，见[实际窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L46-L65)及[相对标签定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L41-L49)。
2. 在最细层逐面查 $F_N(p)\ne\phi_N(p)$。
3. 在终点逐站查 $|Z_h|>\ell^3$，逐面计 $J$ 中的失败。这里没有第二套角主支硬切口。

**从种子造几何。** 对任意当前种子表 $S'$，用相邻一圈 $d$ 盒扩大，含棱角邻盒。取最细一步的 $V$ 为所有至少有一个角点在扩大内的细站、细键和细面，不取该步的粗站元。其余各步的 $V$ 均空。各步领导元、迟发元均空，也不取观测标记和末端失败标签。$V$ **只指定几何**，不要求其上的任何实际违反。

因 $R_N=\varnothing$，最细 $V$ 自动包含于可选元集 $\mathrm{EE}$。由[三元表及十一层扩大](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L33-L76)及[合法结构的递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L127-L163)，这是合法结构。用[结构双射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrcProof.lean#L875-L882)得到相应族。具体从 $j=N$ 向下做。令 $T_N$ 为 $V$ 的所有角点，$T_j=R_j$ 于 $h<j<N$。设 $L_j(k)$ 为接触 $T_j$ 的铺分胞扩大 $k$ 圈后的站点集。则
$$
       H_j=L_j(11),\qquad R_{j-1}=\mathrm{bl}(H_j),\qquad
       D_{j-1}=\mathrm{bl}(L_j(1)).
                                                                    \tag{4}
$$
$D_N=L_N(1)$，但最细保留元的排除规则直接用 $V$。这些集随 $S'$ 单调，$H_j$ 是完整五进块的并。每次从种子区向外最多增加 $C a_j(r_j+25)$ 的物理宽度，除最初的一圈外总量为 $O(a_h(1+\ell))$。所用的[铺分距离结论](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L21-L64)只涉及几何。

## 只在保留处继续查

对当前种子得到的每个 $H_j$，使用**实际**配置作以下检查，见[保留条件 OKw](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L132-L148)。

* $x\in H_j\setminus L_j(2)$ 时要求 $W_j(x)=1$。
* $x$ 在 $H_j$ 最外层铺分胞时，另要求 $\mathrm{labLe}$ 的小窗 $K p_j$。
* 对每个细站、键、面元 $e$，所有角点都在 $H_j$ 时，要求[站、键或面条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L24-L39)的阈值 $K^4 p_j$。$j=N$ 排除 $e\in V$，$j<N$ 排除有角点在 $D_j$ 的元。这里读的是面主角，且不查粗站残差。

若有失败，把这一轮全部失败处的归属盒加入种子，重新按 (4) 造区域。若无失败，停止并记最终种子为 $S$。该规则在有限环面必停。确实旧种子的全部站点在最细时属于 $T_N$，在较低层属于 $D_j\subseteq R_j$，由整块对齐及 (4) 归纳。前两项不查这些位置，第三项的相应元也都已排除。故每个失败的归属盒必为新盒。无需在最外层加入任何活动标签的窄窗。

**稀疏性。** 每次选入某一盒，都有该盒固定扩大内的[原守卫失效](sparse.md#结论)见证。事实上若高层守卫通过，则实际 $|Z_j|\le C\ell_j^2$、$|\phi_j|\le 4g_j\ell_j^2$，最细真面无主支差，终点通过硬圆盘且 $\chi_p=1$。站、键、面和一步核残差至多 $C\ell_j^2$，按[局部窗口的证明](../diagonal/guard.md#闭盒中的读数)或[由条件到窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L50-L57)，连 $K p_j$ 小窗也通过。所读邻域的物理宽度为 $O(a_j(1+\ell_j))$，对重选的固定 $K$ 在 $h$ 充分大时小于 $d$。这是在每个可能的失败位置直接判定，未假定轮次之间独立。再用多盒估计的固定扩大版得 (3)。

## 固定最终表以后读回各轮

先在每一步取块轴规范，同时相应旋转更细层。相对角及各次检查不变，因[块轴规范](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L84-L128)锚在父块角点，[折叠中心](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L92-L124)按同一角点相位变换。变换最细键时对面整数作对应的整余边界换标，真面保持。固定一张候选最终表 $S$，取它的几何和保留标签 $w$。保留标签是轴规范中的**实际**标量和自由键相对角，没有减去中心。

以下读数完全不用活动标签。

1. 所有 $H_j$ 上的标量、两端都在 $H_j$ 中的键。标量直接取 $w$。块内键由所属块的自由角给出，跨块键由父键和两端块的自由角给出，见[配置 cnf](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L92-L102)及[纤维 fib](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L113-L128)。父键两端在 $R_{j-1}$，若 $j-1>h$ 则在下一套保留集 $H_{j-1}$ 内。逐级回推到 $U_h$ 时两端都在 $R_h$。尤其这些键不依赖任何复标量。
2. 以 $H_j$ 中的站 $x$ 为起点的全部 $W_j$ 和小窗判定。这里须特别处理指向活动块的自由键。由[保留相对角等式 labLe_held](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L1833-L1844)，其相对角就是 $w$ 中该键的主值，补齐整张纤维的共同相位抵消。标量标签也直接由 $w$ 给出。判定还读父站 $\mathrm{bl}(x)\in R_{j-1}$ 周围的粗数据，半径为 $\lfloor r_j/10\rfloor-6$。若 $j-1>h$，该球及所需的一格余量都在 $H_{j-1}$ 内，因为 $R_{j-1}$ 周围 $10r_{j-1}$ 格都在该集，见[GeoDist 的第三项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L47-L64)。若 $j-1=h$，只读 $R_h$ 的 $4r_h$ 邻域。
3. 任何早先一轮的保留检查。候选前缀种子 $S'\subseteq S$ 的 $H_j(S')\subseteq H_j(S)$，故以上两项已经覆盖。第三类检查只用两端或四角都在保留集内的元。特别，最终这三类检查可以把活动标签全部置零后照读，正好得到 $\mathrm{OKw}$ 的递归定义。为此不需断言置零后的配置也会触发同一批活动站窗口。

这是重放各轮的具体做法。对候选 $S$，先固定 $J\subseteq\mathcal P_D$ 和下节的整数差额 $n$。在最初的宽窗检查中，**只检验最终的全部保留站**，包括最深部位。最细面差额在所保留的面外按零读。终点在 $D_h$ 读硬圆盘的失败位置，外部暂按通过读，面失败位置直接取 $J$。得到初始种子后按上述三项重放各轮。若有任何一步要加入 $S$ 外的盒，或停止后未恰好得到 $S$，则拒绝。用 $I_{S,J,n}(w,y)$ 记通过重放的指标。它只用所述外围数据。

在真实历史中，若最终表为 $S$，每个不在最终 $H_j$ 的站必有 $W_j=1$，因为初始宽窗失效的整盒都已成为种子。每个初始失配面都在最细 $V$ 内，终点的圆盘失败站与 $J$ 中各面四角都在 $D_h$ 内，因几何预留一圈。反之，给定上述外部数据，若 $I=1$、外部按通过读的终点条件确实通过、所有非保留站的宽窗为一、未保留最细面确实无差额，则最初种子完全一致，以后逐轮核对，最终表恰为 $S$。因而固定一张表后，对活动站所需的全部信息是
$$
                      \prod_{j=h+1}^N\prod_{x\notin H_j} W_j(x).
                                                                    \tag{5}
$$
没有检验这些站上任何更小的窗。即使不同种子给出同一 $\sigma$，仍以 $S$ 作为离散变量，实际历史的最终 $S$ 唯一。

## 面整数与主值

记 $P_V$ 为最细 $V$ 中的面。对 $p\in P_V$ 取整数 $n_p=(F_N(p)-\phi_N(p))/(2\pi)$，在其它面取零。设 $b_N$ 为最细键的任意主值角表，$k=(db_N-\phi_N)/(2\pi)$。在固定键下原面整数恰为 $m=n-k$。这是面整数求和的逐项换标。只需保证 $dm=0$。

先给所有 $h<j\le N$ 的一个确定性估计。在重放通过且 (5) 为一时，
$$
  |\phi_j(p)|\le1/100
   \quad\text{若 }\begin{cases}
      p\notin P_V,& j=N,\\
      p\text{ 无角点在 }D_j,& h<j<N .
    \end{cases}                                                    \tag{6}
$$
若面四角都在 $H_j$，由保留站第三类检查直接有 $|\phi_j|\le K^4g_j p_j$。否则有一角点活动。所有四个角点所属五进块中的每站离这枚活动点至多五格，若是保留站则一定不在 $L_j(2)$，由 (4) 或铺分距离的 (c')。这些整块上的宽窗全为一。因此由[小角纤维估计 plaq_win](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L158-L178)，
$$
          |\phi_j|\le 4c_7+24(C c_7+g_j K^2p_j).
$$
$C c_7$ 是自由角中心的[统一上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L109-L126)。按参数次序在 $K$ 后取 $c_R$ 更小，使 $c_7=K c_R$ 满足此处小量，再使 $h$ 足够大。上述估计仅用宽窗，没有用原结构的元素截断乘积。

若一个最细三胞不碰 $P_V$，其六面均由 (6) 控制。主角外差分是 $2\pi$ 的整数倍，绝对值至多 $6/100$，因此自动为零。若有一面在 $P_V$，整枚三胞的所有角点都位于 $H_N$ 内，六个主角都能在保留端读取。只加下述外围指标即可，
$$
     I_{\rm cl}=\mathbf1\{d(\phi_N+2\pi n)=0
                           \text{ 于所有碰 }P_V\text{ 的三胞}\}.
$$
由 $d^2b_N=0$ 这与所需的整数闭性等价，未额外限制周期。最细真面能量相对于全体主面能量的因子为
$$
       L_n=\exp\left[-\frac1{2g_N^2}\sum_{p\in P_V}
                   \big((\phi_N(p)+2\pi n_p)^2-\phi_N(p)^2\big)\right].
                                                                    \tag{7}
$$
它也只读保留端。这里 $R_N$ 为空，故连最细 $V$ 中各站的主面能量都留在 $\mathcal G_\sigma$ 内。

## 保留端的真实粗面

写 $\delta_j=F_j-\phi_j$。由 $F_{j-1}=\mathcal Q_1 F_j$，
$$
       \delta_N=2\pi n,\qquad
       \delta_{j-1}=\mathcal Q_1\delta_j+
                           \mathcal Q_1\phi_j-\phi_{j-1}.            \tag{8}
$$
将 $j=N$ 时的例外面限定在 $P_V$ 内。归纳断言 $h\le j<N$ 时 $\delta_j$ 仅支在四角全属 $D_j$ 的面上，每个可能非零的值只读 $w$ 的角、$n$ 与 $U_h$ 在 $R_h$ 内的键。

对高度 $j-1$ 的一面，令 $P$ 为它的四个角点在高度 $j$ 的四块之并。求 $\mathcal Q_1$ 用到的细面都在 $P$ 内。若 $P$ 不碰 $T_j$，由归纳 $\delta_j$ 在这些细面为零，且 (6) 给出 $1/100$ 小角界。由[一步小角等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L37-L57)，$\mathcal Q_1\phi_j=\phi_{j-1}$，故 (8) 给零。若 $P$ 碰 $T_j$，其直径不到十格，故 $P\subseteq L_j(1)\subseteq H_j$。父面四角全在 $D_{j-1}$，(8) 中的全部细角和父角均由保留键公式读取。归纳成立，得到 (2)。特别即使某一步圈的主值改变，所需的额外读数也只在上述保留端。

## 换元与全部外部因子

从含复标量的正增广律开始。令 $\lambda_h=1$，逐级取 $\lambda_j(x)=\lambda_{j-1}(\mathrm{bl}\,x)\,\mathrm{axg}(U_j)(x)$。变换后的每层键均在块轴规范中，其平均恰为变换后的父键。各层噪声核不变，最细面整数作前述换标。$w$ 按这套轴规范读取，由整条实际历史唯一确定。只给定 $Y_h$ 时，仍需对 $w$ 积分。在任一层先作角点为一的块规范，向更细层常量提升，不改变最后的轴规范表。

在每个 $S,J$ 上分别换元。先用[一步积分与粗规范协变性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L170-L201)，由细到粗保留整条轴规范历史和计数的面整数。具体地，最细步先对闭整数求和，因规范改变只作保持真面的重编号，满足一步积分的块规范条件。以后每步作块规范时，对此前保留的更细变量作相应的常量提升，其 Haar、标量 Lebesgue 及圆高斯核不变。因此任一非负可测的最终数据读数都可留在被积式中。也可先对裸乘积测度沿平均键分解，再把原权、辅助核和读数同时乘入。

每步 $H_j$ 正是 $R_{j-1}$ 的全部五进子块。由[标签换元 StepVar 与 WinEq](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L22-L51)及[其证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVarProof.lean#L320-L331)，对固定父数据，把 (5) 中的这一步改写为保留标签及活动实标签上的积分。活动标量减去中心，活动自由角减去中心再除以 $g_j$。在活动站恰好留下 $\mathrm{Rgl}$ 及 $\mathrm{wn}$，后者是半径 $K^2p_j$ 的标量圆盘和同宽键区间。Jacobian 为
$$
                 c_\sigma=\prod_{j=h+1}^N
                 (g_j/(2\pi))^{248|R_{j-1}^c|}.
$$
因接受的历史必有 (5)，可在换元前先乘入它。反向在新变量上，$\mathrm{WinEq}$ 保证活动窗口中原 (5) 恒为一，于是重放检查确实等价。整数闭性及能量差刚好是 $I_{\rm cl},L_n$。一步核在 $R_{j-1}$ 的部分为
$$
    K_{\rm out}=\prod_{j=h+1}^N\prod_{q\in R_{j-1}}
          \pi^{-1}\exp\big(-|Z_{j-1}(q)-
                  (\mathrm{avz}(U_j)Z_j)(q)|^2\big).
$$
它只用上一节已给出的保留端读数。在补集上的一步核、全部最细主面能量和反项、所有活动标签宽窗，合起来恰为 $\mathcal G_\sigma$ 的递归被积式。因所有项非负可按任意顺序作迭代积分。

明确写出 (1) 的剩余因子。用 $\mathcal Z$ 表以[最细主面密度的反项常数约定](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L53-L66)计、但面能量取真实面的原配分。即反项在每站取 $\mu_t(g_N^2|Z_N|^2-a_N^2)$，与原作用只差常数。则
$$
 \begin{aligned}
      A_{S,J,n}(w,y)={}&\mathcal Z^{-1}c_\sigma
        \mathbf1_{J\subseteq\mathcal P_D}
        I_{S,J,n}(w,y) I_{\rm cl} L_n K_{\rm out}\\
        &\cdot \prod_{p\in J}(1-\chi_p)
           \prod_{p\in\mathcal P_D\setminus J}\chi_p .
 \end{aligned}                                                     \tag{9}
$$
对 $D_h$ 中的终点模长，检查结果已计入 $I$。在 $D_h$ 外只保留 (1) 的圆盘。角因子除 (9) 和 (1) 的 $\chi_p$ 外无其余终点测试。特别，所有 $j>h$ 都**没有**在活动处再查任何站、键、面条件或第二个相对角切口。最细主面相合的限制在换标后已经用尽。由此得到无符号的精确密度 (1)。

## 可容许性与内域变化

在 $A$ 和 (1) 两类显式乘积均为正时，$\mathrm{OKw}$ 已由重放给出。在高度 $h$ 的任一 $r_h$ 球，若不遇 $D_h$，则 $|Z_h|\le\ell^3$，球内面主角至多 $2g\ell^3$。由[径向小规范](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L57-L62)，球内实际键可改成实角至多 $4r_hg\ell^3$。将这些数据在外面延零，由[小场解及上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65)得到参考解。在层单位的界为 $C r_h g\ell^3$，足以满足 $c_R$ 与 $\mathrm{Usz}$，在最细格的曲率界为 $C s^{-2}r_h g\ell^3\le s^{-2}K^6r_hg\ell^8$。故[Adm 的 A3、A4](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L163-L198)成立。取无分量开关、无参数，A1、A2 为空条件。终点 $\mathrm{omW}$ 也自动为一，因为只查所有角点避开 $D_h$ 的站键面，阈值 $2K p_{h+1}$ 大于上述界。无需调用有隙末层的真空模长假设。

由[有区域的归纳结论](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L200-L248)，$\mathcal G_\sigma>0$，其对数除几何常数外恰为
$$
     -\sum_{q\notin R_h}(\mathrm{mS}_q+\mathrm{WS}_q)
            -\sum_{j=h+1}^N\sum_{x\in H_j\setminus R_j}\mathrm{tS}_{j,x}.
                                                                    \tag{10}
$$
这里 $\mathrm{tS}_{j,x}$ 以子层 $j$ 作索引，即原高度的第 $j-1$ 步。$R_h$ 外各站的 $r_h$ 球都避开 $D_h$，故有 $\mathrm{IndC1}$，距离 $R_h$ 至少 $r_h$ 时含无移除项的误差界。对于带参数的 $\mathrm{IndC1}$、$\mathrm{IndC3}$，固定 $\sigma,w$ 后，若变化不触及 $R_h$ 的 $4r_h$ 邻域，A2 与 A4 不变。准确地说，要求该邻域的站值及从它出发的键在整个参数表相同。还须在每个受影响的球上给一套**共同**小规范，延拓后的层数据满足所用系统的加权小球条件。这时按上面的参考解证明逐球检查 A3 即可，所需曲率上界同前。例如在符合 $\mathrm{AdmSys}$ 的有限个二值开关上，若每份变化的支撑在该开关标定处，且在统一规范中的数据系统范数为 $O_K(r_hg\ell^3)$，则足够。没有从单份配置可容许性直接推断任意多参数的加权界。

若固定 $S,J$，以一份终点站相位作规范变换，其向更细层的提升在每个终点块上恒定。保留标量按祖先相位同步旋转，相对键角、整数差额不动。这一变换保持全部检查及外部因子，也保持 $\mathcal G_\sigma$。后者可在未移心积分里逐层旋转活动标量，用折叠中心的协变性和块内圆盘的不变性。因而当相位在各个分离孔的 $4r_h$ 邻域连同出发键的端点上分别为常数时，只把相应孔的保留标量旋转，无需改变其余保留标签。

## 终点角切口的导数

可在一开始固定如下具体选择。设 $f(u)=e^{-1/u}$ 于 $u>0$，否则为零，取
$$
      \chi(v)=\frac{f(2-|v|)}{f(2-|v|)+f(|v|-1)}.
$$
$\chi$ 与 $1-\chi$ 都有光滑平方根。令 $b_p=\chi_p$ 于 $p\notin J$，$b_p=1-\chi_p$ 于 $p\in J$。对任意固定整数 $k\ge1$ 及实数 $q\ge1$，在 $b_p>0$ 上取对主角的 $k$ 次对数导数，定义在零密度处为零。则在**整份增广律**上
$$
      \mathbb E |\partial_{\phi_h(p)}^k\log b_p|^q
          \le C_{k,q}(g\ell^3)^{-kq}e^{-c\ell^6}.                 \tag{11}
$$
先对给定实际历史的这一枚 Bernoulli 求和。对 $b=\chi,1-\chi$，$b|\partial_v^k\log b|^q$ 在正值处有界，并只支在 $1\le|v|\le2$，因端点的反距离幂由平坦指数吸收。再用[真面尾和主支失配](half.md#实面提升与角字符)，$\mathbb P(|\phi_h(p)|\ge g\ell^3)\le 2e^{-\ell^6/2}+C e^{-c/g^2}$。这给 (11)。若只读 (1) 中可变的通过面，乘相应指示后上界不变。角沿 $A+u w'$ 平移时，负对数密度的二次切口项为 $-\sum_{p\notin\mathcal P_D}(Dw')_p^2\partial_{\phi_h(p)}^2\log\chi_p$，其中 $D$ 为实外差分，$w'$ 支在内域。随机方向可用 (11) 配 Hölder。此处的矩界没有条件于某个特定的稀有孔形。
