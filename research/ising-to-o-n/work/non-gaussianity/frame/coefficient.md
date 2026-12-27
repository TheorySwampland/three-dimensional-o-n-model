# 四分量两份振幅之和的逐系数比较

**研究推导，待复核。** 取有限零场四分量铁磁球面图，允许一般正平方半径表 $q$。采用[两种分面](sectorpair.md)的 $X=\sqrt2 x_1$，$Y=\sqrt2 y_1$，$D_j=x_j^2-y_j^2$，$D=D_1+D_2$。加撇表示整图的独立副本，$U=D+D'$，$\Delta A=A-A'$。令
$$
           P_X=\prod_{\ell=1}^{2k} X_{a_\ell},\qquad
           P_Y=\prod_{\ell=1}^{2k} Y_{a_\ell}.
$$
每一根端腿可各自取非负窗。给定任一点 $i$，在 $U$ 上定义
$$
     \nu_i^X(\phi)=\tfrac12\langle\Delta P_X\Delta D_i\,\phi(U)\rangle,
       \qquad
     \nu_i^Y(\phi)=-\tfrac12\langle\Delta P_Y\Delta D_i\,\phi(U)\rangle .
$$
$D_i$ 在无分面下标时指位置 $i$ 的总差，分面量写为 $D_{1,i},D_{2,i}$。这两份测度均非负且互为反号推前。非负性可先固定每点两份同势平面平方振幅的无序对，再对排序符号用 [FKG](../discovery/gap.md#一张非负密度)。角均值 $\mathbb E[P_X\mid D]$ 不减，$\mathbb E[P_Y\mid D]$ 不增。两条同窗端腿时，除固定常数和坐标缩放外正是[报告前的两份标记](../reconnect/latent.md)。

## 全部标记的比较

将全部端点配对的共表指定桥相加为 $\Pi$，总的实际时间向量记为 $T$。给定 $T$，在平方半径表 $q-T$ 和 $q$ 上各独立取一份原图的两平面差，和记为 $U^T$。对任意位置表 $J$，允许重复，以 $U_J$ 表乘积，空积为一。则
$$
       \boxed{\quad
       |\nu_i^X(U_J)|=|\nu_i^Y(U_J)|
          \le \int T_i\,\mathbb E[(U^T+T)_J\mid T]\,d\Pi
          =\int T_i
             \sum_{\substack{A\subseteq J\\ |A|\equiv |J|\ (2)}}
                     T_A\,\mathbb E[U^T_{J\setminus A}\mid T]\,d\Pi .
                    \quad}                                           \tag{1}
$$
子集取编号标记。右边逐项非负，因为 $D$ 在两张混合平面上是两份二阶余弦之和。给定混合平面振幅后每一份都有非负角矩。空表给等号。奇数次时 $A$ 必须至少有一枚，特别有
$$
        \|\nu_i^X\|=\|\nu_i^Y\|=\int T_i\,d\Pi,\qquad
         |(\nu_i^X-\nu_i^Y)(U_j)|\le 2\int T_iT_j\,d\Pi .              \tag{2}
$$
在 (1) 和 (2) 的右边不必按每个 $i$ 分别选新的桥律。

## 保留两份图的排序符号

记 $H_x=x_1^2-x_2^2,\ H_y=y_1^2-y_2^2$。下列两个量的符号对每一张 $J$ 成立，
$$
       \langle\Delta P_X\Delta D_{1,i}\,U_J\rangle\ge0,\qquad
       \langle\Delta P_X\Delta D_{2,i}\,U_J\rangle\le0 .               \tag{3}
$$
只须在两份图的共同权重中展开
$$
   \prod_{\ell=1,2}\exp\{h_\ell\cdot(D_\ell+D'_\ell)\}.
$$
给第一份插入 $P_X$，在第一块势上给两份各加 $+t$ 和 $-t$ 于位置 $i$，或在第二块各加 $-t$ 和 $+t$。要证的是 $t$ 一次项关于 $h_1,h_2$ 的系数逐一非负。交换两份图就将 $2P_X$ 化为 $\Delta P_X$。不除以带势的配分。

采用[固定合并图的证明](../../../../phase-diagram/work/doubling/merged.md#条件正性)。在混合平面 $(x_j,y_j)$ 分别取角。在每点固定两份第一混合平面的平方振幅无序对，第二混合平面随之固定且次序相反。零相互作用时以独立公平号 $\sigma_v$ 排序，第一块两份半径可写成 $a_v\exp(\pm b_v\sigma_v)$，$b_v\ge0$。在第二块只交换两份的编号亦有这种表示。零半径可由极限处理。

每一块内，真键和一份共同二阶势的指数分别按总次数展开。去掉非负常数，每个因子是
$$
       \cosh(u)(C+C')+\sinh(u)(C-C').
$$
$C=\cos L(\theta)$，真键的 $L$ 是角差，势的 $L$ 是二倍角。相应的 $u$ 为两端 $b_v\sigma_v$ 之和或单点 $2b_v\sigma_v$。新加的 $t$ 一次项只将该处一个因子改为
$$
       \sinh(u)(C+C')+\cosh(u)(C-C').
$$
这正是第二块要反向取差的原因。$P_X$ 另给非负常数、第一块的若干 $\exp(b_v\sigma_v)$ 及第一份单位方向的余弦乘积。

分别用两份角 $\alpha+\gamma,\alpha-\gamma$，其中 $\alpha,\gamma$ 独立均匀。余弦之和给 $2\cos L(\alpha)\cos L(\gamma)$，差给 $-2\sin L(\alpha)\sin L(\gamma)$。第一份外腿的余弦乘积为单个余弦的非负组合，单个余弦在此变量下又是余弦乘积减去正弦乘积。差的数目为奇数时只留后者，否则只留前者。每次实角积分均给一个平方乘非负常数。剩余双曲函数及半径指数对 $\sigma_v$ 的幂级数逐项非负，平均排序符号只去掉奇次。可先固定每条真键的总次数，角积分及排序在每个固定的无序对上均为有限运算，恢复真键指数时用有界半径下的绝对收敛。得 (3)。

## 消去一份真空

由 (3)，
$$
    |\nu_i^X(U_J)|
          \le\tfrac12\langle\Delta P_X\Delta(H_{x,i}-H_{y,i})U_J\rangle
          =\langle P_X H_{x,i} U_J\rangle .
$$
末式用同势平面各自的转动。$U_J$ 在每份图的每个同势平面上均不变，故第二份图上的平方差全部消失，第一份图的 $H_y$ 也消失。余下 $H_x$ 使切口必须在指定桥上，按[开链的插入](sectorpair.md#先按同势的两轴分面)和[两种染色 (2)](../traceaxis/color.md#一份公共的底层测度)，正给出 (1)。同样可从该插入的指数母函数在零点逐次求导，故没有互异点限制。

由此能在每个奇次的和报告中保留至少两枚同一路组的时间。系数比较本身尚未控制[删失位判别](../reconnect/bit.md)的全部有号测试。高阶展开中，与这两枚时间分离的真空矩仍可出现，特别不能把 (1) 直接读成两份正测度之间的支配关系。
