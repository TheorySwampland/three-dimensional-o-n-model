# 单边二荷生成函数与真正不同的场路

**有限图推导，待复核。** 接[磁词的相对损失](reserve.md)。单份实色路上的边次数、顶点时间可以在同一份矩母函数中读取，每条开路至多放一个标。这个函数的全部零点都在负实轴上。用对数导数能控制任意剂量下**原图**达到相应时长的不同路径数，允许路径访问同一格点或同一条边许多次。最后给标准柱的一个有限剂量检验。

## 同一份实际路径表

有限铁磁 XY 图，普通边 $J_e\ge0$，同向纵场 $h\ge0$。在[单份实色配对](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#有限图)下记全部场腿之间的无向开路为 $\mathscr P$，包括同端路。给每个点的所有接合和一份余量分配均匀单纯形份额。令 $N_\gamma(e)$ 为开路使用普通边 $e$ 的副本数，$T_\gamma(x)$ 为其在 $x$ 用掉的份额之和，包括重访。给非负表 $a_e,w_x$，置
$$
 \begin{aligned}
     L_\gamma&=\sum_e a_e N_\gamma(e)+\sum_x w_x T_\gamma(x),\\
     V&=\sum_{e=xy}J_e a_e z_xz_y+\sum_x w_x z_x^2,\qquad
                  F(t)=\langle e^{tV}\rangle_h .
 \end{aligned}
$$
$V$ 没有加入共轭项。则有整函数恒等式
$$
 \boxed{\qquad
     F(t)=\mathbb E\prod_{\gamma\in\mathscr P}(1+tL_\gamma)
         =\prod_j(1+t\lambda_j),\qquad
       \lambda_j>0,\quad \sum_j\lambda_j=\langle V\rangle_h .
    \qquad}                                                        \tag{1}
$$
空乘积取一，零点计重数。有限图也允许右端无穷多个因子。

**边标的剪切。** 先取 $w=0$。写 $q=(1,\mathrm i)^\mathsf T$，普通边作用矩阵变成 $J_e(I+t a_e q q^\mathsf T)$。实色展开按双线性收缩，$(q q^\mathsf T)^2=0$，闭圈的矩阵迹仍为二。开路两个端点均取第一坐标，所得恰为 $1+t\sum_e a_e N_\gamma(e)$。没有给每次访问独立换色。

**点标和边标一起读。** 对任一同号正标签表 $P$，$C(P)=\langle z^P\rangle_h$，用 $C^p(P)$ 表删去一路后的矩，读数均带余振幅。取有序测度 $\mu_{hh,h}$ 则
$$
        \tfrac12\int L_\gamma C^p(P)\,d\mu_{hh,h}
                                  =\langle V z^P\rangle_h .         \tag{2}
$$
点标用[同点切开 (2)](reserve.md#同号词不损失配偶)。边标在一次使用处直接剪开，给它的两个端点各添一枚正复腿。所有正腿都只能接到场腿。合回该边的两种方向正是有序测度的因子二，选择边副本消去指数的阶乘，余下 $J_e$。标记和时间可在每个点同时保留，因换边为外腿不改该点的接合数。若已有半径 $p$，把 $J_e$ 改为 $p_xp_y J_e$、点系数改为 $p_x^2 w_x$，即仍读实际振幅后的 $V$。若 $C(P)=0$ 则直接用未除该矩的配对公式。

现在按标号逐条抽取不同开路。第一次给出的有序测度除以二，余下开放配对在剩余半径上计算，未读份额按该半径平方分配，见[不同开路的次序抽取](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#有限图)。由 (2) 归纳，
$$
   \mathbb E\sum_{\gamma_1,\ldots,\gamma_j\in\mathscr P}^{\ne}
                   \prod_{r=1}^j L_{\gamma_r}
                             =\langle V^j\rangle_h .
$$
在 $t\ge0$ 用非负级数求和，再在紧圆盘上用相应正值支配，就得 (1) 的第一式。

## 为什么只有负零点

若 $t\notin(-\infty,0]$，置 $w=\sqrt t$ 取正实部。对每个单项式按总荷配平，得
$$
     F(t)=\frac{1}{Z(h)}
        \int\exp\left\{\sum_{e=xy}J_e\cos(\theta_x-\theta_y)
                     +V+\tfrac12\sum_i h_i(w^{-1} z_i+w\bar z_i)\right\}d\theta .
$$
等价于作 $z_i\mapsto z_i/w$ 的共同代换，积分只取常数项。此时 $V$ 的二荷系数实非负，两种一次源的实部均非负。先取全部 $h_i>0$，按[两源稳定逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，把 $V$ 作为额外的
$$
       \exp\left(\sum_{e=ij} J_e a_e\partial_{s_i}\partial_{s_j}
                           +\sum_i w_i\partial_{s_i}^2\right)
$$
作用在正荷源 $s_i$ 上，$s_i$ 的归一为 $s_i z_i$。各项维持右半平面稳定性，包括同点两次偏导。也可按[匹配逼近](../../../ising-to-o-n/work/lee/easy.md#两源的实对称表示)只在正克隆之间添边。非负系数及有限图的指数级数保证紧集收敛。最后按 Hurwitz 令部分 $h_i$ 降到零，$F(0)=1$。所以零点只能严格为负。

当 $|t|\ge1$，改用 $z_i\mapsto |t|^{-1/3}z_i$，不必要求一次源有正实部。普通边不变，场及二荷项模均至多图常数乘 $|t|^{1/3}$。因此 $|F(t)|\le C\exp(C|t|^{1/3})$。由整函数的 Hadamard 分解，没有额外指数因子，得到 (1) 的末式。这里只在固定有限图使用增长阶，未主张增长常数随格距一致。

## 对数导数控制原图

令
$$
        \mathcal N(t)=t F'(t)/F(t)=\sum_j \frac{t\lambda_j}{1+t\lambda_j}.
$$
用 (1) 对原图按 $\prod_\gamma(1+tL_\gamma)$ 改权，再独立以 $tL_\gamma/(1+tL_\gamma)$ 的概率标记一条路，标记总数即为参数 $t\lambda_j/(1+t\lambda_j)$ 的独立 Bernoulli 和，因母函数为 $F(tu)/F(t)$。另有原图上界，对 $t\ge0$，
$$
     \boxed{\quad
        \mathbb E\sum_{\gamma\in\mathscr P}\min\{1,t L_\gamma\}
               \le 2\mathcal N(t)-\tfrac12
                     \left.\partial_c\log\langle e^{tV}\rangle_{ch}
                                                        \right|_{c=1}
               \le 2\mathcal N(t).
        \quad}                                                      \tag{3}
$$

确实，写 $R(\gamma,p)=\langle e^{tV}\rangle_{p,h}/F(t)\in[0,1]$，$V$ 也带实际振幅。对 $F(t)$ 的每个同号单项式用[磁词损失 (1)](reserve.md#余图的归一化)，再用 (2)，得到
$$
 \begin{aligned}
    \tfrac12\int (1-R)\,d\mu_{hh,h}
        &=\mathcal N(t)-\tfrac12\left.\partial_c\log\langle e^{tV}\rangle_{ch}
                                                   \right|_{c=1},\\
    \tfrac12\int t L_\gamma R\,d\mu_{hh,h}&=\mathcal N(t).
 \end{aligned}
$$
第一式用每个 $V^j$ 的总荷正好为 $2j$。场导数非负。用 $\min(1,x)\le 1-r+rx$ 于 $0\le r\le1,\ x\ge0$，两式相加即得 (3)。

另可用 $G_j=\langle V^j\rangle_h$ 的相邻矩判定，若 $G_j>0$，
$$
      \mathbb E\sum_{\gamma\in\mathscr P}\min\{1,t L_\gamma\}
                  \le j+t G_{j+1}/G_j .                            \tag{4}
$$
只须用 $R=\langle V^j\rangle_{p,h}/G_j$ 重复证明。右边第一项来自 $2j$ 枚正腿的损失。

## 标准柱的判据

$h=u+v$ 为实际两个固定端面产生的场。若 $a_e=1$ 于任意一组分隔两端的普通边，上式其余权重取零，则
$$
             T_R\le 2\sum_j\frac{\lambda_j}{1+\lambda_j}.
                                                                    \tag{5}
$$
每条真实贯穿至少一次使用这些边，而贯穿数的均值为 $T_R$。这里没有用全格距磁极限。

有[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)时还可在较小剂量上检验。给横向补上周期边，取[局部短路](rejoin.md#与标准柱直接比较)的 $N,w,s,D$，其中 $w=W_{\lfloor N/8\rfloor}\le\epsilon_0 a_s$，$D=\max(2,\lfloor s^\eta\rfloor)$。取 $a_e=1$ 于两端均在 $|x_1|\le 4s$ 的普通边，其余标记权为零。此时对 $t=D b_D/s$，
$$
        \boxed{\quad
            T_R\le C(R/s)^2 w^2/g_s + 2\mathcal N(t).
              \quad}                                               \tag{6}
$$
式中 $\mathcal N(t)$ 以周期柱的生成函数计算，$b_D$ 为二荷轴向二点的平方根。确实在中面用 $O((R/s)^2)$ 座半径 $s$ 的盒覆盖使每条贯穿有一次 $\mathcal H_s$，取各中心都在中面。若 $tL_\gamma<1$，则相应 $Q_{2s}$ 内访问点数小于 $s/(D b_D)$，因为每个访问点都有一次出步仍在所测条带。用[局部短路界 (3)](rejoin.md#穿越一座小盒)求和即可。特别当 $s\asymp R$ 时，(6) 第一项有界。这些判据仍需要对数导数或零点分布的上界。只知道 (1) 中的全部倒根和，不能把 (5) 的右边换成常数。
