# 三个位置的刚性速度公式

**研究推导，待复核。** 在[有限表公式](../xy-cft/pairsector/chain.md)中可显式选取头两份链，使 $C_3=C_4=0$。对**任意光滑无散速度**，只用至多三个互异位置的混合导数。仿射根的增删和非仿射的 Ward 测试可共用这一选择。以下给出无需解线性方程组的系数。

## 两份多项式

采用原文的向量场括号、外链边界 $d$ 和顶点交替差分 $\partial$ 的符号。在三维定向正交基中写
$$
  X(y)=p(z)+(y-z)\times b,\qquad
  P_i=P_{e_i},\quad R_i^z(y)=(y-z)\times e_i .
$$
$p(z)=X(z)$，$\partial_a p=a\times b$，$b$ 与 $z$ 无关。按 $1,2,3$ 循环取指标，令
$$
 \begin{aligned}
  Q_i&=P_{i+1}\wedge P_{i+2},&
  S_i^z&=R_{i+1}^z\wedge R_{i+2}^z,& V&=P_1\wedge P_2\wedge P_3,\\
  Q(t)&=\sum_i t_i Q_i,& S^z(t)&=\sum_i t_i S_i^z,& P_t&=\sum_i t_i P_i .
 \end{aligned}
$$
置
$$
 \begin{aligned}
   A(u,b)&=-\tfrac12(u\cdot b)I-\tfrac14(ub^t+bu^t),\\
   C_1(z;X)&=S^z(b)+\tfrac12\sum_i R_i^z\wedge P_{p(z)\times e_i},\\
   c_2(z;u,X)&=\sum_{i,j}A_{ij}(u,b) S_i^z\wedge P_j
             -\tfrac14\sum_i R_i^z\wedge Q((u\times p(z))\times e_i).
 \end{aligned}                                                     \tag{1}
$$
对有向边 $x,y$，令 $u=y-x,\ m=(x+y)/2$，取
$$
     C_2(x,y;X)=c_2(m;u,X)-\tfrac1{12}|u|^2(u\cdot b)V .             \tag{2}
$$

这两份链分别属于 $\Lambda^2\mathfrak g,\Lambda^3\mathfrak g$，关于 $X$ 线性，第二份对边反向变号。各式关于共同相似变换等变。例如正交变换下 $b$ 为轴向量，$p,u$ 为普通向量，$R_i^z$ 按轴向量基变化，$S_i^z,Q_i$ 也按轴向量基变化。$V$ 在反射下变号。伸缩对每个平移因子给一次长度，正好由右侧的长度次数实现。

所需的三个恒等式是
$$
 \boxed{\begin{aligned}
   d C_1(z;X)&=X,\\
   d C_2(x,y;X)&= C_1(y;X)-C_1(x;X),\\
   C_2(y,z;X)-C_2(x,z;X)+C_2(x,y;X)
      &=\tfrac12 p((x+y+z)/3)\cdot ((y-x)\times(z-x))\,V .
 \end{aligned}}                                                    \tag{3}
$$
最后一行正是 $I_{xyz}(X)V$，包含旋转输入。等式都是多项式恒等式，也适用于退化边和三角形。

## 局部计算

以下所有位置导数都保持整份刚性速度 $X$ 固定。在任意点 $z$ 用 $R_i^z$ 与 $P_i$ 分解结果。由
$$
        [R_a^z,R_b^z]=R_{a\times b}^z,\qquad
        [R_a^z,P_b]=P_{a\times b}
$$
及 $\sum_i e_i\times(t\times e_i)=2t$，得 $d C_1=X$。又有
$$
 \begin{aligned}
   \partial_a R_i^z&=-P_{a\times e_i},\\
   \partial_a S_i^z&=\sum_j R_j^z\wedge P_{a_i e_j-a_j e_i}.
 \end{aligned}
$$
所以 $\partial_u C_1$ 在 $R_i^z\wedge P_j$ 上的矩阵为
$$
             (u\cdot b)I-\tfrac12(ub^t+bu^t),
