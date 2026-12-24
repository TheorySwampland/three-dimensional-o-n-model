# 根的可逆增删与每圈经过的根数

**研究推导，待复核。** 取[足迹与实际时间](mark.md)中的联合律。可用一个直接的可逆过程逐根增删，经过很多根的额外圈更快消失。在磁极点上，各枚宏观圈的长度和经过的根数有联合极限。这里允许看额外表里每一枚圈，不把[两组总时长的换算](mark.md#两枚圈与同点四荷)当成逐圈的换算。

## 可逆过程

有限零场铁磁单位球面图，$N\ge2,\ \kappa=N/2$，取非负表 $H$ 和 $t>0$。记
$$
      y_i=t H_i/N,\quad a=1+1/\kappa,\qquad P_t=P(tH).
$$
按 $p_S\prod_{i\in S}(tH_i)/P_t$ 取根集 $S$。给定 $S$，用[额外表](mark.md#额外圈)，包括根上的零步停留以及强度一的所有碰根非零步圈。令 $U$ 为根和额外圈足迹的并，$q$ 为剩余平方半径。只保留 $S$ 和额外表，普通真空已积分。

以下过程关于这份概率可逆。

* 对 $i\notin U$，以率 $y_i$ 加入根 $i$。在当前 $q$ 上取归一化的 $i\to i$ 普通闭步，分解为该点的零步停留与一份碰该点的额外圈，一并加入表。
* 对 $i\in S$，以率一去掉根 $i$，去掉它的零步停留和一切经过它的额外圈。即使一枚圈也经过其它根，仍在本次去掉。

有限图上总率至多 $|V|+\sum_i y_i$。核对详细平衡时，在含 $i$ 的表中先给出不经过 $i$ 的部分。它由根集 $S\setminus\{i\}$ 产生，须避开 $i$。剩下触 $i$ 的表与普通真空在剩余半径上恰为一条单根闭步与它的余真空。其未归一质量相对当前普通真空为 $q_i/N=1/N$，乘根权 $tH_i$ 就是 $y_i$。各部分的实际时间按卷积扣去，见[顺时擦环的变换 (4)](erasure.md#避开硬点的擦环)。故两种转移的联合质量相同。

沿用[全根表 (4)](mark.md#所有根一起求和)的 $T_0,D_H,R_H$。记 $M=|S|$，$c_j$ 为当前可删除的根中删去后会使 $j$ 离开 $U$ 的根数，置 $C_H=\sum_j H_j c_j/N$。对生成元 $\mathscr L$，
$$
      \mathscr L M=t(T_0-D_H)-M,\qquad
              \mathscr L D_H=t R_H-C_H .
$$
第二式因加入 $i$ 时，对旧足迹以外的 $j$，新闭步到过 $j$ 的概率正是 $K^q_{ij}$，用[两根避开](erasure.md#依次避开及任意标记的真实避开)即可，$q_i=q_j=1$。所以
$$
    \boxed{\begin{aligned}
       \mathbb E_t C_H&=t\mathbb E_t R_H,\\
       \operatorname{Var}_t M-\mathbb E_t M
         &=-t\operatorname{Cov}_t(M,D_H)
                       =t^2(\operatorname{Var}_t D_H-\mathbb E_t R_H).
    \end{aligned}}                                                  \tag{1}
$$
确实单位大小增删给 $-\mathbb E_t[M\mathscr L M]=\mathbb E_t M$，末式也可直接由 $P_t$ 的二阶导数得到。在[磁极点](mark.md#所有根一起求和)上 $\mathbb E_t C_H/\mathbb E_t D_H$ 趋于 $(1+a t)/(1+t/\kappa)$。不同圈的足迹可重叠，有限图中不将 $C_H$ 逐项换为各圈的根数乘足迹权。

## 两组有根数的圈表

再抽出剩余半径 $q$ 上的普通真空。两组圈均记
$$
        x_\gamma=H\cdot T^\gamma/2,\qquad
        k_\gamma=\sum_{i\in S} I_i^\gamma .
$$
这里只记录使用边的圈，根上的独立零步停留不入表。沿用[独立取点页](sample.md#对角标记的边缘律)的三维最近邻、$\beta_*$、W、固定有限 $N\ge3$、可积二荷牛顿纪录、增边图 $J'$、$H$ 及取限次序。对固定 $t>0,\epsilon>0$，限制到 $x_\gamma\ge\epsilon$，两组 $(x_\gamma,k_\gamma)$ 表联合收敛到两份独立 Poisson 表，强度分别是
$$
 \boxed{\begin{aligned}
      &\kappa e^{-(1+a t)x}
                   \frac{(t x)^k}{k!}\frac{dx}{x},
                                   && k=0,1,\ldots
                                             &&\text{普通圈},\\
      &e^{-(1+a t)x}
                   \frac{(t x)^k}{k!}\frac{dx}{x},
                                   && k=1,2,\ldots
                                             &&\text{额外圈}.
 \end{aligned}}                                                     \tag{2}
$$
并且在这份限制下，以趋于一的概率没有两枚不同圈经过同一根。因此任一宏观额外圈的瞬时删除率是其标记 $k$，不同的这类圈不会在同一步被删。以上是平衡下的结论，未断言整条平稳过程有某个动力学极限。

## 在原真空里抽候选圈

证明 (2)。先做有限图恒等式。取 $m$ 枚有编号的互异候选圈，编号集分为 $O,E$ 两组，分别要求是普通和额外圈。给各自长度放 $0\le f_l\le1$，各自根数放 $z_l^{k_l}$，$0\le z_l\le1$。以下各和均遍历指定组别中互异的非零步圈。左侧 $k_l$ 和 $x_l$ 分别是所选圈的根数和长度。右侧在未加标记的原真空 $J'$ 中选候选圈 $\eta_l$，不分组别，置
$$
   q'=\mathbf1-\sum_l T^{\eta_l},\qquad
   r_i(B)=\prod_{l=1}^m z_l(B)^{I_i^{\eta_l}},\qquad
   z_l(B)=
        \begin{cases}0&l\in B,\\ z_l&l\notin B .\end{cases}
$$
约定 $0^0=1$。用 $P_{q'}$ 表按剩余半径确定的对角多项式，见[一份标记表](erasure.md#一份标记表)。则
$$
 \begin{aligned}
  &\mathbb E_t\sum_{\gamma_l\ \mathrm{互异}}^{O,E}
              \prod_{l=1}^m f_l(x_l)z_l^{k_l}\\
  &\quad=\frac{\kappa^{-|E|}}{P_t}
        \mathbb E_{J'}\sum_{\eta_l\ \mathrm{互异}}
             \prod_{l=1}^m f_l(x_l)
               \sum_{B\subset E}(-1)^{|B|}P_{q'}(tH r(B)).
 \end{aligned}                                                      \tag{3}
$$
确实给定 $S$，先从普通和额外两份圈表抽指定的几枚，依[指定真空圈的卷积](../saturation/loop/palm.md#指定真空表)，每枚普通圈给强度 $\kappa$，每枚额外圈给强度一且须经过 $S$。剩余两份表的总质量相对 $q'$ 的普通真空恰为对角系数 $p_S(q')$。对额外候选圈必须有根的事件用容斥，再对 $S$ 求和给 $P_{q'}$。右侧候选圈都从原真空抽，故要补 $\kappa^{-|E|}$。即使多圈共同经过同一根，$r_i(B)$ 的乘积仍正好给该根对所有圈的读数。

在 (3) 的每个 $B$ 项中，把 $P_{q'}$ 换成[真空圈乘积](mark.md#两枚圈与同点四荷)的条件均值。消去 $P_t$ 后，在同一完整原真空中得到因子
$$
  \frac{\displaystyle
    \exp\!\left[-\frac t\kappa\sum_l x_l
                    -t\sum_i H_i q'_i(1-r_i(B))/N\right]\,
       \prod_{\gamma\notin\{\eta_l\}}
                  w\!\left(t\sum_i H_i r_i(B)T_i^\gamma/2\right)}
       {\displaystyle\mathbb E_{J'}\prod_\gamma w(t x_\gamma)},
       \qquad
         w(y)=\frac{\kappa+1-e^{-y}}\kappa e^{-y/\kappa}.            \tag{4}
$$
这是因给定候选圈后其余原真空正是在 $q'$ 上抽样。分子在 $[0,1]$，分母趋于 $p(t)>0$。

## 足迹的替换

只选 $x_l\ge\epsilon$ 的圈时，在原真空下对取法一致地有
$$
 \begin{aligned}
       \sum_i H_i q'_i(1-r_i(B))/N
                &=\sum_l(1-z_l(B))x_l+o_{\Pr}(1),\\
      \prod_{\gamma\notin\{\eta_l\}}
                  w\!\left(t\sum_i H_i r_i(B)T_i^\gamma/2\right)
                &=\prod_{\gamma\notin\{\eta_l\}}w(t x_\gamma)
                                                     +o_{\Pr}(1).
 \end{aligned}                                                      \tag{5}
$$
第一式先用[两份足迹的交叠 (5)](sample.md#独立根切到的圈)去掉同时属于两枚候选圈的点。对一枚候选圈，
$$
     \sum_i H_i q'_i I_i^{\eta_l}/N
         = D_{\eta_l}-x_l/\kappa+o_{\Pr}(1)
         = x_l+o_{\Pr}(1).
$$
首项 $D_{\eta_l}=\sum_i H_i I_i^{\eta_l}/N$ 由[单圈停留分布](site.md#通过极点和带标记的增边)为 $a x_l+o_{\Pr}(1)$，扣掉该圈自己的时间是 $x_l/\kappa$。因而此处给出的是 $x_l$，独立根表中的时长参数则有额外的 $a$。

第二式用 $|w'(y)|\le C\min(y,1)$ 及 $0<w\le1$。对 $x_\gamma<\xi$，乘积差中相应的费用至多为
$$
             C_t \xi \sum_{i,l}H_i I_i^{\eta_l},
$$
因为所有圈在一点的总时间为一。对 $x_\gamma\ge\xi$，除去候选圈后，先用同一交叠结论，取阈值 $\min(\xi,\epsilon)$。零步圈各有 $x_\gamma\le\|H\|_\infty/2$，故不造成例外。所需圈数紧，最后送 $\xi\downarrow0$ 得 (5)。

若还要求不同候选圈不共用根，可在 (3) 里把每个同时属于至少两枚候选圈的 $r_i(B)$ 改成零。由交叠趋零，(5) 完全不变。尤其取两枚候选圈时，碰到共同根的圈对数期望趋零。

## 点过程的识别

(5) 的误差传过 (3) 的期望，因为原真空中长度至少 $\epsilon$ 的圈数受 $\epsilon^{-2}\sum x_\gamma^2$ 上控，有各阶一致矩。由[未删前的圈 (6)](../arrival/law.md#未删以前的圈)，$\sum x_\gamma^2\delta_{x_\gamma}$ 收敛到以 $\kappa e^{-x}dx/x$ 为强度的 Poisson 长度表乘平方长度后的测度。所有 $f_l$ 先取支在 $[\epsilon,\infty)$ 的连续函数。在 (4) 乘积中 $\log w(t x)/x^2$ 有界，零点可连续延拓，指定的有限枚圈可单独除掉，故可先作长度截断，再取此极限。即使除掉各候选圈的因子，整个余乘积仍至多一，因此截断在无穷远的误差可用圈数的矩和紧性控制。

对极限 Poisson 表使用阶乘矩公式。未选圈贡献的乘积均值恰与 (4) 的分母相消。由 (3) 和 (5)，剩下每枚普通候选圈的积分因子为
$$
      \int_\epsilon^\infty f_l(x)\,
         \kappa e^{-x}e^{-t x/\kappa}e^{-t(1-z_l)x}\frac{dx}{x} .
$$
额外候选圈用同一因子除以 $\kappa$ 再减去 $z_l=0$ 的值。这些就是 (2) 的各标记生成函数，所有编号的读数相乘。

固定 $\epsilon$ 时取 $f_l=1$ 也成立，由长度边界无原子及上述截断。于是总数各阶阶乘矩和任意固定次乘积的标记生成函数均收敛。具体地一次强度在长度方向紧，根数方向由 $z\uparrow1$ 时的生成函数连续性得到紧性。每个子列极限上可由更高阶矩保留所列乘积，再按根数的幂级数唯一性逐项读取各阶阶乘矩。对有限个互不交、边界零测的集合，所得联合矩正是独立 Poisson 计数的矩，后者有指数矩，故唯一。这就证明 (2)。

(2) 对额外表的圈没有直接给出 $\epsilon\downarrow0$ 时的总枚数控制。特别是单根闭步中的许多小圈未必能按枚数丢弃。按实际删量则由[总时长极限](mark.md#极点常数)和 (2) 可知，先取格距及极点极限，再送 $\epsilon\downarrow0$，所有额外小圈连同根上零步停留的总 $H$ 时间趋零，依概率成立。确实额外表的总时间有给定的极限，(2) 中额外宏观圈的总时间在去掉截断后也有这同一极限。沿任意共同子列保留两者的大小顺序，等分布和有序性使极限几乎处处相等。
