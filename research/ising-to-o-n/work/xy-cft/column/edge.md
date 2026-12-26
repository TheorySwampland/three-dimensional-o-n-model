# 单份实色图中不同开路的边访问

**研究推导，待复核。** 在[双流访问式](../../large-charge/ghost.md)中，每次标记给两份各带一枚普通腿的积分。下文对单份实色路作相同的计数，每次标记在同一份积分中给一对相邻同号腿。

## 精确式

取有限铁磁 XY 图，非负纵场 $h$，$z_i=p_i e^{\mathrm i\theta_i}$，普通边 $e=xy$ 的作用为 $J_e\Re(z_x\bar z_y)$，纵场为 $\sum_i h_i\Re z_i$。用[实际开路](../arm/distinct.md#有限图)的无标号配对律，$\mathscr P$ 是全部两头接场的开路。每条路不分方向，$L_\gamma(e)$ 计其用过的 $e$ 副本总数。记 $C_h$ 为此场中的正标签矩。

更一般地，先插入一个固定的同号表 $P$，其磁矩 $C_h(P)>0$。全部 $P$ 标签必须直接接到场腿，配对展开为正。以 $\mathbb E_P$ 表按这个读数归一化后的平均，$\mathscr P$ 只计余下两头都接场的开路。$P=\varnothing$ 给原图。对有编号的任意边表 $e_j=x_jy_j$，允许同边重复，有
$$
 \boxed{\quad
   \mathbb E_P\sum_{\gamma_1,\ldots,\gamma_k\in\mathscr P}^{\ne}
      \prod_{j=1}^k L_{\gamma_j}(e_j)
    =\Big(\prod_{j=1}^k J_{e_j}\Big)
      \frac{C_h\big(P+\sum_{j=1}^k(x_j+y_j)\big)}{C_h(P)} .
 \quad}                                                              \tag{1}
$$
左边取有序的互异开路。先在各边副本统一编号，给每条入选路指定一次使用该边的副本。在这个副本中点切断，以两条复正腿代替对应的两条半边。每一侧现在都接到场，内积为一，原先的场到场收缩也是一。没有改变任何点的配对、半度或振幅乘积。反过来，在含新增标签的图上，因同号不能互配，包括 $P$ 在内的所有正腿都接到不同的场副本。第 $j$ 对新腿接起后必为一条独立编号的场到场开路，不会与另一对同路。原来 $e$ 有 $n_e$ 份，其中 $b_e$ 份被标记，标号有 $(n_e)_{b_e}$ 种，乘 $J_e^{n_e}/n_e!$ 留下 $J_e^{b_e}$ 和余图的边权。故没有端点换向的额外因子。

特别对任意非负边权 $c_e$，置 $Y_\gamma=\sum_e c_e L_\gamma(e)$。有整函数恒等式
$$
    \mathbb E_P\prod_{\gamma\in\mathscr P}(1+tY_\gamma)
      =\frac{\left\langle z^P
         \exp\!\left(t\sum_{e=xy}c_e J_e z_x z_y\right)\right\rangle_h}
                    {C_h(P)} .                                      \tag{2}
$$
按 $t$ 的次数展开就是 (1)。有限图上右侧整，左边各系数非负，绝对收敛也由 (1) 给出。这里的乘积每条开路至多一次，允许各路的 $Y_\gamma$ 本身计入重访。

## 一个内区

取[任意阶同号腿](packing.md#适用区域)的 $B,D,s,w,\alpha$，假设 (1) 的补强条件。所有 $c_e>0$ 的普通格边两端都在 $B$。置
$$
  L=w^2 d_s,\qquad A=L\sum_e c_e J_e,\qquad
               H_c=\#\{\gamma\in\mathscr P:Y_\gamma\ge1\}.
$$
由 (1) 和[同号腿的加入式 (2)](packing.md#结论)，对每个整数 $k\ge1$ 有
$$
 \boxed{\quad
   \mathbb E_P(H_c)_k
    \le \mathbb E_P\sum_{\gamma_1,\ldots,\gamma_k}^{\ne}
                          \prod_j Y_{\gamma_j}
    \le (C A)^k\prod_{j=1}^k\max(j^{-\alpha/D},s^{-\alpha}) .
 \quad}                                                              \tag{3}
$$
若只问原图上哪些路使用过指定边集，取 $c$ 为指示即可。与[按硬接线计费](../arm/distinct.md#计数与分配)相比，(3) 用实际边和二荷上盖，$k\le s^D$ 时还有 $(k!)^{-\alpha/D}$。特别
$$
   \Pr_P(H_c\ge k)\le
       \left[\frac{C A}{k}
                  \max(k^{-\alpha/D},s^{-\alpha})\right]^k .         \tag{4}
$$
这里用 $k!\ge(k/e)^k$，及
$\max(j^{-\alpha/D},s^{-\alpha})\le(k/j)^{\alpha/D}\max(k^{-\alpha/D},s^{-\alpha})$。
若图中普通边强有界，$c$ 为边集指示，则 $A\le C s^D$，所以
$$
                    \mathbb E_P H_c\le C\min(A,A^{D/(D+\alpha)}).
                                                                       \tag{5}
$$
事实上当 $k\ge C_1 A^{D/(D+\alpha)}$ 且 $k\le s^D$ 时，(4) 至多 $2^{-k}$，越过 $s^D$ 后亦然。对后一段用 $A s^{-\alpha}\lesssim A^{D/(D+\alpha)}$ 即可。与一阶上界取小便得 (5)。不要求场标签互不重叠。

## 标准柱

令 $T=\mathcal T_R$ 为[标准柱](../../os/vector/twist.md#把三维环带压到一个标准柱体)曲率，$h=u+v$ 为左右两端的诱导场，两层相距 $2R$，自由侧壁。取
$$
        N=\lfloor R/2\rfloor,\qquad w=W_{\lfloor N/8\rfloor},
       \qquad 1\le s\le N/1000,\qquad w\le\epsilon_0 a_s .
$$
用 $O((R/s)^2)$ 座直径至多 $s$ 的面片覆盖中央两层之间的普通边，$s$ 取充分大。对每片用其中心的内区估计，允许自由侧壁切过该片。令 $P=\varnothing$，按实色展开每条左右贯穿至少使用一枚中央边，且贯穿数的均值恰为 $T$。故 (5) 给
$$
             T\le C(R/s)^2
                   \min\{s^2w^2 d_s,(s^2w^2 d_s)^{2/(2+\alpha)}\}.
                                                                       \tag{6}
$$
同一公式可在当前图上删弱普通边与点振幅，左右两组场也可任意减小。有额外同号表时，(6) 仍控制该表抽去全部显式腿到场的开路以后，余下贯穿数的均值。按每份余图计数再平均即为这一均值。

若 $w\asymp a_s$，(6) 的幂次与[单路径的分数阶时间](../pressure/visit.md#同一系数贯穿一次矩两侧)在任意稍小 $\alpha$ 时相符。(3) 另给同表的多路联合估计，并在 $w\ll a_s$ 时保留实际的磁化上盖。单由 (6) 尚不能去掉 $s^2 b_s$ 的正幂，即使再假定 $s\asymp R$。
