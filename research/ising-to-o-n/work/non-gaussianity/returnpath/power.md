# 整迹和首达前缀的两处首交给出二荷时间上指数严格大于一

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维零场最近邻铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md)
$$
 \beta_*=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}
            \sum_j\langle s_0\cdot s_j\rangle_{L,\beta}=\infty\}
$$
及[周期极限态](../../continuity/sphere.md)。写 $z=s^1+\mathrm i s^2$，
$$
  b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle,\quad
  p=\limsup_{R\to\infty}\log_R(R^3 b_R),\quad
  G(i,j)=\langle z_i\bar z_j\rangle,\quad
  X_R=\sum_{i\in Q_R}G(0,i),\qquad A=(X_R/R^3)^{1/2}.
$$
则存在绝对常数 $e>0$ 使
$$
                           \boxed{\quad p\ge 1+e .\quad}             \tag{1}
$$
这是上指数的增益。由 $p\le\limsup\log_R X_R$ 也涵盖[普通盒和的增益](growth.md)，但不提供 $p>3/2$，未证明四点严格亏损。这里不用 W，不辨认自发磁化阈值。

## 同一次抽样，两处首交

反设 $p<1+e$，$e>0$ 充分小，以下各步先固定有限个常数，最后一起取 $e$。取[无穷多个宽二荷纪录](../twoplane/current.md#结论)的 $R$，例如取 $R^{5/2}b_R$ 在二进序列上的向前纪录。用[整迹首交](../continuation/weight/arrival.md#抽样及结论)的几何。$w,f$ 分居 $-Re_1,+Re_1$ 的小盒，各为均匀体积概率除以 $A$，$\mathcal C$ 限整路留在 $Q_{C R}$，$\mathcal D$ 为其内 $|y_1|\le R/4$ 的目标带。$C$ 固定充分大。在充分大偶周期图计算，每个 $R$ 先送热力学极限。距离为最大模。按原图取第一平面平方振幅表 $a$，在同一张角图上按[普通桥及实际时间](../traceaxis/active.md#普通链的绝对时间)独立读

* $P$ 从 $w$ 到 $f$，留盒，首次达到高度 $y_1$ 时到达 $y$，质量记为 $B_y$。
* $Q$ 从 $w$ 到 $y$，留盒，末步首次达到高度 $y_1$，质量记为 $c_y$。

这里 $B_y,c_y$ 都依赖 $a$，乘积未归一测度为 $\Xi_y^a$。顺着 $Q$ 从起点读，记
$$
 \begin{aligned}
 k&=\text{首次碰到 }P\text{ 整条迹的位置},\\
 j&=\text{首次碰到 }P\text{ 从起点到首达 }y\text{ 为止的迹的位置}.
 \end{aligned}
$$
这两次都存在，$j$ 不早于 $k$。尤其 $P$ 首达以后的返回可以使 $k$ 在 $P$ 的后段。保留两个位置使近处拼合不需要预先排除这种返回。

设 $g_a$ 是带实际半径的条件角二点，$t_i=g_a(i,f)/a_i$，所用位置为目标带及其厚度 $R/8$ 的邻域。由[首达分割与删有向边](../continuation/shift/angle.md#一张角图上从首达到平方)，
$$
      B_y\lesssim c_y t_y,\qquad
      \mathbb E_a\sum_{y\in\mathcal D} B_y\gtrsim R,\qquad
      \mathbb E_a\sum_i t_i\lesssim R^3 A .                           \tag{2}
$$
第二式因宽纪录、[普通增长](../twoplane/regular.md#结论)和两窗给定的留盒质量正底，可见[最高层拼合之后的估计](../continuation/shift/angle.md#撤去路径只留下角核)。这里只用一次矩。此后只要 $B_y>0$ 就有 $c_y>0$，定义 $r_y(E)=\Xi_y^a(E)/(B_y c_y)$，其余置零。

## 只在前缀首交很近时使用最高层

取
$$
                 \alpha=10^{-6},\qquad K=R^\alpha,\qquad
                 E_0=\{|j-y|_\infty<K\} .
$$
对 $e\le10^{-5}$ 由[同终点三荷 (1)](window.md#同终点两桥的首交三荷与普通盒和的上界)有 $x=\limsup\log_R X_R\le2-1/500$。用[终窗平方和 (3)](../continuation/predict/growth.md#单个终窗的平方和)的一、四阶矩插值，沿用加厚后的目标带，得
$$
         \mathbb E_a\sum_i t_i^2
          \lesssim R^3 (A^2 R^{-2+e})^{1/3}
          \lesssim R^{2-1/4000}.                                    \tag{3}
$$
第二步只需 $X_R\lesssim R^{2-1/1000}$。令 $U_a$ 为 $\mu^a_{ww}$ 留盒路上的最大单层实际时间的未归一积分。由[两块卷积](../traceaxis/color.md#一份公共的底层测度)及[任意一层的局部时间 (1)](../replica/recordtime.md#任意一层的局部时间)，有 $\mathbb E_a U_a\lesssim R^{2e}$。例外可用单层点数及窗总权的多项式上界支付。

固定 $a,y$。在 $j$ 处取 $P$ 首次达到 $j$ 的前缀及 $Q$ 首次碰到上述首达前缀的前缀，各自包括入步但都不付 $j$ 的停留。两前缀此前的停留支撑互离且都没有 $j$。$P$ 的该前缀必在它首达 $y$ 的时刻以前或恰在该时刻结束，故两边的最高层都不超过 $y_1$。放开以后的限制，$P$ 的继续质量至多 $a_j t_j$，$Q$ 的继续质量至多 $C a_j$，后式用[删有向边 (3)](../continuation/shift/angle.md#一张角图上从首达到平方)和 $g_a\le1$。

按[两前缀在最高层以下拼合](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)，用条件角图的异点配分比改为共同扣量，在 $j$ 补一次有时间标记的停留，其积分至少是 $c a_j^2$，反向其中一臂。拼合路的最高层为 $H$，以 $T_i$ 表该路在 $i$ 的时间。于是
$$
 \begin{aligned}
       c_y B_y r_y(E_0)&\lesssim T_y^* D_y,\qquad
            T_y^*=\max_{|i-y|_\infty<K} t_i,\\
       D_y&=\int_{\mathcal C,\,H\le y_1}
                      \sum_{|i-y|_\infty<K}T_i\,d\mu^a_{ww},\qquad
             \sum_y D_y\lesssim K^4 U_a .
 \end{aligned}                                                       \tag{4}
$$
最后因为每枚标记能配的 $y$ 至多 $O(K^3)$ 个，且标记高度在 $H-K$ 以上。由 $B_y\lesssim c_y t_y$，有 $(B_y r_y(E_0))^2\lesssim t_y T_y^* D_y$。又 $\sum_y t_y T_y^*\lesssim K^3\sum_i t_i^2$。故 Cauchy 给
$$
          \mathbb E_a\sum_y B_y r_y(E_0)
                        \lesssim (K^7 R^{2e+2-1/4000})^{1/2}=o(R).
                                                                    \tag{5}
$$
此处最高层用的是 $j$，整个穿越桥的首交 $k$ 没有理由满足相同的最高层限制。

## 整迹首交的基本费用

下面处理 $E=E_0^c$，证明存在 $\kappa>0$ 使
$$
                \mathbb E_a\sum_y \Xi_y^a(E)
                         \lesssim R^{-1-\kappa}/A .                  \tag{6}
$$
结合 (2)，
$$
      \mathbb E_a\sum_y B_y r_y(E)
         \lesssim \Big(\mathbb E_a\sum_y\Xi_y^a(E)\Big)^{1/2}
                      \Big(\mathbb E_a\sum_y t_y\Big)^{1/2}
                    =o(R),
$$
这就和 (5)、(2) 矛盾。

顺 $Q$ 取进入 $k$ 以前的部分，删入步并保留此前的停留，得到一条从 $w$ 到 $k$ 邻点的臂。若 $Q$ 从 $k$ 起步则付 $w_k$。它与完整的 $P$ 没有共同停留点，故由[异点配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)，可把两份独立密度放大到共同扣量密度。设 $b=a-T(P)$，定义
$$
             F_{a,P}(k)=w_k+\frac{\beta_*}2\sum_{k'\sim k}g_b(w,k').
$$
以下一旦放开 $Q$ 的前缀限制，就可以用 $F_{a,P}(k)$ 积掉前缀。若还在同表读其它臂，先读完 $P$ 及该前缀，其余臂中的角核均可由 $g_b$ 上控。只要给出留盒 $P$，不再指定 $y$ 的选择，基本费用为
$$
     \boxed{\quad
     \mathbb E_a\int_{\mathcal C}d\mu^a_{wf}(P)
                     \sum_{k\in\operatorname{Tr}P} F_{a,P}(k)
                                \lesssim R^{-1+2e}/A .
            \quad}                                                 \tag{7}
$$
事实上按两块卷积，这是物理共表的桥。删除 $P$ 首次入 $k$ 的一步。对两枚靠 $k$ 的邻点腿及真点的一枚腿取同号，移腿一格后按[窗三荷 (4)](window.md#窗的三荷估计)第二行，每个 $k$ 付 $C R^{-4+2e}/A$。若 $P$ 或 $Q$ 没有入步，用 $w_k\lesssim R^{-3}/A$ 及剩余双荷费用 $C R^{-2+e}$。两者都没有则用 $w_k^2 G(k,f)\lesssim R^{-6}/A$。总共 $O(R^3)$ 种 $k$。这也允许所选 $k$ 是 $P$ 的终点。

## 整迹首交近、前缀首交远

以下各振幅或路径例外均可先按 $M_0=50$ 的任意负幂要求取界。例外上 (6) 左侧的和仍只付多项式。具体而言，给定 $a$，每条桥的质量不超过两端总权之积，所有窗总权 $O(1/A)=O(R)$，$y$ 至多 $O(R^3)$ 种。因此只涉及 $(a,P)$ 的例外，可以先把 $Q$ 的质量按此平凡上界积掉。这个次序也用于后面的行估计。

用[近端点长游程 (1)](loop.md#结论)取 $\delta=\alpha/2$，得节省 $\sigma_0>0$。选
$$
               0<\gamma<\min(\alpha/4,\sigma_0/12).
$$
若 $|k-y|_\infty<R^\gamma$ 且 $E$ 成立，$Q$ 从 $k$ 到 $y$ 的后段必经过 $j$，故至少到达距 $k$ 为 $R^{\alpha/2}$ 处。此时在 $Q$ 入 $k$ 后即放开后段，只留这个远游约束。当前角表逐项不超过 $a$，后段质量至多 $R^{-\sigma_0}$。放开首达的标签条件后，固定 $k$，允许的 $y$ 至多 $C R^{3\gamma}$ 种。故由 (7)，这部分的费用至多
$$
                 C R^{3\gamma-\sigma_0} R^{-1+2e}/A
$$
以及已估例外。此处从未在 $P$ 的后段删去远游。

## 远整迹首交，顺序选出游程

剩下 $|k-y|_\infty\ge R^\gamma$。下面详细说明参数的选择及每份测度上所用的信息。

取 $r_1=\gamma/2$。对[真桥后的角核行 (1)](row.md#一次扣量就够)取 $\delta=r_1/2$，得到 $\sigma_1>0$。取 $0<\eta_1<\sigma_1/12$。可同时要求在大盒内
$$
               g_a(i,i')\le R^{-\tau_1}
                   \quad\text{当 } |i-i'|_\infty\ge R^{\eta_1},
                                                                    \tag{8}
$$
其中 $\tau_1>0$ 只依赖 $\eta_1,M_0$。的确如[两端点角核 (5)](window.md#留下第一条整路)，用 $n^2$ 阶矩和 $G(i,i')\lesssim|i-i'|^{-1}$，先取 $n$ 使 $n\eta_1>2(M_0+10)$ 再取 $\tau_1=\eta_1/(2n)$。记
$$
       \lambda_1=\min(\sigma_1,\tau_1)/2,\qquad
         0<r_2<\min(r_1/2,\lambda_1/16).
$$
重复给 $r_2$ 选取 $\sigma_2,\eta_2,\tau_2,\lambda_2$，下标二的 (8) 亦同时使用。取固定整数 $m$ 使 $(m-1)\lambda_2\ge 8$。在[真桥后的矩形 (2)](row.md#一次扣量就够)取 $\epsilon<\min(\tau_1,\tau_2)/8$，给出 $b=a-T(P)$ 上的矩形界。最后取
$$
            0<\chi<\min(r_2/4,\epsilon/100).
$$
在[二荷慢增长排除短步链](transit.md#只用二荷增长的短步链界)中用 $\delta=r_2/2$。除去任意负幂例外，任意按次序列出的公共点，首末距离和最大步长 $l$ 满足
$$
                 \text{首末距离}\le 2R^{r_2/2}+2R^\chi l .          \tag{9}
$$
该例外用原始两条独立角桥的**联合质量**估计。两条角桥的行、矩形例外只检验 $P$ 和 $a$。在除去全部这些例外以后才作选段和移表。

从 $k$ 开始，顺 $Q$ 列出碰到 $\operatorname{Tr}P$ 的每一次访问直到终点 $y$，重复访问也列出。每两个相邻访问之间称为游程，开段完全不碰 $P$，游程的指标为首末最大模距离。置 $z_0=k$。在 $z_{i-1}$ 以后若有指标至少 $R^{r_2}$ 的游程，则取**余下部分中指标最大**的一段，平局取最早者，记首末点为 $x_i,z_i$，指标 $l_i$。继续到无可取者或取足 $m$ 段。设共取 $n$ 段。由 (9)，
$$
 \begin{aligned}
       &n\ge1,\qquad l_1\ge R^{r_1},\\
       &|x_i-z_{i-1}|_\infty\le C R^\chi l_i,\\
       &|y-z_n|_\infty\le C R^{\chi+r_2}
                                           &&\text{若 } n<m .
 \end{aligned}                                                      \tag{10}
$$
的确从 $z_{i-1}$ 到 $x_i$ 之间的所有连续接触位移都不超过 $l_i$，不论中间的路去了多远。这是每步取**剩余**最大值的用途。

删入 $k$ 的一步及每条所选游程的首步和末步。保留 $Q$ 前缀和所选的 $n$ 条开段，对 $z_{i-1}\to x_i$ 的连接段及末尾 $z_n\to y$ 先在原角桥的表上作上界。严格地说，读完保留各段以后，在它们留下的角表上逐段积分其余部分。其余部分彼此按同一次扣量读，当前角表均不超过 $a$，故合计至多付
$$
                        \prod_{i=1}^n g_a(z_{i-1},x_i) .             \tag{11}
$$
末尾一段只付一。即使两条游程紧接，中间的一次停留也恰属于同点连接段。由编号步表和各段可接回原路，删步只损固定常数。

保留各段的停留支撑之并与 $P$ 不交，因而与完整 $P$ 改用共同扣量密度，前缀按 (7) 中的方法积分，各开段只需付
$$
              \sum_{\tilde x_i\sim x_i,\,\tilde z_i\sim z_i}
                                g_b(\tilde x_i,\tilde z_i) .         \tag{12}
$$
这里只有同一张 $b$。在求和中仍要求 $x_i,z_i\in\operatorname{Tr}P$，放开其它限制以前只需保留 (10) 及指标下限。给定 $P$ 后所求的是两格点位置，不数它们在 $P$ 上的访问次数。

## 每个所选游程的两种节省

固定上一个点 $z_{i-1}$ 和一档 $l_i\asymp l$。令 $a'=1$ 当 $i=1$，否则 $a'=2$。把 (11) 对应因子与 (12) 相乘，对 $x_i,z_i$ 求和。

* 若 $|x_i-z_{i-1}|_\infty<R^{\eta_{a'}}$，先数至多 $C R^{3\eta_{a'}}$ 个 $x_i$。给定它以后，$z_i$ 在距 $\tilde x_i$ 至少 $R^{r_{a'}/2}$ 的真迹上，故由 (1) 的行估计，即[余表远行和](row.md#一次扣量就够)，此部分至多 $C R^{3\eta_{a'}-\sigma_{a'}}$。
* 若 $|x_i-z_{i-1}|_\infty\ge R^{\eta_{a'}}$，连接段给出 (8) 的 $R^{-\tau_{a'}}$。按 (10)，两端都在 $z_{i-1}$ 周围半径 $C R^\chi l$，相距 $\asymp l$。用边长 $c l$ 的格胞覆盖，$c$ 固定充分小，各个有效胞对有固定比例的间距。至多 $C R^{6\chi}$ 个胞对，对每对由 (2) 的矩形估计，即[两胞的角核和](row.md#一次扣量就够)，费用不超过 $R^\epsilon$。此部分至多 $C R^{6\chi+\epsilon-\tau_{a'}}$。

两项合计至多 $C R^{-\lambda_{a'}}$。每档都成立，故这 $n$ 段可依次支付，只另损 $O((1+\log R)^m)$。若 $n<m$，按 (10) 末行仅需 $C R^{3(\chi+r_2)}$ 种 $y$。若 $n=m$，即使给 $y$ 任意 $O(R^3)$ 种选择，最后 $m-1$ 条的节省也超过它。因此在 (7) 外还可付
$$
         C_m(1+\log R)^m R^{-\lambda_1}
                 \big(R^{3(\chi+r_2)}+R^{3-(m-1)\lambda_2}\big)
                   \lesssim R^{-\lambda_1/2}.                      \tag{13}
$$
所有例外都在选取 $m$ 段以前处理，故 $\sigma_2$ 不依赖 $m$，不存在用一个随 $m$ 变小的节省去选 $m$ 的问题。

上面依次选定的 $\sigma_i,\eta_i,\tau_i,\lambda_i,\chi,\epsilon$ 都是固定正常数，未依赖 $e$。取 $e$ 同时低于行、矩形、长游程、短步链所需各个正门槛及 $\min(\sigma_0,\lambda_1)/100$，并要求 $e\le10^{-5}$。由 (7)、(13) 及整迹首交近处的估计，得到 (6)。这完成 (1) 的推导。相对于[同一路上多处接触的必要条件](../continuation/link/arrival.md)，这里让不交的开段逐次付出幂次损失，避免按原始接触总数付价。
