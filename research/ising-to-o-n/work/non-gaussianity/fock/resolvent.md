# 实稳定多仿射式中同时消去多对二点

**研究推导，待复核。** 本页只用[实稳定三阶判别式](../slow/array.md#实稳定多项式的一项微分界)。允许若干对二点特别大。在每一对的二变量多项式即将为零处，同时给两变量取相同的实值，然后外推到零点并平均两种符号。这能对所有指定对同时作 Wick 消去。

## 两点及块

令 $P$ 是 $k$ 变量实稳定多仿射多项式，$P(0)=1$，$\partial_i P(0)=0$。设
$$
         B_{ij}=-\partial_i\partial_jP(0),\qquad
                W_{ij}=\sqrt{B_{ij}},
$$
两阵均逐项非负，且对角为零。这里 $W$ 表逐项开根。用 $p_I=[t_I]P$，$t_I=\prod_{i\in I}t_i$，$I\subseteq[k]$。可把 $p_I$ 形式地写成 $\mathbb E\prod_{i\in I}Z_i$，只用各标号至多一次，不要求有相应的概率。若 $P$ 来自中心化随机变量，那么 $-B$ 的非对角元正是两点。

把标号分成单点及若干不交的对，记块表为 $\mathcal C$，其中的对为 $\mathcal D$。令 $W^\times$ 将 $W$ 每块内部置零，其余不变。选正数 $h_i$，每个块内相同，令 $H=\operatorname{diag}(h_i)$，要求
$$
                \|H^{-1/2} W^\times H^{-1/2}\|_{\rm op}\le1 .
                                                                    \tag{1}
$$
对任意 $I$ 定义
$$
       F(I)=\prod_{i\in I}h_i
            \prod_{\{a,b\}\in\mathcal D,\ a,b\in I}
                            (1+W_{ab}/h_a).
$$
存在绝对常数 $C$，有
$$
 \boxed{\begin{aligned}
 \left|\mathbb E
      \prod_{\{a,b\}\in\mathcal D:\ a,b\in I}(Z_a Z_b+B_{ab})
      \prod_{i\text{ 在 }I\text{ 中落单}} Z_i\right|
                       &\le C^{|I|}F(I),\\
 \left|[t_I]P(t)\exp\!\left(\sum_{a<b} B_{ab}t_at_b\right)\right|
                       &\le C^{|I|}F(I).
 \end{aligned}}                                                     \tag{2}
$$
第二行是对所有配对的 Wick 排序，系数符号已经用 $-B_{ij}$ 是两点计入。对 $|I|\ge3$ 还得
$$
          |[t_I]\log P(t)|\le |I|! C^{|I|} F(I) .                  \tag{3}
$$
若 $W_{ab}\gg h_a$，一对所付的是 $h_a(h_a+W_{ab})$，比 $W_{ab}^2$ 少一份内边开根。这里并未要求其余各标号之间的相对距离有下界。

## 有号盒中的行列式比较

给 $u_i>0$，记 $M=\operatorname{diag}(u)-W$。假定 $M\succ0$。取每块内相同的符号 $\sigma_i=\pm1$，可在不同块分别取正负。则
$$
   \boxed{\quad
    0<\left(\prod_i u_i\right)P((\sigma_i/u_i)_i)
              \le \frac{\prod_{A\in\mathcal C}\det(M_{AA})^2}
                         {\det M}.
         \quad}                                                    \tag{4}
$$

先在 $P(x)>0$ 的实邻域中置 $D_{ij}(x)=\sqrt{-\partial_i\partial_j\log P(x)}$，包括对角。写 $s_i=1/u_i$。在 $|x_i|\le s_i$ 中有
$$
   P(x)>0,\qquad
   D(x)\le W\big(I-\operatorname{diag}(|x|)W\big)^{-1}               \tag{5}
$$
逐项成立。确实 $\|\operatorname{diag}(\sqrt s)W\operatorname{diag}(\sqrt s)\|_{\rm op}<1$，由 $M\succ0$ 和非负对称阵的谱半径即得。沿 $ax$、$0\le a\le1$ 的实线段直到第一个零点以前，按[三阶界 (4)](../slow/array.md#实稳定多项式的一项微分界)，令 $T=\operatorname{diag}(|x|)$，有
$$
     D(ax)\le W+\int_0^a D(bx) T D(bx)\,db .
$$
符号用绝对值去掉，方根为零处先在根内加正数，微分后取极限。$D(0)=W$ 用了中心化及多仿射。等号方程的解为 $W(I-aTW)^{-1}$，级数逐项非负且到一仍有界。逐项比较可在第一个零点以前的任意紧区间上，对两矩阵差的正部最大值用积分型 Grönwall 界。故 $\log P(ax)$ 的二阶导数有界，排除第一个零点，给出 (5)。

在非负盒中取
$$
       L(y)=-\log\det(I-\operatorname{diag}(y) W).
$$
对数行列式微分给
$$
          \partial_i\partial_j L(y)=
                     \big[ W(I-\operatorname{diag}(y)W)^{-1}\big]_{ij}^2 .
$$
这里中括号内的阵对称。由 (5) 可用 $\partial_i\partial_j L(|x|)$ 上控 $|\partial_i\partial_j\log P(x)|$。按任意次序加入各块，每次从联合对数中减去此前的对数与新块单独的对数。把此前所有坐标和新块坐标分别乘 $a,b\in[0,1]$，即在单位方形上对跨块混合导数积分。故用 $x_i=\sigma_i s_i$ 时，
$$
 \left|\log P(x)-\sum_{A\in\mathcal C}\log P(x\mathbf1_A)\right|
       \le L(s)-\sum_{A\in\mathcal C}L(s\mathbf1_A).
$$
单块 $P(x\mathbf1_A)$ 是一或 $1-W_{ab}^2s_as_b$，恰等于 $\exp(-L(s\mathbf1_A))$。指数化并提取对角尺度即得 (4)。

## 在每一对的零点外推

先取 $I=[k]$。每个单点令 $u_i=2h_i$。每个双点块 $\{a,b\}$ 令
$$
                u_a=u_b=W_{ab}+j h_a,\qquad j=2,3,4,
$$
各块分别任选。写 $M_0$ 为 $M$ 的块对角部分。每块给 $M_0\succeq2H$，由 (1) 有 $M=M_0-W^\times\succeq M_0/2$，故 (4) 右侧至多
$$
          2^k\det M_0
          =2^k\prod_{i\text{ 单点}}2h_i
                 \prod_{\{a,b\}\in\mathcal D}(u_a^2-W_{ab}^2)
          \le C^k F([k]).
$$
在 (4) 左侧对单点乘上各自的符号，全部符号按块独立平均。为看清所得多项式，将左侧写成
$\mathbb E\prod_i(u_i+\sigma_i Z_i)$。单点只留 $Z_i$，双点只留 $u_a^2+Z_a Z_b$。这在各个独立的 $j$ 上次数至多二。由 $j=2,3,4$ 外推到 $j=0$ 只需系数 $6,-8,3$，每对付常数，且允许 $W_{ab}=0$。外推后即 (2) 第一行。对任意 $I$ 把其它变量取零，原来只留一端的对视为单点，(1) 对相应主子阵仍成立。

## 其余收缩及对数

在 (2) 第二行中先指定处在不同块的收缩，剩下的标号用第一行。对每条跨块收缩 $\{i,j\}$ 提取已由 $F(I)$ 支付的 $h_i h_j$，余因子 $B_{ij}/(h_i h_j)$ 为 (1) 中相应矩阵元的平方，每行和至多一。全体部分匹配的这些乘积之和至多 $2^{|I|}$，只须每次看首个标号未配或与余下某个标号相配，递归即可。被删去的块因子均至少一。这证明 (2)。

最后在对数中减去或加上任一二次式都不改变 (3) 左端。用第二行的生成式取对数，每个集合分拆 $\mathcal P$ 的权为 $(-1)^{|\mathcal P|-1}(|\mathcal P|-1)!$，且 $\prod_{J\in\mathcal P} F(J)\le F(I)$。把乘以 $|\mathcal P|!$ 后的分拆编码为标号排列及分段位置，总数至多 $|I|! 2^{|I|}$。即得 (3)。
