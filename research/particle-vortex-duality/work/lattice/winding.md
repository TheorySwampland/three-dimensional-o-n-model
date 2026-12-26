# 一根封闭长管内的整数通量变换

**研究推导，待复核。** 在 GG 原格 $dm=0$ 真空上，给一个长矩形回路的厚管增加一份定量可控的穿面磁通。全程没有放入外荷。把原格真空在管外变量和一臂的整数通量上投影，得到对移位后的正测度比较。[两份配置的拼接](sewing.md)再把它用于带荷的格步谱底。

## 长度和位置

固定[全轴物理质量](../gauge/thermal.md)中的参数 $\kappa,d,e$，采用[正活动积分的常数次序](../gauge/cavity.md#尺度)。这里 $d$ 是原最粗格步长，$a_j=d5^{-j}$，$g_j=e\sqrt{a_j}$，$l_j=-\log g_j$。细格 $\epsilon=a_N$，$g=g_N$。在[共用中心反项](../diagonal/period.md#结论)处另加 $t\epsilon^2$，$|t|\le T_0$。先用充分大容许的正方偶环面，边长 $Md$，再送 $M\to\infty$。下文 $H$ 是**固定**的充分大停止高度，$N>H$。所有长度先用物理单位。固定非零整数 $b$ 为要移动的磁荷数。

取 $T$ 为大于 $2^9$ 的二次幂，$M\ge10T$。以第三坐标为时间。在 $x_1=0$ 的平面上取矩形，长边平行时间轴，时间从 $0$ 到 $Td$，长边的 $x_0$ 分别为 $0,100d$。第一臂沿时间正向。记矩形边界为 $S$，$U_j$ 为离 $S$ 的最大范数距离至多 $jd$ 的厚管。可把中心线取到最近的高度 $H$ 对偶格上，误差不超过两格。所有截断都留有固定物理宽度的余地。

用细格幺正规范的[原变量](maxwell.md#有限环面和方向) $\rho,b_{\rm link},m$，记 $n=*m$，$X=n+*db_{\rm link}/(2\pi)$，$\partial X=\partial n=0$。取 $\eta$ 为在 $U_{14}$ 外的全部这些变量，按胞中心分配。在时间 $Td/2$ 取第一臂截面，以最接近该时刻的细水平格面为准，横向正方形 $|x_0|,|x_1|\le16d$。定义
$$
                    J=\sum_{\text{截面}}n_2\in\mathbb Z .
$$
$J$ 用幺正规范中的整数；截面边缘的链角已经在 $\eta$ 内。故两份 $\eta$ 相同的配置，$J$ 的差就是 $X$ 穿面量的差。横向或时间移动几格也不改变该差。

## 正测度比较

记 $P$ 为原真空，可按[真实守卫](../diagonal/guard.md#闭盒中的读数)增加独立的辅助高斯量。设 $G$ 为覆盖 $U_{19}$ 的下述长方体中，每个 $d$ 盒通过同页八向守卫的事件。以 $E$ 表只对 $U_{18}$ 内实际细格要求 $\rho$ 和 $|m|$ 至多 $C_N$，其中 $C_N$ 可依赖固定细度，不随 $M,T$ 改变。可取 $C_N<\infty$ 使 $G\subset E$。则有常数 $C$ 与 $N,T,M$ 无关，使
$$
   \boxed{\quad P(G)\ge e^{-C T},\qquad
           E_P[\mathbf1_E f(\eta,J)]
                 \ge e^{-C T} E_P[\mathbf1_G f(\eta,J+b)]
                  \quad(f\ge0).\quad}                              \tag{1}
$$
后式对任意非负可测函数，包括同时依赖管壁上所有细变量的函数。该结论只要求 $M$ 足够大，允许其门槛依赖 $N,T$。

取长方体横向 $[-24d,124d]\times[-24d,24d]$，时间 $[-Td/2,3Td/2]$。一次 $d$ 厚横板里的 $d$ 盒数是固定常数，按[单盒守卫 (1)](../diagonal/guard.md#结论)的并集界，$H$ 充分大后单横板全部成功的概率至少 $1/2$。将每盒八向独立噪声先积掉，得 $[0,1]$ 的原格函数，仅依赖闭盒且关于盒壁反射相容。对若干相邻横板的乘积 $F$，关于外端过原格点的镜面有
$$
                 E_P[F\,\Theta F]\ge(E_P F)^2
$$
由[原格反射正性](shell.md#有局部非负因子的端点)与常函数一配对。横板逐次加倍得到 (1) 第一式。原始变量可共用端面，独立辅助噪声不共用。此处全局好事件的代价按管长计算，未把整个环面的体积放进下界。

## 仅在厚管中消去细变量

在高于 $H$ 的步骤，将 $H$ 当新零层，照[提前停止的几何和轨道](../gauge/pressure.md#选一个共同的停止高度)取 $M'=5^H M,N'=N-H$。取 $H$ 足够大使两侧的紧质量段都有相应 `Good.flow`。允许在重编号的活动积分中把规则小球常数 $c_R$ 选得更小、再增大 $H$；它不改变原始积分、守卫的真实变量、无移除轨道或标签窗 $K^2 l_j^8$。下面只需固定一次这些常数。

在最细格上把 $U_{12}$ 的补集取作[第一枚预留标记](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L148-L204)，记对应分量为 $K_1$。第二枚预留标记取 $U_3$，对应分量为 $K_2$，实际积分先**不启用**它。两者标记函数都为一。每个分量在各高度的三元表取空，不放失败标签。两集各自连通，管外可沿 $x_1$ 远离矩形面再绕行。按格点方盒取整可以令各集和各次块投影连通。最细格起按[每步扩大十一层](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L32-L75)，在高度 $j$ 的物理扩大宽度至多
$$
        C\sum_{i>j} a_i(r_i+25)\le C' a_j(1+l_j),
$$
$r_i$ 为铺分边长，$r_H=r_{H+1}$。再加 $4r_H$ 个新零层格步的 $\mathcal W$ 邻域，仍可在 $H$ 充分大后取总宽度小于 $d/4$。所以单独或同时启用都给合法分量族，两个 $\mathcal W$ 分离超过规定的 $r_H$。这一结论与 $T$ 无关。用 $R_j$ 表 $K_1$ 单独启用的移除集，$O_j$ 表 $j+1$ 层留给 $j$ 的保留集，即 `HO`。由面积计数，有
$$
   |R_H^c|\le C_H T,\qquad
       |O_j\setminus R_{j+1}|\le C T a_{j+1}^{-2}(1+l_{j+1}).
                                                                    \tag{2}
$$
第一式只计活动区，第二式只计管壁边带。长方管的转角不改变上界，因为可用固定个数的矩形面及其扩大控制。

按[真实正活动积分 (3)](../gauge/boundary.md#只保留一份无违反的权重)，取 $K_1$ 的无违反乘数 $0\le D\le1$。在 $G$ 上 $D=1$，若同时启用第二枚标记，其无违反乘数亦为一。此处仅要求每个 $d$ 盒的守卫，不要求一个遍及整条长管的小角规范。守卫直接给相关站点、协变差、面角、标量核及窗口的界，参见[实际守卫的局部论证](../diagonal/guard.md#闭盒中的读数)。它覆盖两套结构一切不是深区的条件；深区的整数闭性仍按原格约束。

置 $y$ 为高度 $H$ 的全站和紧链数据，$w$ 是 $K_1$ 的保留变量及其需另计的面整数。$DP$ 的边缘为
$$
       c\,\mathrm{omW}(y)\,A(y,w)\,\mathcal G(y,w)\,
                        d\mathrm{vol}(y)\,dw .                      \tag{3}
$$
这里 $A$ 为区域因子，$\mathcal G$ 是未移心活动积分。正性及等式直接用同一换元，几何只需上述两项标记和分量分离。保留变量的区域因子只读邻近该区域的终端数据。尤其 $\eta$ 完全由 $y,w$ 确定，且不读 $U_3$ 的 $y$。为说明这一点，在块轴规范中，[逐步重建](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L95-L101)对保留站和自由键直接用 $w$，一块及其紧邻块确定相应纤维。管外深达 $d$ 的点逐层只读保留块及相邻块，几何级数的总物理宽度小于 $d/4$。最细处[自由整数面的位置](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L128-L159)包括接触外部标记的每个面。由真实曲率、链相位及非零的标量相位即可换回幺正规范变量，零标量是零测集。因此 (3) 可再带任意有界的 $\eta$ 函数。

## 在终端增加一圈通量

在高度 $H$ 的对偶格，以矩形 $S$ 的有向整数闭流乘 $b$ 记作 $s$。取整数 $m\asymp d/(4a_H)$。把 $s$ 沿各坐标平移 $[-m,m]$ 内的全部整数位移并取平均，得 $v$。则 $v$ 闭，$\|v\|_\infty\le C_b/m^2$，通过第一臂上述截面的总量为 $b$。每份平移与原矩形流之差，可由三次沿轴平移所扫出的整格面填充，整个填面在 $U_2$ 中。因此有支在 $U_2$ 的实原格联络 $a$ 使
$$
                        *d a=2\pi(v-s).
$$
以 $\tau$ 表只把 $y$ 的各紧链乘 $e^{ia}$。这是保 Haar 体积的双射。在 $G$ 的终端数据上，相关区域的面主角至多 $C g_H l_H^2$，且 $m^{-2}\le C a_H^2\ll g_H l_H^2$，所以主角的星号恰增加 $2\pi v$。$\mathrm{omW}(\tau y)=1$，站点模长不变，协变差用两端模长之和即可；$A(\tau y,w)=A(y,w)$，由[区域因子的读取范围](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L194-L208)。

下面给出关键的粗细度一致比较
$$
                      \mathcal G(\tau y,w)
                            \ge e^{-C_H T}\mathcal G(y,w) .         \tag{4}
$$
此处只对 $G$ 投影得到的几乎处处 $y,w$ 使用。虽然两份配置在每个小球上分别有小规范，但差联络整体携带一单位或多单位通量。不能把两个状态直接放进要求共用规范的普通参数开关。

**改用区域开关。** 固定 $G$ 中的原始正增广配置，令 $w'$ 为同一配置在 $K_1,K_2$ 同时启用时的两套保留数据。保留块的标签是实际块轴规范下的复标量及相对角，不是随区域选择而变的移心变量。因此对 $K_1$ 有相同的 $w$，加入的 $K_2$ 数据在关闭 $K_2$ 时不读。由上面的无违反条件，两者同开的区域因子非零。

读[可容许族的量词 A1–A4](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L163-L179)。取普通参数系统为单点，$K_1$ 总在，$K_2$ 为唯一的区域开关。分别构造两个可容许族，
$$
 \begin{array}{c|cc}
                 &K_2\text{ 关}&K_2\text{ 开}\\ \hline
     Y^{(0)}     & y & y\\
     Y^{(1)}     & \tau y &y .
 \end{array}
$$
* A1 成立，改动全在 $K_2$ 的移除集上方。A2 只约束普通参数，这里自动成立。
* A3 是**先给定区域开关状态，再为每个球选一份规范**，只须与普通参数无关。对任一不遇深区的 $r_H$ 球，$y$ 和 $\tau y$ 都由[径向规范界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L55-L60)分别取到主角 $C r_Hg_H l_H^2$。将球内数据在外部置零，用[小数据解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L62-L65)。归一上界为 $C r_Hg_H l_H^2\ll c_R$，细面差分另有 $25^{-(N-H)}$，因而小于规定的 $K^6 r_H g_H l_H^8\,25^{-(N-H)}$。
* A4 的 `OKw` 在开时由两区域的真实配置和 `HeldOK` 给出。关时用单区域的同一结论，因为 $\tau y$ 在保留区及其所有读取邻域不变。也可对 $A(\tau y,w)>0$ 和终端条件直接用 `HeldOK`。

以上取 `AdmSys` 允许的 $\gamma/20$ 区域速率。由[带移除递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegSum.lean#L15-L19)的 [`IndC0` 与 `IndC1`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L200-L229)，两份关状态活动积分对数相减时，共同常数抵消，终端站点和按每站 $2(K+e^{3l_H})$ 控制，得 $C_H T$。还必须处理各高度的 $\mathrm{tS}$，逐站的绝对上界不能直接求和。

对 $x\in O_j\setminus R_{j+1}$，它在 $K_1$ 侧距 $K_2$ 的 $\mathcal W$ 至少 $d$。分别将两份关状态与共同的开状态比较。[\(\mathrm{IndC3b}\)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L236-L242)在这一个开关上给出
$$
        |\mathrm{tS}_{\rm 关}^{(i)}(j,x)-\mathrm{tS}_{\rm 开}(j,x)|
              \le 6\exp\{3l_{j+1}-c\gamma d/a_{j+1}\},
                                      \qquad i=0,1.                 \tag{5}
$$
具体地，输出范数用[高度 $j+1$ 的区域权](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L109-L121)，支集为最细格上投影到该 $\mathcal W$ 的全体点。一个开关的非空项至少花 $\exp(c\gamma d/a_{j+1})$ 的网络权。[范数的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPoly.lean#L41-L47)中空项消去，取差只多二倍。共同开状态只用来比较各站读数，并未将两个不同几何的活动积分常数相除。由 (2)，两次应用 (5) 的全部代价至多
$$
             CT\sum_{j\ge H} a_{j+1}^{-2}(1+l_{j+1})
                       e^{3l_{j+1}-c\gamma d/a_{j+1}}\le C_H T .
$$
因此得到 (4)。选取 $w'$ 只需有原好配置作为见证，最终不对 $w'$ 积分。

## 截面读数不依赖活动标签

还须从 (4) 返回真实最细格。固定 $G$ 的原配置和 $y,w$，对 $DP$ 在 $\tau y,w$ 下的条件分布重新抽全部活动标签。下面的结论在这个条件分布中几乎处处成立。不会假设新抽的标签也通过原来的八向守卫。

先说明 $U_{18}$ 和截面所需邻域的每层面主角足够小。取常数使
$$
     4c_7+24(C_c c_7+g_j K^2 l_j^8)\le 1/100
                       \qquad (j>H),\qquad c_7=K c_R ,
$$
其中 $C_c$ 为[中心的相对自由键界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L118-L129)常数。先缩小重编号的 $c_R$，再增大 $H$ 即可，见[参数顺序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L55-L94)。终端 $H$ 的小角已由 $G$ 及上述移位保证。对任一 $j>H$ 的面，读[空三元表系数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L65-L88)与[各步窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L47-L85)。

1. 面角点触及 $R_j$ 时，附近的标签已经保留。由[保留集的几何关系 (a)–(d)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L66)，$R_j$ 及其 $10r_j$ 邻域属于上一步的保留集，祖先保持在相应的移除集及其邻域。逐层重建只需块内标签、母层键及两端块，故这枚面同原配置一致。最细层上的自由整数也已保留。
2. 面不触及 $R_j$，但角点有铺分胞在与 $R_j$ 接触的胞的二层邻域内，则此面属于 `EE` 且不在 `Far`，所以必须有 $\chi=1$，主角绝对值至多 $g_j l_j^8$。最细层用 `chiZ` 的真曲率界。
3. 其它情形下，各角点所在块的全部站点均满足 `winL`，因为铺分胞由完整五进块组成，在二层以外施加大窗口或更小的外层窗口。用[\(\mathrm{plaq\_win}\)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L156-L176)，其主角由上面常数的左端控制。

在最细格对不触及外部标记的所有面，`thZ` 的 $W'$ 还强制真曲率等于主值。故上述区域全部细面都有 $|F|\le1/100$，主值链表示中的整数有绝对常数界。细标量模长也至多某个 $C_N$。在保留处是原 $G$ 的数值；在窗口处是有界中心加有界标签，固定 $N$ 时局部数据的界与整条管长无关。靠近移除区而不在窗口的站点可直接用同一 $\chi$ 的站点阈值。特别 $E$ 成立。

取粗截面，方向和位置同上，横向边长约 $32d$，四周落在 $\eta$ 的内部。由[面平均的逐步恒等式 `det_step`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L39-L68)，对原配置和重新抽取的配置分别有
$$
   \text{高度 }H\text{ 的面主角}=\mathcal Q_{5^{N-H}}F .
$$
这里用实际 $F$ 本身，没有除以 $g$。若 $s=5^{N-H}$，$\mathcal Q_s$ 对每个粗面是对 $s^3$ 个格点偏移作平均，每次取对应的 $s\times s$ 个细面之和，见[五进偏移公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtForm.lean#L82-L136)。所有读取的点均在守卫范围内。粗截面上先求和，给每个偏移一整张细截面。两份配置的 $X$ 之差是闭流，并在各偏移面四周及各面间相连的侧壁为零，因为这些变量均由相同的 $\eta$ 给出。因此每个偏移的穿面差都等于 $J$ 的差。另一方面粗面主角的改变按定向相加恰为 $2\pi b$。所以重新抽取后的 $J$ 必为原来的 $J+b$，与活动标签如何选择无关。

最后，把 $\mathbf1_G P$ 投到 $y,w$，由 $G\subset\{D=1\}$，它被 (3) 支配。以 $\tau$ 推前后，(4)、Haar 不变性和相同区域因子使所得边缘被 $e^{C_H T}$ 乘 (3) 支配。按新边缘重新抽取上述条件律，就得到满足 $E$、保留 $\eta$ 并使 $J$ 增加 $b$ 的正测度。对它应用 $f$ 即得 (1) 第二式。整个构造未向 `GG` 的闭性方程输入外荷。
