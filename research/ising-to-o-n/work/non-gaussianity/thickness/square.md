# 纯张量没有余项时的零场路径平移

**研究推导，待复核。** 取[振幅平移](shift.md)的 W 和可积纪录。以下只需 $G^2$ 局部可积，不必取牛顿核。固定 $N\ge3$，两块的维数是 $d,e\ge1$，$\lambda=d/N,\ c=1-\lambda$。额外假设为[独立余项](../frequency/residual.md#等式)满足
$$
                     K_0=K-2\alpha^2 G^2=0 .                       \tag{1}
$$
例如牛顿平台若[横频响应下界](../frequency/ledger.md)在单位频率取等，就有这个条件。这里不假定所有牛顿平台都取等。

## 单块可计算的读数

对第一块平方振幅表 $r$，在 $d$ 维零场条件角图中抽磁自旋，含实际半径 $\sqrt{r_i}$，每轴仍用 $\sqrt2$ 与 $1/(R^3\sqrt{g_R})$。令 $\eta_{\epsilon,x}$ 为以 $x$ 为中心的非负光滑紧支近似单位，取同一母窗。对固定实光滑紧支 $v$，令
$$
 \begin{aligned}
       Q_{A,\epsilon}(v)
          &=\frac12\sum_{j\in A}\int v(x)
                \left[X_j(\eta_{\epsilon,x})^2
                       -G(\eta_{\epsilon,x},\eta_{\epsilon,x})\right]dx ,\\
       F_{A,\epsilon}(r;v)
          &=\alpha\mathbb E_{d,r}Q_{A,\epsilon}(v) .
 \end{aligned}                                                       \tag{2}
$$
第二块相同。格点磁窗作连续的中心平移，积分仍对连续位置。减去的是同一列的连续高斯期望，所有表上用同一项。$F$ 不用另一块的坐标或整图的总半径。$d=1,2$ 时对 $v\ge0$，$F$ 随表逐坐标递增，由 Griffiths 或圆周 Ginibre 即得，证明平移公式时不需要这个性质。

从原图读 $k$ 条指定的普通桥，可以有不同的固定非负光滑紧支端窗。用[共同底层测度](../traceaxis/color.md#一份公共的底层测度)，将全部路径时间扣完后再在余图抽一份零场真实自旋。$k$ 有限固定，未归一。各桥的格点平方半径扣量记为 $T_i$，定标时间记为 $L_i(v)$。末图两块平方振幅为 $a,b$，故
$$
              a+b=1-\sum_{i=1}^k T_i,\qquad
                  a_I=a+\sum_{i\in I}T_i\quad(I\subset[k]).
$$
写 $Q^*_{A,\epsilon}$ 表用同一次末图自旋做 (2) 的第一行。

## 实际时间是振幅读数的增量

对任意固定 $p<\infty,\ p\ge1$，用 $\simeq$ 表先取热力学及格距上极限，再送 $\epsilon\downarrow0$ 的 $p$ 阶平均误差为零。则在同一份联合测度上，
$$
 \boxed{\begin{aligned}
    F_{A,\epsilon}(a_I;v)
         &\simeq \alpha Q^*_{A,\epsilon}(v)+\sum_{i\in I}L_i(v),\\
    F_{B,\epsilon}(b_J;v)
         &\simeq \alpha Q^*_{B,\epsilon}(v)+\sum_{i\in J}L_i(v).
 \end{aligned}}                                                     \tag{3}
$$
$I,J$ 各任取，允许相交。对空桥表，(3) 表明只给定一块的振幅就能在均方意义恢复该块的磁 Wick 平方之和。对一条普通桥，先在原振幅 $r$ 上用本块零场图读这条桥，则
$$
    F_{A,\epsilon}(r;v)-F_{A,\epsilon}(r-T_1;v)\simeq L_1(v).
                                                                    \tag{4}
$$
同一条真实桥也可以向另一块归还，上一式对另一块分别成立。由此读到的时间在每个窗上相同。这里没有用独立参考路径替换真实路径。

## 总平方半径为一时

用 $D=D_{P_A-\lambda I}$，实际自旋上读
$$
         D(v)-\alpha c Q_{A,\epsilon}(v)
                  +\alpha\lambda Q_{B,\epsilon}(v)\simeq0 .         \tag{5}
$$
二阶误差极限是 $\operatorname{tr}((P_A-\lambda I)^2)(v,v)_{K_0}/4$，由[全部含磁腿的连通式](../polar/all.md#恢复全部含磁腿的词)及 Wick 点分裂得到。固定 $\epsilon$ 的连续位置积分可按磁窗的有限乘积取限，用固定 $\epsilon$ 时磁高矩的一致界或先用 Riemann 和。格距极限后，$G^2$ 局部可积保证各平滑二次型在二阶均方收敛，再用高斯二次型的一致高矩。$D$ 的高矩用[张量阶乘界](../frequency/residual.md#阶乘增长)。故 (1) 给每个固定次的 (5)。

在 (5) 中给定原振幅 $r$，第一项已经确定，两个 $Q$ 条件独立。因此 (5) 的二阶误差恰为
$$
 \begin{aligned}
      &\|D-c F_{A,\epsilon}(r)+\lambda F_{B,\epsilon}(1-r)\|_2^2\\
      &\quad+\alpha^2 c^2\,\mathbb E\operatorname{Var}(Q_{A,\epsilon}\mid r)
          +\alpha^2\lambda^2\,\mathbb E\operatorname{Var}(Q_{B,\epsilon}\mid r).
 \end{aligned}
$$
各项均趋零。由条件 Jensen 及插值，三项中各自的误差都在所有固定次范数下趋零。

## 指定桥以后的无迹张量

在末图仍有
$$
       D^*(v)\simeq\alpha c Q_{A,\epsilon}^*(v)
                         -\alpha\lambda Q_{B,\epsilon}^*(v).        \tag{6}
$$
左侧必须按末图总平方半径来取无迹部分，即
$$
        D^*(v)=\frac1{m_R}\sum_x v(x/R)
                      \left[a_x-\lambda\big(1-\sum_i T_i(x)\big)\right].
$$
为证 (6)，把矩阵拆成有限个两轴平方差。对其中每一对轴，用第三轴 $Z$ 读全部指定桥，把所有端窗放大到同一大窗 $l$。末图该项误差的绝对 $p$ 次幂不读 $Z$ 坐标。将其乘在指定桥上放开配对，上界就是原物理图的 $Z(l)^{2k}$ 乘同一非负误差幂的均值。这里可以只保留另两轴真自旋，因为在给定它们时，其余坐标仍用剩余半径抽角变量，按[分块卷积](../traceaxis/color.md#一份公共的底层测度)消去配分即可。由 Cauchy、磁高矩及原图对应的 (5) 得到结论。每对另选一根轴即可，不需同一根轴同时避开全部标签。

## 一次归还与部分归还

先将全部桥归给 $A$。原表 $r=a_{[k]}$ 的边缘相对未读桥的原振幅律有任意固定高阶密度界。事实上归还给两块任一分配时，都可用两个角图的条件 $2k$ 阶以内同窗矩的乘积上控密度。放大端窗到 $l$ 后，指定配对质量至多是全部配对之和，条件 Jensen 与原磁矩给出界。若还要读 $A$ 的末图实际角变量，将全部桥归给 $B$，则 $a$ 在这张原振幅表上未扣量，$A$ 仍有原条件律。因而上一节之前得到的条件误差估计给
$$
      F_{A,\epsilon}(a)\simeq\alpha Q_{A,\epsilon}^*,\qquad
      F_{B,\epsilon}(b)\simeq\alpha Q_{B,\epsilon}^* .
$$
两式各用一次对侧归还。另由全归 $A$ 的表上 (5) 的条件均值式及逐点半径恒等式，
$$
        c F_{A,\epsilon}(a_{[k]})-\lambda F_{B,\epsilon}(b)
           \simeq D^*(v)+c\sum_i L_i(v).
$$
将 (6) 代入，即得 $I=[k]$ 的 (3)。

一般 $I$ 时，把 $I$ 内的桥归给 $A$，其它归给 $B$。只读
$$
       F_{A,\epsilon}(a_I)-F_{A,\epsilon}(a)
                            -\sum_{i\in I}L_i(v)
$$
的绝对矩，积分掉 $B$ 的各桥，只多一个关于原表 $1-a_I$ 的桥质量权。它在只读 $I$ 的联合积分下仍有二阶界，由原表的高阶密度界及条件 Jensen 即得。于是 Cauchy 把只读 $I$ 时的结论传来。交换两块得到另一半，证明 (3)。

同一对表之差 (4) 在另加任意一份固定的补块实磁场后也成立。具体地，只给 $B$ 加场，全部指定桥均归 $A$，$A$ 图按零场读路径。原表只多一个补块磁指数的条件均值除以原配分比，有任意固定高阶界，因此用 Cauchy 即可。此处先固定实场，不给场强趋于无穷的一致结论。

(3) 把可观察的单块积分和真实时间放在同一份耦合上。[振幅的分布平移](shift.md)则可在单次归还后的分布上使用独立参考桥。两者合用仍须处理末图磁平方和路径之间的依赖，不能由归还前后各自的边缘律直接作独立卷积的反演。
