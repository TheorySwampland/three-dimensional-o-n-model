# 单调删减历史上的后缀响应

取有限铁磁 XY 图，普通边与外场标签全部非负。写外场为 $u+v+w$，允许不同标签在同一点。用 $K$ 表示横向核，$m$ 为纵向均值。给定任意逐点不增的历史
$$
 \mathbf1=p^0\ge p^1\ge\dots\ge p^N\ge0 .
$$
在第 $n$ 步，普通边改为 $p_i^n p_j^n J_{ij}$，各标签场均乘 $p_i^n$。以 $K_n$ 记此时横向核，定义
$$
 U_n(i)=(K_n p^n v)_i,\qquad
 V_n=(p^n v)^{\mathsf T}K_n p^n(u+w),\qquad
 D=V_0-V_N\ge0.
$$
这里 $p^n$ 在矩阵式中作对角乘法。$V_n$ 把除 $v$ 以外的标签全放在另一端，因而随删减单调。$U_n(i)$ 未必单调。

## 整段历史的最大估计

任取一组点 $S$ 和在其上严格正的权 $d$，外部取零。允许它们依赖于已经得到的整段历史。令 $G$ 是原图无场点积核，写
$$
 m_* =\max_{i\in S} m_i(u+v+w),\quad
 B=\max_{i\in S}(G d)_i/2,\quad
 H=\max_{i\in S} U_0(i),\qquad W=\|d\|_1.
$$
则对任意 $t>0$ 有
$$
 \boxed{\quad
 \sum_{i\in S}d_i\max_{0\le n\le N}U_n(i)^2
 \le 2W(tB)^2+2(m_*+tB)\left(D/t+WH\right) .
 \quad}                                                              \tag{1}
$$
特别地，左侧没有当前点的削弱系数，右侧与删减步数无关。

**证明。** 先考虑更一般的查询序列。指定任意 $n_1\le\dots\le n_L$，第 $j$ 次查询在点 $i_j$，权 $w_j>0$，同点同刻均可重复，令 $d=\sum_jw_j\delta_{i_j}$。在每次查询处添一个独立角标签，强度为 $t w_j$。所有新标签从一开始就加到原图中，在其查询之前强度保持不变，查询后立即移除。设第 $j$ 次查询时尚存标记的权为 $d^{(j)}=\sum_{l\ge j}w_l\delta_{i_l}$，记
$$
 B_j=(K_{n_j}d^{(j)})_{i_j},\quad M_j=m_{i_j}^{(n_j)},\quad
 u_j=U_{n_j}(i_j).
$$
最后的 $m^{(n_j)}$ 取未添标记的删减图。用 $K_j^t,m_j^t$ 表示此时添标记后的核和该点磁化，$u_j^t=(K_j^t p^{n_j}v)_{i_j}$。由 [Rayleigh 比较](phase/rayleigh.md)，完整标签角的曲率矩阵沿历史按半正定序不增，已移除的标签补零行列。将 $u+w$ 的角速度定为零，$v$ 的角速度为一，所有新标签角速度为零。记移除第 $j$ 个标签时这个方向的曲率下降量为 $D_j$。曲率矩阵的差在该方向和第 $j$ 个标签方向间的交叉项是 $-tw_j u_j^t$，后者的对角项至多 $tw_j m_j^t$。故 $tw_j(u_j^t)^2\le m_j^t D_j$。

在历史初始时，添标签后的 $v$ 曲率至多为 $V_0+t d^\mathsf T U_0$，因为原标签之间的横向核随加场下降。历史末尾全部新标签都已移除，终值恰为 $V_N$。由此 $\sum_jD_j\le D+t d^\mathsf T U_0$。又由磁化对纵场的导数 $0\le C_L\le K$ 及横向核随加场下降，
$$
 m_j^t\le M_j+tB_j ,\qquad
 0\le u_j-u_j^t\le t(K_j^t d^{(j)})_{i_j}\le tB_j .
$$
第二式是将 Ward 表示
$u_j=M_j-(K_{n_j}p^{n_j}(u+w))_{i_j}$
与增场后同一表示相减，磁化及原 $u+w$ 项的变化都不提供正项。得到单边估计
$$
 \boxed{\qquad
 \sum_j w_j\frac{(u_j-tB_j)_+^2}{M_j+tB_j}
 \le D/t + \sum_j w_j U_0(i_j).
 \qquad}                                                             \tag{2}
