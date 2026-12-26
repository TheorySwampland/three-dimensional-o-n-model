# 挖去一段行程后的四条外臂

**研究推导，待复核。** 取[独立两桥](near.md)的三维临界最近邻自由 XY、$f,G,K,X_R,Y_R,a_R$ 和 $P=\mu_{ff}\otimes\mu_{ff}$。在第一条桥 $A$ 的步序中，令
$$
       I(v)=\{i:A_i\in B+v\}.
$$
在 $I(v)\ne\varnothing$ 上记
$x(v)=A_{\min I(v)},\ y(v)=A_{\max I(v)}$。
如果 $Y_R=R^{o(1)}$，则存在 $\kappa>0$，使
$$
 \boxed{\quad
      P\{\exists\,v\in Q_{R^\kappa}:\ I(v)\ne\varnothing,\
                   |x(v)-y(v)|_\infty\le R^\kappa\}
                   \lesssim R^{-\kappa}.
       \quad}                                                      \tag{1}
$$
交换两条桥也成立。与[短弦禁止远游](../virial/return.md)不同，(1) 不要求在这条弦内有任何远行。因而在非高斯纪录上，除去幂小质量，出现相交的情形中同时有[全部小平移的许多不同交点](multiplicity.md#三维中全部小平移的不同交点)和每张表的首末位置相隔一个正幂的距离。

## 先读两端

先取 $v=0$，两端窗可由原窗的固定倍大窗代替。把步列 $A$ 写为 $A_0,\ldots,A_n$。若 $A_0$ 或 $A_n$ 是交点，则由[单访界 (2)–(3)](../virial/charge.md#所有尺度)，取
$B_R=\max_{l\le R}(l/R)^{7/4}\sqrt{K(le_1)}$，费用至多
$$
       C\sum_i f_i G(i,f)\,\langle z_i^2\bar Z_f^2\rangle
                         \lesssim B_R\le R^{-3/2+o(1)} .
$$

其余情形暂写 $i=\min I(0), j=\max I(0)$，
$x=A_i,\ y=A_j,\ u=A_{i-1},\ w=A_{j+1}$。
删去两条连接边 $u\to x,\ y\to w$，保留两段外路和 $x$ 到 $y$ 的内段，允许 $i=j$。对各固定步列，原权恰为三段共用一份真空的指定配对权乘 $(\beta_\chi/2)^2$。因为顶点的接合总次数丝毫未改，一切步的方向还可反向。

按[分组删段](../axis/pack.md#依次断开指定步列)先读两段外路，内段解限后求和，只付余图从 $x$ 到 $y$ 的二点乘两端余半径，所以至多付 $G(x-y)$。给定 $x,y,u,w$，外路仍是一份真空下的两条指定普通桥，且两段都避开整条 $B$。就这两段合在一起的点次数表与 $B$ 的点次数表用[真空比乘性下界](../../large-charge/twotrail.md#真空比的乘性下界)，其乘积权至多是**同图**三条指定桥的权，没有阶乘损失。这时去掉避开要求。

给 $B$ 在 $x$ 的一次到达作标记，舍弃它还到过 $y$ 的条件。用[带标签的切口](near.md#近接的两处切口)把 $B$ 在 $x$ 断开并把两段都定向到 $x$。两条外路也都定向到 $u,w$。所以固定这四个位置以后总质量至多
$$
        C G(x-y)\, C(2x+u+w-4f)
                \lesssim G(x-y)\, C(3x+y-4f).                     \tag{2}
$$
这里 $4f$ 为四枚按 $f$ 独立求和的负腿，末步用[有界荷移一步](../../embedding/energy.md#有界电荷的局部换位)。

以上先在有限自由盒进行。端点和标记位置固定，解限以后用增边取无限格的关联上界，原步列取[自由极限](near.md#近接的两处切口)后按 Fatou 求和即可。

## 恰用内段的二点

记 $P_m(x)=\langle z_x^m\bar Z_f^m\rangle$。在[两份荷表乘积界](../../infrared/charged.md#证明)里用差 $x-y$，再对四枚外腿 Cauchy，得到
$$
     G(x-y) C(3x+y-4f)
       \le\sqrt{ P_4(x)\, C(2x+2y-4f)} .
$$
因此内段费用在这里恰好消去。由[同号比 (3)](../axis/shift.md#反号源固定后的同号比)及复 Wick，根号内第二因子至多为 $6P_2(x)P_2(y)$。对固定偏移 $y-x$，由[全格四荷和](near.md#真四荷的全格和)，
$$
       \sum_x G(x-y) C(3x+y-4f)
           \lesssim \left(\sum_x P_4(x)\sum_x P_2(x)^2\right)^{1/2}
           \lesssim R^{-\delta}R^3B_R^2
$$
对某个 $\delta>0$ 成立。这里两个和式中的变量各自独立。于是给定偏移，无论大小，受控质量均幂小。平移 $B$ 后两窗仍可统一由两倍大窗支配，计入 $O(R^{3\kappa})$ 种 $v$ 和 $O(R^{3\kappa})$ 种偏移，用 $R^3 B_R^2\lesssim Y_R$，取 $\kappa$ 充分小即得 (1)。
