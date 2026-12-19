# 交替路的前缀与停止位置

在[二分匹配表示](../sector/matching.md)中，四阶亏损可以看成一条交替路的前缀流量的二次代价。下面用另一种数据描述该代价。一份样本在交替路已经停止时尝试接一条指定类型的边，另一份样本从路中抽取实际经过这种边之前的前缀。两者的似然比正好是删去前缀后的一个单源响应，另有显式的边和端点系数。

## 路与前缀

取有限平衡二分图 $H=L\sqcup R$，边权 $w_{pq}\ge0$，完美匹配配分函数 $Z>0$。取 $f$ 支撑于 $L$，$g$ 支撑于 $R$，先设严格正。简单路 $\gamma$ 从 $a\in L$ 出发，$w_\gamma$ 为边权乘积，$H_\gamma$ 表示删去路上全部顶点。下文奇偶一律按边数。定义
$$
u_\gamma=\sqrt{w_\gamma}\, Z(H_\gamma)/Z\quad(\gamma\text{ 奇}),\qquad
v_\gamma=\sqrt{w_\gamma}\sum_{y\in R\setminus\gamma}
g_y Z(H_\gamma\setminus y)/Z\quad(\gamma\text{ 偶}).
$$
包括只含根 $a$ 的偶路，$v_{(a)}=G_{ag}$。由[割线公式](secant.md)的 $A(0,0),B(0,0)$，
$$
\mu(\gamma)=f_a g_p u_\gamma^2\quad(\gamma:a\to p\text{ 奇}),\qquad
\sum_\gamma\mu(\gamma)=G_{fg}=:U,\qquad
\sum_{\gamma:a\to q\text{ 偶}}f_a f_q v_\gamma^2=J(ff;gg)=:J.
\tag{1}
$$
最后的求和遍历全部根和全部终点。记 $\Gamma$ 为按质量 $\mu$ 取的完整奇路，非概率归一化。写 $\gamma q\preceq\Gamma$ 表示 $\gamma$ 后接顶点 $q$ 所得路径是前缀。

**前缀公式。** 对任意奇路 $\gamma:a\to p$ 及未访问的邻点 $q\in L$，
$$
\boxed{\quad
\mu\{\gamma q\preceq\Gamma\}
=f_a\sqrt{w_{pq}}\,u_\gamma v_{\gamma q}.
\quad}                                                            \tag{2}
$$
当 $u_\gamma>0$，这个质量也等于
$$
f_a w_{pq}u_\gamma^2\,G^{H_\gamma}_{qg}.
\tag{3}
$$

**证明。** 在 $H_\gamma$ 上对 $q$ 展开完美匹配，并在 $H_\gamma$ 右边多一个点的情况下按右侧未匹配点是否为指定点展开。得到
$$
\begin{aligned}
\sqrt{w_{pq}}u_\gamma
&=\sum_{y}\sqrt{w_{qy}}\,u_{\gamma q y},\\
\sqrt{w_{xp}}v_\tau
&=g_p u_{\tau p}+\sum_{q}\sqrt{w_{pq}}\,v_{\tau p q},
\qquad \tau:a\to x\text{ 偶}.
\end{aligned}                                                       \tag{4}
$$
第一式 $\gamma$ 奇，第二式用右侧多一点的 $H_\tau$，$p$ 为尚未访问的邻点。求和只允许再延长成简单路。这也解释了为何 (2) 不需要在剩余配分为零时做除法。

把第一式乘 $f_a v_{\gamma q}$，第二式乘 $f_a u_{\tau p}$。相邻路径之间的公共项即为从短前缀流向长前缀的质量。在偶路上全部转出，在奇路 $\tau p$ 上先留下 $f_a g_p u_{\tau p}^2=\mu(\tau p)$ 再转出。根流量直接由首步求和得到 $f_a\sum_p\sqrt{w_{ap}}u_{(a,p)}v_{(a)}=f_a v_{(a)}$，因为首步的完美匹配递推给 $\sum_p\sqrt{w_{ap}}u_{(a,p)}=1$。树深有限，由末端向前求和即得 (2)。(3) 直接展开 $v_{\gamma q}$。

## 停止时尝试与实际经过

选定一类由 $R$ 指向 $L$ 的边 $\mathcal E$，还允许根据整个已知前缀决定某条边是否被计入。取样数据为 $(\gamma,q)$，其中 $\gamma$ 是奇路，$(p,q)$ 是选中的正权边，$q$ 未被访问。定义两个有限测度
$$
\mathsf A(\gamma,q)=\mu\{\gamma q\preceq\Gamma\},\qquad
\mathsf S(\gamma,q)=\mu(\gamma)\frac{w_{pq}}{f_q g_p}.
$$
令 $A,S$ 为它们的总质量。$A$ 是完整奇路经过所选边的次数积分。$\mathsf S$ 在完整奇路停止后按已知的系数对可尝试边加权。令 $J_\mathcal E$ 为 (1) 中长度至少二且末步被选中的偶路部分。则
$$
\boxed{
J_\mathcal E
=\sum_{\mathsf S>0}\frac{\mathsf A^2}{\mathsf S}
+\sum_{\mathsf S=0} f_a f_q v_{\gamma q}^2 .
}
\tag{5}
$$
特别当 $A>0$ 时，
$$
J\ge\frac{A^2}{S}
\left[1+\chi^2(\mathsf A/A\Vert\mathsf S/S)\right],\qquad
\chi^2(P\Vert Q)=\sum_{Q>0}\frac{(P-Q)^2}{Q}.
\tag{6}
$$
因为 (2) 给出 $\mathsf A\ll\mathsf S$，且在 $\mathsf S>0$ 处它们的密度比为 $f_q G^{H_\gamma}_{qg}$。将 (2) 平方即可证明 (5)。若某些测试权为零，可只选 $f_q g_p>0$ 的边，保留相应的下界。

