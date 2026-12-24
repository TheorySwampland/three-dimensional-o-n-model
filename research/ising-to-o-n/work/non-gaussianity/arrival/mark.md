# 任意有限分量的弱桥与额外一访

**研究推导，待复核。** 取[弱腿分离表](../saturation/weak/bound.md)的三维偶周期端点、W 及宽二荷纪录，固定 $3\le N<\infty$，$3/2<\rho<3$。即 $g_R=\langle\zeta_0\bar\zeta_{Re_1}\rangle$、$b_R^2=\langle\zeta_0^2\bar\zeta_{Re_1}^2\rangle$、$m_R=R^3 b_R$，$\max_{j\le R}(j/R)^\rho b_j\lesssim b_R$。实色 $X,Y,Z$ 均带 $\sqrt2$，$\zeta=(Y+\mathrm iZ)/\sqrt2$。以下 $G,\alpha$ 是[磁链](../tensor/apply.md)的共同极限量。先在充分大的偶周期图工作，再取格距极限。无需外端有响应下界。

取非负光滑紧支大窗 $f$，实际格点权为 $f(x/R)/(R^3\sqrt{g_R})$，按 $V(f,f)=\langle X_f^2\rangle=1$ 规范。固定 $D\Subset\{f>0\}$。令 $w$ 为任意非负格点权，$W=V(w,f)>0$。用[共同余量的普通桥](../traceaxis/active.md#普通链的绝对时间)，取第零号 $w\to f$，第 $1,\ldots,k$ 号均为 $f\to f$。未归一联合测度除以 $W$，记为 $\Pi_k$。各号实际时间除以 $m_R$ 后的位置测度为 $L_i$，额外编号 $i\ge1$ 的首尾为 $a_i,c_i$，位置均除以 $R$。记
$$
     A_i(g,h)=\frac{g(a_i)h(c_i)}{f(a_i)f(c_i)},\qquad
     b(g,h;\phi)=\alpha\int\phi(x)(Gg)(x)(Gh)(x)\,dx .
$$
各个 $g,h$ 为非负光滑窗，受 $C f$ 控制。分母为零的端点不出现。

## 结论

对任意固定 $k$ 和支在 $D$ 的连续紧支 $\phi_i$，
$$
 \boxed{\quad
  \int H\prod_{i=1}^k A_i(g_i,h_i)L_i(\phi_i)\,d\Pi_k
       -\int H\,d\Pi_0\prod_{i=1}^k b(g_i,h_i;\phi_i)\ \to0 .
       \quad}                                                       \tag{1}
$$
$H$ 只读弱桥的全部格点历史，可随图变化，要求 $|H|\le C(1+L_0(D)^a)$，$a$ 任意固定。允许额外任意固定个无标记编号及其端窗比，各贡献相应的 $G(g,h)$。这将[额外桥各标记一次](../saturation/weak/extra.md)从三、四分量推进到全部固定有限 $N\ge3$。关键是先用[纵场的一访单边式](../tensor/field.md#有限图的单边式)只恢复**同一窗、一个普通编号**的均值，之后的二阶矩上界只需同号标签。

## 固定数目的普通编号有时间高矩

对每个固定 $k$，$\Pi_k$ 质量趋一，投影到第零号和任意 $l\le k$ 个普通编号后，与 $\Pi_l$ 的总变差趋零。均由[弱端末图 (2)](../unmarked/extra/weak.md#结论)得出。每一编号在 $D$ 内的总时间在此测度下有任意固定阶上极限界。边长 $dR$ 的格胞在 $D$ 内的最大定标时间，先送格距趋零，再送 $d\downarrow0$，在任意固定阶趋零。这里不要求高矩的原始上界随 $k$ 一致。

具体地，固定大奇数 $m$ 使 $m(3-\rho)>6$。放大到仍在 $\{f>0\}$ 内的有限个盒。对任一所选编号，在同胞内作 $m$ 次标记，位置两两间距至少为 $l\asymp dR/L$，$L$ 为充分大的固定整数。按[奇数枚切口](../twoplane/weak.md#分格自洽)把该编号两端取成负荷、标记按实走次序取交替正负二荷。每条未标记的其它桥取两端异号。若弱端不在所选编号上，仍取弱端为负。放开接合限制后仅有非负项。因而只需一根负弱腿、固定数目普通窗和 $m$ 处二荷的平面词上界。以 $W b_R^m$ 为单位，它至多为
$$
               C_{m,k,L}\, d^{-m\rho-3}
                   \left(1+\sum_{i=1}^m J_R(x_i)\right),\qquad
       R^{-3}\sum_{x/R\in D} J_R(x)\lesssim1 ,                       \tag{2}
$$
其中 $J_R$ 如[分离表 (1)](../saturation/weak/bound.md#分离位置估计)。可稍放大 $D$。

核对 (2) 不涉及分量数的上限。用[小胞内的辅助点交换](../saturation/weak/vacuum.md#保留一对余图二荷时弱桥时间的高矩)及[多个普通窗的改动](../saturation/weak/cycle.md#集中到小胞的部分)，将全部 $2k+1$ 枚普通窗都留在表中，**不**先用两块正关联去掉无标记桥。辅助偶极只放在每个正二荷位置。交换弱腿到正普通窗时，前表由[磁窗逐腿界](../offdiagonal/window.md#把窗当作单腿)付 $C B(l)^m$，其中 $B(l)=\max_{j\le l}(j/l)^\rho b_j$，后表除偶极分母后至多付 $C(W+\sum_i V(w,x_i)/\sqrt{g_R})$。交换到一枚辅助点或正二荷位置时，其余普通窗只在前表，各自付常数。按[任意分量的小比例交换](../twoplane/weak.md#从外端交换时保留小比例)选距及平均辅助点，所得两项和至多为
$$
       \frac{C B(l)^{m-1}}{\sqrt{g_R}} \sum_i
       \left[B(l)V(w,x_i)+l^{-3}\sum_z
                       \langle \zeta_{x_i}^2\bar\zeta_w\bar\zeta_z\rangle
       \right].
$$
辅助点 $z$ 限在 $f$ 有正下界的稍大紧集，故内和至多为 $C R^3\sqrt{g_R}\langle\zeta_{x_i}^2\bar\zeta_w\bar\zeta_f\rangle$。再用 $B(l)\lesssim_L d^{-\rho} b_R$ 即得 (2)。这里及下文引用[弱腿的分离上界](../saturation/weak/bound.md)只需[原图弱腿矩](../twoplane/weak.md)及平面荷交换。

用 $R^{-3}$ 对每个位置求和，所有胞合计至多 $C_{m,k,L}d^{m(3-\rho)-6}$，因 $J_R$ 所在一枚可放开，余下 $m-1$ 枚都在同胞。若从一胞的时间测度独立抽取 $m$ 个位置，达到给定分离的条件概率不足一半，则某个边长 $dR/L$ 的子胞承担固定比例的母胞时间，比例只依赖 $m$。这是对标记对作并集界再将球用有界个子胞覆盖。故全体母胞时间的 $m$ 次方和积分至多为上述费用的两倍加 $C_m$ 倍的子胞相应积分。底层 $l$ 有界时用每点时间至多一，$\Pi_k$ 质量有界，付 $C_{m,k,L}R^3/m_R^m$。由 $m_R\gtrsim R^{3-\rho}$，取 $L^{m(3-\rho)-6}>C_m$ 即可求和。再增大 $m$ 并插值，得所需高矩和最大胞结论。

## 先恢复同窗的一阶

取非负 $\phi$。在原图加纵场 $tX_f$，$t>0$ 固定。对读完 $j+1$ 条桥的末图 $q_j$，置
$$
     P_{q_j}(t)=\langle e^{t X_f}\rangle_{q_j},\qquad
     Z_{j,t}=P_{q_j}(t)/P_{\mathbf 1}(t).
$$
每根腿含该处余下半径。在 $\Pi_j$ 下，$Z_{j,t}\to1$ 于每个固定阶。事实上[弱腿末图 (1)–(2)](../unmarked/extra/weak.md#结论)给每个固定 Taylor 系数的一次绝对误差趋零。正实源级数尾用该文 (4) 的同窗高斯上界，任意高阶一致可积性由条件 Jensen 将 $t$ 放大固定倍数给出。这里只需 $j=0,1$。

按纵场权归一第零号桥，令 $C_t=\int Z_{0,t}\,d\Pi_0\to1$。用[一访单边式 (2)](../tensor/field.md#有限图的单边式)，余图配分因子望远镜消去，得到
$$
   0\le B_{\mathbf1,t}(\phi;f,f)
        - C_t^{-1}\int L_1(\phi) Z_{1,t}\,d\Pi_1
       \le \frac4{t^2 C_t}\int L_0(\phi) Z_{0,t}\,d\Pi_0 .           \tag{3}
$$
左端的 $B_{\mathbf1,t}$ 为原图有场普通 $f,f$ 桥的未归一一访。由[一访 (1)](../tensor/field.md#有限图的单边式)和[允许磁窗重叠的磁链](../offdiagonal/window.md#实场与格距极限)，每个固定 $t>0$ 下它趋于 $b(f,f;\phi)$。上节高矩允许两处 $Z$ 都在取限时删去。于是
$$
    \limsup_R\left|\int L_1(\phi)\,d\Pi_1-b(f,f;\phi)\right|
           \le 4t^{-2}\limsup_R\int L_0(\phi)\,d\Pi_0 .
$$
右侧的时间已在零场。送 $t\to\infty$ 即得均值。这一步没有在 $t$ 和格距同时变化时作比较。

## 二次上界和改变端窗

对两个标记位置 $x,y$，在不同普通编号上各标记一次。有逐点式
$$
 \begin{aligned}
   W\int T^1_x T^2_y\,d\Pi_2
       &=\frac1{5!}\langle\zeta_w\zeta_x^2\zeta_y^2\bar\zeta_f^{\,5}\rangle\\
       &\le W\,B_{\mathbf1,0}(x;f,f) B_{\mathbf1,0}(y;f,f) .
 \end{aligned}                                                       \tag{4}
$$
这里 $T^i_x$ 是未除时间单位的格点实际时间，右边的 $B(x;f,f)$ 也是格点一访。第一式由[切口 (2)](../tensor/cut.md#原格点恒等式)，五枚正腿各接一枚负腿，所有负端相同。只需 $x\ne y$，同点对求和可用最大胞界去掉。第二式是[单侧同号乘积界](../traceaxis/direction.md#一条可用的多标签比较)，将单枚弱腿、两对标记分为三组。于是 $\int L_1(\phi)L_2(\phi)\,d\Pi_2$ 的上极限至多 $b(f,f;\phi)^2$。

将普通编号增至 $n$。先对固定 $n$ 放大格图，再送 $n\to\infty$。由投影的一致性和高矩，在每个固定 $n$ 取限后，同一编号的每个固定阶矩与只用一个普通编号时相同。故 $n^{-1}\sum_{i=1}^n L_i(\phi)$ 与 $b(f,f;\phi)$ 的二阶均方差的两重上极限为零，展开平方即可。任意固定阶由 Jensen 及插值给出。允许 $\phi$ 为实窗，先处理正负两部。由可交换性及投影的一致性，保留 $H$ 后指定固定多个不同普通编号的各次一访也取积。确实将指定编号换成无放回平均，再换成经验均值的乘积，重复编号项只占 $O(1/n)$，每种固定重数的费用在第一次极限后统一有界。因而 (1) 已对 $g_i=h_i=f$ 成立。

现在取 $c f\le g\le C f$。把大窗换成 $g$ 后重新归一，使用刚才的结论，并用第零号终点比 $f/g$ 换回 $w\to f$。所有普通编号保留为 $g,g$，按各自的齐次性撤去方差归一。因 $V(w,g)/W$ 上下有界，这给 (1) 中所有 $g_i=h_i=g$ 的情形。换回 $\Pi_n$ 后，对 $A_i(g,g)L_i(\phi)$ 作上段的二阶经验平均，只需已经证明的一、二编号公式。因此可同时使用有限个不同的 $g$，仍保留 $H$。对任意 $0\le g\le C f$，先加 $\epsilon f$ 再令 $\epsilon\downarrow0$，误差按同窗总时间控制。最后反转每条普通桥不改时间及其它桥的读数，故可将各编号的两端逐一对称极化。无标记编号按[弱端末图 (2)](../unmarked/extra/weak.md#结论)放在最后投掉，先截断其它读数再用两边高矩。即得 (1)。
