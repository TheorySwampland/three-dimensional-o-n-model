# 标记另一条路，只计会切断它的格盒

**条件定理，研究推导待复核。** 取[两条横向路的接通](tworoad.md)的三维临界自由 XY。假设非零全格距磁极限及标准柱曲率一致有界，$a_s$ 的正规变化指数为 $-\Delta$，$1/2<\Delta<3/4$。在有限图的非负纵场下，给定一条已抽出的横色路 $\gamma$ 与余振幅 $p$。记 $S$ 为 $\gamma$ 的支撑，以下概率均在此条件下。给出路径后可再选择窗和线，选择不用余图自旋或开闭。

## 线与体窗

体窗权 $f\ge0$ 支在边长 $s$ 的一只格盒，每点至多 $C/s^3$。另在某一坐标连续 $s$ 层内每层至多选一点 $z_j$，赋 $0\le\ell_j\le 1/s$。这些点均在边长 $C s$ 的一只盒 $Q$。先设 $Q$ 离 $f$ 的支撑至少 $c s$，$c>0$ 固定。设
$$
       1\le d\le c_0 s,\quad
        \operatorname{dist}_\infty(z_j,S)\le d,\quad
        \operatorname{diam}_\infty S\ge c s.
$$
每个 $z_j$ 的 $C_0d$ 邻域在抽路前有完整格边及单位振幅，原非负纵场在这些邻域内至多 $c_*/(d^3 a_d)$。这里 $C_0$ 足够大，$c_*,c_0$ 足够小。其它区域允许原格删弱边。设余图横向 FK 表为 $\omega'$，绝对值为 $r'_x$，两者均按 $p$ 取样。对余图簇 $C$ 记
$$
       F_C=\sum_{y\in C}f_y r'_y,\qquad
       L_C=\sum_{z_j\in C}\ell_j r'_{z_j}.
$$
补开后原表记为 $\omega$，其中 $\gamma$ 所在簇为 $A$，有 $\omega'\subset\omega$ 和 $r'_y\le r_y$。令 $M_A=\sum_{y\in A} f_y r_y$。则对任意 $0<\alpha<1-\Delta$ 有
$$
    \boxed{\qquad
       E\sum_{C:C\not\subset A} F_C L_C
           \le C_\alpha a_s^2
               \exp(C_\alpha\sqrt{\log(2+d)}) (d/s)^\alpha .
         \qquad}                                                     \tag{1}
$$
因此只须 $d\le s\exp(-B\sqrt{\log(2+s)})$，$B$ 固定充分大，就有
$$
       \boxed{\qquad
       K_{p,h}(f,\ell)\ge b\,a_s^2
                \quad\Longrightarrow\quad
                    \Pr(M_A\ge c_b a_s)\ge c_b
             \qquad}                                                \tag{2}