对任意所选前缀的事件 $D$，(6) 蕴含
$$
J\ge\frac{A^2}S\frac{(\mathsf A(D)/A)^2}{\mathsf S(D)/S}.
$$
也可用任意同样数据的统计量 $b$，
$$
\left(\int\sum_{\gamma q\preceq\Gamma} b(\gamma,q)\,d\mu(\Gamma)\right)^2
\le J\int\sum_q \frac{w_{pq}}{f_qg_p} b(\gamma,q)^2\,d\mu(\gamma).
\tag{7}
$$
两式均只需 Cauchy–Schwarz。这里关于以后怎样走的事件不能直接作为 $D$ 或 $b$，要先给出只由已知前缀决定的量。

## 一组明确的尺度

在三维临界自由 XY 的立方体观测窗 $D_R$ 内，对 Bessel 截断图每个克隆取 $f=g=(n X_R)^{-1/2}$，窗外为零。这里 $n=R^3$，$X_R$ 是点积二点函数的半径 $R$ 立方体和。$\mathcal E$ 取窗内全部首克隆之间的默认边和跨邻点边，均按 $R\to L$ 的方向标记。为避免与半径混淆，右侧 $R$ 在此只表示匹配图的负点。每个末点只有有界条候选且边权有界，故
$$
S\le C n X_R U .
$$
另一方面，对充分大的半径、自由体积、克隆截断，有
$$
U\asymp1,\qquad A\gtrsim X_R .                                        \tag{8}
$$
取极限的次序是先固定观测窗，取足够大的自由盒，再取足够大的克隆截断。以下说明带方向的下界。

取 $D_R$ 中央半盒的点 $x$，标记第一默认边在完整路上出现的事件 $A_x$，先不限制方向。[无方向单访及克隆比较](../sector/matching.md#从克隆回到原格点)给
$$
\mu(A_x)\gtrsim X_R/n.
$$
这里用 $\sum_{a\in D_R}G(a,x)\asymp X_R$，来自[粗倍增](../infrared/scale.md)；同样 $U\asymp1$。若路从负点走到正点，已经记入 $A$。若从正点走到负点，且路没有当场结束，则下一步必是一条跨到某邻点 $y$ 的边。这一步的初点是 $x$ 的第一负克隆，$y$ 也在窗内。

需保证其终点以固定概率为 $y$ 的第一正克隆。称一个编号在 $y$ 处活跃，若两份匹配中至少一份没有使用该编号的默认边。条件于 $A_x$ 后，全部邻点的活跃编号数之和有统一的期望上界。确实，单访切换删去 $x$ 的标记边并换色后得到两份独立的两洞匹配，每份的一个洞为 $x$ 处指定首克隆。每个邻点的活跃编号数至多是两份总跨边次数加洞数，切换不改变这个上界。将首克隆洞放宽至任意编号只使期望的分子增大，而总权比由[克隆比较式 (9)](../sector/matching.md#从克隆回到原格点)控制。对全部编号求和的源流，任意给定邻边次数的期望均有统一上界，同页的边微分证明适用。有限窗上的这些有穷多个读数可在取足够大截断后同时满足两倍以内的界。

故存在固定 $D$，使活跃编号总数超过 $D$ 的坏事件在 $A_x$ 内至多占四分之一。保留正到负后继续走向某 $y$ 且活跃数不超过 $D$ 的情形。对 $y$ 的两份匹配同时重排编号，正负克隆一起换，路、端点的物理位置及上述事件保持。给定忽略编号的轨道，将活跃编号的位置视为有标签，权重正比于
$$
\prod_{a} c_{k_a}^{d_a},\qquad c_k=4/j_{0,k}^2,\qquad d_a\in\{1,2\}
$$
在互异编号上的乘积，其中 $d_a$ 是该位置未用默认边的匹配份数。理由是先除以每个编号在两份中均用默认边的基准权。跨边权和外腿权都不依赖编号。对不同重排若有稳定子，其重数也相同。因 $\sum c_k=1$，有标签的总权至多一。令上述终点的编号为一，余下依次为二至活跃编号数，给出至少 $\prod_{k=1}^D c_k^2>0$ 的权。故这些情形有统一正比例计入 $A$。

对 $x$ 求和，正到负且立刻结束的损失最多 $U$。每次计入的步由出发物理点 $x$ 唯一确定其本次标记来源。因 $X_R\to\infty$，得到 (8)。

从而在这些有限近似中
$$
\boxed{
J\gtrsim \frac{X_R}{n}
\big[1+\chi^2(\mathsf A/A\Vert\mathsf S/S)\big].}
$$
特别地，若有仅依赖已观察前缀和尝试边的事件，在实际经过样本下概率有正下界，而在停止尝试样本下为 $O(X_R/n)$，便能给出宏观四阶正缺口。并未证明这种区分强度。只有 (8) 时下界仍为 $X_R/n$ 量级。
