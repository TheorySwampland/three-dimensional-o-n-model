# 单壳上的四次配对与内外两面

**固定共形聚点上的推导，待复核。** 三维临界自由 XY，取[光滑换表的真实切向](../rayleigh/switch.md#同一份真磁场上的四种读数)。用[闭四形式 (3)](../weakform/tetrahedron.md#读数和转移公式)与[有孔配对 (1)](../comparison/star.md#量词和结论)。记 $H$ 为光滑表的一层 Casimir 势，$Z$ 为磁径向能量三中的实标量初级，$J(F)$ 表在无穷远读 $Z$。以下把 $J(H)$ 收到**一圈可任意薄的立方壳**，且保留下来的四个微分方向都在内壁附近。还可在同一张表上反过来只读外壁附近，所获符号相反。

## 记号

令 $B_n=[-n,n]^3\cap\mathbb Z^3$，$\Lambda=B_{10N}$。给定真场后各格独立的光滑字母概率为 $p_i(x_i)$。$q$ 为实际联合律，$S_R$ 为 $\Lambda$ 中的得分给定 $R\subset\Lambda$ 中报告后的条件平均。对于 $I=(i_1,\ldots,i_4)$ 是 $R$ 的互异有序位置，记
$$
 \begin{aligned}
    A_{R,I}(x_R)
       &=J\left(\prod_{j\in R\setminus I}p_j(x_j)
                 \left(\bigwedge_{a=1}^4 d p_{i_a}(x_{i_a})\right)
                                   (D,P_1,P_2,P_3)\right),\\
    K_R(I)&=\sum_{x_R} A_{R,I}(x_R)\, S_R(x_R) .
 \end{aligned}
$$
$d$ 沿真场的共形作用，$D,P_j$ 分别为伸缩及三份平移。第一行是质量，第二行是实数，重位时均取零。$c(I)$ 是有向四面体落在原点单位格胞内的带号体积。对 $L\subset R$ 写
$$
            \mathcal A_R(L)=\frac1{4!}\sum_{I\in L^4} c(I)K_R(I).
$$

## 结论

取整数 $1\le w\le N/8$，完整壳
$$
          G=B_{N+3w}\setminus B_{N-3w}.
$$
只要 $G\subset R\subset\Lambda$，有
$$
  \boxed{\qquad
            \mathcal A_R(R\cap B_N)
                    =J(H)/3+ O(N^C e^{-c w}).
           \qquad}                                                  \tag{1}
$$
中间子表可逐格任意选择。只留 $R=G$ 时，对 $1\le t\le w$ 置
$$
 G_{\rm i}(t)=B_{N-3w+t}\setminus B_{N-3w},
      \qquad G_{\rm o}(t)=B_{N+3w}\setminus B_{N+3w-t} .
$$
则
$$
 \boxed{\begin{aligned}
              \mathcal A_G(G_{\rm i}(t))&=J(H)/3+O(N^C e^{-ct}),\\
              \mathcal A_G(G_{\rm o}(t))&=-J(H)/3+O(N^C e^{-ct}).
 \end{aligned}}                                                     \tag{2}
$$
特别可取 $w=t=\lceil\log^2 N\rceil$，两式均为任意负幂精度。这里 $A,K$ 及得分的下标仍是**整圈** $G$。两端都可由同一圈的无孔真实边缘取得。

## 一次删位

对任意有限 $R$，$A_R$ 是满上端星形四循环，且忘一位 $v$ 后有 $\pi_v A_R=A_{R-v}$。这是[循环与得分 (3)](../comparison/star.md#循环与得分)，或直接将撤值面按 $d\sum p_i=0$ 求和、保值面按 $J$ 消去外微分即可。于是
$$
                       \sum_{i\in R}K_R(i,j,k,l)=0 .               \tag{3}
$$
对每个有序 $I$，$A_{R,I}/q_R$ 在任意固定有限阶的范数至多是 $N$ 的多项式，一致于所有子表。它是在半径 $40N$ 的球面代表乘四份对数速度后给定实际报告的条件平均，其中代表再乘 $(40N)^3$。

定义 $\Delta_I S_R=\sum_{J'\subset I}(-1)^{|J'|} S_{R\setminus J'}$。因各 $dp$ 在该格求和得零，$K_R(I)$ 中可换入 $\Delta_I S_R$。在星形余链上取
$$
              w_{R,I}=\mathbf 1_{\{I\subset B_N\}}\,
                                         c(I)\Delta_I S_R .
$$
本节沿用通常的字母 $w$ 称这份余链，壳宽只在不带下标时用。于是 $\langle A_R,w\rangle=\mathcal A_R(R\cap B_N)$。用[星形同伦](../sampling/star.md#加入新胞)中只把固定叶 $v$ 变成首边的 $H_v$，有
$$
    \mathcal A_R(R\cap B_N)
        -\mathcal A_{R-v}((R-v)\cap B_N)
                      =\langle H_v A_R,\delta w\rangle .            \tag{4}
$$
这是 $\partial H_v+H_v\partial=1-\iota_v\pi_v$，$\iota_v$ 以未读中心补回该位置。上端不改，$H_v A_R$ 仍有上述多项式界。

对五元组 $I$，[五次差的公式 (5)](../comparison/star.md#循环与得分)给
$$
 (\delta w)_{R,I}
    =\left(\sum_{a=1}^5 (-1)^{a-1}
      \mathbf1_{\{I-i_a\subset B_N\}}c(I-i_a)\right)\Delta_I S_R.
$$
括号不为零时只有一枚在 $B_N$ 外，另四枚的凸包同原点单位格胞相交。因而整个五元组的最大模直径至少 $N-1$。即使 $R$ 有很多孔，只要 $G\subset R$，对这些 $I$ 都有
$$
                    \|\Delta_I S_R\|_{L^s(q_R)}
                            \le C N^C e^{-cw}                       \tag{5}
$$
某个固定 $s>1$。

列出 (5) 的完整环。若某点在 $B_{N+w}\setminus B_{N-w}$，以它为心，在半径 $[w/4,w/2]$ 内避开其余四点占用的位置后有宽度至少 $c w$ 的环。整个环在 $G$ 内，因直径下界，仍有某点在环外。若无上述点，在 $B_{N+w}\setminus B_{N-w}$ 中直接以零为心取一条环。此时五元组在环两侧均有点。对有限的小 $w$ 可用原得分的多项式矩。

两种情形只用一条全读的环。为说明其余位置可任意省略，先对全盒得分按[一个切口 (2)](../multiplication/slice.md#一个切口)拆成内项加外项，保留环的内外各三分之一作预测。偏心时先以该中心作更大的盒，再按得分相容性限制到当前表。给定 $R\setminus J'$ 后，内项的预测按外三分之一的报告分隔，可去掉最外端条件，外项的预测用内三分之一同理。在任意略低的固定矩下两次代价都只有多项式乘 $e^{-cw}$，只要求完整的这三道环，详见[未读块之间的完整环](../comparison/star.md#在未读块之间找一段完整环)。对 $J'$ 求交错和即得 (5)。这个论证对任意固定枚数、在所用环两侧各有一枚且均不进入环的活动组有效。

因此 (4) 在删去 $G$ 以外任一点时只付 $C N^C e^{-cw}$。从全盒走到 $R$ 至多用 $C N^3$ 次，起点由[有孔表的配对 (1)](../comparison/star.md#量词和结论)给 $J(H)/3+O(e^{-cN})$，于是得 (1)。

## 只留同一边的四个方向

对 $I\subset G$，若 $c(I)\ne0$，则每一枚点至单位格胞都有距离至少 $N-3w-1$，而它们的凸包与该格胞相交，故直径至少 $N-3w-1$。有一枚点在两道厚 $t$ 的壁以外时，以它为心在 $[t/4,t/2]$ 内取完整环，用 (5) 的四点版，得
$$
                       |K_G(I)|\le C N^C e^{-ct}.
$$
若四枚全在两壁且分居两侧，直接在中段作同一估计。于是 (1) 的有效内组只剩 $G_{\rm i}(t)$。连同外组一起计时，除两组以外的带权项都可忽略。

最后，由 $\delta c=0$，在有限顶点集 $G$ 上 $c$ 为交错删点的余边界。固定一枚顶点 $o$，取 $b(i,j,k)=c(o,i,j,k)$ 即有 $\delta b=c$。所以 (3) 给
$$
                              \mathcal A_G(G)=0 .
$$
两组的符号必相反，得 (2)。讨论的检测若换成[同一格角的有限插入](../modulus/finitepole.md#有孔表及整字的应用)，对每张子表仍可作 (3)–(5)，(1)–(2) 中 $J(H)$ 同时换为 $-J(H)$ 即可。

这项约化只需要真实有限盒的四角估计，不假定有五链的定量填充。完整环有时可以从两个远位置中任选一端取得，这里两壁同侧的四枚可能全部贴着未测区域，尚未证明其带权和趋零。
