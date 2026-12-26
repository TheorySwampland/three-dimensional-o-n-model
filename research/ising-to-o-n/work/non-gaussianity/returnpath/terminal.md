# 两条路都在同一真点结束，终窗平方和只付任意小幂

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)和[周期极限态](../../continuity/sphere.md)。写 $G(i,j)=\langle z_i\bar z_j\rangle$，$X_R=\sum_{Q_R}G(0,i)$，$A=\sqrt{X_R/R^3}$。下面给出
$$
                 \boxed{\quad x=\limsup_R\log_R X_R
                              \ge 1+\frac2{25} .\quad}              \tag{1}
$$
这是关于上增长的结论。未用 W。关键是[七份连接核](../splice/seven.md)和[按位移多选的推广](../splice/travel.md)同时用于穿越桥和两条在同一个真点结束的探测桥。后者不要求首达，通过距离分档取得条件二点的平方和界，再支付[同一高度的首次访问](height.md#同一前缀只计一次每层的首次访问)。

## 同一套指数条件

以下令 $x<u=1+e$、$0<e<2/25$，反证它们不能同时成立。记
$$
   \lambda=3-u,\qquad \Delta=\lambda-u,\qquad
          b_0=4\lambda/7,\qquad a_0=(6\lambda-e)/7.
$$
有 $G(i,j)\lesssim (1+|i-j|_\infty)^{-\lambda}$。先取 $\omega<1$ 充分靠近一，使
$$
                  \Gamma=2a_0+b_0-3-(3-a_0)/\omega>0 .
$$
确实在一的极限是 $(2-25e)/7$。以 $S$ 为留盒的基准半径，在 $Q_{C S}$ 上用[两条真桥的游程](displacement.md#结论)。预先固定有限组正门槛 $t_l$。由[同一路上的位移 (2)](../splice/travel.md#同一条路上的位移)，除去两桥联合质量的任意负幂例外，任意连续不漏的接触子列，若相邻指标皆至多 $s\ge S^{\min_l t_l}$，其跨度至多 $C s^{1/\omega}$。先按预定点端使用，再对多项式权求和，不需要放大例外。

给定平面平方振幅表 $a$，在同一张条件角图上独立取两条留盒路 $P,Q$。$P$ 经过 $y$，$Q$ 在 $y$ 结束。写 $k$ 为 $Q$ 首碰 $P$ 整迹的位置。以下估计从 $k$ 到 $y$ 的接触列跨度至少 $S^\alpha$ 的质量，其中 $\alpha>0$ 固定。只考虑两种情况。

* 两条路都从窗 $f$ 出发，在 $y$ 结束。$y$ 固定，不要求首达。窗支在 $Q_{C R}$，逐点至多 $C/(R^3 A)$，$S=R^{10}$。大盒内 $G(i,f)\lesssim A$，因为距窗 $O(R)$ 的点用[轴值与盒和](../../large-charge/tensorhardy.md#轴值和与盒内和)，更远处用 $g_R\lesssim A^2$。记 $F_*=A^2$。
* [两处首交](quantitative.md#两种首交及门槛)的穿越桥及探测桥，$S=R$，对首达点 $y$ 一并求和，记 $F_*=R^3 A^3$。这里 $P$ 首达后还要走到终窗。

在每种情况下，先按 $a$ 积分的联合未归一质量都满足
$$
       \boxed{\quad
          \mathrm{Mass}\{\text{接触列跨度}\ge S^\alpha\}
                        \lesssim_{\alpha,\theta} F_* S^{-\theta},
                     \qquad 0<\theta<\alpha\Delta,\quad\alpha<1 .
           \quad}                                                  \tag{2}
$$

## 同时处理两种终点

对游程中 $m$ 段的指标 $l_i\ge s$，其余段均不超过 $s$。$m$ 可以很大但为固定数。连接段的端距至多 $C s^{1/\omega}$。用 $L=\sum_{i\le m}\log_S l_i$，$v=\log_S s$。按[删步、位置和 (5)](quantitative.md#远处按长游程删步)首行和[七份连接核 (5)](../splice/seven.md#位置求和)，每批档、各组合型除去 $C_m F_*$ 后同时有
$$
 \begin{aligned}
                &S^{-\Delta L+u(m+1)v/\omega},\\
                &S^{C_1-m\Gamma v+(3-a_0)v/\omega} .
 \end{aligned}                                                      \tag{3}
$$
其中 $C_1$ 固定，不依赖于 $m$。

具体说，在第一种情形，先在 $P$ 第一次访问各个不同的标记点时删入步，标记点包括 $k,y$ 和各所选游程两端。若 $P$ 访问 $y$ 多次，在 $y$ 选**末次访问**而非首次，仍枚举所有不同点的切口次序。于是各不同点之间有一棵顺序生成树，外臂只有 $P,Q$ 的两条起窗臂。入步不存在时直接付 $f_i\lesssim A$。若起点与 $y$ 重合且还经过其它标点，仍能按所列次序删入步。由[固定配对界 (2)](../splice/neighbor.md#给定一份配对)每根窗臂付 $O(A)$，每条格点边按自身的 $d^{-\lambda}$ 给价。按最小生成树数位置时以固定 $y$ 为根，不计 $S^3$，正好只剩 $F_*=A^2$。这给 (3) 首行。

次行所用的七次矩上界只要求 $x_i,z_i$ 中孤立的编号各有 $P$ 的两条腿和开段的一条腿，可以通过[在相邻标记间加步](../splice/seven.md#沿各条段调整符号)实现指定的同号方向。末端 $y$ 和 $k$ 原本就不在此要求内。若二者之一与另一个编号位置重合，则该编号的隔离半径为一。固定端点及窗腿的额外多项式以 $S^{C_1}$ 计费即可，$A^{-1}\lesssim R$。这些调整不改变 $m$ 的系数。第二种情形直接是上述两处所引的游程估计。

按[三种门槛](quantitative.md#逐次降低门槛)选段即可得到 (2)。为说明常数无须与 $m$ 比较，取 $t_j=2^{-j}t_0$，$0\le j\le J$，记指标至少 $S^{t_j}$ 的游程数为 $N_j$。选小常数 $c,t_0$ 使 $t_0<\alpha\omega$，$u(c+t_0)/\omega<\Delta\alpha-\theta$。

* 若 $N_j t_j\le c$，全选该档以上的各段，取 $s=S^{t_j}$。连接段总跨度为 $o(S^\alpha)$，故最少有一条长段，且最长指标至少 $S^\alpha/(2m)$。用 (3) 首行。
* 若 $N_j t_j\ge B$，取最大的 $\lceil B/t_j\rceil$ 段，令 $s$ 为门槛与未选最大指标二者中的大者。用 (3) 次行，只要事先固定 $B\Gamma>C_1+3+2(3-a_0)/\omega$。
* 其余情形全选最小门槛以上的各段，$v=t_J$。有 $L\ge\sum_{j<J}(t_j-t_{j+1})N_j\ge J c/2$ 而 $m v<B$。取 $J$ 充分大即可用 (3) 首行。

所有档及次序只损失固定对数幂，以上各次采用的指数都有严格余量。$J$ 和所有常数先固定再送 $S$ 趋于无穷。

## 终窗的平方

对第一种情形固定任意小 $\alpha>0$。接触列跨度小于 $S^\alpha$ 时，$k$ 在 $y$ 周围这个半径的盒内。不再选段，只读 $Q$ 直到首次入 $k$，后段质量至多一。$Q$ 的该前缀与 $P$ 仍可按[不交的异点配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)合为同表。固定 $k$ 后，$P$ 在首次到 $k$ 时删入步，指定桥费用合计至多 $C A^2 d(k,y)^{-\lambda}$。$k=y$ 时直接用两根窗臂。于是两条留盒路的联合质量至多
$$
                          C_\alpha A^2 S^{\alpha u} .
$$
离盒部分可以在原来的角图上直接积分。一条路放大到 $C/A$，另一条路平均回物理图。后者离盒必须碰到六面之一，按[普通桥的镜面界](../../continuity/real-wick.md#反射图和二阶球谐)及窗口总权，最多付 $C/(S A)$。这里 $y$ 在固定倍数 $R$ 盒内。故离盒总贡献 $O(A^{-2}/S)=o(A^2)$。取 $\alpha$ 足够小，对任意固定 $\epsilon>0$ 得到
$$
 \limsup_{\rm vol}\mathbb E_a g_a(y,f)^2\lesssim_\epsilon R^\epsilon A^2,
     \qquad
 \limsup_{\rm vol}\mathbb E_a\sum_{y\in\mathcal D} t_y^2
                                    \lesssim_\epsilon R^\epsilon X_R.
                                                                    \tag{4}
$$
第二项用[删有向边 (3)](../continuation/shift/angle.md#一张角图上从首达到平方)以邻点的 $g_a$ 代替带本点逆平方振幅的核。这里只对目标带取和。这是对假设中的模型所作的中间推导。

## 穿越和矛盾

在第二种情形取 $\alpha=1/4$，$K=R^\alpha$。$j$ 是 $Q$ 首次碰到 $P$ 的首达前缀的位置。按[同一前缀只计一次每层的首次访问 (4)](height.md#同一前缀只计一次每层的首次访问)及 (4)，
$$
        \left(\mathbb E_a\sum_y B_y r_y\{|j-y|_\infty<K\}\right)^2
                   \lesssim_\epsilon R^{2\alpha+2u-1+\epsilon}
                          =o(R^2).
$$
若 $|j-y|_\infty\ge K$，整份接触列有跨度至少 $K$。因为 $2e<\alpha(1-2e)$，可取 $2e<\theta<\alpha\Delta$。按 (2) 及[穿越桥与两路质量的换算](quantitative.md#逐次降低门槛)，
$$
        \left(\mathbb E_a\sum_y B_y r_y\{|j-y|_\infty\ge K\}\right)^2
                    \lesssim R^{6-\theta} A^4=o(R^2).
$$
这与 $\mathbb E_a\sum_y B_y\gtrsim R$ 矛盾。由此得 (1)。

若[多选位移](../splice/travel.md)与 (3) 中大段数一行的 $\Gamma>0$ 可推广，则这里同一证明仅要求存在 $\alpha$ 使
$$
                       \frac{2e}{1-2e}<\alpha<\frac12-e ,
$$
即 $e<(2-\sqrt3)/2$。这里尚未得到这一范围上的游程估计，也未把 (1) 换成二荷时间或下增长率的同阶下界。
