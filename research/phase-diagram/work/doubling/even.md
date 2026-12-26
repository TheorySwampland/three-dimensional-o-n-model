# 全部偶宽的压强、能量差与方向投影

研究推导，待复核。以下将[固定截面压强](shape.md)、[切面似然](lag.md)、[长周期能量差](filter.md)的结论从二次幂宽度延至全部偶数 $L\to\infty$。仍是三维最近邻单位自旋，$2\le N<\infty$ 固定。没有改动[任意阶能量导数](../thermal/excess.md)的宽度范围。这里用到的体量先在无限格上确定，不随当前有限图的宽度改变。

另有方向投影的迹范数式。在零场有序点，$B=L^2$，$P,\pi,n$ 为[长周期能量差](filter.md)中的真空转移、层律及层均值方向，$I_L$ 把球面均匀概率上的函数等距映为 $f(n)\in L^2(\pi)$。若整数时间 $l/B\to u>0$，则
$$
       \boxed{\qquad
        \big\|P^l-I_L e^{u\Delta_{S^{N-1}}/(2\rho)}I_L^*\big\|_1
                   \longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
下标一为迹范数。这也给出[面积时间的完整热谱](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/trace.md#定理)的任意有限分量版本。这里的谱结论用于隔开变温中的各荷首态，其热响应符号尚未确定。

## 铺砌改成整数等分

在时间长 $rL$ 的周期图上，$r\ge1$ 为固定整数。先分为 $r$ 个 $L$ 立方块。其后每代把每个长方块各轴尽量均分为二，奇长分出的两段相差一，长度一的轴不再分，递归到单点。此构造见[奇长的逐级分散](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md#二沿各尺度分散零和源)。令 $l_j=L/2^j$ 为标称尺度，$0\le j\le\lceil\log_2 L\rceil$，块边长为 $\lfloor l_j\rfloor$、$\lceil l_j\rceil$ 中的正数，与 $l_j$ 一致可比。每个父块至多八个子块。某些末层块与父块完全相同，相关差为零。

取 $l=l_j$，用 $\mathcal A_l(\xi)$ 记 $\frac12\sum_C |C||\bar\xi_C|^2$ 在第 $j$ 代铺砌的全部平移上的平均，定义 $D_l=\mathcal A_l-\mathcal A_{2l}$ 于 $j\ge1$。末代恰给 $\frac12\sum_i|\xi_i|^2$，首代 $\mathcal A_L$ 恰是[固定长宽比的顶层](shape.md#固定长宽比的场估计)。对单一平移，
$$
        D_l^{\rm tile}(\xi)
          =\tfrac12\sum_{C:\,\text{本代}} |C|\,
                      |\bar\xi_C-\bar\xi_{\operatorname{parent}(C)}|^2 .
$$
平移平均后 $\mathcal A_l$ 的乘子为
$$
        w_l(k)=\sum_C\frac{|C|}V
                   \left|\frac1{|C|}\sum_{x\in C}e^{\mathrm i k\cdot x}\right|^2 ,
                           \qquad V=rL^3 .
$$
由嵌套、直径界和 Parseval，
$$
     0\le w_{2l}\le w_l\le1,\qquad
     1-w_l(k)\le C l^2 |k|^2,\qquad
     V^{-1}\sum_k w_l(k)=\#\{C\}/V\le C l^{-3}.
$$
因而差的乘子非负且至多为 $C\min(1,l^2|k|^2)$。所有按标称尺度求和的几何级数照旧。

## 逐项传递场估计

列出推导[固定长宽比式 (3)](shape.md#固定长宽比的场估计)所用输入。此步不需要对有限图量作温度微分。

* [周期经验更新和局部投影集中](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md)、[实倾斜的条件符号和电阻](../thermal/tilt.md)中用到有限图形状的位移界及非零频高斯支配只要求偶周期、有界长宽比。局部邻域按最短边截断，所用的固定窗口或其逐轴增大不要求尺寸整除全图。[整盒固定精度集中](../thermal/round.md#固定精度的零场集中)用滑动块的全部平移，亦无整除条件。
* 在[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)中，用上述铺砌。从子块均值到父块均值逐轴替换区间，沿每条线用前缀流，每边流量至多 $C/l^2$，总边数 $O(l^3)$，同代重叠有界。因此第 $j$ 代仍付 $C l^{-1/2}(\sum_C\|b(C)\|_{2p}^2)^{1/2}$。最粗处合并 $r$ 个整块同[原构造](shape.md#固定长宽比的场估计)，全图常数源仍付 $(hV)^{-1/2}\|b(\Lambda)\|_{2p}$。
* [整盒模长](../thermal/round.md#直接估不变量)、[纵向磁窗 (3)–(5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)以及[实倾斜下的矩 (2)–(5)](../thermal/finite.md#实倾斜下的矩)的块内计算先取固定的上述铺砌。一级边长 $l$ 的体积和边界代价分别仍为 $O(l^3)$ 和 $O(l^2)$，线性和放在常数倍的立方体内按零延拓，零和表保持零和。对全图测试，铺砌块个数为 $O(V/l^3)$。对边长 $k$ 的局部线性测试，支撑相交的块个数为 $O((1+k/l)^3)$。因而分部后原来的各阶矩界不变。
* 特别说明中心化平方频带 $D_k(\xi)$。其确定二次型的绝对行和有界，故[条件导数与乘子 (2)、(3)](../thermal/band.md#条件导数的和)仍适用。对同一铺砌上的 $l\le k$ 块，一个转动和只读所在子块与父块的均值差，按零和线性估计付 $C_p l^3/\sqrt k$。对 $l\ge2k$ 块，它是整组父块的并。逐块旋转产生的自旋二次项完全抵消，留下的线性表正是子块和父块的确定均值之差作系数，该差仍为 $O(kL^{-1-2\delta})$，用实倾斜的均值空间差界。故其在该块上的代价仍为 $C_p k L^{-1-2\delta} L^{\delta/2} l^{5/2}$。代回上面的分部，$D_k$ 的中心化范数仍至多 $C_p\sqrt{Vk}\log(2L)$。最后才平均全部平移。
* [小场上端的有限图比较](../thermal/spectrum.md#从有限周期传到体谱)沿起始盒逐轴加倍，允许任意偶数起始边长。其余[谱主项和四阶余量](../thermal/casimir.md#纵向响应的离散主项)只用上述各级的均值、方差、乘子归一和及低频上界。顶层按 $\mathcal A_L$ 处理。于是[固定长宽比式 (3)](shape.md#固定长宽比的场估计)及小至零场的模长估计在全部偶宽成立。后面的 Poisson 求和、方向积分、只加倍时间均不需要二次幂。[切面似然](lag.md)所用零场低频联合律及方向平均撤场只用这些场估计。其余转移与角流计算对 $t=rL/2$ 为整数即可。

## 先取柱长与荷的范围

[长周期能量差](filter.md)使用无限时间真空及有限时间迹两个对象。相关输入的先后如下。

1. 在各个宽度上先取真空，定义 $P,E_q$，不以有限时间时指定荷的配分替代首值。[层差共轭界和两种横向平均 (3)、(6)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/neutral.md)使用周期高斯支配，允许任意偶宽。由此得到[小能量乘权下的层长度](filter.md#小能量乘权下的层长度)。
2. [层增量系数 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#定理)的次面积式对全部 $1\ll j\ll B$ 成立，用 $j=\lfloor\sqrt L\rfloor$。其本身由时间频带和固定第一荷下界得到，未使用完整热谱。球谐弦长界是逐个有限阶的确定估计，常数显式为 $c_q/(N-1)$，故[方向投影热迹 (6)](filter.md#在方向投影上用尽热迹的主项)可同时取 $q\le D\sqrt{L/r}$。固定 $r,D$ 后先送 $L$，再送 $D$，最后才可增大 $r$。
3. 对首副本的能量，所需的[首能量式 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#二取出最小能量)在第一步就给 $1\le q=o(L)$。固定正荷取球谐升阶后的下界，趋于无穷的 $q$ 用小偏移倍增下界，二者共用从第一荷升阶的上界。对有界但不固定的列取常值子列即可。这里的上限 $D\sqrt{L/r}$ 已在此范围内。更大的 $q$ 在迹的尾部只用[所有荷的虚角下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界) $E_q\ge c_\beta\min(q^2/B,q)$。因而无需先用[从 $o(L)$ 到 $o(B)$ 的倍荷推导](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/charge.md#无穷时间)，也没有把只对固定荷得到的首向量收敛用于增长的荷。
4. 对有限时间 $rL$ 的完整热迹，使用已延至全部偶宽的[压强式 (1)](shape.md#结论)，与首副本热迹比较，得[非角向谱隙 (1)](filter.md#结论)。对 $l\gg L\log L$ 的实际温度导数，先以谱隙逐宽度丢弃补空间，再用首值。时间 $l\ll B$ 下主荷数为 $\sqrt{B/l}\ll\sqrt L$，仍只需上条输入。

## 传到迹范数

给定固定 $q\ge1$。取球谐概率正交归一基 $Y_{q,b}$，置 $f_{q,b}=|M|Y_{q,b}(n)/(\pi|M|^2)^{1/2}$。由[真空单步增量 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#一时间频带与无限格)和相同的弦长界，
$$
                  \mathcal D(f_{q,b})\le C_{q,\beta}/B .
$$
$f_{q,b}$ 在首副本之和中的投影只涉及 $q$ 次，因为转移与正交群作用交换。记 $\Pi_{q,L}$ 为该阶首副本的投影。由谱隙
$$
               \|(1-\Pi_{q,L})f_{q,b}\|_2^2\le C_{q,\beta}/L .
$$
换为 $Y_{q,b}(n)$ 只用 $|M|\to m$ 于二阶范数。故 $\Pi_{q,L}$ 与 $I_L\mathbf1_{\mathcal H_q} I_L^*$ 的迹范数差趋零，两者有相同的固定有限秩，且前者在后者的每个基向量上逼近恒等。零阶两投影本就相同。

现在 $l/B\to u>0$。补空间的迹由[长周期式 (2)](filter.md#结论)趋零。全部首副本在 $q>D$ 的迹按虚角下界一致可和，先保留有限多阶，再送 $D\to\infty$。每个固定 $q$ 的 $l E_q\to u c_q/(2\rho)$，连同刚才的投影逼近，得 (1)。于是对每个固定 $C>0$ 避开所有 $c_q/(2\rho)$，$-B\log P$ 在 $[0,C]$ 上的全部特征值最终恰为相应 $B E_q$，各有 $h_q$ 重。
