# 固定鬼簇后的接触容量

采用[标记簇角流](contact.md)的记号，只保留一个鬼点 $o$，普通边耦合至多 $\beta$，普通点的普通边度数至多 $\Delta$。允许任意强的鬼点边和其它轴的任意场，$Y$ 仍无场。本页先给定 $T$ 开边图中鬼簇 $G$ 的顶点集，不再给定普通点的角度。$G$ 以下包括 $o$。令 $\Lambda$ 为所有不在 $G$ 内的普通点，$\mathbb E_G$ 表示这个条件期望。令 $S\subset\Lambda$ 为任意集合，可以是 $G$ 的函数。

对每个 $T$ 开簇 $C\ne G$，令 $\mathcal B(C)$ 为 $C$ 与 $G$ 之间的底边集。把[两次接触 (7)](contact.md#只标鬼点时的三种计数)中该簇的一项记作
$$
            Q_C(f)=\sum_{\{e,g\}\subset{\cal B}(C)}
                                    Q_{e,g}^{b,b}.
$$
这里的权 $b$ 含给定绝对坐标后另抽的 $Y$ 开簇指标。$f$ 是普通点上的剖面。取
$$
          {\cal E}_S(f)=
           \sum_{\{i,j\}\text{ 普通边}:\,\{i,j\}\cap S\ne\varnothing}
                                J_{ij}(f_i-f_j)^2.
$$

## 结论

对每个 $G,S$，有
$$
 \boxed{\qquad
       \mathbb E_G\sum_{C\subset S} Q_C(f)
                           \le 2\,{\cal E}_S(f).
 \qquad}                                                             \tag{1}
$$
实际上右侧中 $f$ 在 $G$ 和 $S$ 中邻接 $G$ 的点上保持不变，其余值可任意选择，故可取相应调和延拓的能量下确界。还有一个只在 $G$ 和原场点上固定值的版本。令
$$
     {\rm cap}_S(f;G)=\inf_{v|_{(G\setminus\{o\})\cup{\rm supp}\,h}=f}
                                      {\cal E}_S(v).
$$
则
$$
 \mathbb E_G\sum_{C\subset S} Q_C(f)
    \le C_{\beta,\Delta}\left(
          {\rm cap}_S(f;G)
          +\sum_{\substack{i\in S,\ j\in G\setminus\{o\}\\i\sim j}}
                                  J_{ij}(f_i-f_j)^2\right) .           \tag{2}
$$

## 条件角流恒等式

固定 $G$ 不会改变每张允许开边图内部的角度密度，故[分部公式 (4)](contact.md#固定开边的角度积分)仍成立。在不属于 $G$ 的点之间，给定其余边后仍按通常的开边权比合并或不合并，因这些变动不改变 $G$。从 $G$ 到 $\Lambda$ 的边则必定关闭。

记 $\alpha_i$ 指示 $i$ 的整个簇包含于 $S$ 中。实际自旋表示下令
$$
 Z_i=\sum_{a\sim i}J_{ia}\big(\alpha_i T_iY_a-Y_i\alpha_a T_a\big).
$$
鬼点不在 $S$ 内，故 $\sum_i Z_i=0$。给定角度和开边，所选簇的不同符号独立、均值零。因此 $\mathbb E_G Z_iZ_j$ 等于先对所有 $C\subset S$ 的 $H_{i,C}H_{j,C}$ 求和再取条件平均。

设 $\widetilde L_{ij}$ 按[双接触公式](contact.md#记号与公式)中的 $L_{ij}^D$ 定义，改为条件平均，且把不完全包含于 $S$ 的各簇视作标记簇。令
$$
 \widetilde N_{ij}=J_{ij}\mathbb E_G\!\left[
       r_i r_j\alpha_i\mathbf1_{\{i\leftrightarrow j\}}+
       Y_iY_j\left(\alpha_i\alpha_j+
                         (1-K_{ij})|\alpha_i-\alpha_j|\right)\right].
$$
则
$$
       \mathbb E_G Z_iZ_j=\widetilde L_{ij}-\widetilde N_{ij}
                           \qquad (i\ne j).                           \tag{3}
$$

为证 (3)，先看两条不同的边。若它们都在 $\Lambda$ 内，按[两条不同边](contact.md#两条不同边)计算，簇权由是否标记变为是否未标记，乘积系数恰变号。若两边都跨越 $G$，它们已经关闭，乘积的贡献就是同一未标记簇同时接触这两条边的指标。若只有一条边跨越 $G$ 而另一条边在 $\Lambda$ 内，固定其它边，称跨界端所在的外部块为 $B$。后一条边若连起 $B$ 和另一个块 $C$，开闭权比为 $u=(e^{2K}-1)/2$。闭时乘积为 $\mathbf1_{\{B\subset S\}}$，开时乘积为 $-\mathbf1_{\{B\cup C\subset S\}}/u$。两者的未归一和恰为 $\mathbf1_{\{B\subset S,\ C\not\subset S\}}$。其它情形由零乘积或单边中心化给零。在 $G$ 内的边不涉及任何所选簇。

同一支普通边若在 $\Lambda$ 内，可直接从全选减去[标记簇公式 (6)](contact.md#同一条边)得到上述 $\widetilde N$。跨界边一定闭，若外端簇被选中，方括号贡献恰为 $K-1$，否则为零。这就证明了 (3)。

用零行和及正性得到
$$
  0\le\mathbb E_G\left(\sum_i f_i Z_i\right)^2
   =\sum_{\{i,j\}}(f_i-f_j)^2
                              \left(\widetilde N_{ij}-\widetilde L_{ij}\right).
$$
给定 $T$ 图后 $Y$ 符号仍为无场铁磁系统，故 $\widetilde L_{ij}\ge0$，
$\widetilde N_{ij}\le2J_{ij}$，后者为正时至少一端在 $S$。左侧所求的接触只保留 $\widetilde L$ 中两个标记端都在 $G$ 的部分，故得到 (1)。

## 每个边端的行和

给定 $G$ 后，普通点 $i\in\Lambda$ 的 $T$ 符号没有场。对每条跨界边 $e=ig$，$i\in\Lambda$、$g\in G$，定义
$$
        X_{e,i}=J_{ig}r_g\sigma_iY_i,\qquad
        X_{e,g}=J_{ig}Y_g T_i .
$$
这里仍允许 $g=o$。不同接触的
$\mathbb E_G X_{e,a}X_{e',b}$ 非负，恰为 (7) 的带权接触概率，其中两条边必须落在同一非鬼簇上。相同接触的两端乘积也非负，均由两组符号分别求和得到。此处未限制 $C\subset S$。

对 $\Lambda$ 中所有点同时作 $T,Y$ 旋转，生成元为 $D_\Lambda$。把 $\Lambda$ 内的开边全部积分掉，条件密度在这些点上为原图内边权乘跨界因子
$$
               \prod_{ig}\exp\left(J_{ig}(Y_iY_g-r_i r_g)\right),
$$
这里省略了其它坐标项。因为跨界边一律关闭，且 $G$ 内接鬼点的限制不涉及 $\Lambda$，故对数密度的导数正是
$$
                           X=\sum_{e,a}X_{e,a}.
$$
因此
$$
 \begin{aligned}
 \mathbb E_G X_{e,g}X
    &= J_{ig}\mathbb E_G Y_gY_i\ \le J_{ig},\\
 \mathbb E_G X_{e,i}X
    &= J_{ig}\mathbb E_G\left[r_g
              \big(2\delta(T_i)Y_i^2-r_i\big)\right]
                                                   \le C_{\beta,\Delta}J_{ig}
                     \qquad(h_i=0).
 \end{aligned}                                                       \tag{4}
$$
这里 $\delta$ 项表示在 $T_i=0$ 的两个角度取条件密度的边界贡献。固定平面外坐标和其余自旋，$T_i=R_i\cos\varphi_i$、$Y_i=R_i\sin\varphi_i$。导数 $\partial_{\varphi_i}(\sigma_iY_i)$ 在两个开半圆内为 $r_i$，两个跳跃都为 $-2R_i$。条件角密度在 $h_i=0$ 时一致有界，因为只涉及至多 $\Delta$ 条普通边，故在分片分部积分后得到 (4)。没有对任意强的 $h_i$ 采用这个上界。

最后取 (2) 定义中的最优延拓 $v$。对每次接触的端点 $a,b$，
$$
        (f_a-f_b)^2\le
          3(v_a-v_b)^2+3(f_a-v_a)^2+3(f_b-v_b)^2.
$$
第一项用 (1)，其余两项用 (4) 及逐项非负性。两端的误差只可能来自 $S$ 内普通跨界端 $i$，此处
$(f_i-v_i)^2\le2(f_i-f_g)^2+2(v_i-v_g)^2$。这证明 (2)。

这个比较只用剩余区域的一部分即可控制完全落在其中的簇。取 $S=\Lambda$ 虽然覆盖全部接触，但其容量还可能与整柱的容量同阶。目前还没有证明只付鬼簇附近的局域代价即可控制全部长程项。
