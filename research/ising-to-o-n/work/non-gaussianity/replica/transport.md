# 分离壳间的净荷与条件平面相关

**研究推导，待复核。** 三维最近邻零场铁磁球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的平移不变选态，先送热力学极限。不假设 W。采用[任意内尺度的普通窗](collar.md)的 $a_d=X_d/d^3,\ B_d=\max_{l\le d}(l/d)^\rho b_l$，固定 $3/2<\rho<3$，写 $m(d)=d^3 B_d$。以下半径本身无需为纪录。

## 净荷估计

固定 $0<\epsilon<1$，$0<c<C$。给定整数 $l_1<\cdots<l_n$，$r_i=2^{l_i}$，$c r_i\le |x_i-b|_\infty\le C r_i$。各半径充分大，相邻 $l_i$ 之差至少 $h_0$，$h_0$ 只依赖固定参数。给每个 $x_i$ 一至两枚同号腿，净荷 $q_i\in\{\pm1,\pm2\}$，总和零。置
$$
        \mathcal T(q)=\sum_{i<n}(l_{i+1}-l_i)
                                  \left|\sum_{j\le i} q_j\right| .
$$
用 $C(P)$ 表[平面标签矩](../../large-charge/labelexchange.md)，一枚正腿为 $z_x=s_x^1+\mathrm i s_x^2$，负腿为其共轭。则
$$
   \boxed{\quad
       C\big(\textstyle\sum_i q_i x_i\big)
           \le C_\epsilon^n
                  2^{-(1-\epsilon)\mathcal T(q)/2}
                  \prod_{|q_i|=1}\sqrt{a_{r_i}}
                  \prod_{|q_i|=2}B_{r_i} .
          \quad}                                                     \tag{1}
$$
特别地，各个间隙按它上面的**净荷**分别收费。证明在[分离多点的指数常数](../slow/tower.md)中改用体积辅助窗，并对每次跨中心交换保留一个指数权。