$$
于所有充分大的 $s$。$b>0$ 任意固定，$K_{p,h}$ 是给定路径和余振幅后余图的横向二点。与[幂距离重抽](../arm/prune.md#幂距离)相比，这里允许距离到 $s$ 除以一个次幂因子，不要求预置大余簇或小方差损失。尚需余图在相应线上的响应下界。

## 每一枚会切断连接的盒都要被访问

将各 $z_j$ 按格宽 $d$ 的立方网格分块。在每个非空格块取一个所选点为中心，在该点周围取半径 $a d$ 的立方体 $B_i$ 和半径 $b_0 d$ 的立方体 $B_i^+$，$b_0\gg a\gg1$ 为固定整数。选择 $a$ 使[局部接通 (1)](tworoad.md)可在 $B_i$ 内使用，只要两条已抽路径都经过中心的 $2d$ 邻域，并在其 $16d$ 邻域之外仍有点。$B_i^+$ 可在两路都碰 $B_i$ 时使用，只须相应的路径直径条件，由 $d\le c_0s$ 保证。按有限多个颜色分组，使每组的 $B_i^+$ 两两互离。以下固定一组，$i(j)$ 为 $z_j$ 所在块编号。放大 $C_0$、减小 $c_*$ 可使每次局部接通的下界同为
$$
                        1/L,\qquad L=\exp(C\sqrt{\log(2+d)}).
$$

对 $y$ 在体窗中，称 $B_i$ 为 $y$ 的割盒，若在原表 $\omega$ 上 $y$ 接到 $S$，而**去掉 $B_i$ 的所有顶点**后 $y$ 不再与剩下的 $S$ 相连。记本组这样的盒数为 $N_y$。取 $x=z_j,\ i=i(j)$，在 $r'_x r'_y\mathbf1_{\{y\leftrightarrow x\text{ 于 }\omega'\}}$ 改权下，按[开路及簇的联合取样](../arm/attach.md#路径给定后的补开)抽一条余图横色路 $\eta$，并记第二次余振幅。未归一质量为 $K_{p,h}(y,x)$，$\eta$ 上各边都在 $\omega'$ 中打开。再按原来的条件核补回 $\omega$。给任一整数 $k\ge1$，
$$
\begin{aligned}
 &E[r'_x r'_y\mathbf1_{\{y\leftrightarrow x\text{ 于 }\omega',\
                                           y\notin A\}}]\\
 &\quad\le e^{-k/L}K_{p,h}(y,x)\\
 &\qquad+L E[r'_x r'_y\mathbf1_{\{y\leftrightarrow x\text{ 于 }\omega',\
                      B_i\text{ 是 }y\text{ 的割盒},\ N_y\le k\}}].
\end{aligned}                                                       \tag{3}
$$

确实，给定两路及两次余振幅，先看 $\eta$ 碰过的本组 $B_j$ 数量。若大于 $k$，每一处 $\gamma$ 也碰过，且 $y\notin A$ 要求这些 $B_j^+$ 全部未能接通两路。逐个用局部条件界即给首项。若至多 $k$，固定 $B_i$ 外最后余图的绝对值与外边及两次外部补开。删除 $B_i$ 后 $y$ 不通剩下的 $S$ 是这些资料的事件，且由原来 $y\notin A$ 蕴含。保留这个外部事件，在 $B_i$ 中令 $\eta$ 与 $\gamma$ 接通，条件概率至少 $1/L$。这时 $B_i$ 为割盒，而沿 $\eta$ 从 $y$ 走到局部接通点、再在 $B_i$ 内走到 $S$，给出一条见证路。其它任何割盒均与 $B_i$ 互离，必碰到 $\eta$。故 $N_y\le k$。忘掉第二条路及取样标记得到 (3)。与仅从一枚外部入口出发的做法相比，这里使用了 $\eta$ 在本盒内的一整段，且每枚其它割盒都消耗另一段允许的访问。

## 两个规模界

令 $F_*=\sum_{C:C\cap Q\ne\varnothing}F_C$，取本组中单块线权的最大值
$$
            L_*=\max_{C,i}\sum_{j:i(j)=i,\, z_j\in C}\ell_j r'_{z_j}.
$$
任意固定 $l\ge1$ 及 $\epsilon>0$ 有
$$
       \|F_*\|_l\le C_l a_s,\qquad
          \|\max_C L_C\|_l\le C_l a_s,\qquad
           \|L_*\|_l\le C_{l,\epsilon}(d/s)^{1-\epsilon}a_d .
                                                                    \tag{4}
$$

先证 $F_*$。在余图将 $Q$ 上所有横色号固定为正，给无号表的权正比于 $2^{-n_Q}$，其中 $n_Q$ 为碰到 $Q$ 的簇数。这是开边的递增函数。$F_*^l$ 对绝对值和开边都递增，由[横向联合正关联](../arm/cluster.md#单窗与任意远端)，期望只增。新图中给定绝对值和开闭后横色读数 $Y_f$ 的条件均值就是 $F_*$。对正偶次幂，用 Jensen 后只须估计带这些正号的 $E Y_f^l$。

固定绝对值后，横色各磁词的条件均值非负，随横色绝对值递增。正号条件下的横振幅律仍满足格条件，撤去纵场只使它增大，见[正交场取样中的符号比较](../smoothing/orthogonal.md#根簇的代价)。再把 $Q$ 上的单位横绝对值升至一，成为横色正钉扎。由 Ginibre 可放回原振幅、格边，接入更大的全格。此时 $f$ 上每点至硬端距离至少 $cs$，磁化至多 $C a_s$，而 $G_\infty(f,f)\le C a_s^2$。在同向再加 $Y_f/a_s$，对增压积分，纵向连通二点由[零场普通核](../arm/vacuum.md#记号与抽路)上盖，故正指数矩有界。负指数矩不大于正指数矩，得 $F_*$ 各阶界。

$\max_C L_C$ 的界直接用[单簇线质量](../channel/line.md#图和线)。对于 $L_*$ 取充分大的偶数 $n\ge l$ 估 $n$ 次矩，先按线的指定坐标将连续的 $s$ 层分成至多 $C s/d$ 段、每段长 $d$，一个网格块最多碰两段。对各段用同一单簇界再求和，得到
$$
              E L_*^n\le C_n (s/d)(d a_d/s)^n .
$$
这里每段内可能涉及许多格块，只需整个段的上界。取 $1/n\le\epsilon$ 得 (4)。

## 加权收回

对 (3) 乘 $f_y\ell_j$ 求和。首项至多 $C e^{-k/L}a_s^2$，因 $K_{p,h}\le G_\infty$。第二项的期望内，给定原表和余表，对每个 $y$ 至多使用 $k$ 个线块，而且所计的 $x$ 和 $y$ 必在同一余簇。故整项至多
$$
               L k E[F_* L_*]\le C_\epsilon L k a_s a_d
                                               (d/s)^{1-\epsilon}.
$$
取 $k=\lceil 2L\log(2s/d)\rceil$，回收固定个数组。由正规变化 $a_d/a_s\le C_\epsilon(s/d)^{\Delta+\epsilon}$，即得 (1)。

最后 $K_{p,h}(f,\ell)=E\sum_C F_C L_C$。若满足 (2) 左端，在 $B$ 充分大及 $s$ 充分大时，$E\sum_{C\subset A}F_C L_C\ge b a_s^2/2$。该被积量至多为
$$
                        \min(M_A,F_*)\ \max_C L_C .
$$
由 (4) 取四阶矩和 Cauchy，即得 (2)。

## 不预留窗与线的距离

即使 $Q$ 和体窗相交，(2) 仍成立，常数还可依赖 $b,C$。确实对每个 $z_j$，将距它小于 $\epsilon s$ 的体窗点同时舍去，误差不超过
$$
     \sum_j\ell_j\sum_{|y-z_j|_\infty<\epsilon s}
                       f_y G_\infty(y,z_j)
          \le C_\delta \epsilon^{3-2\Delta-\delta} a_s^2
$$
于任意固定充分小的 $\delta>0$ 及充分大 $s$ 下。取 $\epsilon$ 充分小。以边长 $\epsilon s/10$ 的格网划分两端，只取相距至少 $\epsilon s/2$ 的整对块；舍去的对均在上述近处。因此有一对相距固定正比例的块，贡献至少是 $a_s^2$ 的固定正倍数。对该对限制后的 $f,\ell$ 应用 (2) 即可，$d/s\to0$ 使新的几何余量也成立。
