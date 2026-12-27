# 有序三访和全部时间矩只需一根最强空轴

研究推导，待复核。取[有序三次取样](../targetclock/ramsey.md)的有限图，只要求一根最强空轴 $X$。对角键满足 $J_{ij}^X\ge J_{ij}^a\ge0$，其余轴上允许非负实场。坐标均带实际半径。用两枚 $\sqrt2 X$ 腿取代起终复荷，仍按[实际时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)取总预算 $q_i$，一条指定链有质量 $2E[X_f X_g]$。以下先取 $N\ge2$。不等强时不把虚拟色作为实变量加到模型中。

## 固定同一终点窗

$u$ 是任意非负终点窗。给起点窗列 $\mathcal A=(a_1,\ldots,a_k)$，写 $J(\mathcal A;u)$ 为 $k$ 条有编号指定路径的质量。第 $i$ 条从 $a_i$ 连接至自己的 $u$，每条均用上述因子二。所有路径按同一配对图计，归一只除一次真空配分，$J(\varnothing;u)=1$。则
$$
 \boxed{\quad J(\mathcal A,\mathcal B;u)
             \le 2^{|\mathcal A||\mathcal B|}
                              J(\mathcal A;u)J(\mathcal B;u).\quad}  \tag{1}
$$
直接依赖[单强轴的开路删槽](../anisotropy/open.md#以高斯槽作为顶点)与[其余轴有场时的删槽递推](../turn/slot.md#软半径及两个起点算子)。

确实先回到单位球面，把实际半径吸收到场、键及标签权。取非负场 $h=\epsilon u$ 加在 $X$，先令 $u$ 严格正。用后一个引文中无记录的 $f_I(x),H_i,y$，以及所有软半径槽都取用的情形。此处 $H_a=\sum_i a_i H_i$。记 $\mathcal A$ 已经施加过的算子积为 $H_{\mathcal A}$。在 $x=y$，有
$$
        \frac{H_{\mathcal A} f_I}{f_I}
           =\text{所列起点各按单轴真腿插入、均接到场的软半径权}.
$$
具体地，取系数前每次只乘 $(C_z h)_a/2$，没有任意两枚起点互配的项。$x=y$ 补回未标记的全部场路。于是取 $k$ 次导数的系数与[回到球面](../anisotropy/open.md#回到有自环的球面图)的 $P_k$ 完全相同，可另取不同非负起点。被动实场只改 $W(z)$。$f_I$ 各系数仍正，[原点二阶式](../turn/slot.md#零点的试验)取 $w=0$ 和同一删槽递推，保证在任意 $x\ge0$，已取任何多次 $H_a$ 后均对数凹。这里用[有号方向的递推](../turn/jet.md#普通方向的齐次化)中允许先施加 $c+\partial_v$ 的结论，每个 $H_a$ 恰为这种算子。

对于 $g=H_{\mathcal C} f_I$，写 $H_a=c_a+\partial_{v_a}$。有
$$
     (H_a g)(H_b g)-g H_a H_b g
                 = -g^2\partial_{v_a}\partial_{v_b}\log g .
$$
这张对称矩阵半正定，且对角元至多 $(H_a g)^2$，因为 $H_a^2 g\ge0$。由 Cauchy 得
$g H_a H_b g\le2(H_a g)(H_b g)$。从
$H_b H_{\mathcal C} f_I/H_{\mathcal C} f_I$
逐一删除 $\mathcal C$ 中指定的一批标记，每删一枚至多付二。对 $\mathcal B$ 的每枚依次删除 $\mathcal A$ 并相乘，即得 (1) 的软半径到场版本。各阶标签都固定，先送软半径槽数趋于无穷，按前述有自环球面极限的实展开处理。每项指定质量被相同插入的全非负矩控制，实轴和其它各轴的指数可同时加倍以控制尾。除去 $\epsilon^{|\mathcal A|+|\mathcal B|}$，送 $\epsilon\downarrow0$。每枚起点的场端抽出，排列数消去场腿阶乘。最后乘回每路因子二并用连续性。这就得到 (1)。为避免分母为零可先加严格正窗和连通的正键。

## 还原有序取样

记 $A_i(f,g)=\int T_i\,d\mu_{fg}=J(i,i;(f,g))$，最后一个记号指两条起点均为 $i$、终点分别为 $f,g$ 的指定配对。等式是一次时间切口，两个终点不同也可以。在起点 $i$ 加小场，用[单强轴一访矩阵 (2)](strong.md#两根普通连接在同一点会合)即得 $A_i$ 至多一个正特征值。这里从总预算 $q_i/2$ 和单实色质量同时改为 $q_i$ 与两倍质量，一访相应乘四。故
$$
      A_i(f,b)\ge \sqrt{A_i(f,f) A_i(b,b)},\qquad
      A_i(f,b)\le 2 G(i,f) G(i,b),\qquad G(i,j)=2E X_iX_j.
                                                                    \tag{2}
$$

按[三访的指定接法](../targetclock/ramsey.md#指定接法)，令 $P(a,b,c)$ 是在整桥 $f\to f$ 上按先后取到三处标记的质量。令 $u=f+t b$。每条路径可反向，故
$$
       t^2 P(a,b,c)\le J(a,a,c,c;u)
                        \le16 A_a(u,u) A_c(u,u).
$$
第一项只保留 $a\to f,a\to b,c\to b,c\to f$，真实时间拆分保持。第二项用 (1)。同理，[任意奇次的证明](../targetclock/sequence.md#按先后交替指定荷号)中 $m$ 组起点各两枚，终点同一 $u$，可用 $2^{2m(m-1)}\prod_{i=1}^m A_{a_i}(u,u)$ 作上界。代回各自分档求和，(2) 正好提供其余条件，故两页的三访式及各阶矩均成立，仅固定阶常数改变。这里没有用单强轴上交错的真实复荷涨落。

## 三维全周期

取[全周期路长矩](../targetclock/volume.md)的三维有界参数和正下界 $\gamma=J^X$。令
$$
       S_X=\sum_i E X_0 X_i,\qquad d_1=1+\mathbf E D .
$$
$\mathbf E$ 按两端自由的 $X$ 路归一。则对每个固定 $p\ge1$ 有
$$
     \mathbf E(1+D)^p
       \le C_p d_1(S_X d_1)^{(p-1)/2}
          \exp\!\left(C_p\sqrt{\log(2+S_X)\log(e+\log(2+S_X))}\right)
                                                                    \tag{3}
$$
且 $1\le p\le3$ 时可去掉指数内的第二个对数。

补充单强轴的切面。若点集 $D_0$ 隔开 $x,y$，在每条桥首次到达 $D_0$ 后、第一次停留前，按[该页首次到达证明](../targetclock/volume.md#桥上各处的到访)有本点总时间的条件均值至少 $c$，因为该处未削弱，指定两端的余图实号读数有一致的局部次数矩。该证明只要求一根强空轴，另一个实轴没有用于控制次数。于是
$$
         G(x,y)\le C \sum_{i\in D_0} A_i(x,y)
                     \le C'\sum_{i\in D_0} G(x,i)G(i,y).
$$
在距起点 $C_0(2+S_X)$ 以内可以选球面使 $C'\sum_{D_0} G(x,i)<1/2$，由壳不交与总行和，若直径更小就不用尾估计。连续换起点重复，即有 $G(x,y)\lesssim \exp[-c|x-y|/(2+S_X)]$。由 (2) 一访也有同类尾。至此[只在本地分档](../targetclock/volume.md#不对整个周期分档)及同页时间、步数转换全部适用，$d_1\asymp\ell$、$S_X$ 是该页 $S$ 的一半。这证明 (3)，不需对单强轴的局部二荷作任何近似。
