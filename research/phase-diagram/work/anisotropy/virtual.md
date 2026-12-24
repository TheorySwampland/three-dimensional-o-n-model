# 只用三根轴的稀疏记录二阶分部

**研究推导，待复核。** 这里把[部分格点的转动估计](../center/sparse.md)推广到 $N=3$，仍然允许任意非负辅助源。关键是在第二次分部里用一对必须彼此相连的标签表示多出的一根轴。不会给真空配分增加一种圈颜色。

## 条件图和一对标签

有限铁磁图，单位球面，$N\ge3$。真实场为非负表 $h$，沿 $X$。取另外两根轴 $Y,W$，固定点集 $S$，记录 $Y_S$。$\langle\cdot\rangle$ 表示给定记录后的均值，$\mathbb E$ 表示原律。$a$ 是辅助实表，写 $W_a=\sum a_i W_i$ 等。以下带一对 $Z$ 的记号表示如下的**配对读数**。先给定除 $X,W$ 以外的全部坐标，对余下圆周的边、场和外腿作实配对展开。该对 $Z$ 标签也放入球面分母，二者必须经配对和普通边彼此相连，沿途按单位颜色计权，不与任何其它标签或场腿相接。真空仍用这个圆周的配分。最后取回给定原记录 $Y_S$ 的条件平均。

在这个用法下，写
$$
 \begin{aligned}
 K_{ij}&=\langle W_i W_j\rangle=\langle Z_i Z_j\rangle,\qquad
 b_i^a=(Ka)_i,\\
 M_{ij}^a&=\langle Z_i W_j Z_a W_a\rangle,\qquad
 H_{ij}^a=\langle Z_i W_i W_j Z_a\rangle,\qquad
 R_{ij}^a=(H_{ij}^a)^2/M_{ij}^a .
 \end{aligned}
$$
分母为零时若分子也为零，商取零。$M^a$ 对称。$M^a,H^a$ 关于 $a$ 的系数非负，$M^a$ 的二次形式系数满足
$$
   \langle Z_i W_j Z_k W_l\rangle
     =\langle Z_k W_l Z_i W_j\rangle
     =\langle Z_j W_i Z_l W_k\rangle .
$$
后一等式只把给定的两条路互换颜色。$W$ 和 $Z$ 都没有场腿可接，因而
$$
  \langle(W_a^2-Z_a^2) W_i W_j\rangle=2 M_{ij}^a.                    \tag{1}
$$
两条来自 $a$ 的外腿彼此相连时两项正好抵消，其余两种连接相等。$a=h$ 时有
$$
      b_i^h=\langle X_i\rangle,\quad
      H_{ij}^h=\langle X_i W_i W_j\rangle,\quad
      M_{ij}^h=\langle X_i X_j-W_iW_j\rangle.                         \tag{2}
$$
前两式把唯一的 $X_i$ 腿追到场。后一式中 $X_i,X_j$ 彼此相连时由 $W_i W_j$ 消去，分别接到场时，给这两条路分别换 $Z,W$ 色。也可在 $X,W$ 平面分部得到最后一式。

