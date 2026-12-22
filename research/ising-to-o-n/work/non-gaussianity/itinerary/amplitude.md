# 给定振幅后任意两端的整条桥

**研究推导，待复核。** 取[全程路径识别](identify.md#结论)的条件，含 $N\ge3$、W、牛顿平台、可积纪录和 $p=G*f>0$ 在全空间。本页允许 $f$ 变号。沿用[振幅抽样](../longitudinal/sample.md#先给振幅再读路)，先在两块 $A,B$ 给场
$$
                   t_A X_f+t_B Z_f,\qquad
           t_A\to\infty,\quad t_B\ge0,\quad
                         t=\sqrt{t_A^2+t_B^2}.
$$
$X,Z$ 分别是两块内的实轴，$t_B$ 可固定或任意变化。固定场强先取热力学、格距，再送 $t_A\to\infty$。设 $2\le\dim A<N$，取 $Y$ 为 $A$ 中另一实轴。按原图真实场取 $A$ 的整张初始平方振幅 $a$，两块各自再读任意固定有限条额外普通桥，统称 $\Gamma$，端窗均可任取非负光滑紧支。保留初始振幅和已有桥的全部格点资料，以 $\mathbb Q_\Gamma$ 表联合未归一测度。$r$ 为 $A$ 的最终剩余表。

## 结论

给定上述资料，固定 $g,k$ 任意非负光滑紧支端窗，在 $A$ 描述中开一条新桥。对一致曲线及总时长的任意有界连续读数 $F$ 有
$$
 \boxed{\quad
  \int\left|\int F(T_R,X_R)\,d\mu^{A,r,t_A}_{g k}
                         -\mathcal B_{g k}(F)\right|
                                   d\mathbb Q_\Gamma\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
这里仍用整图的时间单位。$g,k$ 均无需受 $f$ 控制。对一维块，$f$ 非负、$k\le C f$ 时也有同一结论，见末节。

## 在给定振幅后取得一条受势桥的总质量

选固定光滑紧支 $w\ge0$ 使
$$
                 h=f+\alpha wp\ge k,\qquad
                     h>0\text{ 在 }\operatorname{supp} k\text{ 上}.
$$
令 $c=G(g,f)=\langle g,G_w h\rangle$，$G_w$ 为[参考势核](../polar/jordan.md#两臂的联合公式)。可设 $g\not\equiv0$，故 $c>0$。下面先证
$$
       \int\left|\int e^{-L(w)}d\mu^{A,r,t_A}_{g h}-c\right|
                                      d\mathbb Q_\Gamma\to0 .       \tag{2}
$$
这份结论可保留任意额外整桥，包括新增的任意固定条 $A$ 图桥。

在给定资料的 $A$ 图上，只给 $Y$ 轴按 $w$ 删圈。以 $\mathcal E^r_w$ 表删后物理期望连同删量平均。令
$$
                H_Y=t_A^{-1}D_{XY}(w)-\alpha Y_{wp}.
$$
有
$$
                 \int\mathcal E^r_w H_Y^2\,d\mathbb Q_\Gamma\to0 .
                                                                    \tag{3}
$$
为证，先在 $A$ 图给定 $r$ 上展开[预测平方 (2)](signed.md#只用一份软势的预测平方)。展开本身只用两轴。两枚 $X$ 相连的正余项具体是一枚有两标记的闭圈，带 $t_A^{-2}$，暂不在 $A$ 内另取颜色。其余各项都是单桥未归一积分，分别有势 $w$ 或无势，最多另有一枚 $L(w)$。给 $\mathbb Q_\Gamma$ 积分，按[不读振幅的卷积](../longitudinal/sample.md#不读振幅时恢复整图)，每条完整桥和指定圈都可以把两块余图合并到原整图。这个步骤允许 $f$ 变号，因为只卷积实纵场配分。端点符号仅在指定的端窗上拆分。闭圈项先放开时间衰减，在整图染成垂直于总纵场的两轴，连同 $\Gamma$ 由[指定圈绝对矩](../longitudinal/signed.md#指定圈与主路的绝对矩)上控，费用 $O_\Gamma(t_A^{-2})$。特别 $\dim A=2$ 时未借第三个块内颜色。

对单桥各项按[正势纵场](../longitudinal/positive.md#结论)在已有 $\Gamma$ 以后取限。每项都是 $\|\mathbb Q_\Gamma\|$ 乘参考值加趋零误差，因不读振幅后的额外桥边缘正是 $\Pi_{\Gamma,t}$。合计的参考值为
$$
       \langle h,G_w h\rangle-G(f,f)-2\alpha G(wp,f)
                           +\alpha\int w p^2=0,
$$
其中 $G_w h=p$。这就证明了 (3)。

在每个 $r$ 上，$\mathcal E^r_w[Y_g H_Y]$ 恰为
$$
                 \|\mu^{A,r,t_A}_{gf}\|
                     -\int e^{-L(w)}\,d\mu^{A,r,t_A}_{g h}.
$$
第一项若 $f$ 有号，这里及下文取有号端的**总积分**，不用全变差。确实 $Y$ 段受势，$X$ 段接纵源，沿时间用
$\int w(I_s)e^{-U_s(w)}ds=1-e^{-L(w)}$ 即得。由于 $\mathcal E^r_w Y_g^2$ 由该图无势 $g,g$ 桥质量上控，其 $\mathbb Q_\Gamma$ 平均有界，故由 Cauchy 和 (3) 两项之差在绝对值积分下趋零。第一项本身是 $\langle X_g\rangle_{A,r,t_A}/t_A$。按[受场末端的投影 (2)](../longitudinal/sample.md#不读振幅时恢复整图)，此项在同一绝对值积分下趋于 $c$。原证明只用整图磁高斯及垂直于两场轴的第三色，允许 $f$ 有号，误差由 $O_\Gamma(t_A^{-1})$ 控制。因此得到 (2)。

## 抽取完整曲线

先对新桥用 $g,h$ 两端和权 $c^{-1}e^{-L(w)}$。在给定的 $A$ 图中再依次读 $j$ 条这样的桥，记所得含 $\Gamma,a$ 的联合测度为 $Q_j$。它对这 $j$ 个编号可交换。因已有任意固定表时均有 (2)，对固定 $j$ 投掉任何一个新编号与 $Q_{j-1}$ 的误差在总变差下趋零。此前的各份权至多为固定倍数，允许在所引估计中保留。

不读初始振幅时，所有实际路径按卷积恢复整图的联合法。因此对每条新桥上的有界连续路径函数 $D_i$，参考均值是
$$
                  b=c^{-1}\mathcal B_{gh}(e^{-L(w)} D).
$$
这里每个编号用同一个函数 $D$。由[整条桥 (1)](identify.md#结论)，指定两枚不同编号的 $D_i,D_l$ 乘积读数趋于 $b^2$ 乘极限总质量。定标占时 $L(w)$ 可用连续曲线计算，插值代价由时长紧性及势的连续性消去。故
$$
        \limsup_{t_A\to\infty}\limsup_R
                 \int\left|j^{-1}\sum_iD_i-b\right|^2dQ_j
                         \le C_{\Gamma,D}/j .
$$
常数与 $j$ 无关，因为先固定 $j$ 取极限后总质量不随 $j$ 改变。乘任意模不超过一的 $a,\Gamma$ 读数，再用可交换性及 (2) 投回一条，最后送 $j\to\infty$，得单桥在 $\mathbb Q_\Gamma$ 下的绝对误差版本。

在此式取
$$
            D=(k/h)(X_R(T_R))\,F(T_R,X_R)\,
                              \min(e^{L(w)},M).
$$
终窗比在 $h=0$ 处置零，连续有界。先固定 $M$，再送 $M\to\infty$，去截断在单条未衰减的 $g,k$ 桥上只付 $L(w)>\log M$ 的质量。按原图的一阶时间界及 $\Gamma$ 即趋零。乘回 $c$ 得 (1)。

## 一维块受控末端

若 $A$ 只有一维，先限于 $f\ge0,\ 0\le k\le C f$。直接用[原振幅抽样 (2)](../longitudinal/sample.md#不读振幅时恢复整图)取 $h=f,w=0$，再用上节的完整曲线抽取。终窗比在 $f=0$ 时置零，虽未必处处连续，但参考末端在该零集无质量。也可先在 $f\ge\epsilon$ 取平滑截断再撤销，以 $C f$ 覆盖余量。这给出一维条件 Ising 图上的 (1)。普通路的两端要彼此连接，并未把有场 Ising 的非截断磁二点等同于此质量。
