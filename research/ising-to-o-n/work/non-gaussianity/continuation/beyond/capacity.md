# 有任意分岔的树分隔，按最深公共祖先控制单泡

**研究推导，待复核。** [路径宽度证明](../further/foursite.md)用了一维可和卷积。若每张分隔层后都有任意多条分支，沿树把几何核直接相加会付分支数。以下给一类分隔树上的单泡下界，不付这个代价。只须分隔点对沿每条枝衰减，可以在同一深度有大量弱相关的分隔点，不限同层点之间的相关比值。核心是探针的加权平方和 (4)，其权允许两个分隔点的二点很小。

## 设定

有限连通铁磁单位球面图，零场，固定整数 $N\ge3$，单点均匀概率，正边指数为 $J_{ij}s_i\cdot s_j$。写
$$
 G_{ij}=\mathbb E(s_i\cdot s_j),\quad M_f=\sum_i f_i s_i,\quad
 J(f)=\tfrac12\big[(N+2)(f^\top Gf)^2-N\mathbb E|M_f|^4\big].
$$
取一棵有限有根树。每个图顶点可在一个非空连通节点集出现，相邻顶点的出现集相交。在树节点 $w$ 出现的图顶点是 $S_w$。在其出现集内给每个图顶点任指定一个标签。$T_w$ 表标签在 $w$ 或其后代的图顶点集合。令 $w\preceq v$ 表示 $w$ 为 $v$ 的祖先，允许相等，$d(w,v)$ 为树距离。假定
$$
    |S_w|\le k,\qquad
    \max_{a\in S_w,b\in S_v}G_{ab}\le\psi_{d(w,v)}
          \quad(w\preceq v),\qquad
    \sum_{m\ge0}\psi_m^2\le A,\quad\psi_0=1.                        \tag{1}
$$
空集最大值取零。则有
$$
 \boxed{\displaystyle
    \left(\sum_i h_i (Gf)_i^2\right)^2
          \le C_{N,k,A}\, J(f)\sum_{i,j}h_i h_j G_{ij}^2,
                         \qquad f,h\ge0 .}                          \tag{2}
$$
事实上，若只知某个固定间距 $d_0\ge1$ 的上界小于 $1/k$，隔 $d_0$ 层用一次下述 (3)，即可得几何衰减。这里允许同时扩大图和树，要求上述参数一致。也可以对不连通图逐分量应用该结论后用 Cauchy 合并，因独立时 $J$ 可加。

