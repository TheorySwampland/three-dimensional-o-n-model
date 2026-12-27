# 真表中两任意弱端的命中给出一次时间

研究推导，待复核。取[普通相对幂和单根常数](board.md)的好参数及事件，$N$ 为最大档，$R=2^N$。给任意固定 $h\ge2$，下文的 $t$ 遍历 $R^{1/h}\le t\le R$ 的二进值，中心可在 $Q_{C R}$，$C$ 为任意固定数。角图在 $Q_{L t}(z)$ 完整，其余可任意弱化，$L$ 为充分大固定数。$x,y$ 是两个任意弱外端，$G$ 为当前普通核，$V$ 为 $Q_{3t}(z)$ 的均匀概率，$\nu_{xy}$ 为总量 $G(x,y)$ 的实际桥，$T_E$ 为其中在 $E$ 的实际时间，初始平方预算为 $a_i=r_i^2$。写 $M_t=t^3 b_t$。

## 结论

除去 $\lambda$ 概率 $O(2^{-10N})$ 的表，同时对以上全部选择，
$$
 \boxed{\begin{aligned}
        \nu_{xy}\{\text{命中 }Q_t(z)\}
             &\lesssim G(x,V)G(y,V)/g_t ,\\
        \nu_{xy}\{\text{命中 }Q_t(z)\}
             &\lesssim M_t^{-1}\int T_{Q_{10t}(z)}\,d\nu_{xy}.
 \end{aligned}}                                                      \tag{1}
$$
令 $W_t=t^3 b_t^2$，则先有下列单向比较
$$
                 \boxed{\qquad W_t\lesssim W_R\quad(\sqrt R\le t\le R).\qquad}
                                                                    \tag{2}
$$
后一式对任意整数 $R$ 成立。对 (1) 可在扩大幂次后选更小的例外，允许相应地重取好表和常数。本页证明只需上述一个例外幂。

## 不要求第二枚外端正常

