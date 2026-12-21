# 增长上指数为 $3/2$ 时的转折尺度

**研究稿，待复核。** 取[条件命中](trial.md)的三维临界 XY、假设 W、自由态、折叠真空及全部记号。本页将该文的容量推论从普通磁化率的统一下增长放宽到一个上指数条件。核心是[中间穿越](split.md)允许每次试验中的各壳相距任意远。

## 结论

假定
$$
       p_+=\limsup_{R\to\infty}\frac{\log X_R}{\log R}=\frac32,
       \qquad
       \liminf_{R\to\infty}\frac{D_R}{(\log R)^{b_0}}<\infty
                        \quad\text{对某个 }b_0<\infty .              \tag{1}
$$
用 $S_R$ 表示[正源障碍](../../large-charge/positiveobstacle.md)的高斯加权二点和，$\mathcal B_R=\sum_{Q_R}G^2$。存在一列二进半径 $R\to\infty$ 满足
$$
   \frac{D_R}{\mathcal B_R}\lesssim \frac1{\log R},\qquad
   \limsup\frac{S_{2R}}{S_R}\le\sqrt8,\qquad
   \liminf\frac{S_{4R}}{S_{2R}}\ge\sqrt8 .                           \tag{2}
$$
[逐段分摊](layer.md)进一步把下式中的 $\gamma$ 提升到一。同一列上对任意固定深长方体 $K_0$、任意 $0<\gamma<1$，
$$
  \boxed{\qquad
     A_R\limsup_{\rm box}\mathbb E C_+(F\cap R K_0)
                     \le C_{\gamma,K_0}(\log R)^{-\gamma}.
  \qquad}                                                          \tag{3}
$$
于是对任意固定非负 $v\in C_c^\infty(\operatorname{int}K_0)$，可逐样本选 $0\le u\le v_R$ 支于 $R K_0\setminus F$，使 $A_R\limsup_{\rm box}\mathbb E E(v_R-u)$ 也满足 (3)，常数还可依赖 $v$。

因此在 W 与 (1) 下，[正源障碍 (14)](../../large-charge/positiveobstacle.md)中的孔集修正代价在检测其严格间隙的同一列上趋零，强制出现该文 (15) 的正源延拓反例。这里 (1) 中关于 $D_R$ 的条件只须在一列上成立。若有所有尺度的上界 $D_R\lesssim(\log R)^{b_0}$，则 (1) 的上指数条件也由[临界二点下界](../../sector/fold.md)自动满足。

## 多壳条件命中的一致版本

