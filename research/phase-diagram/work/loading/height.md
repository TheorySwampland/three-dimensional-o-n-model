# 三分量的严格三半下幂及两种分量的严格场下幂

研究推导，待复核。取 $N=3,4$，分别假设[减轴带](triple.md#真实减轴带)、[减平面带](../enhancement/interior.md#结论)的 (A)，包括 $\beta\in\mathcal D_N$。用[逐表磁化](field.md)和[二荷历史](bridge.md#从普通增长到二荷)的记号。

## 结论

对每个 $0<q<q_*$，有 $\epsilon>0$ 及 $\delta>0$，使任一周期聚点的真实活动二点满足
$$
     c(1+|x|)^{-3/2+\epsilon}\le G_q(x)
                       \le C(1+|x|)^{-1-\epsilon} .
                                                                    \tag{1}
$$
在任一相应零场表律下，几乎每张表上有
$$
      c(a) h^{1/3-\delta}\le m_0(a,h)
                       \le C(a) h^{1/5+\delta}\qquad (0<h<1).
                                                                    \tag{2}
$$
真实 $M_q(h)$ 同时有两侧界，常数确定；下界也对给定表后的均值再按零场表平均成立。严格余量允许随 $q$ 变化。下界没有涉及 $q=0$。

## 把普通增长证明移到三分量

(1) 的上界见[三分量](window.md#结论)和[四分量](../enhancement/seal.md)，四分量下界是[真实温带中的绝对下幂](../enhancement/ceiling.md)。三分量从[四标签及增长历史](bridge.md#三分量真实四标签)接续。以下列出后半段各步的输入，特别是未冻结时可能读到单个被动符号的地方。

1. [小窗删图](../enhancement/mirror.md#典型表上任意外部删弱)的过点面式已允许三分量。作[固定自由盒的单边预算 (2)](../enhancement/wall.md)时，单点先验换成 $\nu(dt)=dt/(2\sqrt{1-t})$，阈值核控制的是 $\int t(1-t)F'(t)d\nu(t)$。固定角星在 $k$ 次以内的每个幂 $t^{j/2}$ 加 $1-t$ 后保留 $1/(j+3)$，$j\le k+O(1)$，见[符号单点积分](sign.md#两端的单点先验)。故对数幂和自由盒的一根磁腿结论不改。由此[任意弱端](../enhancement/port.md)、[短段筛选](../enhancement/ridge.md)和[普通端系数](../enhancement/carrier.md)照用[整表分解](moment.md#结论)，所需六路、坏小半径比例都只用先验在零端的指数。
2. [一荷及二荷所有朝向](../enhancement/azimuth.md)、[近团正矩](../enhancement/quartet.md)的真实图输入由[两块历史的三分量版](bridge.md#从普通增长到二荷)给出。固定半径后的删图、标记和换边始终在圆周。对[根小窗](../enhancement/patch.md)、[近根定位](../enhancement/focus.md)及[有号报告](../enhancement/filter.md)，有序耦合及窄参数带的共同输入分别是 [Beta 条件格律](plane.md#单个被动符号时的逆矩)及[整表的倾斜预算](moment.md#正矩和表倾斜)；固定一批半径以后其余坐标的比较仍以 $\nu$ 为参考。由此得[经验返回](../enhancement/refocus.md)的同一极限及条件版。读全部自旋时被动符号可直接按[指数边界估计](bridge.md#即使给定整表被动符号的边界影响仍指数小)恢复。
3. [非高斯根同号损失](../enhancement/top.md)中在真实图上读的[球面单端式](../../../ising-to-o-n/work/xy-cft/endpoint/sphere.md#结论)本来适用各个分量数。按该页所列标记论证，把单点分母一律改成 $N=3$，改色仅在两根活动轴之间，另一轴始终留其原有强度。辅助偶极与有背景四标签由同一[真实四标签](bridge.md#三分量真实四标签)。给定表后的两层、点裂、有限历史的切换是条件圆周的运算。最后一次非高斯根的绝对下幂已在[同表两路的三分量版](bridge.md#从普通增长到二荷)中给出。
4. [高荷界](../enhancement/bundle.md)、[高荷正矩](../enhancement/tangle.md)、[弱桥停后自选集](../enhancement/mass.md)只在真实多标签交换、已列的反射和半径表估计处需要未冻结的模型。多标签交换在余轴为一时直接用三分量定位，$K_e\le\gamma_e$ 正是所用条件。给定表后真实时间的局部公式以 $a_i$ 作初始平方半径，始终只有两根活动轴。故[真实高斯根联合核](../enhancement/spine.md)及其后[有序时间矩](../enhancement/refund.md)具备同样输入，沿一列高斯经验根的[固定长段保留率 (6)](../enhancement/prism.md#长段的代价)不改。
5. 最后[同号合并](../enhancement/collapse.md)、[弱端损失](../enhancement/sprout.md)和[单根常数](../enhancement/leap.md)只再使用固定表圆周的实际桥和上述单表输入。给定真实历史的[两种高度计费](../enhancement/altitude.md)遂适用；在末层以一次见证而非每次把常数截到一，按[三半下幂](../enhancement/ceiling.md)的经验增量矛盾即得 (1) 左式。取左侧好参数传至任一正减量。这里每个极限只先用固定的有限个倍率，没有将单表上的例外估计换成对随格距发散的任意一批倍率同时成立。

## 回到小场

先在好参数用[逐表场下界 (3)](field.md#单张表上的下界)，取 $p=3/2-\epsilon$。有 $u_R\gtrsim R^{-p}$，在 $h_R=1/(R^3\sqrt{u_R})$ 时
$$
           \sqrt{u_R}\gtrsim h_R^{p/(6-p)},\qquad
             p/(6-p)<1/3 .
$$
于是固定充分大的 $B$，有
$\lambda_q[(h_R^{p/(6-p)}/m_B(a,h_R))^3]\le C_q$。由 Jensen，$\lambda_q m_0(a,h_R)=\lambda_q m_B(a,h_R)$ 有确定正下界乘 $h_R^{p/(6-p)}$。按 Markov 和二进可和性，逐表下界可以损失任意小的固定正幂，传到单点只须乘依表的正数。$h_R/h_{2R}$ 有界且离一，给任意小场，左侧一个好参数的有序耦合给任意正减量的聚点。真实场上界在[活动升温 (1)](field.md#结论)中已证，将冻结均值以 Markov 在二进场上再损失任意小正幂即得 (2)。各处均可缩小 $\delta$。