$$
纯平移部分为 $-Q(u\times p(z))/2$。这里用了 $\sum_i (u\times e_i)\times(p\times e_i)=u\times p$。在 $S_i^z\wedge P_j$ 到 $R_i^z\wedge P_j$ 的分量上，$d$ 为
$A\mapsto A+A^t-\operatorname{tr}(A) I$，见[刚性运动的链空间](../xy-cft/pairsector/chain.md#三维刚性运动的链空间)。同时 $d(R_i^z\wedge Q(t))=Q(e_i\times t)$。于是
$$
                    d c_2(z;u,X)=\partial_u C_1(z;X).              \tag{4}
$$

把 $c_2$ 看成关于 $z$ 的一形式，$u$ 是其方向参数。计算 $\partial_a c_2(z;u,X)$ 时，含一个旋转的部分为 $\sum_j R_j^z\wedge Q(t_j)$，其中
$$
 \begin{aligned}
  t_j
     &=e_j\times\big(A(u,b)^t a+\tfrac14 u\times(a\times b)\big),\\
  A(u,b)^t a+\tfrac14 u\times(a\times b)
     &=-\tfrac14\big(a(u\cdot b)+u(a\cdot b)+2b(a\cdot u)\big).
 \end{aligned}
$$
第一行用到了 $A$ 对称，故 $\sum_{i,l}A_{il}e_i\times e_l=0$。第二行关于 $a,u$ 对称。剩下的纯平移部分由微分 $R_i^z$ 给出，为
$$
 \tfrac14\sum_i(a\times e_i)\cdot((u\times p(z))\times e_i)V
             =\tfrac12 a\cdot(u\times p(z))V .
$$
相减得
$$
        \partial_a c_2(z;u,X)-\partial_u c_2(z;a,X)
                         =p(z)\cdot(a\times u)V .                  \tag{5}
$$

沿边积分恰有 $\int_{-1/2}^{1/2}c_2(m+t u;u,X)\,dt=C_2(x,y;X)$。确实在以 $m$ 为原点的基中，$S_i^{m+tu}$ 的二次项为 $t^2 u_i Q(u)$。乘 $A$ 后给 $t^2 u^t A u V=-t^2 |u|^2(u\cdot b)V$。另一项的二次项含 $u\cdot(u\times(u\times b))=0$。一次项积分为零。于是 (4) 的线段积分和 (5) 的三角形 Stokes 公式给出 (3)。这里仅用一次函数的三角形均值和二次函数的线段积分。

## 从仿射根到一般无散速度

取[原文的混合导数](../xy-cft/pairsector/chain.md#链边界与混合导数) $\Omega,\mathcal L_n$，$J_i$ 为 $v$ 在 $x_i$ 的刚性一阶部分，$\bar J_n$ 为所列 $n$ 点的平均刚性速度，代数运算后再代回位置，导数不作用于系数。由 (3) 及 $\mathcal L_n(\partial B)=\mathcal L_{n-1}(d B)$，
$$
 \begin{aligned}
    \sum_i D_i(J_i) F
       &=\mathcal L_2(G_2)+\mathcal L_3(G_3),\\
    G_2&=\partial(C_1\bar J_1)-(\partial C_1)\bar J_2,\\
    G_3&=\partial(C_2\bar J_2)-(\partial C_2)\bar J_3
                                +I(\bar J_3-v)V .
 \end{aligned}                                                      \tag{6}
$$
具体先在二点式加减 $(\partial C_1)\bar J_2$。留下的链是 $d(C_2\bar J_2)$，故升至三点的 $\partial(C_2\bar J_2)$。再用 (3) 最后一行。对无散 $v$，$I(v)$ 是顶点差分，$d V=0$，故 $\mathcal L_3(I(v)V)=0$。局部表有公共刚性运动误差时，逐次升链只需在总运动导数前至多两枚位置导数，见[带误差的公式](../xy-cft/copy/rigid.md#带误差的链公式)。大表仍可用紧支向量势的截短边积分替换 $I(v)$。在直径小于一的组内保持原式。

对仿射无散速度，减掉公共刚性速度后 $v(x)=Ax$，此处 $A$ 为任意对称无迹矩阵。此时 $J_i=P_{Ax_i}$，通量差为零，且
$$
 \begin{aligned}
 C_1(x;P_b)&=\tfrac12\sum_i R_i^x\wedge P_{b\times e_i},\\
 C_2(x,y;P_b)&=-\tfrac14\sum_i R_i^m\wedge Q((u\times b)\times e_i).
 \end{aligned}
$$
这两式已足够定义[对称无迹根](../xy-cft/pairsector/shear.md#定义根读数)并在整张小表作增删消元。[真格应力](../xy-cft/copy/stress.md)中各项的相对位置幂只用相似等变性，故沿用原估计。[两型定标 (5)](unit.md#两种无散速度确定两个系数)还要测试紧支的非仿射无散速度，在两窗旁可分别为常速度。对该步用完整的 (6) 及[原格 Ward 展开](../xy-cft/copy/ward.md#在格胞中心展开速度)，从而同一批三点以内的系数足够。未将全局仿射速度当作紧支速度使用。
