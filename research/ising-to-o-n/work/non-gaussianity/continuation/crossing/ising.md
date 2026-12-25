# 无界分隔层上的单泡估计

**研究推导，待复核。** 把[四流稿](../ising/four.md#余下的准确问题)中同窗、非负探针的 Ising 型单泡下界从自由块传到一棵树上。允许每块有任意多个边界点，每个界面任意秩，块之间没有公共割点。代价是每块向外的耦合总量有界。证明有两个额外输入。一是用六阶混合累积量控制任意一次加边时四阶亏损的相对变化。二是处理分支之间的交叉项时给二点势不等式换探针，使一个因子保留完整子树，另一个因子只计入一层。这样可同时避免界面大小和树的分支数损失。

## 定理

有限零场铁磁单位球面图，单点均匀概率，边作用 $J_e s_i\cdot s_j$，$0\le J_e<\infty$，整数 $N\ge3$。记
$$
 \begin{aligned}
 X_i&=\sqrt N\,s_i^1,\qquad G_{ij}=\mathbb E X_iX_j=\mathbb E(s_i\cdot s_j),\\
 M_f&=\sum_i f_i s_i,\qquad
 J(f)=\tfrac12[(N+2)(f^\top Gf)^2-N\mathbb E|M_f|^4]
        =-\tfrac{N+2}6\kappa_4(X_f),\\
 B(h)^2&=\sum_{i,j}h_i h_j G_{ij}^2 .
 \end{aligned}
$$
最后一个累积量等式由旋转不变性得到。称单泡常数至多为 $C$，若
$$
    \left(\sum_i h_i(Gf)_i^2\right)^2\le C\, B(h)^2 J(f)
                              \qquad(f,h\ge0).                        \tag{1}
$$

以一棵有限有根树为指标，把顶点划分成互不相交的非空块 $P_w$。不同块之间的正边只连父子块。假定

* 每块的自由诱导子图有单泡常数至多 $C_0$。
* 对每块 $P_w$，恰有一端在该块的边强之和至多为 $L$。

则整图有单泡常数至多 $C(N,C_0,L)$。**不要求 $L$ 小**，也不限制树深度、每块大小、内部边强、块与块之间的边数或各块内的最小相关。

沿用[树分隔稿的输入](../beyond/capacity.md#设定)。非负 $F,H$ 有分别超可加的交叉亏损 $d_*(F,H)$，满足
$$
 d_*(F,F)=J(F),\qquad d_*(F,H)\ge c_N(GF)_a^2(GH)_a^2
                       \quad\text{对任意单点 }a.                     \tag{2}
$$
尤其 $J$ 超可加，$\|Gf\|_\infty\le C_N J(f)^{1/4}$。记 $G(f,g)=f^\top Gg$。同一篇稿用的[二点势估计](../next/maximum.md#任意有限分量的二点势极大值估计)给非负 $a,b,r$
$$
  \left(\sum_i r_i (Ga)_i(Gb)_i\right)^2\le
       C\,G(a,b)\sum_{i,j} r_i r_j (Ga)_i G_{ij}(Gb)_j .            \tag{3}
$$

## 加边时四阶亏损的相对界

在任意这样的有限图上，有
$$
       |\partial_{J_e}J(f)|\le C_N J(f)\qquad(f\ge0).                \tag{4}
$$
常数与 $e$ 两端的位置、已有边强和图均无关，端点重合时导数为零。

先取 $Z$ 为含源的配分。在每个点沿实向量 $(x_0,x')$ 插入
$-\mathrm i x_0 X_i+x'\cdot\sqrt N(s_i^2,\ldots,s_i^N)$，
称逐点 $x_0\ge |x'|$ 的方向为锥方向。对方向 $v$ 写
$$
 p_k(v)=-\frac1{(k-1)!}\,\partial_v^k\log Z(0),\quad k=2,4,6 .
$$
[实锥稳定逼近](../../../continuity/cone-source.md#实铁磁图)及[有理对数导数](../further/curvature.md#重复一个边界方向)给锥方向 $v,u$ 上
$$
 0\le p_6(v)\le p_4(v)^{3/2},\qquad
 0\le \partial_u p_4(v)\le
             4\sqrt{p_4(v)}\,[-\partial_v\partial_u\log Z(0)].       \tag{5}
$$
这里左边的 $\partial_u p_4(v)$ 是把方向 $v$ 换成 $v+t u$ 后对 $t$ 求导。确实在实稳定多项式逼近 $P$ 上，$p_k(v)$ 是 $P(sv)$ 的所有根按重数取倒数 $k$ 次幂之和，第一式随即成立。函数 $\partial_u\log P(sv)$ 的虚部在上半平面非正，故除 $A-Bs$、$B\ge0$ 外只有简单分式 $w_\alpha/(s-\alpha)$，$w_\alpha\ge0$，极点是上述实根。于是方向导数是 $4\sum w_\alpha/\alpha^4$，由 $\alpha^{-2}\le\sqrt{p_4(v)}$ 即得第二式。可先取内锥再连续到边界，最后在原点非零的邻域取逼近极限。

设 $f\ne0$，齐次化至 $J(f)=1$，以 $v=(f,0)$ 表相应纯时间方向。由 (2) 有 $\sup_i G(f,i)\le C_N$。考虑在任意两个点 $a,b$ 同时沿锥方向 $u_1,u_2$ 加源，每个方向仅支在相应点且时间分量为一。对 $0\le t_1,t_2\le1$，有
$$
         p_4(v+t_1u_1+t_2u_2)+p_6(v+t_1u_1+t_2u_2)\le C_N.
$$
因为 $p_4(v)=1/(N+2)$，(5) 右边方括号在此单位方形对 $u=u_1,u_2$ 均由 $C_N$ 控制，直接用二点旋转对称性和 $G_{ij}\le1$ 即得。积分 $\sqrt{p_4+\epsilon}$ 的导数，送 $\epsilon\downarrow0$，再用第一式。固定次数的二元多项式在单位方形有界，其系数也有界，例如在等距网格插值。因此对任意颜色 $\alpha$ 有
$$
 \left|\kappa(X_f,X_f,X_f,\sqrt N s_a^\alpha)\right|
 +\left|\kappa(X_f,X_f,X_f,X_f,\sqrt N s_a^\alpha,\sqrt N s_b^\alpha)\right|
   \le C_N .
$$
这里纯时间插入乘 $\mathrm i$，纯空间插入用两个时间分量为一、空间分量相反的锥方向相减再除二。所需系数分别是 $p_4$ 的 $t_1$ 项与 $p_6$ 的 $t_1t_2$ 项。

令 $A=\sqrt N s_a^\alpha,\ D=\sqrt N s_b^\alpha$。对 $\kappa_4(X_f)$ 作边强微分，贡献是下式对颜色取平均，
$$
 \kappa(X_f^{[4]},A,D)+4\kappa(X_f,A)\kappa(X_f^{[3]},D)
                       +4\kappa(X_f,D)\kappa(X_f^{[3]},A) .
$$
方括号表独立槽位。确实在 $tX_f$ 倾斜的律中把 $\mathbb E_t AD$ 写成协方差加两均值之积，取四阶导数，零场奇矩消失。上面的界与 (2) 证明 (4)，再按齐次性还原。对非零 $f\ge0$ 始终有 $J(f)>0$，故积分得改变总边强绝对量 $L$ 时 $J(f)$ 至多相差 $e^{C_N L}$ 倍。

## 总强有界的加边与跨割

先给出局部结论。在任何图上增加总强至多 $L$ 的边，若原图对某一对 $f,h\ge0$ 有 (1)，则新图对这一对也有 (1)，常数只依赖原常数、$N,L$。下文 $C$ 允许这三项依赖。沿直线插值，写 $G_t,J_t,B_t$ 为当前量。对 $t\le1$，
$$
             G_t(i,j)\le e^L G_1(i,j).
$$
确实分母增长至多 $e^L$ 倍，未归一的分子展开各边后系数非负，因球面奇坐标矩消失而偶坐标矩非负。加一条边 $ab$ 的微分满足
$$
 |\partial_{J_{ab}} G_t(i,f)|\le C_N
   \left[G_t(i,f)+G_t(i,a)G_t(b,f)+G_t(i,b)G_t(a,f)\right].
$$
分母项直接估计，分子四矩的每一颜色读数由全部同色四矩控制，因旋转不变的三种配对系数非负。再用[单色偶矩的配对上界](../next/bubble.md#任意源和权的低精度展开)及 $G_t(a,b)\le1$ 即得。由半正定性
$$
             \sum_i h_i G_t(i,a)^2\le B_t(h)
$$
（取 $G_t$ 的单位 Gram 向量 $v_i$，在 $v_a$ 上测 $\sum h_i v_i v_i^\top$，该矩阵的 Hilbert–Schmidt 范数是 $B_t$）。令 $Q_t=\|\sqrt h G_t f\|_2$，根号按点乘。故由 (2)、(4) 有
$$
     Q_t\le Q_0+C L\int_0^t\left[ Q_s+B_1(h)^{1/2}J_1(f)^{1/4}\right]ds .
$$
原图 (1)、(4) 与 $B_0\le e^L B_1$ 控制首项，Gronwall 给出局部结论。特别地，取切断某块全部外边的图为原图，$f,h$ 同支在该块时可直接用自由块的单泡估计，故已得**全图律下的逐块 (1)**。

另取任意划分 $U,V$，跨边总强至多 $L$。写边强为 $J_{ab}$（$a\in U,b\in V$），$l_a=\sum_b J_{ab},\ l_b=\sum_a J_{ab}$。构造矩阵
$$
    \mu(a,b)=J_{ab}+l_a l_b,\qquad \sum_{a,b}\mu(a,b)\le L+L^2 .
$$
则有
$$
         G_{ij}\le C\sum_{a\in U,b\in V}\mu(a,b)G_{ia}G_{bj}
                                    \quad(i\in U,j\in V).            \tag{6}
$$
按[条件一阶矩界 (6)](../beyond/capacity.md#有符号探针两个独立副本在分隔处的投影)的做法，在两侧自由律下展开 $n$ 条有序跨边并指定颜色。给定一侧除第一坐标以外的各坐标，第一坐标的符号是零场铁磁 Ising。按边因子的常数项与等号指示项展开后，在等号边连通分量上独立赋均匀符号。外端 $i$ 的分量内必须还有一枚第一色标记才有贡献。按此标记并界，其余坐标绝对值用一上界，故对未乘 $\sqrt N$ 的自旋乘积得到自由律上界 $\sum_{k=1}^n G^U_{i a_k}/N$。另一侧同理。两侧相乘时，两个标记若相同得到 $J_{ab}$，若不同则得到 $l_a l_b$。其余边与颜色的绝对级数可由 $C_N e^{NL}$ 控制，因为有 $n$ 或 $n(n-1)$ 种选法以及 $1/n!$。分母至少 $e^{-L}$，自由二点由上文分子正性可换为 $e^L G$，即证 (6)。

## 子树的两个量

记 $w\preceq v$ 表祖先关系，允许相等，$F_m(w)$ 为正下方树距离 $m$ 的所有后代，$T_w=\bigcup_{v\succeq w}P_v$。写 $S_w$ 为 $P_w$ 及所有儿子块的并。令 $\mu_w$ 为逐个切开儿子子树所得的 (6) 中矩阵及其转置之和，各按零延拓到 $S_w^2$。总质量至多 $2(L+L^2)$。对 $i,j$ 所在块的最深公共祖先为 $w$ 且两块不相同，有
$$
                 G_{ij}\le C\sum_{a,b}\mu_w(a,b)G_{ia}G_{bj}.        \tag{7}
$$
记 $f_w=f\mathbf1_{T_w}$，定义
$$
 Y_w=\max_{a\in S_w}G(a,f_w),\qquad H_w=\max_{a\in S_w}
              \sum_{i\in T_w}h_iG_{ia}^2,\qquad
 B_w^2=\sum_{i\wedge j=w}h_i h_j G_{ij}^2,
$$
其中 $i\wedge j$ 为上述公共祖先。于是 $\sum B_w^2=B(h)^2$。

由[沿树路径的条件密度下界](../beyond/capacity.md#具体图类)，距 $l$ 块的两点 $G_{ij}\le C q^l$，可取 $q=1-e^{-2(L+1)}<1$。确实沿路径积分掉各旁支得到 Markov 链，每一步条件律相对切开后前方的自由边缘密度至少 $e^{-2L}$，故作用于有界函数使振幅缩小到至多 $q$ 倍。对每个坐标用零均值即可。特别地对 $v\in F_m(w),a\in S_w$ 有
$$
     G(a,f_v)\le C q^m Y_v,\qquad
     \sum_{i\in T_v} h_i G_{ia}^2\le C q^{2m}H_v.                     \tag{8}
$$
若 $a\in T_v$ 则 $m\le1$ 且 $a\in S_v$。否则在 $T_v$ 的父边割用 (6)，外侧端点在父块，距 $a$ 至少 $m-2$，内侧端点在 $P_v$，用 $\mu$ 总质量界及三角不等式即得。

有
$$
                     \sum_w Y_w^4\le C J(f),\qquad
                     \sum_w H_w^2\le C B(h)^2.                      \tag{9}
$$
证明同[树分隔稿](../beyond/capacity.md#探针在树上的加权平方和)，改为每个节点只选一个最大点。具体地，对 $Y_w$ 固定大 $m$，置
$L_w=J(f_w)-\sum_{v\in F_m(w)}J(f_v)$，则 $\sum_w L_w\le m J(f)$。在最大点把源分成这些 $f_v$ 与余下的一份。若余份贡献至少一半则 (2) 给 $Y_w^4\le C L_w$。若每份贡献均至多一半，可按整份分成贡献均至少四分之一的两组，用 (2) 的交叉项也得该界。否则某个 $f_v$ 贡献至少一半，(8) 给 $Y_w^4\le C q^{4m}Y_v^4$。固定 $m$ 每个 $v$ 至多有一个这样的祖先，求和吸收即得。对 $H_w$ 在最大点取 (3) 的两个端点，探针限于 $T_w$。右端按 $v=i\wedge j$ 分组，用 Cauchy 和 (8) 得
$$
                   H_w^2\le C\sum_{m\ge0}q^{2m}
                                      \sum_{v\in F_m(w)} B_v H_v.
$$
先对 $w$ 求和再用 Cauchy 即得 (9)。

## 换探针处理两层间的乘积

$(Gf)_i$ 来自同块的部分由全图律下的逐块 (1) 控制。确实写 $g_w=f\mathbf1_{P_w}$、$h_w=h\mathbf1_{P_w}$，则
$$
 \sum_w\sum_{i\in P_w} h_i(Gg_w)_i^2\le
 C\sum_w B(h_w)J(g_w)^{1/2}\le C B(h) J(f)^{1/2}.
$$
以下只需处理异块。对 $i\in T_v$ 令
$$
 z_{iv}=\sum_{j:\ i\wedge j=v,\ i,j\ {\rm 异块}} G_{ij}f_j ,
 \qquad K_v=\sum_{i\in T_v} h_i z_{iv}^2,\quad K=\sum_v K_v .
$$
其余 $z_{iv}$ 置零。(7) 与 (9) 给
$$
 K_v\le C H_v Y_v^2,\qquad K\le C B(h)J(f)^{1/2}.                  \tag{10}
$$
把 $\sum_i h_i(\sum_v z_{iv})^2$ 展开，对角正是 $K$，余项按严格祖先 $w\prec v$ 计两次。由 (7)，每对的费用至多
$$
        C Y_w\sum_{a,b}\mu_w(a,b) E_{v,a},\qquad
        E_{v,a}=\sum_{i\in T_v}h_i z_{iv} G_{ia}.
$$
若分别在两层使用 (7)，会遇到单条边两端相关极小时的损失。改在 (3) 中取端点 $f_v$ 与 $a$，并用探针
$$
        r_i=\mathbf1_{i\in T_v}\, h_i\, z_{iv}/(G f_v)_i ,
$$
零分母处置零。此探针逐点至多为 $h_i$，因为 $z_{iv}\le(G f_v)_i$。故
$$
 E_{v,a}^2\le C\,x_{v,a}
     \sum_{i,j\in T_v}h_i h_j z_{iv}G_{ij}G_{ja},
                  \qquad x_{v,a}=G(a,f_v).                           \tag{11}
$$
要点是外因子 $x_{v,a}$ 仍可在同代子树上相加，右边的 $z_{iv}$ 则仍能用 (10)。

设 $v\in F_l(w),\ l\ge1,\ a\in S_w$。把 (11) 中的和按 $u=i\wedge j\in F_m(v)$ 分开。对固定 $u$ 作 Cauchy，再用 (8)，得这一份至多
$$
 C q^{l+m} B_u
    \left(\sum_{i\in T_u}h_i z_{iv}^2\right)^{1/2} H_u^{1/2}.
$$
设
$$
      D_{v,m}=\left(\sum_{u\in F_m(v)}B_u^2\right)^{1/2},\qquad
      R_{v,m}=\max_{u\in F_m(v)}H_u ,
$$
空集最大值取零。同代子树不交，对 $u$ 再作 Cauchy，开平方后把 $m$ 分开，
$$
 E_{v,a}\le C\sum_{m\ge0}q^{(l+m)/2}
                x_{v,a}^{1/2} D_{v,m}^{1/2}K_v^{1/4}R_{v,m}^{1/4}.   \tag{12}
$$
固定 $l,m$，在所有 $(w,v,a,b)$、$v\in F_l(w)$ 上以 $\mu_w(a,b)$ 为权求和。因 $\sum_{v\in F_l(w)}x_{v,a}\le Y_w$，
$$
   \sum_{w,v,a,b}\mu_w(a,b)
             (Y_w x_{v,a}^{1/2})^{8/3}\le C\sum_w Y_w^4\le C J(f).
$$
同一权下 $D_{v,m}^2,K_v,R_{v,m}^2$ 的和分别至多为 $C B(h)^2,C K,C B(h)^2$。这里既用每个 $v$ 至多对应一个 $w$，也用每个 $u$ 至多对应一个 $v$。于是对乘回 $Y_w$ 的 (12) 用指数 $8/3,4,4,8$ 的 Hölder，除几何因子外所得上界为
$$
 C J(f)^{3/8} B(h)^{1/2} K^{1/4} B(h)^{1/4}
                         \le C B(h)J(f)^{1/2}.
$$
对 $l,m$ 求和即控制全部交叉项。连同逐块结论与 (10)，得 (1)。

## 图类与三维缺口

例如每个块可取任意有限铁磁树，自由块单泡常数由[单点拼接](../next/bubble.md#单泡常数在任意单点拼接下保持)一致给出。取一列这样的块，每块有 $k$ 个点，在相邻两块间连完备二部图，每边强度 $L/(2k^2)$。还可把各匹配边强度增加 $L/(2k)$，此时将定理参数取为 $2L$。跨块矩阵满秩，删掉少于 $k$ 个点无法切断相邻两块间所有连边，且块数、块内树的分支数及 $k$ 可以同时增大。定理同样允许将每块换成已有一致单泡常数的其它图。对于任意分支树，可把跨块预算按邻居分配。

在三维最近邻临界立方格上，按平行层分块会有面积量级的跨层总边强。证明同时在 (4) 的积分、(6) 的总质量与 (8) 的衰减率上依赖 $L$。因此这里去掉了对界面点数和秩的上限，尚未去掉对跨块总作用的上限，也未给出全格临界非高斯性的结论。

转向大量弱边时，[磁响应稿](ports.md)允许任意块图，[高秩匹配稿](matching.md)进一步允许界面总边强增长，另从复磁场的外插入界得到三维四点 Wick 假设下的稀有事件推论。
