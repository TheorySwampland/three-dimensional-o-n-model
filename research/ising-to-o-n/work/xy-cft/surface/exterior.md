# 整面转移上的奇磁词只留一枚磁腿

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。用[正密度母尺度](../recurrent/power.md#选择及记号)的原格四点幂降，得到完整平面转移的相对误差幂次。允许任意平面态，不要求磁场全列收敛、伸缩律、开环带分隔或径向谱条件。核心是将[差荷行列式](determinant.md)改成两个块算子的反对称张量，在周期迹中把每一块的净荷同时改成二与零。

## 结论

沿用[整面转移](../recurrent/sandwich.md#未取格距极限的结论)。用复磁场单位，写
$$
 \begin{gathered}
 z_x=e^{i\theta_x},\quad G(x-y)=E z_x\bar z_y,\qquad
 a_M^2=M^{-3}\sum_{x\in Q_M} G(x),\qquad Q_M=[-M,M]^3\cap\mathbb Z^3,\\
 G_L=\sum_{j\ge1}G(j\lfloor L/2\rfloor e_0),\qquad S=G_L/a_M^2,\qquad
 (u,B_L(F)v)=E[\overline{u(X(-L))}\,F\,v(X(L))] .
 \end{gathered}
$$
$X(t)$ 是第 $t$ 个完整时间层。$F$ 是支在 $Q_M$ 内的奇磁词，至多 $d$ 枚 $z/a_M,\bar z/a_M$。每腿取定点，或按逐点绝对值至多 $C M^{-3}$ 的窗独立求和。任两定点腿互距至少 $c M$。允许有界系数绝对和的线性组合。

定义
$$
 \begin{aligned}
   \gamma_M^+(F)&=a_M\lim_{|w|\to\infty}\frac{E[F\bar z_w]}{G(w)},&
   \gamma_M^-(F)&=a_M\lim_{|w|\to\infty}\frac{E[F z_w]}{G(w)},\\
   P_M F&=\gamma_M^+(F) z_0/a_M+\gamma_M^-(F)\bar z_0/a_M .
 \end{aligned}
$$
系数存在且一致有界，见[远腿系数 (1)](../stress/odd.md#结论)，或用固定支撑的极限和异号 Wick。只在净荷 $+1,-1$ 分别有贡献。取[正下密度集 $\mathcal A$](../recurrent/power.md#选择及记号)，$j\in\mathcal A,\ R=2^j$，$c_0 R\le L\le C_0 R,\ 1\le M\le L/16$，则
$$
   \boxed{\qquad
      \|B_L(F)-B_L(P_M F)\|
              \le C_d (M/R)^\sigma\,a_R/a_M,\qquad \sigma>0 .
      \qquad}                                                        \tag{1}
$$
常数允许依赖固定的几何参数。特别，去掉两侧热隙、改在两个能量不超过 $\lambda/R$ 的任意向量间测量，右侧只须乘 $e^{2\lambda L/R}$，如[两端能量截止](../recurrent/sandwich.md#两端能量截止)。这里 $G_L\asymp a_R^2$ 且 $S\lesssim M/R$，用母尺度上普通二点的固定倍比较、向外的严格幂界和滑动红外。

## 偶度图的重新定向

取任意零场有限铁磁 XY 图，在每个带编号的块 $i$ 放两份净荷相同的单项式 $F_i,H_i$。这里净荷取 $\epsilon_i=\pm1$，所有标签保留编号，暂时不放归一化因子。记
$$
              D_i=F_i^{(1)} H_i^{(2)}-H_i^{(1)} F_i^{(2)} .
$$
对全部原标签的副本分配 $\lambda$，保留每枚标签的原荷号。称分配合格，若每块在一个副本上净荷 $2\epsilon_i$，另一副本上净荷零。写 $A_\lambda,B_\lambda$ 为两副本各自的荷表，$C(P)=E[z^P]$。则
$$
       \left|E^{\otimes2}\prod_{i=1}^n D_i\right|
                \le 2^n\sum_{\lambda\ \mathrm{合格}}
                                      C(A_\lambda)C(B_\lambda).
                                                                         \tag{2}
$$
右侧不多出物理标签。

用[双副本定向数 (1)](../../switch/identity.md#定向数)。各单项具有相同和荷。固定无向重数、和荷定向，在差荷中用带外腿的半边配对。配对权为 $2^{\#\text{闭圈}}$ 除以各点半度阶乘之积，开放迹只须连接差荷异号标签。块内差荷表为 $\pm(F_i-H_i)$，此处按标签读荷。把连接不同块的开放迹看成一个多重图的边，其顶点是块。每块外腿总数为偶，所以每处度数为偶。若某个连通分量顶点数为奇，将其中全部块的副本同时交换。相容条件不变，系数反号，正好抵消。

余下每个连通分量顶点数为偶。可使全部跨块迹重新定向，在每个顶点净流出为 $\pm 2$。证明如下。

* 选一份奇度生成子图。将顶点两两配对，在连通分量内为每对选一条路，把所有路按边模二相加即可。补图也是处处奇度。
* 在子图和补图内分别把每个顶点除一枚半边以外的半边两两相接。各自得到圈和一组开放迹，后者的端点构成顶点集上的完美匹配。
* 两个匹配的并为若干偶圈，允许重边。每圈作二分染色，将上述两套开放迹都从第一色指向第二色。圈随意定向，内部经过的顶点进出相抵，端点净流出如所需。

块内的迹端仍取异号。由此给每个标签指定差荷号，块内差荷总数为 $\pm2$。对和荷中原正负号不作改变，每个标签按差荷号与原号相同或相反放进第一或第二副本，必为合格分配。这里不要求这种分配原来就在乘积的展开中。每个未消去的配对在原式中系数绝对值至多 $2^n$，在合格分配的非负和中至少出现一次。求和即得 (2)。同址标签无需预先合并。

## 反对称张量

对净荷一的 $F$，取时间零位置 $y=2M e_1$，其中 $e_1$ 是空间轴，写 $H=z_y/a_M$。用[四点行和 (1)](../recurrent/collision.md#原格四点费用)的 $\xi_L(2M)$，该处二点行和用实场单位，和这里相差固定常数。则在**全部** $L\ge16M$ 上有
$$
 \begin{aligned}
  \mathcal D &= B_L(F)\otimes B_L(H)-B_L(H)\otimes B_L(F),\\
  \|\mathcal D\|
     &\le C_d\,\xi_L(2M)\, S(1+S)^{(d-1)/2} .                       \tag{3}
 \end{aligned}
$$

在[固定自由横截面](../recurrent/sandwich.md#固定自由横截面)上，将 $\operatorname{Tr}(\mathcal D^*\mathcal D)^{n/2}$ 展成长度 $2nL$ 的双副本周期迹。每块读数恰为 (2) 的 $D_i$，隔一块反射共轭。线性展开，窗权取绝对值。每块的合格分配数至多 $2^{d+1}$，均满足[净荷二的四点抽取 (3)](../recurrent/pair.md#每组净荷二时直接抽取)的条件。每个正净荷块在荷二所在副本中抽出两枚正腿和两枚外负腿，得到 $n/2$ 份四点。此前抽取在尚未轮到的正净荷块只能删负腿，故能逐个进行。

由[周期四点与余配对的估计](../recurrent/collision.md#原格四点费用)，每步按两个目标标签、所在块及四个位置求和至多花
$$
                 C_d S^2 \xi_L(2M)^2 + o(1) .
$$
这里 $y$ 离所有原定点腿至少 $M$。余下至多 $(d-1)n$ 枚腿用同块行和 $C_d+o(1)$、异块行和 $C_d S+o(1)$ 作异号 Wick，先在固定抽取历史上求和，再从末步往前求和。取 $n$ 次根送 $n\to\infty$，再耗尽横截面，得到 (3)。

净荷绝对值 $k\ge3$ 的单项式直接在单层周期迹用异号 Wick。每块至少有 $k$ 枚标签跨出，故至少有 $kn/2$ 条异块边。异块费用除以 $S$ 后统一估计行和，得
$$
            \|B_L(F)\|\le C_d S^{k/2}\quad(S\lesssim1).
$$
在所取母尺度已强于 (1)。同理 $k=1$ 的上界是 $C_d\sqrt S$。

## 以反射伙伴取系数

以 $\vartheta$ 表关于时刻 $L$ 的位置反射，$\Omega=1$ 为平稳向量。置 $w=B_L(H)^*\Omega$。由整面 Markov 性，
$$
 \|w\|^2=E[H\overline{\vartheta H}]
              =G(2L e_0)/a_M^2,\qquad
 \langle\Omega,B_L(F)w\rangle=E[F\overline{\vartheta H}].
$$
对 (3) 的第二份用 $\Omega,w$ 收缩，得
$$
 \left\|B_L(F)-c_L(F)B_L(H)\right\|
        \le\|\mathcal D\|/\|w\|,\qquad
  c_L(F)=\frac{E[F\overline{\vartheta H}]}{E[H\overline{\vartheta H}]} .
                                                                         \tag{4}
$$
在所取母尺度 $\|w\|\asymp \sqrt S$，由[四点相对幂降 (1)](../recurrent/power.md#选择及记号)，右端至多 $C_d (M/R)^\sigma\sqrt S$。且
$$
           \left\|B_L(H)-B_L(z_0/a_M)\right\|
                         \lesssim (M/R)\sqrt S .
$$
确实单腿留中间半段作块，其范数至多 $C\sqrt S$，两侧用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)的 $\|(U_y-1)A^{\lfloor L/2\rfloor}\|\lesssim M/L$。剩下要把 $c_L(F)$ 换成 $\gamma_M^+(F)$。

## 两枚可选的远腿

在任意有限铁磁图上，令 $T$ 是 $m+1$ 正、$m$ 负的有号表，指定 $x\in T_+$。写 $G_{xu}=C(x-u)$，则
$$
 \boxed{\quad
 \big|C(T-v)G_{xw}-C(T-w)G_{xv}\big|
       \le \sum_{u\in T_-}G_{xu}\,C(T+u-v-w) .
 \quad}                                                               \tag{5}
$$
$u$ 取负腿位置，$T+u$ 表删去该腿。从差荷 $T-x-v+w$ 的 $w$ 出发，终点若为 $v$ 则翻转后交换两枚远腿，若为 $u$ 翻转后恰得右端两表。放开连接限制得到单侧界。交换 $v,w$ 后右端不变，得到另一侧。保留同址标签即可在同点使用。

取母尺度 $R$，$|v|_\infty\asymp R$，$w$ 沿更大的 $\mathcal A$ 半径的轴向点趋远。对 $a,b\in Q_M$ 有
$$
                C(a+b-v-w)
                 \lesssim (M/R)^\tau\, G_{xv}G_{xw}
                         \qquad (\tau>0).                            \tag{6}
$$
只须证 $M/R$ 足够小时。(6) 保留实际的第二条远边，说明如下。

写 $b_l=\sqrt{C(2\cdot0-2l e_0)}, d_l=b_l/a_l^2$。按[内支撑以外的一次普通纪录 (6)](../recurrent/power.md#一对近腿和两枚任意远腿)取二荷近纪录 $s$，使 $s\ge 2M,\ s/R\lesssim(M/R)^\delta,\ d_R/d_s\lesssim(s/R)^\delta$，允许减小 $\delta>0$。在[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)取近腿 $a,b$，第一远腿 $v$，段宽 $s$。其普通二点比较及 $t(v-a),t(v-b)\lesssim d_R$ 来自 $R$ 的[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)。于是
$$
          C(a+b-v-w)\lesssim
                    \big(C(2a-v-w)+C(2b-v-w)\big)/d_s
                    \lesssim a_{|w|_\infty}^2 b_R/d_s .
$$
末步用同文的[一访上界 (1)](../../embedding/association/residence-power.md#结论)，$|v-a|\asymp R$，二荷上包络可用 $R$ 的值乘固定常数。两端普通二点均与相应盒平均可比，得 (6)。

在 (5) 右端将 $v,w$ 与其实际的两枚正伙伴 $a,b$ 抽为一组，余下保留真矩，见[按组抽取](../stress/ring.md#保留真实配对)。用 (6) 后得
$$
 \left|\frac{C(T-v)}{G_{xv}}-\frac{C(T-w)}{G_{xw}}\right|
   \lesssim (M/R)^\tau\!
      \sum_{u\in T_-}\ \sum_{\substack{a,b\in T_+\\a\ne b}}
                         G_{xu}\, C(T+u-a-b) .                      \tag{7}
$$
右端的 $a\ne b$ 指不同标签。对原窗腿求和时，右端双和至多 $C_m a_M^{2m}$。事实上对最后的真矩用异号 Wick，所得各图由不相交边和至多一条长度二的路径组成，只有 $x$ 可能同时接两条边。普通边用盒和及定点间距。二边路径若两端都是定点，它们相距至少 $c M$，故至少一条边的二点至多 $C a_M^2$，对中点的窗再用盒和。若中点也是定点就逐边使用距离。其余情形先求和一个端窗。

令 $v=\vartheta y$。由[整团平移](../recurrent/collision.md#穿过原格最短距离)，$G_{xv}/G_{yv}=1+O(M/R)$，而 $G_{xw}/G(w)\to1$。各分式在取窗绝对权求和后均为 $O_m(a_M^{2m})$，用 Wick 和一条远边即可。将 (7) 乘回 $a_M^{-2m}$，再送 $w\to\infty$，就有
$$
              |c_L(F)-\gamma_M^+(F)|\le C_d(M/R)^{\min(1,\tau)} .
$$
代回 (4)，用单腿的 $C\sqrt S$ 上界得到 (1)。净负一荷取共轭。整个论证只对给定磁词的插入作了限制，未把任意有界块函数的展开系数视作一致有界。