先证[条件命中 (2)](trial.md)可以去掉 $r_m\le K r_1$，常数也不依赖 $K$。此节仍只用 W 和对每个选定半径的[纪录条件](insertion.md#记号和极限次序)、[下降条件](trial.md#条件命中)，无须 (1)。保持
$$
  \exp((\log n)^{1/4})\le r=r_1,\qquad r_m\le n^{1/30}.
$$
在这些实际镜面源中，近端探针距根均至少 $cr$，而各壳距离镜面都与 $n$ 同阶。为处理 [多壳插入](insertion.md)中的一般符号，写
$$
 W=B\prod_i(A_i^*)^{k_i}\,P,\qquad
 P=\prod_{\text{各侧各层}}\,
       \max_{\text{该层内不交异号对}}
          \prod_{(u,v)} \max(1,G_{uv}/A_i^*) .
$$
本节公式中的 $W$ 指这个数值上界，假设 W 仍指 Wick 反设。只需保留每个近侧前缀净荷绝对值至少一的符号。以下说明[相对换根 (1)](concentration.md)可将 $W_*$ 换为 $W$，常数只依赖探针数和固定的纪录常数，无须最大最小倍率有界。

* 对原物理矩及根移动 $O(r^{3/4})$ 后的物理矩，按[前缀净荷计数](insertion.md#每个前缀的净荷)即有上界 $C_m W$。同层异号近对的放大已包含在 $P$ 中。最外端的时间隙至少 $r/2$，且 $W\gtrsim_m n^{-O_m(1)}$。因此[插值差分](endpoint.md#移动最外的标签)的误差仍为 $C_m W(\log n)^2 |u-a|/r$，允许两端逐次移动。
* [辅助开迹的中间壳](concentration.md#不同壳上的联合矩)均放在第一探针层以内。两份的 $\eta$ 始终是原荷，故旧的每个前缀在两份 Wick 配对中合计至少有一条腿出去，分左右两侧分别如此。这在辅助方向反转后也成立，因原标签只是在两份间转移，物理标签的正负保持。对于 $l_1<\cdots<l_j$ 的辅助标记，只在一侧的根与第一层之间多出 $j$ 个层，每层有两枚相反物理标签。因此新的上界为 $C_{m,j}W\prod_\nu A_{l_\nu}$。若该侧在某一中间前缀的 $\alpha$ 净荷绝对值至少三，再付该步的相邻权比。在逐个剥取短对的误差中，被剥的两个标签均在旧第一层以内，翻转它们不改变任何旧前缀的净荷。对同一中间壳的重复标记，若彼此相距至少 $s$，也仍是至多每两枚标签一对短配，层中共有 $2q$ 枚时额外放大至多 $C_q(A_s/A_l)^q$。所以[集中式 (2)](concentration.md)保持成立。
* 单个辅助标记的端点不匹配，反转一条原正标签 $t$ 至负根的段后，根侧在辅助标记所在壳及以内的 $\alpha$ 净荷为三。具体地，新荷为原 $\alpha$ 荷加 $2u-2t$，$u$ 是中间标记，$t$ 在原探针或另一侧。因此上界 $C_m W A_l$ 再付 $C A_r/A_l$。对[盒内读数的切口](endpoint.md#还原两个局部读数)保留两份荷 $P^*-a+u-i+j,a-u+i-j$，其中 $P^*$ 是原标记物理源，$i,j$ 为小盒与半径 $\lfloor l/4\rfloor$ 壳的切口。两者合计仍是 $P^*$，所以各旧前缀的计数不动。根与首层之间共增加 $u,i,j$ 三对物理标签，可另付 $C A_l^3$。确实切口靠近 $a$ 时，唯一相距可小于 $cl$ 的 $a,i$ 在同一物理层中同为正。靠近 $b$ 时 $b,i$ 同为负。故不会额外出现更短的异号配对。对两个壳求和仍只付 $C(H+1)^2l^2$。这说明[读数比较中的全部误差](concentration.md#用同一混合律比较两个源)都可用 $W$ 计量。

因此每个固定 $D>0$，在 $p(\log r)^D\to\infty$ 的列上，都有 $F_f(U)=p F(U)+o(pW)$，对全部倍率一致。这里 $p$ 是旧读数的根期望。这个误差在同盒 $q$ 枚额外标记的分格中仍按[近对放大 (5)](insertion.md)求和。故[跨壳的配对计数](carrier.md)原样成立。若 $s_i=\pm1$ 且各使用层只插入一对标记，则由[任意倍率的 Wick 下界 (1)](split.md)，[符号和 (3)](trial.md#净荷在正负一间变动)也成立。这些断言都是固定 $m$ 后沿 $n\to\infty$、最小相邻倍率趋于无穷的任意列。各个被省去的配对只收取相邻层的权比，不涉及最大倍率。

最后按[正部估计 (5)–(7)](trial.md)先选 $t,m,\theta$。若不能取一个固定下限 $d$ 及统一误差常数，只须令 $d$、所需误差常数及 $n$ 同时趋于无穷，便与上述任意列的估计矛盾。因而对任意固定 $\epsilon>0,D>0$，存在 $m,d,\theta$ 使
$$
 \mathbb E_*[f\,;M_i<\theta X_{r_i}\text{ 对所有 }i]
       \le\epsilon p+C_{\epsilon,D}(\log r_1)^{-D}                   \tag{4}
$$
对满足所需逐壳条件且 $r_{i+1}\ge d r_i$ 的任意半径成立。$M_i$ 仍从根追至首次距根 $\lceil r_m^8\rceil$，截断例外按最大半径计。

## 选择转折列

由 (1) 和[临界折叠下界](../../sector/fold.md)有
$$
       X_s=s^{3/2+o(1)},\quad g(s)=s^{-3/2+o(1)}.
$$
确实 $g(s)\lesssim X_s/s^3\le s^{-3/2+o(1)}$，故 $1+\sum_{l\le s}l g(l)\le s^{1/2+o(1)}$，折叠下界给相反幂。取 $b>\max(0,b_0)$，由[转折纪录的选法](trial.md#选取相邻放大比转折的纪录)，在同一列 $R=2^L$ 上有 (2) 中的两次放大比条件，并有
$$
        D_R\lesssim L^b,\qquad
        D_{2^i}\gtrsim D_R(i/L)^b\quad (1\le i\le L).               \tag{5}
$$
该处选择只用 $D_s=s^{o(1)}$。

给 $j\ge0$ 写 $h_j=2^{3j/2}g(2^j)$。由立方壳求和有
$$
          \sqrt{D_{2^i}}\lesssim \sum_{j\le i}2^{-3(i-j)/2}h_j .
$$
又 $\sum_{j\le L}h_j^2\lesssim\mathcal B_R$，用半径与 $2^j$ 同阶的一范数内球壳即可。由可和卷积和 (5)，$\mathcal B_R\gtrsim\sum_{i\le L}D_{2^i}\gtrsim L D_R$，证明 (2) 余下部分。

## 分开选择多个高权壳

设 $\mathcal R$ 为[下降纪录](../../large-charge/rootring.md)的二进指标，故每个所用半径均满足 (4) 的单壳条件，向内增长可取 $\rho=1/2$。固定 $1\le \alpha<\beta\le4$。对充分大的 $J$ 有
$$
       \sum_{j\in\mathcal R\cap[\alpha J,\beta J]}D_{2^j}
             \gtrsim_{\alpha,\beta}
        \sum_{(\alpha+\tau)J\le i\le(\beta-\tau)J} D_{2^i},
        \qquad \tau=(\beta-\alpha)/4 .                              \tag{6}
$$
说明为何两端可以留任意小的固定比例。$\log h_i=o(i)$ 使上述卷积在所用 $i$ 上来自 $j<(\alpha+\tau/2)J$ 的部分为 $O(\exp(-c_\tau J))$，而每个 $\sqrt{D_{2^i}}=\exp(o(J))$。故右边由较大指标的 $h_j^2$ 之和控制。把非纪录 $j$ 归到不晚于它的最近一次 $2^j h_j$ 历史纪录 $k$，则 $h_j\le2^{-(j-k)}h_k$，且 $k\ge\alpha J$，否则违反 $\log h_i=o(i)$。若纪录尚未满足下降条件，下一步仍为纪录且 $h$ 至少放大 $2^{1/5}$。同样由 $\log h_i=o(i)$，在到达 $\beta J$ 以前必有满足下降的纪录。两次归并的代价都是几何和。由 $h_j^2\lesssim D_{2^j}$ 得 (6)。

取 $0<\delta<1/2$ 使 $1-(b+1)\delta>\gamma$，取 $D>b+2$ 及 $2\epsilon<4096^{-2D/\delta}$，用 (4) 固定试验参数。在 $L^{1-\delta}\le J\le L/128$ 时，将 $[J,4J]$ 内取出 $m$ 个两两分离的子区间 $[\alpha_i J,\beta_i J]$，间隔和长度都是 $J$ 的固定正比例。用 (5)、(6)，每一子区间中的下降纪录总权满足
$$
         W_i=\sum_{j\in\mathcal R\cap[\alpha_i J,\beta_i J]}D_{2^j}
                        \gtrsim_m D_R J(J/L)^b .
$$
在各区间中独立按此权选择一个半径，供 (4) 使用。为得到只依赖根前缀的事件，预先把整段的读取半径扩为 $2^{32J}$，对各个下降纪录都以这个半径计算两根前缀的环带份额。若它达到 $\theta X_{2^j}$ 则称该纪录成功。扩展前缀只会增加份额。

设 $E_J$ 为上述子区间中全部成功纪录的总权小于 $\min_i W_i/2$。在 $E_J$ 上，按样本固定后选出的 $m$ 个半径都失败的概率至少一半，这是对各区间被抽到成功纪录的概率作并集界。对 (4) 再平均抽取结果，得
$$
            \mathbb E_*[f\,;E_J]\le 2\epsilon p+C J^{-D}.
$$
用[条件命中后的分段递推](trial.md#对无偏容量的推论)，从 $J_1=\lceil L^{1-\delta}\rceil$ 起反复乘 $4096$，直到不超过 $L/128$。所有这些事件同时发生的根概率至多 $C L^{-D}$。若某一段不发生，则由成功壳的有界重叠及 $g(18r_i)\gtrsim A_{r_i}$，在深窗内区根处势至少
$$
                 c D_R J(J/L)^b\ge c D_R L^{1-\delta(b+1)} .
$$
按[均衡测度与去偏](cost.md#对低势点求和)以此为门槛，乘回 $A_R$ 后代价至多
$$
                  C L^{-1+\delta(b+1)}
                       + C D_R\big(L^{-D}\log L+R^{-c}\big) .
$$
由 (5) 即得 (3)。

上述二点和的上指数等于 $3/2$ 时，允许各固定倍数之间出现任意长的低增长区间。若 $p_+>3/2$，参见[上指数放宽](profile.md)。若 $D_R$ 最终快于所有对数幂，本页仍未证明小代价修正。在 (1) 的范围内，余下问题是如何在同一修正势上控制固定正源的延拓损失。
