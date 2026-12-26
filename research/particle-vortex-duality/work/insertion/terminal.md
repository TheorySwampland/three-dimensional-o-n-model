# 在 GG 的末层读出真实贯穿磁通

**研究推导，待复核。** 采用 [GG 原构造的公开版本](https://github.com/marikgoldstein/qed3-mass-gap/tree/ae798153b56caf21b5efdfac843fa8aeece07744)、[稳定质量段](../diagonal/stability.md#结论)和[气体界的预留量](../diagonal/tilt.md#一次缩小气体的参数)。这是对原推导的附加数学论证，没有声称下述带源定理已经形式化。参数的额外小量在 $\ell_{\min}$ 之前选，按下文在原先的选择中共同取得。物理电荷 $e$ 固定，最粗间距 $d$，$a_j=d5^{-j},\ g_j=e\sqrt{a_j},\ \ell_j=-\log g_j$，最细间距 $\epsilon=a_N$。用原容许偶环面，最细边长 $n=5^N M$，物理边长 $R=Md=n\epsilon$。$M$ 充分大的条件仍可依赖 $N$。

## 结论

在原中心及稳定段内，存在 $s_0>0$，独立于 $N,M$，可取 $s_0=c_1\ell_0$，使对全部三个整数周期 $K$ 和每个轴 $i$，
$$
 \boxed{\quad E_t\exp(z M K_i)\ne0\quad(|z|\le s_0).\quad}         \tag{1}
$$
因此有**固定的物理宽度** $H_0>0$ 使全部充分大容许环面
$$
 \boxed{\qquad
    E_t[e^{H_0 R |K|_1}\mathbf1_{K\ne0}]\le e^{-H_0R},\qquad
    -\log\Pr_t(K=k)\ge H_0R |k|_1\quad(k\ne0).
 \qquad}                                                         \tag{2}
$$
第二式的概率也可换成相对零周期配分 $z_k$，必要时再缩小 $H_0$。故定层物理恒源平台至少包含 $\{\|H\|_\infty\le H_0\}$。不靠标量谱隙直接推指数矩。关键是把最细整数的影响逐次推到末层，避免[最细层强制造违反](../diagonal/disc.md)的逐层小半径损失。

## 实面和模角之差

记 $F_N=db_N+2\pi m$ 是最细**单位电荷**联络的实际二形式。沿实际粗化历史，$U_j$ 取各层圆周键，$\phi_j(p)=\arg U_j(\partial p)$，并记
$$
       F_{j-1}=\mathcal Q_1 F_j,\qquad
       \delta_j=F_j-\phi_j,\qquad
       D_j=\mathcal Q_1\phi_j-\phi_{j-1}\quad(1\le j\le N).
$$
$\mathcal Q_1$ 是每个偏移等权、每个 $5\times5$ 面求和的[实面平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L123)。此处 $D_j$ 只记一步误差。每行和 $25$，每列和 $1/5$，后者因每个细面总共被 $25$ 种偏移及小面位置读到，权为 $1/125$。由离散 Stokes，真实闭性保持，每个截面的和仍为 $2\pi K_i$。一律在原单位格末层的幺正规范读取 $b_0=\arg U_0$。有精确式
$$
 \begin{split}
   V&=(F_0-db_0)/(2\pi)\\
    &=(2\pi)^{-1}\left[\phi_0-db_0+
        \sum_{j=1}^N\mathcal Q_{5^{j-1}}D_j
                           +\mathcal Q_{5^N}\delta_N\right],
 \end{split}                                                       \tag{3}
$$
$\mathcal Q_{5^l}$ 表 $l$ 次迭代，零次为恒等。$V$ 为实闭表，$\sum (*V)_i=M K_i$。**不要求** $F_0-\phi_0$ 逐面是整周。只将其作为实表。

下文在[无标记 GG 结构积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L86-L134)中工作。结构可有符号。每份分离族记为 $\sigma$，分量记为 $c$，末层支持为 $W(c)$，保留集
$H_j(c)=\mathrm{HO}(\{c\},j-1)$，高度 $j$ 的移除集 $R_j(c)=\mathrm{RR}(\{c\},j)$。
$P_{\rm fc}(c)$ 为最细自由整数面。对每份结构定义非负数
$$
  B_c=|W(c)|+\ell_0|\mathrm{fl}(c)|+\sum_{j=1}^N\ell_j |H_j(c)|,\qquad
  E_c=\sum_{p\in P_{\rm fc}(c)}(f_p^c)^2,
$$
$\mathrm{fl}(c)$ 是末层失败标签集，$f_p^c$ 是按动能归一的[保留面真实曲率 ftr](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L146-L155)。我们在结构的非零被积项上有
$$
 \boxed{\quad
     V=\sum_{c\in\sigma}V_c,\qquad
     d V_c=0,\qquad
     \ell_0\|V_c\|_1\le C_0(B_c+E_c).
       \quad}                                                      \tag{4}
$$
$V_c$ 只读原分量标签，面起点和全部角点在 $W(c)$ 内。常数可取绝对常数。只对无标记分量构造它，标记分量不改。

## 逐层把差额分给保留变量

说明 (4) 在**原有符号展开**上的理由。不能仅由正积分下的好事件代替这一步。用[单步几何和因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L26-L98)，令 $A_j(c)$ 为移除集或该步违反元碰到的铺分胞，即该处 $\mathrm{AA}$。$A_j$ 及其 $11$ 圈均在 $H_j$。全族的各层移除集、保留集、违反元均按分量取并，保留集互离，见[分离结构](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrSumProof.lean#L103-L127)。只需以下三个判定。

* 最细 $\delta_N$ 在自由面外严格为零。这里使用[第一步 thZ 的 lz 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L69-L86)，故远端二次展开也保留该事实。自由面四角在 $H_N(c)$，且 $\delta_N(p)=g_N f_p^c-\phi_N(p)$。
* 对高度 $j-1$ 一面 $p$，取四个角点在高度 $j$ 的四个子块之并 $P$。若 $P$ 不碰任何 $A_j(c)$ 的两圈扩大，则 $P$ 上的全部宽窗等于一。确实[非零因子引理 Theta_ne](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L458-L475)给出这些窗乘积非零，包括迟发处宽窗减小窗的情形。对任何角点在 $P$ 中的内部细面，其各角所属子块均在 $P$，故由[纤维角估计 plaq_win](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L158-L178)，
$$
                |\phi_j|\le 4c_7+24(C_{\rm cen}c_7+
                                         g_j K_{\rm win}^2\ell_j^8)
                       \le1/100 .
$$
$K_{\rm win}$ 是锐窗常数，$c_7=K_{\rm win} c_R$。这里对每步用[中心的共同界及小量次序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L988-L1030)，在选 $c_R$、$\eta$ 时将数值目标从 $1$ 降至 $1/100$，允许性见[参数次序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L80-L96)。实际角与相对标签的纤维表示由块轴规范得到，所算面角不变。由[一步小角等式 det_step](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L37-L57)可知 $D_j(p)=0$。

若 $P$ 碰到某个 $A_j(c)$ 两圈，则 $P$ 整体都在 $H_j(c)$。同一个五进块属于同一铺分胞，四个相邻块的所属胞相同或相邻，故 $11$ 圈有足够余地。这唯一确定分量。将 $D_j(p)$ 分给该分量，绝对值至多 $26\pi$。其面数至多 $C|H_j(c)|$。所需的细键两端均在 $H_j(c)$，父键两端在 $R_{j-1}(c)$。因而它们可只由保留的相对角和父键恢复，递推至末层，见[保留标签的共同读法](../guard/hole.md#固定最终表以后读回各轮)。这一步只恢复实际键，不需要在活动标签上积分或重新检查。等价地可用[同一分量的局部读法](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldProof.lean#L716-L731)。

* 末层 $\phi_0-db_0$ 只在至少一个键标签失败的面上可能非零。其余键主角至多 $g_0 P_w$，$P_w=\ell_0^4$，$4g_0 P_w<\pi$。该失败键所属分量含其起点两圈的全部末层标签，见[RN 和 WW](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L165-L204)。故每个此类面可分给一个分量，由该分量直接读取，绝对值至多 $5\pi$。

每一项再向末层平均时，有贡献的父面的子块并必含该项起点，故父面的一个角点为该起点所属块。迭代后此角点在相应分量的末层移除集内，其邻角在 $W(c)$ 内。于是分量支持彼此分离到无三胞同时碰到两份。由 (3) 闭性给每个分量闭性。计数 $\ell^1$ 范数每次平均至多乘 $1/5$。每个失败键只付四个面，每一步至多付 $C|H_j(c)|$。在自由面上若 $g_N f_p^c\ne\phi_N$，则 $|g_N f_p^c|\ge\pi$，故 $|g_N f_p^c-\phi_N|\le C g_N^2(f_p^c)^2$。用 $\ell_0 g_N^2\le1$ 及 $\ell_j\ge\ell_0\ge1$ 即得 (4)。所有构造可以在单分量变量上作可测定义，对不满足 (4) 的单独数据把 $V_c$ 置零。这不影响任何实际非零项。

## 插入和估计

在[原气体结构的分量因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L86-L134)上作 $\Phi_c\mapsto\Phi_c L_c$。若 $L_c$ 只读该处允许的变量，且
$$
             |L_c|\le \exp\{B_c+E_c/8\},                          \tag{5}
$$
则仍有原气体上界和无标记配分的绝对值正下界。说明这一点所需的具体余量。

1. $E_c/8$ 使用[整数求和的余量](../diagonal/disc.md#自由整数的实际余量)。[保留能量 kepF](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L70-L93)中相应系数从 $1/4$ 降为 $1/8$，固定其它变量，对每个整数的高斯求和用 $f/\sqrt2,\sqrt2g_N$，数值常数不变。
2. $\sum_{c\in\sigma}B_c\le\mathrm{costF}(\sigma)$。按同一处定义，末层 $|W|$ 已含在内，各保留集互离，每个失败标签在[末层被移除的标签集](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L26-L61)中，该集合在 $\mathrm{costF}$ 的系数正是 $\ell_0$。在[钉扎积分的最后一步](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L245-L260)，只需将第一个 $C_t^9\mathrm{costF}$ 多计一份 $\mathrm{costF}$，其余输入及窗口均不动。原[数值收尾](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThmC0Proof.lean#L98-L112)实际只用 $2C_t^9+C_t\le C_t^{12}$ 且 $C_t\ge2$，故 $2C_t^9+C_t+1$ 同样足够。于是形状求和以前已恢复原来的 $C_t^{12}\mathrm{costF}$，指数、小量和价格均不必改变。
3. 可先把 $L_c$ 在其模超过任意给定上限处截断为零。此时绝对收敛条件由原来的 $\mathrm{Conv}$ 直接得到，非零项上原窗口和连接项估计均适用。由上述两步得 $\mathrm{Bounds}$，故[UnitBulk](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L61-L73)上下界成立。在固定环面先对正包络 $\exp(B_c+E_c/8)$ 同样作截断。逐分量取绝对值，单族其余指数仍是原实数，应用上界再单调收敛，给全族的可积支配，因而可去掉全部截断。上、下界皆保留。这里允许标记分量取 $L_c=1$，在无标记和中它们不出现。

对 (1) 取 $L_c=\exp(z\sum (*V_c)_i)$，选 $s_0 C_0<\ell_0/16$ 即可。先对纯虚 $z$ 应用[原结构求和式的插入推导](../diagonal/tilt.md#在真空积分公式中插入)。乘子在原实际终点和整数求和的逐项比较中由 (3)–(4) 相同，每个因子只读保留变量及 $W(c)$ 的末层标签，故能从活动积分提出。原来为零的项不变。没有把有符号结构的概率当成条件概率。真实有限环面的矩母函数整解析，右端结构和按前述支配在 $|z|<2s_0$ 解析，故两边在此盘相同，(1) 随之成立。

同一插入论证还允许将 $\sum (*V_c)_i$ 换为任意公共有界末层外表与 $V_c$ 的配对，并在末层各起点另乘**有界**的单位格标签函数。确实 $F_0$ 是最细真实曲率的固定线性函数，$db_0$ 是最终幺正规范的标签函数。前者用原结构求和的有界相位插入，后者在取定末层标签后直接乘入，此前各步的恒等式是末层数据逐点的。下页将区分 $W(c)$ 内外的标签因子。

## 物理平台

在 (1) 的盘中取原点为零的全纯对数，按 Maxwell 界实部至多 $C M^3|z|^2$，因为 $\epsilon\sum X_i=R K_i=d M K_i$。应用[短虚周期](../diagonal/meissner.md#短虚周期)的论证，这次周期是 $2\pi\mathrm i/M$，故
$$
       \sup_{|z|\le s_0/8}|E_t e^{z M K_i}-1|
                              \le C M^3 e^{-s_0 M/8}.
$$
反号对称及逐轴求和给 (2)，可取 $H_0=c_0s_0/d\asymp\ell_0/d$，$c_0>0$ 为充分小的绝对常数。对 $z_k$ 用 $\Pr(K=0)\to1$ 即可。

在[参考电荷的重标](../diagonal/thread.md#传给冻结层及比较阈值)中，可对 $t\le t_{N,\mathrm H}$ 先与稳定段内部的稍大正质量比较。由 $z_k$ 的逐站序，统一得到
$$
     z_k(t)\le e^{-c\,\lambda R |k|_1},\qquad
         h_{*,N}(t)/\epsilon\ge c\,\lambda .                      \tag{6}
$$
这里 $\lambda=5^{-j}$ 是参考长度的倒数，原环面的参考物理边长为 $\lambda R$。对所有足够小的参考电荷可按相同气体余量取 $c>0$。个别任意偶周期列没有 (2) 的原气体输入时，仍可用恒源热力学压强的全列唯一性传递 (6) 中第二式。此处没有对其它周期列直接断言全部原子的有限体积估计。
