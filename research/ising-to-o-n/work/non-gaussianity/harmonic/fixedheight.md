# 相对起点的每一张格面与无穷桥早段

**研究推导，待复核。** 用[真首达三次矩](frontmoment.md#普通终窗)及[当前亏损](frontloss.md#带亏损的三次矩)的模型和记号。取宽二荷纪录 $R$，这里要求 $3/2<\rho<2$。以下 $b$ 为任意预定的正整数，到达面从实际起点 $a$ 算起，即 $x_1=a_1+b$。入点为 $y_b$，只扣到入步时为止的表为 $q_b$。这个面允许随 $a$ 平移，不以 $R$ 张面的平均代替它。

## 一根薄层腿

取固定倍数盒 $Q=Q_{CR}$ 中的起窗 $w$ 及终窗 $f$，满足[普通体窗](frontmoment.md#普通终窗)的条件。先不要求 W。令 $F\ge w,f$ 为覆盖这些窗的固定倍数盒窗，逐点至多 $C'R^{-3}/\sqrt{g_R}$，取 $G(y,F)\gtrsim\sqrt{g_R}$ 在 $y\in Q$ 一致。$F$ 可取光滑窗。放开 $Q$ 的倍率时可保持 $F$ 不变，因从任一 $y$ 到 $F$ 的固定正质量子球有固定倍率的距离，比较常数可依赖于 $Q$。写
$$
           w^{(l)}(a)=w(a)\mathbf1_{\{a_1=l\}} .
$$
对 $y\in Q$，在全格整数 $l$ 上一致有
$$
 \boxed{\begin{aligned}
      G(y,w^{(l)})&\lesssim\sqrt{g_R}/R,\\
      \pi[z_y^2\bar z_F\bar z_{w^{(l)}}]&\lesssim b_R/R,\\
      \pi[z_y^3\bar z_F^2\bar z_{w^{(l)}}]&\lesssim
                                     b_R^2/(R\sqrt{g_R}) .
 \end{aligned}}                                                     \tag{1}
$$
前两行用[普通轴值比较](../twoplane/regular.md#结论)与[一枚体窗 (3)](../offdiagonal/window.md#把窗当作单腿)。给 $s=1\vee|a-y|_\infty$ 的点，普通二点至多 $C g_R(R/s)^\rho$，二荷配 $a,F$ 至多 $C\sqrt{g_R} b_R(R/s)^\rho$。一个距离档在薄层中至多 $C s^2$ 个点，故可和。

末行用[带背景交换 (4)](../../large-charge/labelexchange.md#多标签交换)，两表分别取所求矩及 $G(y,F)$。冻结共同的一正腿 $y$ 和一负腿 $F$，从余下负腿中指定 $w^{(l)}$ 与真空交换。伙伴只能是 $y$，所以
$$
   \pi[z_y^3\bar z_F^2\bar z_{w^{(l)}}]\,G(y,F)
       \lesssim \pi[z_y^2\bar z_F^2]\,
                       \pi[z_y^2\bar z_F\bar z_{w^{(l)}}] .
$$
第一因子至多 $C b_R$，得 (1)。这一步没有估计两枚薄层腿同处一个二荷矩。

## 普通桥的单层矩

记 $B_b=G_{q_b}(y_b,f)/\sqrt{g_R}$、$D_R=(R b_R/g_R)^{2/3}$。各式只计入面成功的记录。则
$$
 \boxed{\begin{aligned}
    \mathbb E_{w,f}\mathbf1_{\{y_b\in Q\}} B_b^3
                    &\lesssim D_R^3 ,\\
    \mathbb E_{w,f}\mathbf1_{\{y_b\in Q\}}
             \frac{B_b^3}{\sqrt{d_{q_b}(F)}}
                    &\lesssim D_R^3 ,\\
    \mathbb E_{w,f}\mathbf1_{\{y_b\in Q\}} B_b^{-1}
                    &\lesssim R^2 g_R,\\
    \mathbb E_{w,f}\mathbf1_{\{y_b\in Q\}} B_b^2
                    &\lesssim D_R^2 d(F)^{1/3}\qquad(N=3,4).
 \end{aligned}}                                                     \tag{2}
$$
各式常数独立于 $b$。确实对每个 $y$ 先限制起窗为 $w^{(y_1-b)}$，再放开其余筛选。按[四阶角矩的插入](frontmoment.md#普通终窗)把 $G_q(y,f)^4$ 上估为 $G_q(y,F)^4$ 再补一次零步终止，得到
$$
       C\pi[z_y^3 z_F\bar z_F^3\bar z_{w^{(y_1-b)}}] .
$$
抽去正腿 $F$。若抽到 $w^{(y_1-b)}$，用 $G(F,w^{(y_1-b)})\lesssim1/R$ 及[同根三荷](frontmoment.md#普通终窗)的 $C b_R^2/\sqrt{g_R}$。若抽到 $F$，用 (1) 末行。第二行的带亏损插入直接用 (1) 末行，见[单点场比较](frontloss.md#带亏损的三次矩)。两式均对 $O(R^3)$ 个 $y$ 求和。第三行消去后段，补零步终止，再用 (1) 首行。末行仍由[首根的前缀界](frontloss.md#两个分量数下用单一起始窗)和 Hölder 给出，起点在选面时已知。

首行与第三行也可取真起点 $0$，$w=\delta_0/\sqrt{g_R}$，此时 $w$ 不受 $F$ 控制。确实对每个 $y$，在 (1) 后两行的 $1/R$ 换成 $(R/s)^\rho$、$s=1\vee|y|_\infty$，仍成立。直接抽正腿 $F$ 时用 $G(F,w)\lesssim1$。在真面上 $(R/s)^\rho$ 的和至多 $CR^2$。末行不能用该逐点论证直接带过去。

## 早于任一小固定比例面的全部记录

现在假设 W，按[真实转移](infinite.md#逐个真实步的极限)取从零出发的无限桥。$\mathcal H_b$ 是到达第一坐标 $b$ 入步为止的全部位置及已过真实时间，含独立辅助数。给定任意正整数 $b_R^*=o(R)$，对每个 $0<c<C<\infty$ 都有
$$
 \boxed{\qquad
    \sup_{\substack{|x|\le CR\\ x_1\ge cR}}
       \big\|\mathbb P_{0,\infty}|_{\mathcal H_{b_R^*}}
                     -\mathbb P_{0,x}|_{\mathcal H_{b_R^*}}\big\|_{\rm TV}
                                      \longrightarrow0 .
       \qquad}                                                      \tag{3}
$$
此式**无需无死亡条件**。这里与[小球首出](shell.md#结论)的差别是读到入面可能走到任意远的侧方。

取任一共同子列，先用[内侧互离球](shell.md#在一侧选许多球)的 $k_m$，支在第一坐标正侧离零正距。固定 $m$，取 $\theta>0$ 足够小，$k_m$ 支在第一坐标大于 $2\theta$ 处。以格点体概率权 $u_\theta$ 混合起点，母窗光滑，支在原点半径 $\theta/4$ 内。以 $w_\theta=u_\theta/\sqrt{g_R}$ 为磁窗。读到固定面 $x_1=\lfloor\theta R\rfloor$。由[投影比较 (3)](shell.md#确定的终窗下界)，按未归一普通桥测度 $\mu_{w_\theta,k_m}$ 读出的报告相对 $u_\theta$ 混合的无限桥报告，其差的正部质量趋零。后者总质量趋一，前者趋于 $p_{k_m}$ 对起点母窗的平均。故两报告的全变差上极限在再送 $\theta\downarrow0$ 后至多 $1-p_{k_m}(0)$。

相对各自起点的 $\mathcal H_{b_R^*}$ 总能在到达上述固定面以前读到。将起点平移回零，普通桥终窗的平移误差如[确定的终窗下界](shell.md#确定的终窗下界)，当 $\theta\downarrow0$ 时按总质量可忽略。于是对 $\mathcal H_{b_R^*}$ 有
$$
     \limsup_R\| \mathbb P_{0,\infty}-\mu_{0,k_m}\|_{\rm TV}
                              \le1-p_{k_m}(0).
$$
其中真起点使用磁腿 $\delta_0/\sqrt{g_R}$。由于 $p_{k_m}(0)\to1$，对任给小量可固定一枚 $k_m$ 使两份律在上极限内任意接近。

要把 $k_m$ 换到任意 $x$，先注意
$$
             \lim_{\eta\downarrow0}\limsup_R
            \mathbb P_{0,\infty}
               \{\text{到面以前已出 }Q_{\eta R}\}=0 .               \tag{4}
$$
对每个固定 $\eta>0$，将[向内球的设计](shell.md#在一侧选许多球)限在 $Q_{\delta\eta}$ 中，$0<\delta<1/8$ 任给。可在该上限内逐个加球，使 $1-p_{k_m}(0)$ 任意小。此时 $k_m$ 的两端都在 $Q_{\eta R/2}$ 并不能单凭支撑保证桥留在 $Q_{\eta R}$，还需用到下列估计。对从零到其中 $z$ 的每条桥，出 $Q_{\eta R}$ 的概率至多
$$
               C\,g_{\lfloor\eta R/2\rfloor}/G(0,z).
$$
这是[六面触面](../twoplane/cut.md#跨盒桥)的真点式。取格距极限后，右侧至多 $C'\delta$，因为 $t\mathcal G(t)$ 不增，且对每份固定设计支撑与零分离。故先令 $R\to\infty$，逐个 $\eta$ 让误差和 $\delta$ 任意小，即得 (4)。实际上对每个固定 $\eta>0$ 内层上极限即为零。

因此可选 $s_R=o(R)$、$s_R\to\infty$ 使出 $Q_{s_R}$ 早于到面的概率趋零。在[小球换端](shell.md#结论)取此 $s_R$，该次序的事件在小球首出时可知。有限点端桥的同一概率亦趋零，余下 $\mathcal H_{b_R^*}$ 的任何读数都已在首出以前获知。补上两个例外便给 (3)。所有子列均可如此处理。

## 在每个指定高度读磁行

取 $H_b=h_{y_b}(q_b)$，无改动图的值为一。则对任意 $b_R^*=o(R)$ 的正整数列，
$$
 \boxed{\qquad
       H_{b_R^*}=O_{\Pr}(D_R),\qquad
       H_{b_R^*}^{-1}=O_{\Pr}(R^2g_R),\qquad
       H_{b_R^*}=O_{\Pr}(D_R\,d(F)^{1/6})\quad(N=3,4).
       \qquad}                                                      \tag{5}
$$
这里 $F$ 是一枚固定光滑大窗，不依赖所测高度。若另有[无死亡](outward.md#无死亡时从开侧远壳逼近常数一)，则 (5) 还适用于任意指定的 $1\le b_R^*\le C R$。上述陈述等价于分别对相应范围内**单个高度的概率取上确界**，没有把上确界放入随机事件内部。

确实取固定小球起窗 $u$，令 $w=u/\sqrt{g_R}$，终窗 $f$ 在第一坐标足够高的正侧，三者的支撑及起终面之间的关系可预先固定。早面情形用 (3) 并平移起点，给同一 $u$ 混合的两份桥报告全变差趋零。这里有限桥应对每个已知起点单独按 $G(a,f)$ 归一，再用 $u$ 作混合。各个归一化因子 $G(a,f)/\sqrt{g_R}$ 有统一正上下界，因原图磁核在分离紧区有此界。两报告密度之比为 $H_b G(a,f)/G_q(y_b,f)$，故趋一于概率。由 (2) 及入点在固定倍数的盒内依概率紧，给出 (5)。后者也由 (4) 直接得到。

无死亡时把起窗的固定镜像窗 $f$ 放到比全部待测面更高之处。先读到起终窗之间一张更高的**共同**固定面，使用[远壳换端](outward.md#结论)给出的无限桥对普通镜像桥的一致绝对连续，证明见[同一初始亏损](frontloss.md#无限桥上的同一初始亏损)。再缩小到各自的相对高度报告，仍有一致绝对连续。于是普通桥上的 (2) 及六面触面界可如该页传给 $H_b$ 上尾。下尾只须在无限桥上消去一次 $H_b$，按 (1) 首行及补一次零步终止，限制到 $Q$ 后得到 $\mathbb E H_b^{-1}\mathbf1_{\{y_b\in Q\}}\lesssim R^2g_R$，再放开 $Q$。最后用平移不变性撤掉起点混合。