回顾[分隔和刚性输入](../further/foursite.md#输入与带外部点的归纳)。若 $w$ 在 $i,j$ 的标签间路径上，或在任一含 $i$ 的层到任一含 $j$ 的层间的路径上，则
$$
        G_{ij}\le\sum_{a\in S_w}G_{ia}G_{aj}.                       \tag{3}
$$
确实，图路径上各点的出现集之并连通，故必有点出现于 $w$，用普通桥并界即可。取非负窗时可求和。对 $F,H\ge0$，[双窗估计 (10)](../further/foursite.md#另一条双窗估计任意图及小分隔集)给
$$
    d_*(F,H)\ge c_N(GF)_a^2(GH)_a^2
                \quad\text{对任一 }a,\qquad d_*(F,F)=J(F).
$$
且 $d_*$ 对两个变量分别超可加。以下 $C$ 可随 $N,k,A$ 变化。

## 探针在树上的加权平方和

定义同层上的矩阵和一笔按最深公共祖先分开的费用
$$
 H_w(a,b)=\sum_{i\in T_w} h_i G_{ia}G_{ib}\quad(a,b\in S_w),
 \qquad B_w^2=\sum_{i,j:\,i\wedge j=w} h_i h_j G_{ij}^2,
$$
$i\wedge j$ 表两个标签的最深公共祖先。对角也按此约定。则
$$
  \boxed{\displaystyle
        \sum_w\sum_{a,b\in S_w}\frac{H_w(a,b)^2}{G_{ab}}
                         \le C\sum_w B_w^2 .}                        \tag{4}
$$
对给定的 $a,b,w$，在[二点势估计 (1)](../next/maximum.md#任意有限分量的二点势极大值估计)取探针 $h\mathbf1_{T_w}$，得
$$
      \frac{H_w(a,b)^2}{G_{ab}}
        \le C\sum_{i,j\in T_w} h_i h_j G_{ai}G_{ij}G_{jb}.
$$
将右端按 $v=i\wedge j$ 分开，则 $w\preceq v$。设 $m=d(w,v)$。第 $v$ 项 Cauchy 后至多为
$$
     B_v
       \left(\sum_{i\in T_v}h_iG_{ai}^2\right)^{1/2}
       \left(\sum_{j\in T_v}h_jG_{bj}^2\right)^{1/2}
        \le k \psi_m^2 B_v \sum_{c\in S_v} H_v(c,c).
$$
末步对两个平方和分别用 (3) 及 (1)。固定 $v$ 后每个 $m$ 至多一个祖先，所以对全部 $w,a,b$ 求和至多为
$C\sum_v B_v\sum_c H_v(c,c)$。此式用 Cauchy 后的第二因子由 (4) 左端的对角部分开方控制，即得 (4)。这一估计并未向整个子树反复索取 $B^2$。

## 子树的内外两个势

令 $f_w=f\mathbf1_{T_w}$，写
$$
     y_{w,a}=(G f_w)_a,\qquad t_{w,a}=(G(f-f_w))_a .
$$
将证明
$$
  \boxed{\displaystyle
      \sum_w\sum_{a\in S_w}
          (y_{w,a}^4+y_{w,a}t_{w,a}^3)\le C J(f).}                 \tag{5}
$$

选正整数 $m$ 使 $\eta=\psi_m$ 足够小，只依赖 $k$，可取 $m\le C(k,A)$。写 $F_m(w)$ 为距 $w$ 恰为 $m$ 的后代，令
$$
  L_w=J(f_w)-\sum_{v\in F_m(w)}J(f_v),\qquad
  f_* = f_w-\sum_{v\in F_m(w)} f_v .
$$
由超可加，$L_w\ge J(f_*)\ge0$。在第 $m$ 层及以后，各节点有唯一的上溯 $m$ 步祖先，故 $\sum_w L_w\le m J(f)$，因为前 $m$ 层中每层的 $J(f_w)$ 之和至多 $J(f)$。

固定 $a\in S_w$，把 $y=y_{w,a}$ 分成来自 $f_*$ 和各个 $f_v$ 的贡献。若 $f_*$ 贡献至少 $y/2$，单点四次下界给 $y^4\le C_N L_w$。若每份都不超过 $y/2$，由累加到首次达到 $y/4$ 可将这些整份分成两组，组源 $F,H$ 各有至少 $y/4$ 的贡献。于是 $L_w\ge 2d_*(F,H)\ge c_N' y^4$。最后若某个 $f_v$ 贡献至少 $y/2$，由 (3) 在 $v$ 分隔，
$$
    y^4\le16\eta^4 k^3 \sum_{b\in S_v} y_{v,b}^4.
$$
故三种情形合并对 $a,w$ 求和，得到
$$
   \sum_{w,a} y_{w,a}^4
       \le C m J(f)+16 k^4\eta^4\sum_{v,b}y_{v,b}^4 .
$$
选 $\eta$ 足够小吸收，证毕 (5) 第一项。

对第二项由 (3) 沿每隔 $m$ 层的分隔，先将 $\psi_l$ 换成几何上界 $C q^l$，$0<q<1$。具体地从距起点 $m$ 的层开始分隔，每步付至多 $k\eta<1$。对任意节点 $v$ 和 $b\in S_v$，按 $v$ 和外源标签的最深公共祖先 $w$ 分组。只对该组用 (3) 在 $w$ 分隔，再加大组源为 $f_w$，有
$$
   t_{v,b}\le\sum_{w\prec v}\sum_{a\in S_w}G_{ab}y_{w,a},
 \qquad
   t_{v,b}^3\le C\sum_{w\prec v}\sum_{a\in S_w}
                          q^{d(w,v)}G_{ab}y_{w,a}^3 .
$$
末步为加权 Hölder，给每项分配 $q^{d(w,v)/2}$ 的权，这些权和有界，再用 $G_{ab}^2\le C q^{2d(w,v)}$。另一方面，对 $w,a$ 和每个 $l\ge1$，
$$
 \sum_{v\in F_l(w)}\sum_{b\in S_v} G_{ab} y_{v,b}
       \le k \sum_{v\in F_l(w)} (G f_v)_a
       \le k y_{w,a}.
$$
第一步是[单点传递](../../../dimer-hit/pin.md#单点条件均值和剩余项)，第二步是同代子树互不相交。乘回 $y_{v,b}$ 后求和几何级数，(5) 第二项由第一项得证。

## 合并

对 $i\in T_w$，记 $z_{i,w}=\sum_{j:\,i\wedge j=w}G_{ij}f_j$。在 $w$ 用 (3) 有
$$
   z_{i,w}\le\sum_{a\in S_w}G_{ia} y_{w,a},\qquad
   \sum_{v\prec w}z_{i,v}=(G(f-f_w))_i
                  \le\sum_{b\in S_w}G_{ib} t_{w,b}.
$$
$(Gf)_i$ 是沿其祖先的 $z_{i,w}$ 之和。展开平方，按两个祖先中更深的一个记账，得
$$
   \sum_i h_i (Gf)_i^2
      \le \sum_{w,a,b}H_w(a,b)y_{w,a}(y_{w,b}+2t_{w,b}).
$$
用 (4) 作 Cauchy 后只须限制
$\sum_{w,a,b} G_{ab} y_{w,a}^2(y_{w,b}^2+t_{w,b}^2)$。
前项由 (5) 即得。后项利用 $G_{ab}y_{w,a}\le y_{w,b}$ 和 $0\le G_{ab}\le1$，
$$
    G_{ab}y_{w,a}^2 t_{w,b}^2
          \le (y_{w,a}^4)^{1/3}
                    (y_{w,b}t_{w,b}^3)^{2/3}.
$$
再用 (5)，即得 (2)。这一步利用了 (4) 中的 $1/G_{ab}$，不需要同层两个分隔点的相关有正下界。

## 具体图类

先假定各图点被分到一棵树的互不相交的非空组 $P_w$，组内至多 $K$ 个点，组间边只接树上的相邻两组。每对相邻组之间的所有耦合之和至多为 $C$。允许任意多子组，组内耦合可任意大。取 $S_w=P_w\cup P_{\mathrm{parent}(w)}$（根省去父组），$k=2K$。

沿任一条组路径积分掉各旁支，得到整组自旋的非齐次 Markov 链。每次从上一组向下一组传递，条件律相对去掉这两组的连边后下一侧的自由边缘，密度为 $\exp(\sum_{\rm 跨组}J_{ij}s_i\cdot s_j)$ 再归一化，故至少为 $e^{-2C}$。每步将有界函数的振幅（上确界减下确界）乘至多 $1-e^{-2C}$，从而距 $m$ 组的两点有 $G_{ij}\le 2N(1-e^{-2C})^m$，对每个坐标用零场中心化即可。两张 $S$ 间组距离至少为它们在树上的距离减一。故 (1) 成立，得到与树的分支数和深度无关的 (2)。

特别地，**树宽、最大度数和最大边强都有固定上界**时有统一的 (2)。为自足，这里给出构造所需分组的一种粗界。取连通图，设树宽至多 $k_0-1$，最大度数至多 $\Delta$，可令 $\Delta\ge1$。在任一诱导子图和任意非负顶点权下，都有大小至多 $k_0$ 的分隔集使余下每个连通分量的权至多原权的一半。确实，将各点权转移到其出现树中的某个标签，选树上加权重心层并删去该层全部顶点即可。重心可从任一节点沿超过一半总权的方向移动，必不回头。

取整数 $d$ 使 $2^d\ge2\Delta$，固定 $M=4\Delta(2^d-1)k_0+2$。逐个递归处理剩下的连通分量 $U$，已知 $U$ 的外邻只在父组，$U$ 中有外邻的点集 $F$ 大小至多 $M$。初始时令 $F$ 为任一单点。以 $U\setminus F$ 内每个点连往 $F$ 的边数为权，权和至多 $\Delta M$。在 $U\setminus F$ 做 $d$ 轮上面的平衡分隔，在第 $j$ 轮只分隔权超过 $\Delta M/2^j$ 的分量，$1\le j\le d$。每轮以后最大权至多 $\Delta M/2^j$，而本轮这样的分量少于 $2^j$。故至多用 $2(2^d-1)$ 个分隔集。把所有分隔点和 $F$ 合并成当前组，大小有固定上界。余下每个分量中有外邻的点数至多
$$
             \Delta M/2^d+2\Delta(2^d-1)k_0\le M.
$$
递归成立。每个非初始分量在产生时均邻接当前组，故其 $F$ 非空，过程终止。组间边只接父子组，单对组间总耦合有界，满足前段条件。

这包括由有限截面小图沿任意有限树拼成的分岔网络，例如沿满二叉树给每个节点放两个点，在每个父子对之间匹配两条边，每个组内两点另以边相连。边强可处处相同且严格正，层与层之间没有单点接缝。对于三维临界立方格，(1) 的固定宽度假设仍然不满足。若希望直接用真实的大分隔面，需在 (3) 的和及 (4)、(5) 中同时降低对分隔层大小的依赖。本页没有得到任意三维临界尺度的一致四点亏损。

## 有符号探针，两个独立副本在分隔处的投影

对上一节的互不相交分组 $P_w$，仍假定每对父子组的跨组总耦合至多 $C$，每组至多 $K$ 个点。若还有
$$
              \min_{w,\,a,b\in P_w} G_{ab}\ge\gamma>0 ,
$$
则 (2) **允许 $h$ 为任意实列**，常数只依赖 $N,K,C,\gamma$。这给[单点拼接上的带号估计](../../../large-charge/blockbubble.md)以外的一类例子，允许整组传递而没有共同接点。下文标签取顶点所在的组，(5) 对 $S_w=P_w\cup P_{\mathrm{parent}(w)}$ 成立。

先给一个条件一阶矩界。删去一对邻组间的边后，分开的两侧记作 $U,V$，记跨边为 $pq$，$p\in P_w\subset V$，$q\in U$。用 $G^U$ 表删边后的自由相关。对 $j\in U$ 有
$$
 \left\|\mathbb E[s_j\mid s_{P_w}]\right\|_\infty
       \le c_{N,C}\sum_{pq}J_{pq}G^U_{jq}
       \le c'_{N,C}\sum_{p\in P_w}G_{jp}.                         \tag{6}
$$
为证首步，给定 $s_{P_w}$，在 $U$ 的自由律上展开跨边指数。分母至少为 $e^{-C}$。在第 $n$ 项估计分子坐标时利用
$$
  \left|\mathbb E_U s_j^\alpha\prod_{\ell=1}^n s_{q_\ell}^{b_\ell}\right|
     \le \sum_{\ell:\, b_\ell=\alpha} G^U_{j q_\ell}/N .
$$
确实，给定除 $\alpha$ 以外的各坐标，余下符号是边强为
$J_{ij}|s_i^\alpha s_j^\alpha|$ 的零场 Ising。将每边因子写成
$e^{-\lambda}+(e^\lambda-e^{-\lambda})\mathbf1_{\{\sigma_i=\sigma_j\}}$
后，在所选等号边的连通分量上独立赋均匀符号。符号乘积平均非零要求 $j$ 的分量中还有某个 $\alpha$ 插入，按该处并界并只保留这两处的绝对值，重新平均即得。允许同点插入。于是提出一条跨边后其余绝对级数用 $\sum_{n\ge1}(NC)^{n-1}/(n-1)!$ 控制。至于次步，用两侧自由律展开 $G_{jp}$ 的分子，每项非负，因展开内部边后任一点的任一坐标奇矩消失，偶次单项式非负。保留恰有一条跨边且端点为 $p$ 的项，分母至多 $e^C$，得
$G_{jp}\ge e^{-C}\sum_q J_{pq}G^U_{jq}/N$。这证明 (6)。

取独立副本 $s'$，记
$$
  A_i=s_i\cdot s_i',\qquad \mathcal P_w=\sigma(s_{P_w},s'_{P_w}),
 \qquad R_w=\mathbb E\!\left[\sum_{i\in T_w}h_i A_i\mid\mathcal P_w\right].
$$
对 $w$ 的儿子 $v$ 令 $R_{v:w}=\mathbb E[R_v\mid\mathcal P_w]$。有
$$
 \sum_w\|R_w\|_2^2
       \le \frac{e^{8C}}{N}\sum_{i,j}h_i h_j G_{ij}^2 .            \tag{7}
$$
确实按父先子后的任一顺序揭示各组，$\sum_i h_i A_i$ 的条件期望鞅差恰为根的 $R_{\rm root}$ 和每条父子边的 $R_v-R_{v:w}$，因未揭示各子树给定父组后相互独立。每个儿子组给定父组的律，相对其无条件边缘密度至少为 $e^{-8C}$。这是因为单副本给定父组的律相对断边后自由边缘密度在 $[e^{-2C},e^{2C}]$，其平均也在同一范围。由方差是与常数的最小均方差，鞅差方差至少为 $e^{-8C}\|R_v\|_2^2$，而 $\mathbb E A_i A_j=G_{ij}^2/N$。这给出 (7)。

为保留 $h$ 的抵消，取单副本条件向量
$$
  Y_w=\mathbb E[M_{f_w}\mid s_{P_w}],\qquad
  Q_w=\mathbb E[M_{f-f_w}\mid s_{P_w}],\qquad
  Y_{v:w}=\mathbb E[M_{f_v}\mid s_{P_w}].
$$
记 $D_w(Y)=Y\cdot Y'+Y\cdot Q_w'+Q_w\cdot Y'$，撇号表示在第二副本计算。则有精确求和式
$$
\begin{split}
 \frac1N\sum_i h_i(Gf)_i^2
   ={}&\sum_w\mathbb E[R_w D_w(Y_w)]\\
     &+\sum_{w\to v}\mathbb E\!\left[
             R_{v:w}\{D_w(Y_w-Y_{v:w})-D_w(Y_w)\}\right].
\end{split}                                                        \tag{8}
$$
为见此式，固定 $i$ 并沿其标签的祖先链按合并一节的 $z_{i,w}$ 展开平方，节点 $w$ 收到 $z_{i,w}^2+2z_{i,w}(G(f-f_w))_i$。若 $i$ 属于 $P_w$，这正是 $N\mathbb E[A_iD_w(Y_w)]$。若 $i$ 在儿子 $v$ 的子树，则 $z_{i,w}=(G(f_w-f_v))_i$，故对应项为
$N\mathbb E[A_iD_w(Y_w-Y_{v:w})]$。此处用到两副本独立、旋转不变和给定本组后 $i$ 与外部源条件独立。对 $i$ 求和，把共同项提出并将子树条件期望写成 $R_{v:w}$，即得 (8)。

令 $y_w=\sum_{a\in P_w}y_{w,a}$，$t_w=\sum_{a\in P_w}t_{w,a}$，$y_{v:w}=\sum_{a\in P_w}(G f_v)_a$。由 (6) 分枝使用及组内直接项，
$$
 \|Y_w\|_\infty\lesssim y_w,\qquad
 \|Q_w\|_\infty\lesssim t_w,\qquad
 \|Y_{v:w}\|_\infty\lesssim y_{v:w},\qquad
 \sum_{v:\,w\to v}y_{v:w}\le y_w .
$$
于是 (8) 的第一行按节点的系数至多为常数乘 $y_w(y_w+t_w)$，第二行按边的系数至多为常数乘 $y_{v:w}(y_w+t_w)$。由单点传递 $y_{w,a}\ge\gamma y_w/K,\ t_{w,a}\ge\gamma t_w/K$ 对每个 $a\in P_w$ 成立，因此 (5) 给
$$
 \sum_w y_w^2(y_w+t_w)^2
       \lesssim\sum_w(y_w^4+y_w t_w^3)\lesssim J(f).
$$
按边的系数平方和满足同一界，因为同父各 $y_{v:w}$ 平方和至多为 $y_w^2$。最后在 (8) 用 Cauchy、$\|R_{v:w}\|_2\le\|R_v\|_2$ 及 (7)，即得带号版。这里的 $\gamma$ 仅用于最后的组内比较，前文非负探针结论无此条件。