$$
分母为零时分子也为零，按零计。取每个位置的最大时刻并按先后排序，令 $w_j=d_{i_j}$，由 $M_j\le m_*$、$B_j\le B$ 即得 (1)。这里仍可利用 (2) 只计未来查询的特性，且可直接使用当时的正场核。

例如 $H\le m_*$，$Wm_*>0$，$b=B D/(W m_*^2)\le1$。取 $t=m_* b^{1/3}/B$（$b=0$ 时取极限）给出
$$
 \frac{\sum_i d_i\max_n U_n(i)^2}{W m_*^2}
 \le 6\left(b^{2/3}+H/m_*\right).                                      \tag{3}
$$
控制量是访问集合的点积核势相对于总访问权的大小。只用全部历史的最大值代替 $H$，就失去此处的增益。

## 一条标记开路的总损失

现在从 $u$ 到 $v$ 按[横向开路展开](screen.md#任意源的不等式)抽一条路径，初始总质量 $F=u^\mathsf T K v>0$，归一到概率。$p^N$ 是包含最后一次标记的全部删减，可在中途取任意前段。则
$$
 \boxed{\qquad
 \mathbb E D\le\frac{V_0}{2F}.
 \qquad}                                                              \tag{4}
$$
并且对任意 $s>0$，
$$
 \Pr(D\ge s)\le\frac{V_0}{F}
        \exp\!\left(-\frac{(s-1)_+^2}{2V_0}\right).
$$
第二式仅在大偏差时有用。这里不用全局假设 $V_0$ 有界。

先从所有 $u+w$ 到 $v$ 的开路中按计数取一条。记完整的开路族中这类路径数为 $Z$。由[两标签角度乘积](phase/angle.md)，$Z$ 是独立 Bernoulli 和的极限，每个参数至多 $1/2$。有 $\mathbb E Z=V_0$ 和 $\operatorname{Var}Z\ge V_0/2$。按计数选路后，条件于所选路径及删减参数，余图仍是相应的删减 XY 开路律。此式由[标记开路](screen.md#任意源的不等式)保留其余路径数的生成变量直接得到，每点的配对分母比给出同一个标记积分。因此此时的 $\mathbb E V_N$ 为 $\mathbb E[Z(Z-1)]/V_0$，即
$$
 \mathbb E D=1-\operatorname{Var}Z/V_0\le1/2 .
$$
路径按标签可区分，选中 $u$ 到 $v$ 的概率为 $F/V_0$，条件于此即本页所用路径律。由 $D\ge0$ 得 (4)。尾界则对余图的 $e^{-t(Z-1)}$ 作条件 Jensen，再用全图 Bernoulli 和下尾。详言之，标记前归一的尺寸偏置给
$$
 \mathbb E_{\rm 标记}e^{tD}
 \le e^{t(V_0+1)}\frac{\mathbb E[Z e^{-t Z}]}{V_0}
 \le e^{t(V_0+1)}\mathbb E e^{-t Z}
 \le e^{t+t^2 V_0/2}\qquad(t\ge0).
$$
应用 Chernoff 并条件于 $u$ 端即可。

在[低损失贯穿历史](../large-charge/enhancement.md)的环带，$F\gtrsim\mathcal T_R$ 且 $V_0=F+w^\mathsf T K v\le F+C\mathcal T_R$，所以可在高概率事件上同时取 $D=O(1)$。用此估计仍需把同一个位置集合的势 $B$ 和总访问权联系起来。它没有证明该文要求的后缀响应与原图响应逐项可比。

## 一般角速度与不相邻的两端

允许每个场标签 $a$ 有独立角速度 $f_a\in[0,1]$，写 $h=\sum_a h^a$，$v=\sum_a f_a h^a$，两端 $u_0,u_1$ 分别是零速度和单位速度标签的部分或全部。仍置 $U_n=K_n p^n v$，改用
$$
 V_n=\sum_{a<b}(f_a-f_b)^2(p^n h^a)^\mathsf T K_n p^n h^b.
$$
式 (1)–(3) 原样成立。加标记场时速度取零，原标签间项随加场下降，新增项至多为 $t d^\mathsf T U_0$，因为 $f_a^2\le f_a$。正半定比较只需把原来的 $v$ 速度读数换成所有原标签按 $f_a$ 的线性组合。$U_n$ 的误差用 $h-v\ge0$ 及 Ward 式完全一样处理。

若按 $u_0$ 到 $u_1$ 的路径计数抽样，$F=u_0^\mathsf T K_0u_1>0$，则有
$$
 \mathbb E D\le V_0/F .                                                  \tag{5}
$$
确实，给每条开路 $\gamma$ 权 $c_\gamma=(f_a-f_b)^2$，其中 $a,b$ 是其端点标签。全图的 $Z_f=\sum_\gamma c_\gamma$ 均值为 $V_0$。按标记开路求和，条件于所标路径及参数，余路的权和均值正是 $V_N$。因 $D\ge0$ 且所选两端间路径的 $c_\gamma=1$，
$$
 F\mathbb E D\le
 V_0^2-\mathbb E\sum_{\gamma\ne\gamma'}c_\gamma c_{\gamma'}
 =\mathbb E\sum_\gamma c_\gamma^2-\operatorname{Var}Z_f
 \le V_0 .
$$
此处两路求和按有序对计。取三维格上距离量级 $r$ 的两个盒，$f$ 在其间以 $O(1/r)$ 的相邻差变化，支集在边长 $O(r)$ 的盒内。普通边的梯度相位与标签相位可经角度变换互换，故 $V_0\le \beta\sum_{x\sim y}(f_x-f_y)^2\le C\beta r$，与场强无关。若两盒间的 $F$ 至少为 $c r$，则全部删减的平均角曲率损失有常数上界。

## 高响应点集的容量

定义非空有限点集 $A$ 的容量
$$
 \operatorname{Cap}_G(A)=
 \left[\min_{\mu\ge0,\ \|\mu\|_1=1,\ \operatorname{supp}\mu\subset A}
 \mu^\mathsf T G\mu\right]^{-1}.
$$
空集取零。设 $M>0$ 是某一区域上初始磁化的上界。对 $0<r\le M$，在此区域中取出
$$
 A_r=\{i:\max_n U_n(i)\ge r,\ U_0(i)\le r^2/(24M)\}.
$$
则
$$
 \boxed{\qquad
 \operatorname{Cap}_G(A_r)\le C\, M D/r^3 .
 \qquad}                                                             \tag{6}
$$
这在一条开路上同时约束所有时刻的全部空间位置，不必限制为实际访问点。也允许把 $G$ 放大为逐项支配它的另一无场点积核后使用。事实上，取容量定义的极小概率权 $d$。在其支集内任意两点间微量搬运质量，一阶变分为零，故 $Gd$ 在支集恒为 $1/\operatorname{Cap}_G(A_r)$。在 (2) 取各点达到最大值的时刻和 $t=r\operatorname{Cap}_G(A_r)$，则 $tB_j\le r/2$。左侧至少为 $r^2/(6M)$，最后一项至多 $r^2/(24M)$，得 (6)。

例如三维中 $G_{ij}\le C_0(1+|i-j|_\infty)^{-1-\eta}$，$0<\eta<2$ 时，对任意有限 $A$ 有
$$
 \operatorname{Cap}_G(A)\ge c\max\big\{|A|^{(1+\eta)/3},\,
                      |\{|i|_\infty:i\in A\}|\big\}.
$$
前者用均匀权，在半径 $|A|^{1/3}$ 内对幂核求和，外面逐项放大。后者在每个出现过的半径上各取一点，再用均匀权和 $\sum_{j\ge1}j^{-1-\eta}<\infty$。所以由 (5)，按两端的标记开路抽样有
$$
 \mathbb E\left[ |A_r|^{(1+\eta)/3}
        + |\{|i|_\infty:i\in A_r\}|\right]
 \le C \frac{M V_0}{r^3 F} .
$$
对临界模型，若另有正场二阶矩体积 $Q(h)$ 在零附近有界，可用[单步谱降幅](../large-charge/exponent.md)给出的某个 $\eta>0$。这是关于高响应区域位置的约束。只有极少数点被高频重复访问时，位置计数不能代替访问次数。
