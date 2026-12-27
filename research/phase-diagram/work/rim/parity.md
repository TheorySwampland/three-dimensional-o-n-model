# 纵向任意阶单项式与局部实坐标字的比较

研究推导，待复核。沿用[逐点硬钉](freeze.md)，$F=\prod X_i^{k_i}$，$A_i=\operatorname{Cov}(F,X_i)$，$B_i=\operatorname{Cov}(F,X_i^2)$。$S$ 为连通集，$o\in S$，置
$$
                    L_S=C^{|S|}\prod_{i\in S}(1+k_i)^{5/2}.
$$
记 $U$ 为 $S$ 上 $d$ 枚纵向坐标的乘积。同一点可重复。则
$$
 \boxed{\qquad
   0\le\operatorname{Cov}(F,U)
       \le L_S
       \begin{cases}
           B_o,&d\ \text{偶},\\
           A_o+B_o,&d\ \text{奇}.
       \end{cases}
       \qquad}                                                      \tag{1}
$$
这里右端与 $d$ 无关。若 $U$ 改为任意实坐标的乘积，或两块 $P=X+\mathrm iY$、$Q=Z_1+\mathrm iZ_2$ 中任意字符的实际坐标乘积，左端取绝对值，右端加 $2^d$ 倍。奇数情形把左边再乘 $S$ 上任意一点的场 $h_w$ 后也只需 $B_o$，因为可先选择 $o=w$，用[本点场 (1)](pin.md)及半径邻点比较。该页 (1) 这里只需第一项，外腿的部分不用。

## 一次测试的实场

[本点场及任意测试](pin.md)中的 (2)–(5) 也允许这里的 $F$。确实给定 $X_i^2=a$ 后，原单项式在 $i$ 留下 $a^{k_i/2}\sigma_i^{k_i}$，其余仍为纵向实坐标字。用硬钉两号后的 Ginibre 和格序，得到该页完全相同的 $g,b,s$ 单调和 $l\ge0$。其后只用这些关系，以及 $Z^2\operatorname{Cov}(F,X_i)$ 沿单点场的非负幂级数。因此仍有
$$
          h_i A_i\le C B_i,\qquad
          |\operatorname{Cov}(F,\psi(X_i))|
                    \le C(A_i+B_i)\|\psi\|_\infty .                 \tag{2}
$$
这里对 $i\in S$ 使用，常数无须读取 $F$ 的次数。特别在 $o$ 另加 $X_o$ 到指数时，新图的 $B_o$ 和 $E F$ 的增量都至多 $C(A_o+B_o)$，用新旧密度比是单点函数即可。

## 在全钉的集合上

将 $S$ 全部钉为纵轴两号后，$S$ 内每一真边的 $W_e=X_iX_j$ 及 $X_o$ 都只取 $\pm1$。$F$ 在这张图中仍为纵向非负类。由[逐点硬钉 (1)](freeze.md)，
$$
  M_S-M_\varnothing+
        \sum_{e\subset S}\operatorname{Cov}_{\mu_S}(F,W_e)
                       \le L_S B_o .
$$
另有
$$
        \operatorname{Cov}_{\mu_S}(F,X_o)\le L_S(A_o+B_o).
$$
事实上左边至多为在全钉图将 $h_o$ 增加一时的均值增量乘固定常数，用 $e^{X_o}=\cosh 1+X_o\sinh 1$。先在未钉图加场再全钉，按 (2) 及在加场图使用硬钉界，即得所要上界。下文各次可放大 $L_S$ 定义里的 $C$。

在 $S$ 内选一棵生成树。$U$ 在钉后图上是某些 $W_e$ 之积，$d$ 为奇时再乘一次 $X_o$。确实每条边取不取由它下方子树的总次数模二决定。记取到的这些两值量为 $V_1,\ldots,V_p$，$p\le |S|$。对任意一个被选的 $V_l$，把这些量在指数内的系数分别增加至多一之后，有
$$
 \operatorname{Cov}_{\rm 增}(F,V_l)
         \le C^{|S|}\operatorname{Cov}_{\mu_S}(F,V_l)               \tag{3}
$$
对 $V_l$ 及所有被增量的原强度都有固定正底时成立。这里的边原强度均有正底，但 $X_o$ 的原场可以为零，故在奇数情形按下一段的办法单独处理。

(3) 的边版本是因为[双副本](../anisotropy/replica.md#逐点展开)对 $Z^2\operatorname{Cov}(F,V_l)$ 在所有被改变的系数上给出非负幂级数。硬钉可用正二次单点势作极限。在每个两值量上有 $V+V'\in\{0,\pm2\}$，故全部 Taylor 次数只分为零、正奇数和正偶数三类。取零次、一次、二次的插入作为基，三类系数正比于 $1,\sinh(2J),\cosh(2J)-1$。改变强度时每类只花固定倍数，配分比也有指数界。

现在令所选的量在指数中各增加一次。若有 $X_o$，先单独改变它，均值增量如上已由 $L_S(A_o+B_o)$ 支付。此后把真边一起增加。起点处的边协方差之和由硬钉界支付，若刚加过场，再用 (2) 支付加场图的 $B_o$。增加真边的整段使用 (3)，只需改变边强。故整段的均值增量至多为 $L_S$ 乘 (1) 对应的读数。

另一方面该增量乘配分比等于
$$
        \operatorname{Cov}_{\mu_S}\left(F,\prod_{l=1}^p e^{V_l}\right)
                 \ge (\sinh 1)^p\operatorname{Cov}_{\mu_S}(F,U).
$$
这是逐个写成 $\cosh 1+V_l\sinh 1$，全部子积为纵向非负类。配分比至多为 $e^p$，故 (1) 已在钉后图成立，右端仍在原图读取。

## 从钉后回到原图

把 $U$ 以系数一直接加到原指数，记相应均值为 $M_{\varnothing,U}$。按非负展开，
$$
          \operatorname{Cov}(F,U)\le e (M_{\varnothing,U}-M_\varnothing).
$$
新增的 $U$ 保持绕 $X$ 的旋转对称，且在固定某一点的绝对 $X$ 后仍为第一块的非负类，系数随该点的绝对值不减。故[单点硬钉的单调性](freeze.md#单点费用和端点导数)仍适用，$M_{\varnothing,U}\le M_{S,U}$。这里只用单调，不用有 $U$ 时的定量剥腿。最后
$$
     M_{S,U}-M_\varnothing
        = M_S-M_\varnothing+
              \frac{\sinh 1}{\mu_S e^U}\operatorname{Cov}_{\mu_S}(F,U).
$$
两项均已支付，证明 (1)。

若 $U$ 含其它坐标，照[两块压到一张圆周](source.md#把两块压到一张有场圆周)的 (2) 后推导，只需 $F$ 在两个活动面中都为第一类且对横轴反射不变。这里的 $F$ 正有此性质。实坐标先各展开成两个复坐标，系数绝对和为一，得到所述 $2^d$ 版本。