第一式即[两次线性化 (2)](aperture.md#分母与结论)，取 $r$ 为 $t$ 的一个充分小的固定二进比例。证明第二式先用 $2h$ 代替 $h$，允许向下多走一段。记 $g=g_t,\ b=b_t,\ d=b/g,\ \alpha=G(x,V),\ \beta'=G(y,V)$。先证
$$
           \frac1{M_t}\int T_{Q_t(z)}\,d\nu_{xy}
                          \gtrsim \frac{(\alpha\beta'/g)^2}{G(x,y)}.
                                                                    \tag{3}
$$
若 $\alpha\beta'=0$，第一式已给命中零，商相应作零。有正响应时两个端都与完整内区连通。以下移中心到零。按[合并同号端](collapse.md)的记号写
$$
      A_i=G(y,[i]),\qquad F_{ij}=G([i],[j]),\quad
      B_{ij}=C([i]+[j]-x-y),\quad H_i=C(2i-x-y).
$$
在 $Q_t$ 及其附近需要的辅助窗中，所有核心端有 $A_i\gtrsim\beta',\ G(x,[i])\gtrsim\alpha$，由[两个弱端的下盖](link.md#两个任意弱端)。两者不预设逐点上盖。取 $Q_t$ 内一个小固定比例盒 $B_0$ 和远窗 $S$，令 $q_i$ 为[局部二荷的门槛权](collapse.md#核心行与局部二荷)，支于 $B_0$ 的核心。该权满足[小盒权 (1)](carrier.md#结论)，在 $B_0$ 平均有正底。由该页 (2)，
$$
              \operatorname{av}_{B_0} q_i A_i\lesssim\beta' .
$$
故取充分大固定数 $D$，只保留 $A_i\le D\beta'$ 的 $q_i$ 仍有正的平均下界。

现在才取 $\theta$ 充分小，按边长 $\theta t$ 分格，至少一格 $B$ 上保留权的平均仍有固定正底。记这座格上的保留权为 $q'_i$。各次平均用 $|B|$ 归一。对 $q'_i,q'_j>0$ 的分离好对，指距离至少 $\delta t$ 且是[核心好对](collapse.md#核心行与局部二荷)，其中 $0<\delta\ll\theta$。则
$$
           q'_i\operatorname{av}_{j:\ \text{分离好对}}q'_j B_{ij}
                                      \lesssim H_i/d .              \tag{4}
$$
说明[一访合并 (4)–(6)](collapse.md#用本地一访合并一枚好对)在这里的改动，尤其不要求在辅助窗 $S$ 上有 $A_k$ 的逐点上盖。其式 (4) 原样成立，$S'$ 只删去非核心及与 $j$ 不好的伙伴。对 $k\in S'$，
$$
           K_i(j,k)\gtrsim g A_k/A_i,\qquad
           \operatorname{av}_{a\in S'} l_a K_i(a,k)
                           \lesssim g(1+A_k/A_i).
$$
第一式因 $F_{ij}\gtrsim g/\theta$，$F_{jk}\lesssim g$，$A_k/A_i\gtrsim_D1$，用四标签三角。第二式由同文 (2) 及普通行和。故在转置核使用[有向反平均值 (3)](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#两个方向)时，取**同行的比**，得到原来的 (5)，无需分别取分子最大值和分母最小值。回到正向核，分离好对 $j$ 上用 $q'_j$ 作中间权。该处 $A_j\lesssim_D A_i$，且 $F_{ij}\lesssim_\delta g$，所以 $K_i$ 的带权行平均至多 $C_\delta g$。得到 (4)。

对任意 $q'_i,q'_j>0$，可在 $B$ 中取同时与二者都是分离好对的 $w$，$q'_w$ 的总量至少 $c|B|$。用小盒平均上盖取 $\delta$ 充分小，再用逐点次幂上盖去掉两组稀疏坏伙伴。由四标签三角且 $A_i,A_j,A_w\asymp_D\beta'$，
$$
   B_{ij}\lesssim \operatorname{av}_{w:\ \text{两个分离好对}}
                                q'_w(B_{iw}+B_{jw}).
$$
于是按[定向数 Gram 内积](../../../ising-to-o-n/work/xy-cft/pole/gram.md#有限图内积)，
$$
 \begin{aligned}
        c(\alpha\beta')^2
        &\le \big(\operatorname{av}_i q'_i G(x,[i])G(y,[i])\big)^2\\
        &\le G(x,y)\operatorname{av}_{i,j}q'_i q'_j F_{ij}B_{ij}\\
        &\lesssim G(x,y)(g/d)\operatorname{av}_{i\in B}H_i.
 \end{aligned}
$$
末步先用刚得的三角，再用 $F$ 带权行和及 (4)。一次时间积分为 $\sum H_i/2$，从而证得 (3)。门槛 $D$ 先用整个 $B_0$ 选定，细格 $B$ 的选择在其后，故无须让每座细格都留下足够大的二荷权。

## 小尺度递推的底层

写 $P_t(z)=\nu_{xy}\{\text{命中 }Q_t(z)\}$，$I_t(z)=M_t^{-1}\int T_{Q_{10t}(z)}\,d\nu_{xy}$。由第一项及 (3) 有
$$
                       P_t(z)^2\lesssim G(x,y) I_t(z) .
$$
取固定大二次幂 $K>10(L+1)$，以半径 $t/K$ 的盒覆盖 $Q_t$，每座的 $(L+1)t/K$ 邻域都在 $Q_{2t}$。对每座读到该邻域的首次入口后用上式。按前缀 Cauchy，零阶重拼至多 $P_{2t}$，时间重拼至多 $C_K I_t$，因十倍小盒仍在大盒的十倍内且固定倍率 $M$ 可比。求和即得
$$
                P_t\lesssim_K \sqrt{P_{2t} I_t}.
$$
对每个固定 $\eta>0$，故 $P_t\le C_\eta I_t+\eta P_{2t}$。$P_{2t}$ 再以固定多座半径 $t/2$ 的盒覆盖，各座十倍盒在 $Q_{10t}$ 内，完整性有余量。其 $I_{t/2}$ 之和至多 $C I_t$。故若上一级各座已有 $P_{t/2}\le \Lambda I_{t/2}$，本级即可用 $C_\eta+C\eta\Lambda$。

底层 $t_0$ 取不小于 $R^{1/(2h)}$ 的首个二进档再放大固定倍数，以便所有调用都在已保证的范围。在所需区域所有 $a_i\ge R^{-20}$，除去 $O(R^{-10})$ 的表概率，由单点有界条件密度。首次到达 $i$ 的条件剩余时间均值为 $a_i/2$，用[单点换成一访](suture.md#在同一位置对两份条件概率各作一次标记)的带平方预算版本。故按单点求和，$\Lambda(t_0)\le C R^{23}$。选 $\eta$ 充分小使 $C\eta<2^{-60h}$，到 $R^{1/h}$ 以上时底层贡献已消去。有界的最初几档可以直接放大常数。上述中心的递归平移仅需再加固定倍的 $R$。证明了 (1)。

## 两桥相遇盒的个数

由[统一四阶亏损](board.md)及[分离相遇](link.md#同表的相遇)，取两条按 $\mathbf1_{Q_R}/(R^3\sqrt{g_R})$ 给端权的桥，条件于同表独立。取 $Q_{C R}$ 内的相遇位置，距全部端至少 $\delta R$，该事件有固定质量下界。可同时要求两条桥均不出 $Q_{C R}$，实际角图取 $Q_{(C+2)R}$ 自由盒。每座半径 $R^{1/2}\le t\le c R$ 的小格盒只计距中心至少 $\delta R/2$ 的端点。选 $c$ 充分小，十倍及完整邻域均可用 (1)。在每张好表上，单桥以此端权限制后有
$$
             \int T_{Q_{10t}(z)}\,d\nu\lesssim t^3 b_R,\qquad
                        P_t(z)\lesssim b_R/b_t .                   \tag{5}
$$
前式把一次标记补回全格。按[三点的格胞上盖](flank.md#给定表的窗口)，标记位置在任一 $R^{1/3}$ 小盒中平均均有 $C b_R$ 上盖，所需只是分离普通端与根、真三点上盖及[单表格胞估计](ledger.md#结论)，不用高斯秩一。端窗的普通端彼此可近。覆盖 $Q_{10t}$ 后即得前式。

以有界重叠的 $O((R/t)^3)$ 座盒覆盖，舍去坏表的代价由两桥总量一致二阶矩可略。于是有
$$
                  1\lesssim (R/t)^3 (b_R/b_t)^2=W_R/W_t .
$$
这给同一大盒中 $R^{1/2}\le t\le R$ 的单向比较。对小于此下限的格距**尚不能直接逐次相乘取得统一常数**，全部格距的严格幂仍需另证。


以相邻二进档补齐整数，只用真二荷的固定倍数比较。另由 (2)，任意固定 $\delta>0$ 下均有
$$
              W_t/W_R\lesssim_\delta(R/t)^\delta
                     \qquad(1\le t\le R).                          \tag{6}
$$
确实当 $t<\sqrt R$ 时用平方根逐段降到 $(t,t^2]$，总步数至多 $C+\log_2\log_2(2R)$，而 $R/t\ge\sqrt R$。特别 $b_t/b_R\lesssim_\delta(R/t)^{3/2+\delta}$，$M_R\gtrsim_\delta R^{3/2-\delta}$。若没有全尺度的严格正幂增长，则有 $R\to\infty,\ k\to\infty,\ 2^{-k}R\ge\sqrt R$，其间各档 $W_t\asymp W_R$。否则存在固定的 $k$，使每处充分大右端 $W_R\ge 2 W_{2^{-k}R}$，迭代即得严格正幂。违反处可每个 $k$ 先取充分大 $R$，再用 (2) 比较中间档。
