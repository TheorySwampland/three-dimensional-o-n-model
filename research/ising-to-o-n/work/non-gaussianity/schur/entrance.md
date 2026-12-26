# 沿同一条普通桥改变线性预测

**研究推导，待复核。** [逐图删圈](depletion.md)在每一跳后重选预测。以下把同一份 Schur 差写成**一条普通桥**上的径向导数积分。可沿桥重选、全程不重选，或只更新一部分系数。全程固定时，导数位置以后的权也是当前图的一份真实首达质量。两种端点形式对任意观测点数、任意分量都精确，均不能靠被积项逐点定号证明所求比较。

## 两个系数

有限图，零场，铁磁点积耦合 $J_{ij}$，固定整数 $N\ge3$。$q$ 为当前的正平方半径表，$V=V^q$ 是实际单实轴二点的两倍。固定非空观测集 $S$，$D$ 为补集，$P$ 是到 $S$ 的限制。考虑两种约定。

* 软剂量取 $S$ 上严格正的对角阵 $T$，$\Lambda=T^{-1}$，令 $dK^q_{ij}=\exp(-\sum_{x\in S}T_{xx}T^\gamma_x)d\mu^q_{ij}$，其中 $\mu$ 为[普通桥](../traceaxis/active.md#普通链的绝对时间)，$T^\gamma$ 是实际停留总表。取 $I$ 为整图。
* 硬删除取 $\Lambda=0$，$dK^q_{ij}=\mathbf1_{\{\gamma\subset D\}}d\mu^q_{ij}$，取 $I=D$。

记 $K^q$ 为上述测度的总质量矩阵。对实列 $g$ 定义
$$
 A=PVP^*+\Lambda,\qquad
 a_g(q)=A^{-1}PVg,\qquad b_g(q)=g-P^*a_g(q),\qquad
 C^q=V-VP^* A^{-1}PV .
$$
另一种系数 $u_i(q)$ 是从 $i\in I$ 出发，第一次收到信号时停下的**裸质量**，列的下标在 $S$。软剂量用局部时间上的首个指数钟，硬删除用进入 $S$ 的第一步，未付入点的停留。因而
$$
 u_i(q)=
 \begin{cases}
       TPK^q e_i,&\text{软剂量},\\[2pt]
       J_{SD}(K^q e_i)|_D/2,&\text{硬删除}.
 \end{cases}
$$
$e_i$ 为单点列。记上述裸前缀为 $d\nu^q_{ix}(\omega)$，终点 $x\in S$。它的总质量即 $u_i(q)_x$。按[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，读到信号时的余表为 $r=q-T^\omega$。补接后段有
$$
             (V^q-K^q)(i,g)
                =\sum_x\int V^r(x,g)\,d\nu^q_{ix}.
                                                               \tag{1}
$$
软剂量在一次停留内部切断，前面的已读实际时间与后面的剩余实际时间正好是原停留和切点的两个积分变量。首铃密度带出的 $T_{xx}$ 已计入 $u$。

## 两个端点公式

固定起表 $q^0$，$f,g$ 支在 $I$ 内，允许有号。写
$$
 \mathcal J_f(F)=\sum_{i\in I}\int F_i(q)\,dK^{q^0}_{fi}(\gamma),
       \qquad q=q^0-T^\gamma .
$$
即在积分中使用**刚读完这一条桥**的余表。$\partial_i=\partial_{q_i}$，下标 $i$ 作列时代表 $e_i$。有
$$
 \boxed{\begin{aligned}
 (K^{q^0}-C^{q^0})(f,g)
   &=\mathcal J_f\!\left(a_i(q)^\top P(\partial_i V^q)b_g(q)\right)\\
   &=\mathcal J_f\!\left(u_i(q)^\top P(\partial_i V^q)b_g(q^0)\right).
 \end{aligned}}                                                    \tag{2}
$$
第一行的两个线性预测都按余表计算，第二行只在起表解一次线性方程，$u_i$ 逐项非负。例如硬删除时，第二行只需要知道在第一步进入 $S$ 之前沿路改变平方半径，对一列预先固定的有号窗有何影响。真空始终在全图上。

更一般地，取光滑系数表 $p(q)$，$p(q^0)=a_g(q^0)$，记
$$
             R(q)=PV^q(g-P^*p(q))-\Lambda p(q).
$$
则 (2) 的任一右端都等于
$$
 \mathcal J_f\!\left(
      (PV^q e_i)^\top\partial_i p(q)+u_i(q)^\top\partial_i R(q)
                \right).                                          \tag{3}
$$
可只在 $S$ 的一个固定子集上要求 $R(q)=0$，其它位置的 $p(q)$ 固定于起表值。

### 沿一份裸前缀积分

置 $p_0=a_g(q^0)$。由 (1) 和 $\sum_x\Lambda_{xx}(p_0)_x\int d\nu^{q^0}_{fx}=K^{q^0}(f,P^*p_0)$，得到
$$
 (K^{q^0}-C^{q^0})(f,g)
   =\sum_x\int
      \left[
         \Lambda(p_0-p(r))-R(r)+PV^rP^*(p_0-p(r))
      \right]_x\,d\nu^{q^0}_{fx} .                                 \tag{4}
$$
硬删除时含 $\Lambda$ 的等式两侧都是零。两份差 $p_0-p(r)$、$-R(r)$ 均沿前缀逐时积分，导数前取正号，因为已读量从平方半径扣去。固定一个中间停留内的时刻，记位置为 $i$，当前表为 $q$。在此前时段切成一条 $f\to i$ 的 $K^{q^0}$ 桥，以后仍是一份原规则下从 $i$ 到信号点 $x$ 的裸前缀。故 $-R(r)$ 项接续后的权是 $u_i(q)$。对 $p_0-p(r)$ 项，把其后的所有选择求和，权为
$$
      \Lambda u_i(q)+\sum_x\int PV^r e_x\,d\nu^q_{ix}
          =\Lambda u_i(q)+P(V^q-K^q)e_i=PV^q e_i ,
$$
这里用 (1)，且 $r$ 在这行表示由 $q$ 读完后段的余表。得到 (3)。

在 (3) 中取 $p(q)=a_g(q)$，则 $R=0$，对 $A a_g=PVg$ 求导有 $A\partial_i a_g=P(\partial_i V)b_g$。取 $p(q)=p_0$，则 $\partial_i p=0$。分别给出 (2)。对于这些选择及只更新一部分系数的选择，所需的函数及一阶导数在 $0\le q\le q^0$ 的实际区域内有界。确实无场方向积分展开后，含实际外腿的二点分子和分母都是平方半径的整幂级数，分母有正底。软剂量有 $\Lambda>0$，硬删除时 $S$ 上的半径从未改变，其方向有满支撑，所以要取逆的主子阵在紧集上一致正定。一般 (3) 也只要求 $p$ 在该紧集上有连续一阶导数。所有交换积分可先取绝对值，前缀总时长至多 $\sum_i q_i^0$，裸质量由 $u$ 的显示式有界。

## 真面的要求

在[法向薄带 (2)](strip.md#结论)的三维偶周期磁化率端点、W 及宽二荷纪录下，若谱有多种质量，取该页的 $f=g=h$ 为一对镜像窗之和，$T=(A_*/d)I_S$，$A_*$ 与面片倍数充分大且固定，$d\to\infty$、$d/R\to0$。由 (2)，起表全一时必有
$$
   \limsup_R\limsup_{\rm vol}
       \mathcal J_h\!\left(u_i(q)^\top P(\partial_i V^q)b_h(\mathbf1)\right)<0 .
                                                                    \tag{5}
$$
也可对真面逐次扩大片后用硬删除，见[同侧触面下界](../onset/gap.md#硬命中至少收回线性预测)。给出硬删除时一个免求逆的近似。令 $p_*$ 为任一确定的面列，在第二行积分中用 $b=h-P^*p_*$ 代替 $b_h(\mathbf1)$，则按同一切口，
$$
 \mathcal J_h\!\left(u_i^\top P(\partial_i V)b\right)
      = u_h(\mathbf1)^\top PV^{\mathbf1} b
                        -(V^{\mathbf1}-K^{\mathbf1})(h,b).
                                                                    \tag{6}
$$
因此在多质量时若用光滑面列逼近最优系数，除原图的二次范数误差外，还要估计第一项。裸首达权的总和没有预先归一。不能单用投影在原协方差范数内收敛就略去这项。

## 局部符号的障碍

对每个固定 $N\ge3$，即使硬删除只有两枚点，(2) 的两个被积函数也都可以在镜像偶窗时严格为负，且这样的桥有正质量。

取观测点 $x,y$，在同一侧放两点 $i,j$，另在对侧放其镜像。$i$ 和 $x,y$ 各连强度 $a>0$ 的边，$j$ 和 $x,y$ 各连强度 $b>0$ 的边，镜像边相同。先不加别的边。取 $h=e_j+e_{\theta j}$，各点平方半径均为一，仅在求导时改变 $q_i$。写 $Y=s_x+s_y$、$Q=|Y|^2$，
$$
       L(t)=\int e^{t s^1}d\omega(s),\qquad
       m(t)=(\log L)'(t),\qquad \eta(t)=m(t)/t .
$$
给出 $x,y$ 后，$j$ 的均值为 $b\eta(b\sqrt Q)Y$。由交换对称性，$a_h(q)$ 两项均为
$$
             c(q_i)=2b\frac{\mathbb E[Q\eta(b\sqrt Q)]}{\mathbb E Q}.
$$
改变 $q_i$ 时，$x,y$ 的边缘中只有因子 $L(a\sqrt{q_i Q})$ 改变。故 $c'(1)$ 等于 $2b$ 乘按 $Q$ 重新加权并归一后，下列两个函数的协方差
$$
              \eta(b\sqrt Q),\qquad \tfrac12 a\sqrt Q\,m(a\sqrt Q).
$$
前者严格递减，由[单球零点乘积](branch.md#两份测量)的对数导数即得。后者严格递增，因为 $m(t)>0,\ m'(t)>0$ 于 $t>0$。$Q$ 非常数，所以 $c'(1)<0$。

在起表，第一行被积函数是 $(PV e_i)^\top\partial_i a_h<0$。第二行中 $P(\partial_i V)b_h=A\partial_i a_h$，两项都严格为负，$u_i$ 两项都正，故有同一方向。现在给 $ij$ 和镜像边同时加充分小的正耦合。上述严格号由连续性保留。取 $j\to i$ 只走一步、两份停留均充分短的桥，余表任意接近起表，故两项仍负。该两点观测集的[整式比较](../continuation/ising/pair.md#结论)已经成立。这里的负号只说明要利用对路径及终点 $i$ 的平均。
