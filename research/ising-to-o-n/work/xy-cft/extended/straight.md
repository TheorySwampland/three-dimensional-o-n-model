# 用一条非磁三次正底线消去全部竖直运动

**研究推导，待复核。** 在三维临界自由 XY 的任一不动磁聚点 $P$，取[光滑删去低底及其可生成轨道](prune.md)后的可达层，假定它恰为一条实磁线 $\mathbb R m$ 和一条可留非磁三次正底轨道线 $\mathbb R e$ 的直和。$m,e$ 取单位向量，$e$ 取正号。允许任意多条已删去的轨道及其它三次激发。在[保正转移扩充的表](chain.md)上使用[共同半径的修正表方程 (1)](flow.md#结论)。写 $Y$ 表修正表，$Z=Z_t^0$ 表真实表，$\Pi$ 为中性投影，$\pi=1-\Pi$。本页范数均预留若干份固定严格参数间距，最终用较弱空间，实际的 $Y$ 在最强一份正参数空间内连续。

选一枚[普通磁检测矩](../analytic/flow.md) $x$，用首层单位距定标，使 $x(Z_P)=0$，$Dx(Z_P)\mathcal U(Z_P)m\ne0$。另取[正斜率坐标](slope.md)
$$
                     y=\mathfrak r_{+,O},\qquad e=e_O.
$$
$y(\Pi Y)=0$。实时间上的 $x(t),y(t)$ 指在修正表 $Y(t)$ 的值，$x$ 不表示字母柱。以下仅依赖基点的这两枚选择。

## 归一插入

令
$$
  V(Y)=\mathcal U(Y)(1+\mathfrak E'(Y))\big|_{\mathbb R m+\mathbb R e},
   \qquad (\mathsf X,\mathsf Y)=V\left(D(x,y)V\right)^{-1}.
$$
系数矩阵在 $P$ 为可逆对角阵，在小球仍可逆。$\mathsf X,\mathsf Y$ 保持[全纯插入的一次损失](insertion.md#结论)。确实 $x,y,\mathfrak E'$ 的全纯域可用严格较弱的固定参数，计算矩阵时在同一固定余量内使用 $\mathcal U$ 的界，随后只在更强的一段参数上考虑向量场。由 $\|Y-Z\|=O(a)$ 和[删去的真实速度 (1)](prune.md#结论)，有
$$
 \boxed{\begin{aligned}
       Y'&=\mathsf X(Y)x'+\mathsf Y(Y)y'+O(a^2),\\
       |x'|+|y'|&\le C a,\qquad
       |x'|\le C\big(|P_{\rm m}v|+\|\pi Y\|a+a^2\big).
 \end{aligned}}                                                       \tag{1}
$$
这里只把 $\mathfrak E'(Z)$ 换成 $\mathfrak E'(Y)$，误差再乘一份速度。上式在比实轨道取值弱一档的空间成立。

下面还需要以下三条等式，对任一中性输入 $U$ 有
$$
         \pi\mathsf X(U)=0,\qquad
         \Pi\mathsf Y(U)=0,\qquad
                 \Pi D\mathsf X(U)\,\pi=0 .                        \tag{2}
$$
前两条由[真实插入的分荷 (4)](insertion.md#结论)及归一化得到。第三条先对 $\mathcal U(U)m$ 验证。逐项看[非标记图及带切口的插入](insertion.md)，在中性输出上只有一份输入变化，变化前其余表全中性。若变化在普通片，切口各边两侧的荷互为逆，所有未改片的荷条件及输出条件就迫使该片也中性。若改变有限矩阵，原矩阵在同荷块内作用，改变的非中性项在异荷块。乘逆矩阵作一次变化仍为异荷块，不可能单独出现在总荷为一的输出。定标的固定左逆按[磁词热板检验](moving.md#两端为任意能量的有限组磁检验)保持同荷块和异荷块的分解。定标方程在中性表处也保持该分解，故对定标解求一次异荷变化仍只有异荷块。首层常数没有异荷块。添加的正转移链用[整条轨道的扣除](chain.md#一次插入仍只损失一个参数)，各公式仍是同样的对偶边。以上可先在有限项检验，再在严格间距由全纯收敛对导数送尾。因此 $\Pi D(\mathcal U(\cdot)m)(U)\pi=0$。$\mathfrak E'$ 本身在中性表为零，导数值域在非磁层，故 $V$ 第一列也满足第三式。$x$ 只读磁坐标，$Dx\,V$ 的第一项对非中性变化导数为零。对角阵的逆的一阶对角变化只用对应对角项。故归一后的第一列仍有第三式。

## 返回两个坐标原点

以 $\Phi^s,\Psi^s$ 分别记 $\mathsf X,\mathsf Y$ 的短时间解。由[全纯短控制](../analytic/flow.md#一次损失的幂级数)可取任意有限个预留间距，以下复合均可在固定小球上使用。初值依赖也全纯，逐项由同一展开及较小球内一致收敛得到。实轨道上可先在强空间作有限时间积分，再在弱空间读链式法则。约定
$$
           P_y(U)=\Psi^{-y(U)}U,\qquad
               A(U)=\Phi^{-x(U)}P_y(U).
$$
两份运动分别只改变自己的坐标。由所用向量场的唯一性，短时间解满足相加律，且
$$
       DP_y(U)\mathsf Y(U)=DA(U)\mathsf Y(U)=0 .
$$
特别在 $y(U)=0$ 时 $DP_y(U)\mathsf X(U)=\mathsf X(U)$，故 $DA(U)\mathsf X(U)=0$。有更精确的
$$
 \boxed{\begin{aligned}
      \|DA(U)\mathsf X(U)\|&\le C|y(U)|,\\
      \|\Pi DA(U)\mathsf X(U)\|
                                  &\le C |y(U)|\,\|\pi U\|.
 \end{aligned}}                                                       \tag{3}
$$
确实令 $F(U)=DA(U)\mathsf X(U)$，则
$$
       F(U)=y(U) H(U),\qquad
       H(U)=\int_0^1 DF\big(\Psi^{s y(U)}P_y(U)\big)
                         \mathsf Y\big(\Psi^{s y(U)}P_y(U)\big)\,ds .
$$
这些全纯导数均在预留间距有共同上盖。若 $U$ 中性，$H(U)=DF(U)\mathsf Y(U)$。在 $y=0$ 的片上 $F=0$，故 $DF(U)\mathsf X(U)=0$；更直接地，微分 $DA\,\mathsf Y=0$ 给
$$
         H(U)=DA(U)
             \left(D\mathsf X(U)\mathsf Y(U)
                             -D\mathsf Y(U)\mathsf X(U)\right).
$$
由 (2) 和 $\Pi\mathsf Y$ 在中性表恒零，括号向量非中性。在中性 $U$，$DP_y$ 把非中性送到非中性，$Dx$ 在该部为零。$\Phi^{-x(U)}$ 的初值导数也保持非中性，因为在中性轨道上 $\Pi D\mathsf X\,\pi=0$，可用线性化短控制的逐阶式验证。因此 $\Pi H(U)=0$。从 $U$ 到 $\Pi U$ 用一阶导数界即得 (3) 第二式。

代入 (1)，在实际整段上几乎处处有
$$
 \boxed{\begin{aligned}
        \|(A(Y))'\|&\le C\big(|y|\,|x'|+a^2\big),\\
        \|(\Pi A(Y))'\|&\le C\big(|y|\,\|\pi Y\|\,|x'|+a^2\big).
 \end{aligned}}                                                       \tag{4}
$$
这里完全没有竖向导数 $y'$ 的一次费用。使用同一层序的短解和导数不需把原段按绝对长度拆开。每个时刻都从该时刻的输入直接沿两条直线返回原点，两个时间参数只须分别落在预选的小区间。