下文还会用带 $Z$ 标记的 $Y,W$ 共同或逐点旋转。给定稀疏记录时，这些读数可先在原球面而非条件圆周中展开，用同一对 $Z$ 标签。两种约定一致。对无记录权或只含 $Y$ 的多项式权，按[两路复原](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#二恢复可见轴)的半径矩分解，先展开平面外的作用，再积分各点的平方半径，即恢复全维分母。$Y$ 的额外腿不参与 $Z$ 路。对平滑记录权可统一逼近，只有一对标签时读数由普通 $W$ 二点表示，另有两根 $W$ 腿时每种指定连接非负且不超过 $W$ 的四点，故限度无问题。对改变记录方向用到的指数权，下面在有限二次惩罚上先作二阶微分，再取给定记录的极限。

## 结论

设 $a\ge0$，在 $S$ 上严格正。对任一确定实表 $f$，
$$
 \boxed{\qquad
   \operatorname{Var}\sum_{i\in S}f_iY_i^2
          \le 4\sum_{i,j\in S} f_i^2\,\mathbb E R_{ij}^a .
       \qquad}                                                       \tag{3}
$$
此外
$$
       M_{ij}^a\ge a_i H_{ij}^a,\qquad
       H_{ij}^a\le 2 b_i^a K_{ij},\qquad
       b^a(b^a)^{\mathsf T}-M^a\succeq0 .                            \tag{4}
$$
$M_{ij}^a$ 在 $i,j\in S$ 时几乎处处严格正，直接留 $Z_i Z_i$ 和 $W_j W_j$ 两处配对即可。

### 实场比较及标签

用[实场协方差上界 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。固定条件 $Y_S=y$ 先用惩罚 $-B\sum_{i\in S}(Y_i-y_i)^2$ 逼近，$B$ 有限。再加实场 $\eta W_v$，$v$ 可有符号。对 $a\ge0$ 有
$$
            \operatorname{Var}_\eta W_a\le\langle Z_a^2\rangle_\eta .
$$
右边此时直接表示全维标记路核，在新记录及场权下的配对按普通边连接，且不经惩罚或场腿。$\eta=0$ 时 $W$ 为空轴，两边相等。乘回相对配分后比较二次项，利用 (1)，再送 $B\to\infty$，得到
$$
       v^{\mathsf T}M^a v\le(a^{\mathsf T}K v)^2 .
$$
极限只对在 $\eta=0$ 求出的量使用。它们涉及的配对可先化为给定平面外坐标的形式，随后按近似点质量取极限。有限图各量在记录内点连续，亦可只用几乎处处的 Lebesgue 点。这给 (4) 最后一项。取测试 $a=e_i$，$v=s a'+s^{-1}e_j$，$a'\ge0$，利用左侧非负系数只保留交叉的 $2H_{ij}^{a'}$，再对 $s>0$ 优化，得第二项。首项只留 $M^a$ 中 $W_a$ 的 $a_i W_i$。

## 两次分部

先取完整的 $Y$ 表为记录，不固定其余坐标，用上划线表示给定整表的量。为简记本节去掉上标 $a$，记 $b=b^a,M=M^a$。光滑实表 $w_i(Y)$ 定义
$$
   g_i=\partial_i w_i+\sum_kJ_{ik}(w_i-w_k)Y_k,\quad
   q=\sum_i a_iY_i w_i,\qquad R=q-\bar b\cdot g.
$$
这里 $\partial_i$ 是 $Y_i$ 偏导。对任意光滑 $\phi(Y)$，有
$$
 \begin{aligned}
    \mathbb E(\phi R)&=\mathbb E\sum_i\bar b_i w_i\partial_i\phi,\\
    \mathbb E\big[\phi(q\bar b_j-\sum_i\bar M_{ij}g_i)\big]
         &=\mathbb E\sum_i\bar M_{ij}w_i\partial_i\phi .              \tag{5}
 \end{aligned}
$$
第一式用 $\delta_i Y_i=W_i,\ \delta_i W_i=-Y_i$ 对 $w_i\phi W_a$ 逐点分部并求和。第二式乘子换成 $w_i\phi W_a Z_j Z_a$。标记配对在这一分部中保持原规则。具体地，可先取多项式测试，在原图指数落到的每组边次数中作逐点张量恒等式。在每一点，指定的 $Z$ 腿只在指定路径上收缩，其余腿的 Wick 配对张量在 $Y,W$ 两维的共同正交变换下不变。旋转对 $Z$ 边和 $Z$ 腿的作用为零。把各点导数合并后，沿普通边求导得 $g_i$ 的第二项，场在 $X$ 方向不动。光滑测试由函数及一阶导数一起逼近即可。重复点标号无需合并。

现在记 $w_i=\partial_i\psi(Y_S)$，在 $S$ 外为零，$\mathcal L\psi=\mathbb E[R\mid Y_S]$。由 (5)，
$$
      \mathcal L\psi=-\rho^{-1}\sum_{i\in S}
                        \partial_i(\rho\, b_i\, \partial_i\psi),
$$
$\rho$ 是 $Y_S$ 的边缘密度。按[梯度平方恒等式](../../../ising-to-o-n/work/center-kernel/projection.md#三梯度方程给出的平方恒等式)的代数，(5) 给出
$$
  \mathbb E R^2=\mathbb E\bigg[
      \sum_{ij}\bar M_{ij}(\partial_j w_i)^2+
      \sum_i a_i \bar b_i w_i^2+
      \sum_{i<j} J_{ij}\bar M_{ij}(w_i-w_j)^2+
      (\bar b\cdot g)^2-g^{\mathsf T}\bar M g\bigg].                 \tag{6}
$$
可直接将 $R^2$ 写成
$R q-\sum_j g_j(q\bar b_j-\sum_i\bar M_{ij}g_i)
   +(\bar b\cdot g)^2-g^{\mathsf T}\bar M g$。
前两项用 (5) 分部，所余含 $q,g$ 的微分中，取向量表 $\partial_i w$ 和测试 $w_i$ 再用 (5) 第二式，得 Hessian 的平方。显式 $Y$ 的导数正给出两项低阶费用。

## 从完整表到部分表

需证
$$
              \mathbb E(\mathcal L\psi)^2
                  \ge \mathbb E\sum_{ij}\bar M_{ij}(\partial_j w_i)^2 .
                                                                         \tag{7}
$$
这里不能直接使用 Jensen。沿用[部分记录的转动试验](../center/sparse.md#保留二阶导数)，但只在惩罚及 $W$ 上加实参数。固定一份 $Y_S=y$，此时 $w_i$ 与 $d_i=\partial_i w_i$ 看成给定常数。将记录方向改成 $Y_i\cos(\delta w_i)-W_i\sin(\delta w_i)$，仍用强度 $B$ 的平方惩罚，另加场 $\delta W_d$。在新律中仍有
$\operatorname{Var}_\delta W_a\le\langle Z_a^2\rangle_\delta$。
将 $(Y_i,W_i)$ 换成
$$
    (Y_i\cos(\delta w_i)+W_i\sin(\delta w_i),\
                      W_i\cos(\delta w_i)-Y_i\sin(\delta w_i)).
$$
记录项恢复，$F=W_a$ 变成 $F_\delta$，在标记读数中 $Z$ 路不受变换。实际上这次换元只转动其余各颜色坐标，在全维配对中沿标记路仍只乘标量 $J$。记指数的一、二阶导数为 $D,C$，在 $\delta=0$ 有
$$
 \begin{aligned}
      F'_0&=-q,\qquad F''_0=-\sum_i a_i w_i^2 W_i,\qquad D=g\cdot W,\\
      C&=-\sum_{i<j} J_{ij}(w_i-w_j)^2(Y_iY_j+W_iW_j)
                                       -2\sum_i d_i w_iY_i .
 \end{aligned}
$$
原不等式乘回相对配分后比较二次项，利用 (1)，再送 $B\to\infty$。右移均值平方后得到
$$
  \mathbb E\left[
      q^2-2q\,\bar b\cdot g+g^{\mathsf T}\bar M g-
      \sum_i a_i\bar b_iw_i^2-
      \sum_{i<j}J_{ij}\bar M_{ij}(w_i-w_j)^2\ \middle|\ Y_S\right]
                      \le (\mathcal L\psi)^2 .
$$
其中 $\frac12(F_0^2-Z_a^2)(D^2+C)$ 的项只在有两个 $W$ 时保留，用 (1) 化为 $\bar M$。平均并用 (6) 即为 (7)。

最后用 $Y,W$ 的全图共同旋转，$X$ 场不动，$Z$ 标签不动。对 $F=\sum f_i Y_i^2$ 得
$$
   \tfrac12\mathbb E(F\mathcal L\psi)
     =\sum_i f_i\mathbb E[Y_i w_i Z_i Z_a]
     =\sum_{ij} f_i\mathbb E[H_{ij}^a\,\partial_j w_i].
$$
可用上面 (5) 第二式同样的逐点配对恒等式，这回取共同转动，作用的导数之和为零。以 $M_{ij}^a$ 加权 Cauchy 并用 (7)。$\mathcal L$ 在光滑测试上的像于零均值空间稠密，确实 $b_i^a/(1-Y_i^2)$ 光滑严格正，$a_iK_{ii}$ 的单点下界及球面乘积上的椭圆提升同[原分部最后一步](../center/sparse.md#撤去辅助小场)。故得 (3)。

这里没有假设三分量图有一根实际可用的第四轴。配对公式中只有一对 $Z$，第二次分部和实场比较只用到这对标签及其与 $W$ 标签的至多四腿读数。

## 加入独立高斯噪声

在同一集合上换成记录 $U_i=Y_i+\xi_i$，$\xi_i$ 独立标准实高斯。以下各条件量均改用 $U_S$，则 (1)、(2)、(4) 照旧。此外
$$
 \boxed{\quad
   \operatorname{Var}\sum_{i\in S} f_i Y_i^2
         \le4\sum_{i,j\in S} f_i^2\,
                \mathbb E\frac{(H_{ij}^a+\mathbf1_{i=j} b_i^a)^2}{M_{ij}^a}.
        \quad}                                                       \tag{8}
$$
事实上给定 $U_S$ 等于在给定记录试验中取 $B=1/2$，无须送极限。(5)、(6) 先对固定 $\xi$ 的 $w_i=\partial_{U_i}\psi(U_S)$ 使用，$\partial_{Y_j} w_i=\partial_{U_j}w_i$。再条件于 $U_S$ 做同一转动，得 (7)。此时 $\rho$ 是 $\mathbb R^S$ 上的严格正光滑密度，$0<b_i^a\le\sum a_i$，各有界区域上都有正下界。$\mathcal L$ 在紧支光滑测试上的像仍在零均值空间稠密。确实，若 $g\in L^2(\rho)$ 与该像正交，则为散度型椭圆方程的分布解。局部椭圆正则性给光滑性，乘 $g\eta_R^2$ 分部，用 Cauchy 得
$$
    \int\eta_R^2 \sum_i b_i^a|\partial_i g|^2\,d\rho
        \le4\int |g|^2\sum_i b_i^a|\partial_i\eta_R|^2\,d\rho.
$$
取 $\eta_R$ 在半径 $R$ 球内为一、半径 $2R$ 球外为零、梯度至多 $C/R$，令 $R\to\infty$ 得 $g$ 为常数。

用 $F=\sum f_i U_i^2$，给定自旋取均值只与所求量差常数，故方差至多损失向上的量。计算 $\frac12\mathbb E(F\mathcal L\psi)$ 时，$Y_i$ 项照旧，$\xi_i$ 项用高斯分部得到
$\sum_i f_i\mathbb E[b_i^a\partial_{U_i} w_i]$。由 (7) 得 (8)。

这个版本允许用常数代价撤去有限个记录。记 $D\subseteq S$，$|D|\le2$。给定旧记录 $U_{S\setminus D}$ 时，增加 $D$ 的记录只需将自旋权重乘以
$$
       \exp\sum_{k\in D}(U_k Y_k-Y_k^2/2).
$$
对全表 $Y$ 给定时，$H^a,M^a,b^a,K$ 均非负。故增加记录后这些条件量与旧值之比在 $\exp(\pm C\sum_{k\in D}(1+|U_k|))$ 内，以两边不等式理解零值。给定旧记录时 $U_k$ 仍是有界量加独立标准高斯，因此 (8) 的单个商在平均新增记录后至多为原商的常数倍。$a$ 在此比较中保持固定。这样无需控制给定真实 $Y_i$ 以后余半径接近零时的各个分母。
