# GG 的共轭奇源、稀少分量及末层积分

**研究推导，待复核。** 本页将 GG 真实零增量深窗接入[高斯图估计](graph.md#设定与结论)。固定 $\kappa>0$，取充分小的 $d>0$，再取充分大的 $\ell$，$e=e^{-\ell}/\sqrt d$。沿[已有共同反项的选择](../gauge/family.md#选择一次反项)，允许把 $d$ 的上端预先取小，$\ell$ 的下端预先取大。不改变细格作用、逐层实积分及反项输入。以下的额外积分估计是数学推导，未作为 GG 已形式化的定理引用。

## 真实的两个读数

记 $L=5^N,\ E_0=e\sqrt d,\ g_N=E_0/\sqrt L$。用真实增广律，把末层标量逐站转为非负，令 $l^{\rm a}$ 为此规范中键主角除以 $E_0$，令
$$
          X=L^{-1/2}\mathcal Q_N F_N/g_N,\qquad
                         B=X-D l^{\rm a}.                          \tag{1}
$$
$F_N$ 是单位电荷最细格实面角，$\mathcal Q_N$ 是逐次实面平均，$D$ 为末层键到面的差分。两份读数 $l^{\rm a},B$ 均在共轭下取反，联合律按整粗格平移不变。这是原无标记正积分及各步加入的归一软平均得到的真实读数。[末层径向读数的插入](../diagonal/witness.md#正律上的径向读数)同样允许最后取非负规范后读键标签。零模长和主角的端点都是零测。具体地每个平均标量有复高斯残差，键的平均在 Haar 下有自由的跨块参考角，见[键纤维](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L111-L149)。原细格积分对参考律绝对连续，各级结论归纳成立。整粗格平移保留每一层的角路径约定，不要求辅助区域的离散铺分平移不变。

在无标记分离族 $\sigma$ 中记末层高斯实变量为 $x=(r,l)$，钉住位置取零。存在只读各自分量的奇余项 $U_c,V_c$，使有权的每份历史上
$$
                l^{\rm a}=l+\sum_{c\in\sigma}U_c,\qquad
                                 B=\sum_{c\in\sigma}V_c .           \tag{2}
$$
在最粗格中它们均支于该分量的 $S_c$，且对[单分量的极小延拓塔](rigid.md#保留塔的能量)
$$
                  \|U_c\|_2^2+\|V_c\|_2^2
                                   \le C_{\kappa,d}\mathcal E_c .  \tag{3}
$$

第一项只是 $\mathrm{labF}$ 中的移除键。第二项用[实面差的逐级恒等式](period.md#每一层的实面差)，这次不取截面和。以 $\mathcal Q_{j\to0}$ 表从 $j$ 层到零层的实面平均，零步为恒等，则
$$
      E_0 B=f_0-D A_0+
           \sum_{j=1}^{N}\mathcal Q_{j-1\to0}\delta_j
                       +2\pi\mathcal Q_{N\to0} l_N .
$$
此式的 $l_N$ 是最细主角以上的整数，$A_0=E_0l^{\rm a}$。由[非零项在保留区](period.md#所有非零项均在保留区)，每项只读相应分量的 $w_c,x_{W_c}$。平均后支撑至多再外扩固定的粗格步数，已在 $S_c$ 内。取单独一族的极小延拓，全部这些差额保持不变，其余位置仍为零。用[实面平均收缩](../diagonal/projection.md#有限环面)或直接用各行平均及各列总和，
$\|X_{\rm tow}\|^2\le\|F_{N,\rm tow}/g_N\|^2\le2\mathcal E_c$。
延拓中的全键实标签由[塔能量控制与极小延拓](rigid.md#保留塔的能量)也至多 $C\sqrt{\mathcal E_c}$，故 (3)。由此无需将 $X$ 换成主支近似，层数再大也没有把极稀有位置的误差当成零。

## 在分离族上保留共轭

实底点 $H$ 在站、键间无混合，见[完整两块公式](coarse.md#协方差与衰减率)。记 $\vartheta$ 对 $x$ 只反号键，对各 $w_c$ 将复标量共轭、自由角和其上的主值整数差额反号、移除标签照末层实坐标规则改变。体积测度和钉零条件不变。以下说明可把无标记密度中每个局部因子取成**分别**在同时共轭下不变。重点在原始积分所读标签的变换，不从整份配分的实性推这一点。

1. 在活动积分以前，每一份固定结构的原权及窗口在同时共轭下不变。站与键条件用模长及协变差，面条件用主角或真实曲率的绝对值，软钉用复残差模。参见[条件与相对标签](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L25-L47)、[结构的截断及整数分支](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L38-L79)。各次乘积与包含排除只对同一批指标进行。角平均中的固定路径和乘积按共轭变换，[平均式的 $\mathrm{lnb}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L56-L76) 在切口外也如此。固定层实际角表的任何这种有限圈要么恒为一，要么是非平凡 Haar 角色，故切口零测。体积及层数此时均有限。
2. [折起的中心和实际坐标](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L63-L103)在正则数据上用 $\zeta,\bar\zeta$ 交换及实角取反。由[驻定方程和小球的共轭](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStepOneProof.lean#L1973-L1987)、[小球解的唯一性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTayProof.lean#L269-L281)，中心标量共轭、中心实角反号。不正则时中心为零。故活动复标签及角标签按同样规则改变，所有实窗口保留。相对角也只在非平凡自由角的端点例外。由[每步保留与活动坐标变换](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L24-L50)，这是原来各步测度的换元。各层的异常集合可在换元前排除。
3. [最后的密度恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIntG.lean#L127-L164)在给定保留变量和末层标签时成立。其右边是逐分量原区域权与[剩余活动积分 $\mathrm{GG}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L139-L149)的积及常数和径向 Jacobian。此时可在活动积分中作第 2 步的共轭。整数的重新编号按最细主角以上的差额，时间切口没有附加符号。具体按[按分量恢复整数和整个预留表](period.md#所有非零项均在保留区)，每个有权整数选择对应唯一原表，故可在分量整数求和前作换元。等价地，先在原换元中保留一枚任意有界的 $(x,w)$ 测试，直到活动积分之后才积掉这些标签。由此**逐个分离族**的最终密度关于相应的标签体积几乎处处不变，(2) 的实际余项在单分量上反号。这一论证不要求用零标签填回的假想大角配置避开所有切口。

写 $A_c=\Phi_c e^{-g_c}$，其余因子为窗口、$e^{-g_R}$ 和 $e^{-g_T}$。此处无标记 $\Phi_c$ 为实值，可有符号。取单分量一族得 $A_c$ 与其共轭变换 $A_c^\vartheta$ 的非零集和符号相同（几乎处处），因为其它指数为严格正实数，外侧窗口可限到其内部。因而可换成
$$
     \operatorname{sgn}(A_c)\sqrt{|A_c A_c^\vartheta|},
       \qquad (g_R+g_R^\vartheta)/2,\qquad
                                 (g_T+g_T^\vartheta)/2 .
$$
零测例外以对称版本填入。在整族的原密度中这给原权本身，因乘积为原密度与变换后密度的带原符号几何平均。第二项和第三项仍只读相同局部变量，在新非零集上原来的两份界均适用。余项 $U_c,V_c$ 同样可先取奇部。以后钉零积分只涉及相应的同一标签测度，未在某个额外的子空间上选取这些几乎处处等式。窗口之外新展开项若需取值，总以对称版本定义。

## 读成标记积分

在实 Gaussian $C=H^{-1}$ 上，以 $h$ 为均值，插入局部源
$$
           \prod_c\exp\{\langle s,U_c\rangle+\langle t,V_c\rangle\}.
$$
将完整配分除以未截断零均值 Gaussian 配分及不变常数。所得可精确写成[图估计的分子 $Z(h,(s,t))$](graph.md#设定与结论)，全体 $z_\alpha=1$。这里的 $t$ 是局部源，不是温度。按[末层因子与子集展开](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L89-L170)使用四种标记。

* 分量 $c$ 支于 $S_c$。读 $A_c$ 与上述局部源，积分 $w_c$，在移除的标签上放零点 Dirac，其余坐标用 Lebesgue。家族不分离时给零。两不相容分量的 $S_c$ 必交。
* 剩余项 $R(A)$ 支于 $A$，只在 $A$ 非空且与各 $W_c$ 不交时使用，取 $e^{-g_R}-1$。
* 连接项 $T(q,A)$ 支于 $q\cup A$，取 $e^{-g_T}-1$。给定分量族，每个 $q$ 中的站在一个不同的 $W_c$ 内，$A$ 仍在全部 $W_c$ 外，$q\ne\varnothing$，总数至少二。故所读各分量的支撑已与该标记相交。
* 前三类支撑的并集内、$W_c$ 以外的标签全部乘原窗口。支撑外的每个标签把窗口写成 $1+(\chi_i-1)$，后一项是单站标记。

非法组合给零。由于不相容检查和读取范围都只涉及支撑相交的组合，支撑不交的两组正好满足[测度乘积条件](graph.md#设定与结论)。合法性中的 $A$ 和 $q$ 仅按本次选到的站检查。每个因子在共轭下都满足该处奇偶条件。含源的等式可先只取纯虚源通过积分，下面的绝对值界允许实复导数。$h\ne0$ 是直接在末层有符号积分中改变高斯均值。

## 小价格和长度

记 $\alpha=\tfrac12\min(\gamma/4000,1)$，$\gamma$ 是[选取 $d$ 以前的基准衰减参数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L45-L69)。可取 $g_R,g_T$ 的树长衰减指数为 $\alpha$。具体由[局部项的输入](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLocProof.lean#L3032-L3038)与[第六节分解证明中 $\kappa'$ 的选取](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperSixE.lean#L69-L89)取 $c_0=\gamma/4000,\ \kappa_{\rm weight}=1$。该值不随 $d$ 选择后的 $C_t$ 缩小。若原来存在性命题用了其它见证，直接用该证明的见证重新分解同一局部总和。[构造等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L108-L119)中只有连接项的分配因此改变。实际轨道及 $H$ 不读这个选择。

以下证[图估计 (1)–(2)](graph.md#设定与结论)可对任意预定 $P<\infty$、任意 $0<\lambda\le \alpha/8$ 使用，并有 $\varepsilon\le C e^{-c\ell}$。$P$ 与末层窗口 $\ell^4$ 无关。

1. 取固定小的 $\eta>0$，其上界依赖 $\kappa,d$。单分量的[完整指数 (2) 和扩大协方差的积分 (3)](gas.md#单分量的完整指数)允许先提出 $e^{c_1\mathcal E_c}$，$c_1$ 充分小。该处只用了倾斜乘数至多 $e^{(1-\delta)\mathcal E_c}$。由 (3)，对 $|s_i|,|t_i|\le1$，全部源的模至多
   $e^{c_1\mathcal E_c+C |S_c|}$，先把 $c_1$ 再减半即可。几何平均后的绝对值积分用 Cauchy 和高斯共轭不变性，结果不变。[分离族的共同协方差](gas.md#分量族的共同协方差)允许将各分量界相乘，保留每个钉零处的密度。于是单分量价格可取
   $$
             \exp\{-c(\ell^8 u_0(c)+
                                     \sum_{j=1}^N\ell_j^{16}u_j(c))\}.
   $$
   此处 $\ell_j=-\log(e\sqrt{d5^{-j}})$，$u_0$ 计末层失败标签，$u_j$ 计各步数据。每个 $S_c$ 的体积和连接树长至多 $C\ell^4\sum u_j$，[形状求和](gas.md#形状求和及无零性)中的有根树计数因此允许任何固定 $P,\lambda$。
2. $R,T$ 取价格
   $$
                       e^{-c\ell |S|} e^{-\alpha\,\mathrm{treeLen}(S)/2}
   $$
   乘固定常数。由[原余项与连接界](../gauge/coarse.md#末层的输入)，$A$ 中各站给出 $C\ell^4 e^{-\ell/3}$。$|q|\ge2$ 时有 $4\,\mathrm{treeLen}(q\cup A)\ge r|q|$、$r\ge\ell$，足以从余下树长价格支付各枚 $q$。$|q|=1$ 必有非空 $A$，分一部分 $A$ 的得益即可。项数求和用固定根的最短树往返回路，记录每站首次到达的顺序和位移，有序位移总长至多树长两倍，故在预留的正指数下求和每站只付固定常数。每站属于 $q$ 或 $A$ 也只付固定选择数，毋须再枚举被读分量。
3. 对 $k$ 枚窗口缺失标记有 $\sum_i x_i^2\ge k\ell^8$。把 (1) 中要求的 $1+\eta$ 高斯密度换成 $1+2\eta$ 的密度，余下指数给每枚这类标记 $e^{-c\ell^8}$，行列式至多付 $e^{C |U|}$，$U$ 为该图的总支撑。积分掉所有非分量坐标后即可用第 1 步的钉零估计。

这样取得的 $P$ 可以在 $\ell$ 足够大前任取，$c$ 可依赖 $P,d,\kappa$。所有界关于 $N$ 和该层的容许环面一致。
