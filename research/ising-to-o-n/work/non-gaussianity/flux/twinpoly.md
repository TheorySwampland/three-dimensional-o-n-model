# 在一张确定的稀疏表上给远对加权的多项式平方

**研究推导，待复核。** 取[双空孔](twinsparse.md)中给定的一张位置表，但此处只要求零场两块振幅的[累积量树界](../cascade/tree.md)。不假设 W 或 $K_0=0$。与[一根上的固定阶](../reconnect/expansion.md)相比，这里取两枚确定根，测量位置本身分离，直接按实际报告的二阶矩作比较。

## 结论

三维 $N=3,4$，在偶周期磁化率端点先取原温度周期热力学极限 $\mu$。$1<\rho<3/2$，取二荷纪录 $b=b_R$，$Y=R^3 b^2$。取两份独立样本 $U=(q+q')/\sqrt2,V=(q-q')/\sqrt2$。固定有限位置表 $S$ 及 $i,j\notin S$，全体在直径 $O(R)$ 的盒内，互距至少 $m\ge1$。记
$$
    x=\min(1,|i-j|_\infty/R),\quad
    X=\frac{x^{2\rho}}{b^2}\mathbb E[V_iV_j\mid U]\ge0,
                \qquad \delta=Y/m^3\le1.
$$
只在 $S$ 读独立符号 $\xi_k$，给定两份输入的和时为
$\Pr(\xi_k=\pm1\mid U)=(1\pm\theta U_k)/2$，$0<\theta\le1/(2\sqrt2)$。对任何固定整数 $d\ge1$ 和 $0<\epsilon<3/2-\rho$，任意实多项式 $f$，总次数至多 $d$，有
$$
   \boxed{\quad
       \big|\mathbb E[X f(\xi)^2]-(\mathbb E X)\mathbb E f(\xi)^2\big|
              \le C_{d,\epsilon} x^{-\epsilon}\sqrt\delta\,
                                          \mathbb E f(\xi)^2 .
     \quad}                                                         \tag{1}
$$
因此该类读数的平方在原始实际签律及远对标记下的期望之差是相对小量，只要 $x^{-\epsilon}\sqrt\delta\to0$。右侧没有签的总数或原信号的四阶范数。若 $j$ 的一处横向坐标与 $i$ 隔了 $Rx'$，$0<x'\le x$，将 $X$ 中 $x^{2\rho}$ 改为 $(x')^{2\rho}$ 时同界成立。

## 两根的平方和

对 $E\subset S$ 的正阶数 $k=|E|$，置
$$
      c_E=2^{-k/2}\frac{x^{2\rho}}{b^2}
                   \kappa_\mu(q_i,q_j,(q_u)_{u\in E}).
$$
则对每个固定 $k\ge1$，
$$
               \sum_{|E|=k} c_E^2
                    \le C_{k,\epsilon} x^{-2\epsilon}\delta^k .
                                                                    \tag{2}
$$
在[最小生成树](../cascade/tree.md#模型和结论)上，取 $i$ 到 $j$ 路中最长的一条边，它的长度至少是 $x R/(k+1)$。与直径费用合在一起，两项至多 $C_k b^2 x^{-2\rho}$。删去这条边，剩下两棵分别以 $i,j$ 为根的树。原树界中最短距离的 $\epsilon$ 损失可由 $C_k x^{-\epsilon}$ 及把余边权的指数都升为 $\rho+\epsilon$ 支付。对任意根或中间点 $v$，空间分离给
$$
    \sum_{w\in S\setminus\{v\}}
             b^2 \left(\frac R{|v-w|_\infty\wedge R}\right)^{2\rho+2\epsilon}
                                   \le C_\epsilon\,Y/m^3 .
$$
故从两树的叶开始求和，每步只付 $C_\epsilon\delta$。树形数只依赖于固定的 $k$，即得 (2)。

## 不用估计高阶范数

令 $g(U)=\mathbb E[f(\xi)^2\mid U]$，它对每个坐标至多一次，总次数至多 $2d$。由[两份差的分拆](../reconnect/expansion.md#精确展开)，
$$
         \mathbb E[X f^2]-(\mathbb E X)\mathbb E f^2
                     =\sum_{1\le |E|\le2d} c_E\,\mathbb E\partial_E g(U).
                                                                    \tag{3}
$$
确实每个含单个差读数的块都因交换对称为零，故 $V_i,V_j$ 必须同块。该块内的其它位置给出 $E$，两份输入独立给出 $2^{-|E|/2}$。空的 $E$ 已在左边扣除。

把 $f$ 在符号立方体上化为逐坐标至多一次，令 $y=\theta U$，$f_D(y)=\partial_D f(y)$，$f_\varnothing=f$。给定 $U$，按彼此独立的中心化符号展开，
$$
             g(U)=\sum_{|D|\le d}
                  f_D(y)^2\prod_{j\in D}(1-y_j^2).
$$
故 $\sum_D f_D(y)^2\le(4/3)^d g(U)$。固定 $k\le2d$，在上式逐项求 $\partial_E$，其中 $|E|=k$。落在方差乘积上的位置必为 $L=E\cap D$，其余分为两批 $A,B$ 落在两份 $f_D$ 上。系数绝对值至多 $C_d$。于是对每一份 $D,L$，按矩阵的 Hilbert–Schmidt 界，
$$
 \begin{aligned}
     \sum_{A,B}|c_{L\cup A\cup B} f_{D\cup A}(y) f_{D\cup B}(y)|
             &\le C_d \left(\sum_{|E|=k} c_E^2\right)^{1/2}
                     \sum_{F\supseteq D}|f_F(y)|^2 .
 \end{aligned}
$$
只对互不相交且不交 $D$ 的 $A,B$ 求和，$|A|+|B|=k-|L|$，一个 $E$ 的分法至多 $2^k$。每份 $F$ 在对 $D,L$ 求和时至多重复 $3^d$ 次。合并得到逐输入的
$$
      \sum_{|E|=k}|c_E\,\partial_E g(U)|
                  \le C_d\left(\sum_{|E|=k}c_E^2\right)^{1/2} g(U).
$$
这一步用平方本身的条件展开，避免把无关的背景矩计入响应。取期望后按 (2)、(3) 即得 (1)。这里对每个固定 $d$ 成立，所用树界没有给可累加到所有阶的常数。
