# 独立稀疏取点后，根之间的图只余不交圈

**研究推导，待复核。** 在[磁极点](../arrival/puncture.md)的三维最近邻、周期磁化率端点 $\beta_*$、W、可积二荷牛顿纪录和增边方案下，独立抽取一批格点，平均有发散多个点。把原真空在这些点以外逐点配好，删去回到同一个根且不经过其它根的段。剩下的图以趋于一的概率是孤立点和若干互不交的圈，各种圈数的联合极限可以显式计算。这给出[对角标记](mark.md)的另一种条件计算。以下没有用独立采样代替给定整份圈图之后的条件标记律。

## 根之间的有限图

先取任意有限零场铁磁单位球面图，固定 $N\ge2,\ \kappa=N/2$，$S$ 是根集。用[边重数和实配对表](join.md#用原图的度数和圈计数)，在原真空中暂不看根上的配对。每个根的每个边端顺着已配好的边端走到下一根，所得无向段只计一次。抛开两端相同的段，只保留两端不同的段，得到 $S$ 上的无自边多重图 $G_S$。各点都有偶数度，写为 $2e_i$。零步圈不入图。

对正实数 $\alpha$ 定义
$$
       Z_\alpha(G)=
       \left(\prod_{i\in S}\frac1{2^{e_i}(\alpha)_{e_i}}\right)
                          \sum_\pi(2\alpha)^{c(\pi)} ,
$$
$(\alpha)_e$ 是上升阶乘，$\pi$ 遍历多重图上所有逐点配对，$c(\pi)$ 是配成的圈数。若 $2\alpha$ 是正整数，这正是独立均匀单位球面向量在每边放内积后所得乘积的均值。记
$$
                    W_\lambda(G)=\frac{Z_{\lambda\kappa}(G)}
                                            {Z_{\kappa}(G)} .
$$
对 $P(h)=\sum_S p_S\prod_{i\in S}h_i$ 的[对角系数](join.md)，有
$$
 \boxed{\begin{aligned}
      w_S:=N^{|S|}p_S&=\mathbb E W_a(G_S),\qquad a=1+1/\kappa ,\\
       0<W_\lambda(G)&\le \lambda^{\,c(G)-|S|}\qquad(\lambda\ge1).
 \end{aligned}}                                                     \tag{1}
$$
$c(G)$ 是图的连通分量数，孤立点各算一个。若 $G$ 中各点度数至多二，第二行取等号，两个点之间的双边算作一个长二圈。

为证第一式，按[碰根圈的计数 (1)](join.md#用原图的度数和圈计数)，碰到 $S$ 的圈权从 $2\kappa$ 改为 $2(\kappa+1)$，每根另乘 $\kappa/(\kappa+d_i)$，$2d_i$ 为原图边重数的总度。故在给定根外配对后，比例恰为包含自返段的图上 $Z_{\kappa+1}/Z_\kappa$。每根自返段对球面积分给因子一，可以删去。也可在配对中逐个插回这些段，在度为 $2e$ 处插一条自返段，配对和乘 $2(\alpha+e)$，恰被前因子消去。

为证第二行，从空集起在 $G$ 中逐个选根。对已选集 $I$，将所有经过 $I$ 的圈权改为 $2\lambda\kappa$，并对 $i\in I$ 乘 $(\kappa)_{e_i}/(\lambda\kappa)_{e_i}$。选完时得到 $W_\lambda$。每步要加 $i$ 时固定它以外的配对。此处从 $i$ 回到自身的 $e_i$ 个半成品中，有 $l$ 个经过 $I$。按[有根和无根半成品的插入](join.md#用原图的度数和圈计数)，该步条件质量之比为
$$
        \frac{(\lambda\kappa)_{e_i}}
             {(\lambda\kappa)_l(\kappa+l)_{e_i-l}}\,
        \frac{(\kappa)_{e_i}}{(\lambda\kappa)_{e_i}}
                              =\frac{(\kappa)_l}{(\lambda\kappa)_l}.
$$
这至多一，若 $i$ 直接邻接已选点，$l\ge1$，于是至多 $1/\lambda$。在每个连通分量中按一棵生成树选点即得所需上界。孤立点和圈图的精确值由定义立得。

## 对角标记的边缘律

写 $\widehat K_{ij}$ 为单位方向的二荷相关，$\widehat K_{ii}=1$，沿用[足迹页](mark.md#给定标记的表)的单位。对 $i\notin S$ 有
$$
      \boxed{\qquad
           0\le w_S-w_{S\cup\{i\}}\le \sum_{j\in S}\widehat K_{ij}.
           \qquad}                                                  \tag{2}
$$
由[真实避开 (7)](erasure.md#依次避开及任意标记的真实避开)，左边的差是 $w_S$ 乘根闭步经过 $i$ 的概率。用[额外圈的表](mark.md#额外圈)，经过 $i$ 必有一枚额外圈同时经过 $i$ 和某个 $j\in S$。对每个 $j$，将其排到首根，则所有经过 $j$ 的额外圈均计入这条根闭步。后面每根的闭步总质量至多 $1/N$，因为即使放开避开限制，质量也只是当前根的剩余平方半径除以 $N$。所以该项至多是单根 $j$ 的闭步经过 $i$ 的概率，即 $1-N^2p_{\{i,j\}}=\widehat K_{ij}$，最后用[二点主子式](../arrival/hole.md#剩余半径)。

以下转到所述[极点图 $J'$ 及同一 $H$](../arrival/puncture.md#两份多项式)。记
$$
       P_t=P(tH),\quad y_i=tH_i/N,\quad
        \mathbb P_{\rm ind}(i\in S)=\frac{y_i}{1+y_i},
                          \qquad t>0 .
$$
$\mathbb P_{\rm ind}$ 下各点独立，$S$ 与真空独立。写 $\mathbb E_{\rm ind}$ 时一并平均独立真空。记[实际标记律](mark.md#所有根一起求和)的 $S$ 边缘为 $\mathbb P_t$。先送热力学及格距，再送 $\delta\downarrow0$。有
$$
  \boxed{\qquad
         w_S\longrightarrow p(t)=\frac{1+a t}{(1+t/\kappa)^{\kappa+1}}
                 \quad\text{于 }L^2(\mathbb P_{\rm ind}),\qquad
         \|\mathbb P_t-\mathbb P_{\rm ind}\|_{\rm TV}\to0 .
          \qquad}                                                  \tag{3}
$$
由 (2) 和独立变量的方差分解，
$$
   \operatorname{Var}_{\rm ind} w_S
       \le \sum_i y_i
         \left[\left(\sum_{j\ne i} y_j\widehat K_{ij}\right)^2
                        +\sum_{j\ne i} y_j\widehat K_{ij}^2\right]\to0 .
$$
具体地，按任意次序揭示各点，鞅差的平方均值至多为给定其余点后该坐标的平均条件方差，后者用 (2)。首项趋零由[一处平移平均 (8)](mark.md#两枚圈与同点四荷)，第二项由[两处平移平均](site.md#通过极点和带标记的增边)，那里用的 $K$ 与 $\widehat K$ 只差依赖 $N$ 的固定因子。均值为 $P_t/\prod_i(1+y_i)$，由 $\sum_i y_i^2\to0$ 和[极点公式](../arrival/puncture.md#两份多项式)趋于 $p(t)>0$。实际标记边缘对独立根集的密度正是 $w_S/\mathbb E_{\rm ind}w_S$，故得 (3)。

## 独立根切到的圈

在 $\mathbb P_{\rm ind}$ 中把原真空各点配对全部补上，令
$$
       x_\gamma=\frac12\sum_i H_i T_i^\gamma,\quad
       D_\gamma=\frac1N\sum_i H_i I_i^\gamma,\qquad
       k_\gamma=\sum_{i\in S} I_i^\gamma .
$$
$I,T$ 如[单圈停留分布](site.md)，零步圈 $I=0$。对任意 $\epsilon>0$，限制到 $x_\gamma\ge\epsilon$，有带标记 Poisson 表的收敛
$$
     \boxed{\quad
       \sum_{\gamma}\delta_{(x_\gamma,k_\gamma)}
       \ \Longrightarrow\ \operatorname{PPP}\left(
            \kappa e^{-(1+a t)x}
                     \frac{(a t x)^k}{k!}\frac{dx}{x}\right),
           \qquad k\in\{0,1,\ldots\}.
             \quad}                                                 \tag{4}
$$
并且在这份限制下，任意两枚不同圈以趋于一的概率不含共同根。对 $k\ge2$ 的部分可去掉 $x_\gamma\ge\epsilon$，得到有限点表的收敛。这里 $\operatorname{PPP}$ 表指定强度的 Poisson 点过程。

先说明两圈交叠的控制。对固定 $\epsilon>0$，有
$$
 \begin{aligned}
    \mathbb E_{J'}\sum_{\gamma\ne\eta}
            x_\gamma x_\eta\sum_i H_i T_i^\gamma T_i^\eta&\to0,\\
    \max_{\gamma\ne\eta:\, x_\gamma,x_\eta\ge\epsilon}
                        \sum_i H_i I_i^\gamma I_i^\eta
                              &\to0\quad\text{依概率}.
 \end{aligned}                                                      \tag{5}
$$
第一行就是[同点四荷 (7)–(8)](mark.md#两枚圈与同点四荷)中两枚不同原圈的估计。第二行的空最大值取零。先限两圈在 $i$ 的时间都至少 $\xi>0$，用第一行除以 $\epsilon^2\xi^2$。其余位置在至少一枚圈上有 $I_i=1,\ T_i<\xi$。以连续函数 $f$ 夹在 $\mathbf1_{[0,\xi]}$ 和 $\mathbf1_{[0,2\xi]}$ 之间，用[单圈经验律 (7)](site.md#通过极点和带标记的增边)，这部分的 $H$ 权至多为 $C_N\xi\max_\gamma x_\gamma+o_{\Pr}(1)$。由[原圈极限 (6)](../arrival/law.md#未删以前的圈)最大长度紧，送 $\xi\downarrow0$ 得 (5)。同一原圈极限给出 $x_\gamma\ge\epsilon$ 的枚数紧。故这些圈同时含有某个共同根的两两并事件，给定真空后的概率趋零，因每个位置入选概率至多 $tH_i/N$。

由单圈经验律及 $\sum y_i^2\to0$，在上述各圈上同时有
$$
          \sum_i \frac{y_i}{1+y_i} I_i^\gamma
                                  =t D_\gamma+o(1)
                                  =a t x_\gamma+o_{\Pr}(1).
$$
先删去属于两枚以上所选圈的格点，各圈上现在独立取根，所损概率和均值均由 (5) 趋零。每个点的 Bernoulli 取点可换成同均值的 Poisson 取点，总变差至多常数乘 $\sum_i y_i^2$，由逐点零、一和余下各项比较即得。于是给定各圈，标记趋于按 $a t x_\gamma$ 的独立 Poisson 标记。用原圈极限得 (4)。

最后
$$
   \mathbb E_{\rm ind}\#\{\gamma:k_\gamma\ge2,\ x_\gamma<\epsilon\}
                     \le \frac{t^2}2\,
                          \mathbb E_{J'}\sum_{x_\gamma<\epsilon}
                                                 D_\gamma^2 .
$$
右侧在极限中再送 $\epsilon\downarrow0$ 时为零。确实单圈经验律给出 $\mathbb E\sum_\gamma(D_\gamma-a x_\gamma)^2\to0$，而[原圈极限](../arrival/law.md#未删以前的圈)中平方长度和一致可积，在零点无质量。这就给出 $k\ge2$ 的全表收敛。

## 收缩后的度数

有
$$
        \boxed{\qquad
        \mathbb P_{\rm ind}\{\exists i\in S:\ e_i\ge2\}\to0 .
                       \qquad}                                      \tag{6}
$$
确实若有这样的点，按固定次序选第一个。它的选取只看根外的配对及边重数。再给出其它各根的配对，在该点未接的半成品中，恰有 $e_i$ 个从它回到自身的段经过其它根。原因是外部配对给出的自返段不经过其它根，剩下的 $2e_i$ 枚边端一出发必碰到其它根，最后成对接回。

取其中两个半成品，按真空配对补齐该点。它们成为两枚不同圈的条件概率恰为 $\kappa/(\kappa+1)$。按[局部排列圈](join.md#用原图的度数和圈计数)，可先只在这两枚上取权 $\kappa$ 的排列圈，再插入余下半成品，每次插入都不合并或分裂旧圈。此事件一旦发生，有两枚 $k_\gamma\ge2$ 的不同圈共用根 $i$。由 (4)–(5) 及小圈截断，其概率趋零，故得 (6)。

在度数全不超过二的事件上，恰有每枚 $k_\gamma\ge2$ 的圈给出 $G_S$ 中一枚长 $k_\gamma$ 的圈。沿原圈只记录依次经过的根，连续相同的根合成一次。若在环形次序中仍有重复，就会产生度至少四。不同圈共用根也会产生度至少四。所以对 $l\ge2$，$G_S$ 中长 $l$ 的圈数联合趋于独立 Poisson 变量，均值为
$$
                    \mu_l=\frac{\kappa}{l}
                           \left(\frac{a t}{1+a t}\right)^l .       \tag{7}
$$
该收敛包括圈的总数和非孤立点的总数，因 (4) 中 $k\ge2$ 的有限表在离散标记空间上紧。也可直接用 $k\mathbf1_{k\ge2}\le k(k-1)$ 和小圈截断。

## 改变根之间的圈权

由 (1)、(6)、(7)，任取实数 $\lambda\ge1$，
$$
 \begin{aligned}
       \mathbb E_{\rm ind}W_\lambda(G_S)
        &\longrightarrow
          \exp\left(\sum_{l\ge2}\mu_l(\lambda^{1-l}-1)\right)\\
        &=(1+a t)^{\kappa(\lambda-1)}
              \big[1+a t(1-1/\lambda)\big]^{-\kappa\lambda}.
 \end{aligned}                                                      \tag{8}
$$
第一行只须有界收敛，第二行把两项对数幂级数相减。$\lambda=a$ 时复得 (3) 中的 $p(t)$。令 $\lambda\to\infty$，由 (1) 得到收缩图完全无边的极限概率
$$
                  \exp\!\left[-\kappa\left(
                           \log(1+a t)-\frac{a t}{1+a t}\right)\right].
$$
这份图是独立稀疏采样后再看原真空根外配对产生的图。若直接用实际标记律的根集并独立重抽原真空，由 (3) 也有同样的结果。若标记与真空共用原先的联合权，(1) 所示的条件权会改变圈数的分布。