在第 $i$ 组记 $X_i=\delta_{x_i}/\sqrt{a_{r_i}}$，$\beta_i=B_{r_i}/a_{r_i}$。在 $Q_{\kappa r_i}(x_i)$ 内选一枚非负体积窗 $F_i$，先取 $\kappa$ 是充分小的固定数，再把 $V(X_i,F_i)$ 定为一。由[小窗偶极](collar.md#用小体积窗替换点偶极)，这只付固定常数。任取 $I\subset[1,n]$，各组在 $I$ 中时选一对 $+p_i,-m_i$，为 $X_i,F_i$ 的任一次序，记背景 $Q_I=\sum_{i\in I}(p_i-m_i)$，
$$
       G^I_{ij}=\frac{C(Q_I+A_i-B_j)}{C(Q_I)} .
$$
$i\notin I$ 时 $A_i$ 可取任一标签，$i\in I$ 时只需 $A_i=p_i=X_i$。对 $B_j$ 类似，$j\in I$ 时只需 $B_j=m_j=X_j$。重复指定真点的腿权 $\omega_i=\beta_i$，其余为一。断言
$$
     G^I_{ii}\ge 1/2\quad(i\notin I,\ A_i=X_i,\ B_i=F_i
                                     \text{ 或反向}),\qquad
     \sqrt{G^I_{ij}}\le\sqrt{\omega_i\omega_j}\,W^I_{ij}\quad(i\ne j).
                                                                    \tag{2}
$$
这里令 $D_{ii}=0,\ D_{ij}=C_1 2^{-|l_i-l_j|/4}$，$W^I_{ij}$ 是从 $i$ 到 $j$、中间点在 $I$ 中的步列权之和，每步乘 $D$，每个中间点另乘二。置 $\alpha=(1-\epsilon)/4$。取 $h_0$ 足够大，则
$$
      \sup_i\sum_{j\ne i}2^{\alpha|l_i-l_j|}D_{ij}<1/64,\qquad
      \sup_i\sum_{j\ne i}2^{\alpha|l_i-l_j|}W^I_{ij}<1/16 .          \tag{3}
$$
第二式由三角不等式和几何级数。

核对 (2)。异组时先只留 $I\cap\{i,j\}$。每组出现一枚普通腿或真点双荷加反号体积窗。关于本组附近六面的反射范数分别至多为常数或 $C\beta_i$，用[本地普通窗的反射 (6)](collar.md#一枚双荷与本地普通窗的反射)。面距取充分小的固定倍数 $r_i$，再令 $\kappa$ 更小，保证适用该式。两侧各为净一荷，按[远处预测 (2)](../../continuity/prediction.md#结论)再付 $C 2^{-|l_i-l_j|/2}$。分母至多两组时用普通四标签式和跨组二点已有固定正底。其余同[各中心的辅助偶极 (2)](../slow/tower.md#各中心的辅助偶极)，从 $I$ 中去掉 $t\ne i,j$ 后，平方根增量按 $G_{it}G_{tj}/G_{tt}$ 的平方根上界，所用腿是第 $t$ 组被去掉的那一对，较短背景下它们的权为一。$W$ 中经过 $t$ 一次的步列支付该项。未固定组的分母从空背景的一出发，平方根的总误差至多 $\sqrt2\sum_t W^I_{it}W^I_{ti}$。这同时证明了所用分母为正。

把当前标签表记作 $P$，各组计入其所有辅助腿后的净荷为 $q(P)$，$D(P)$ 为仍有两根同号真腿的各组 $\beta_i$ 之积。要控制
$$
           2^{\alpha\mathcal T(q(P))}\sqrt{C(P)/D(P)} .
$$
按[换出双荷](../slow/tower.md#换出双荷)，每次共轭使选中的双荷 $i$ 为正，令第二表在 $i$ 处取 $X_i-F_i$，在所有负双荷 $j$ 处取 $F_j-X_j$。冻结共同真点各一枚，若辅助腿已在两表中也冻结。用[常数一的根式交换](../reconnect/exchange.md#结论)从另一枚 $+X_i$ 开始。令 $P'$ 是交换后的第一表。每次将一单位净荷从 $i$ 移到 $j$，所以
$$
             \mathcal T(q(P))-\mathcal T(q(P'))\le |l_i-l_j| .
$$
对具体三类交换，除去原分母后，第二表的平方根系数和 $D(P')/D(P)$ 如下。

|与 $+X_i$ 交换的另一腿|第二表平方根系数上界|$D(P')/D(P)$|
|---|---|---|
|其它普通负腿|$\sqrt{\beta_i}\,W^I_{ij}$|$1/\beta_i$|
|负双荷的 $-X_j$|$\sqrt{\beta_i\beta_j}\,W^I_{ij}$|$1/(\beta_i\beta_j)$|
|从第二表换入 $+F_j$|$\sqrt{2\beta_i}\,W^{I\setminus\{j\}}_{ij}$|$1/\beta_i$|

最后一行先去掉 $F_j-X_j$，再用 (2) 的分母。由 (3) 每步的加权系数和有固定上界。所有双荷消去后只余普通腿，对真空作同样交换。跨组配对的平方根系数仍有 (3) 的上界，同组配对只付常数且不改变净荷。每个位置至多两枚真腿和一枚辅助腿，交换至多 $O(n)$ 步。这给出当前量的 $C_\epsilon^n$ 上界，平方及还原点单位即为 (1)。

## 给定一个平面的振幅

固定一个坐标平面，$a_x=|z_x|^2$。给定 $a$，平面角是条件 XY 图，记
$$
      K^a(x,y)=\mathbb E[z_x^2\bar z_y^2\mid a].
$$
取任意有限组互不重叠的二进指标区间 $[d_j,t_j]$。要求所有端点互隔至少 $h_0$，包括本区间的两端。记 $\mathcal A_l=\{x:c2^l\le |x-b|_\infty\le C2^l\}$，置
$$
       Q_j(a)=
       \frac{\sum_{x\in\mathcal A_{d_j},\,y\in\mathcal A_{t_j}}K^a(x,y)}
                       {m(2^{d_j})m(2^{t_j})}.
$$
各 $Q_j$ 非负且随 $a$ 逐坐标不减，任何子集 $J$ 都有
$$
       \boxed{\qquad
          \mathbb E\prod_{j\in J}Q_j(a)
                \le C_\epsilon^{|J|}
                       2^{-(1-\epsilon)\sum_{j\in J}(t_j-d_j)} .
              \qquad}                                               \tag{4}
$$
确实[条件角图的 Ginibre 比较](../../os/vector/cluster.md#振幅单调差与正链权)将条件角余弦期望的乘积上控为同一图上余弦乘积的期望。两项余弦的积为另两个余弦的非负组合，故可逐项迭代。给每对端点各指定一个位置，补入全部振幅因子，展开各段的两种朝向后，原图中每段的内外端各有一枚符号相反的双荷。无论朝向如何，该段内部的累计净荷绝对值均为二，段外为零。于是 (1) 正给出 (4)，位置求和与分母的体积因子相消。若将任意一枚 $Q_j$ 的求和限到一个子集，结论仍然成立。
