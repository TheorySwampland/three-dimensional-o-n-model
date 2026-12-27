# 一步增量和同水平通过之间的完整轨道

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[平静窗与角表](crossing.md#三类实际访问)，并用[局部输运 (2)](local.md#结论)、[整轨取等 (1)](../pairsector/flat.md#结论)。以下把只在一枚时刻趋零的导数接到全体伸缩不动场。对反复访问，另提取一条同时留在给定小邻域的真实伸缩轨道。下文的无连续统假设只用于最后的选择。

## 由一枚导数控制整轨

记 $Y_t$ 为实际场，$K$ 为磁场聚点全体，$F$ 为其中伸缩不动场。把 $M_k$ 在 $T_k$ 以前用 $M_k(T_k)$ 作常数延拓，两侧均有
$$
     |M_k|\le C,\qquad M_k'\ge-e_k,\qquad e_k=C e^{-\gamma k}.
$$
$L_k$ 如[平静窗](../selection/level.md#平静窗的极限读数)，为 $k$ 的仿射函数。取 $\alpha>0$ 充分小，使 $e^{4\alpha L_k} e_k^{1/2}\to0$，定义
$$
 \begin{aligned}
   K_\alpha(s)&=\tfrac\alpha2 e^{-\alpha|s|},&
   A_k(t)&=(K_\alpha*M_k)(t),&
   N_k(t)&=A_k'(t)+e_k .
 \end{aligned}
$$
这里 $A_k$ 只表示这份时间卷积。$N_k=K_\alpha*(M'_k+e_k)$ 非负，且
$$
       e^{-\alpha |u|}N_k(t)
              \le N_k(t+u)\le e^{\alpha |u|}N_k(t),\qquad
           |A_k(t)-M_k(t)|\le \alpha^{-1}(N_k(t)+e_k).              \tag{1}
$$
首式由核本身得到。为证次式，将 $|M_k(t+s)-M_k(t)|$ 上盖为两时刻间 $M_k'+e_k$ 的积分加 $|s|e_k$。再按 $K_\alpha$ 积分，单边核尾恰为该核除以 $\alpha$。这些积分有限，因每一长一区间上非负导数项的积分有共同上界。

令 $\nu$ 为[双标签的时间分布](../selection/transport.md#读数)，约定
$$
       2\int f(t+v)d\nu(v)=[\Sigma f]_t .
$$
定义
$$
 \begin{aligned}
        h_P(s)&=e'_{S_sP}(0+)-Z_{S_sP}(2),\\
        d(P)&=\pi\int K_\alpha(s)\int h_P(s+v)\,d\nu(v)\,ds .
 \end{aligned}
$$
这里 $S_s$ 是伸缩再归一，$e,Z$ 是有限直臂与完整条带率。由[整轨有限总增量 (1)](flow.md#量和次序)，$d$ 有界非负且下半连续。核有全支撑，$h_P$ 下半连续，由[整轨判别](../pairsector/flat.md#结论)有
$$
                   d(P)=0 \quad\Longleftrightarrow\quad P\in F .
$$
对 $k\to\infty,\ t_k\ge T_k+3L_k,\ Y_{t_k}\to P$，有
$$
              \boxed{\qquad \liminf_k N_k(t_k)\ge d(P).\qquad}       \tag{2}
$$
这里及下文都可取任意子列。

确实，在 $K_\alpha$ 卷积中用 $M_k'+e_k$ 的非负性只留 $|s|\le B$，$B$ 固定。局部输运可用任何固定充分小的臂长 $w>0$，因为开角已趋于零。删去非负项得
$$
 \liminf_k N_k(t_k)\ge
      \pi\int_{-B}^B K_\alpha(s)
              \int [e_{S_{s+v}P}(w)/w-Z_{S_{s+v}P}(2)]\,d\nu(v)\,ds ,
$$
这里用了[固定割线的全窗收敛](flow.md#总量与径向极限)。先按凹性送 $w\downarrow0$，再按非负性送 $B\to\infty$，即为 (2)。特别地，任一紧集 $K'\subset K\setminus F$ 上都有共同正的 $d$ 下界。

由 (1)、(2)，以下任一条件都迫使场极限在 $F$ 内，
$$
            A_k'(t_k)\to0
                \qquad\text{或}\qquad
            A_k(t_k+1)-A_k(t_k)\to0 .
$$
对第二项只须在 $[0,1]$ 上积分 (1) 的左式。反向，每个 $P\in F$ 都是这样一列场的极限。对固定 $k$ 沿 $P$ 的任一实现列，$M_k$ 在每个有界偏移内与 $m(P)$ 的差的上极限至多 $C e^{-\gamma k}$，见[不动场上的全部实现 (4)](../selection/critical.md#从几乎处处到整个支撑)。按 $|K_\alpha'|\le\alpha K_\alpha$，先截尾再放大，就有 $|A_k'|$ 的同阶上盖。按 $k$ 取对角即可。因此按单枚导数定义的[等式场集合](../isolation/passage.md#轨道和角势)现在正是 $F$。

当 $A_k'(t_k)\le e_k^{1/2}$ 时，还有
$$
            \operatorname{osc}_{t_k+[-L_k,L_k]} M_k\longrightarrow0,
                      \qquad A_k(t_k)\longrightarrow m(P).
                                                                    \tag{3}
$$
由 (1) 在窗内一致有 $N_k\le2e^{\alpha L_k} e_k^{1/2}$，故 $A_k$ 的振幅及 $|M_k-A_k|$ 均趋零，结论用[平静窗 (3)](../selection/level.md#平静窗的极限读数)。特别在 $A_k$ 从较高处首次达到指定水平时，无需后退 $2L_k$ 即可识别场与势值。若只知道导数趋零，(2) 仍识别不动场，此处没有把 (3) 的势值结论也用于任意慢的趋零。

## 在同一条访问中留下非静止的整轨

称 $V$ 为场律空间的开集。设有一列晚期实段 $[a_i,b_i]$，其中所有实时间样本都在 $V$ 内，两端趋于不同的 $P,Q\in F$。在 $K\cap\overline V$ 中，以下两项至少一项成立。

* 有一非退化连通紧集含于 $F$ 中。
* 有一场 $R\in K\setminus F$，其整条伸缩轨道在 $K\cap\overline V$ 中。若第一项不成立，则两端都收敛到单个不动场，
  $$
       R_\pm=\lim_{t\to\pm\infty}S_tR,\qquad
       m(R_+)-m(R_-)\ge\pi\int_{\mathbb R} h_R(s)\,ds>0 .
                                                                    \tag{4}
  $$
  不要求 $R_-,R_+$ 正好为原来指定的 $P,Q$。

确实，若所有时刻到 $F$ 的距离一致趋零，取整段样本集的 Hausdorff 极限，因实轨连续得到第一项。亦可只取整数样本，首末各向内取整，因极限不动，端点极限不改，相邻步长一致趋零，故仍有第一项。否则取距 $F$ 有固定正下界的时刻 $s_i$ 并取极限 $Y_{s_i}\to R$。到两端的时间都趋无穷，否则由[有界偏移](../fixed/past.md#整段取等与纯不动场)将有 $R=P$ 或 $Q$。每个固定偏移的极限就是 $S_tR$，故整轨留在所述闭集内。

在 $S_tR$ 的任一端，聚点集均为非空连通紧集，因为它是嵌套闭尾部的交。[整轨总增量](flow.md#量和次序)和下半连续性给每个端点聚点 $S$ 都有 $h_S\equiv0$，故在 $F$ 中。若第一项不成立，每端只能有一点。由[过去极限 (5)](../selection/critical.md#过去的极限点)，$m(R_-)=\lim_{t\to-\infty}m(S_tR)$，未来端用[上半连续性](potential.md#结论)有 $m(R_+)\ge\lim_{t\to+\infty}m(S_tR)$。严格增量用 $R\notin F$ 及 (2) 中的整轨判别。这就给 (4)。整个论证不用假设 $m$ 在 $K$ 连续。

若所用段在 $T_{k_i}+5L_{k_i}$ 以后，取 $s_i$ 为整数，另有
$$
 \liminf_i\big(A_{k_i}(s_i+1)-A_{k_i}(s_i)\big)
                       \ge \frac{1-e^{-\alpha}}{\alpha}\,d(R)>0.    \tag{5}
$$
取整数时，可直接在整数样本中检验距 $F$ 的下界，若不存在即得第一项。对使用 (4) 的实段，只须原有整数样本都落在给定不动点 $P_0$ 的充分小邻域中。确实可取开邻域 $W\ni P_0$，使所有充分晚的 $Y_n\in W$ 在接下来一单位时间均留在 $V$ 内。这是 $S_tP_0=P_0$ 对 $0\le t\le1$ 及紧性的结果。首末时刻向内取整即可。

## 任意小的严格上升

若 $F$ 不含非退化连通紧集而 $K$ 非单点，则[三类访问](crossing.md#三类实际访问)只剩第三项。于是对其中每个 $q$ 和 $P\in C_q$，存在一列 $R_j\in K\setminus F$ 满足
$$
 \boxed{\begin{gathered}
            \sup_{t\in\mathbb R} d_{\rm law}(S_tR_j,P)
                                          \longrightarrow0,\\
     0<\pi\int_{\mathbb R} h_{R_j}(t)\,dt
                      \le m(R_{j,+})-m(R_{j,-})\longrightarrow0 .
 \end{gathered}}                                                     \tag{6}
$$
这里 $d_{\rm law}$ 表场律距离。取 $V_j$ 为 $P$ 的缩小邻域，在相应 $W_j$ 内选两枚顺次读出的不同场，用 (4) 即可。最后一项趋零只用 $m$ 在 $F$ 上连续。更一般地，对任何按序有限组不同场，相邻两点之间各有一条上述整轨，在充分晚的同一批表上各有 (5) 的一步。只须对有限个样本间隙同时取子列。这里没有证明各条整轨彼此不同。

设 $F_*$ 是 $F$ 中允许 (6) 的点。故在 $F$ 不含非退化连通紧集时，若每个非空开区间内总有非第一纲的水平 $q$ 使 $F_*\cap F_q$ 至多可数，则 $K$ 只可能为单点。也可以对每个候选 Cantor 集只找一个点，其任一充分小的固定邻域内不能容纳整条非静止伸缩轨道。这样只须检验真实磁聚点上的伸缩作用，局部排除仍未证明。
