# 非高斯复返场的盒和指数可取至少一

**研究推导，待复核。** 三维临界自由 XY，采用[非高斯首越证明](../growth/README.md)及[正下密度](density.md)。在[双向复返 (1)–(2)](return.md)中，可以取同一份非高斯连续场使其点积二点盒质量 $M$ 有
$$
   \boxed{\qquad
       M(t)=t^{p+o(1)}\quad(t\downarrow0\ \text{及}\ t\to\infty),
                    \qquad 1\le p<2 .
   \qquad}                                                          \tag{1}
$$
因而分离二点的幂次为 $p-3$，质量平方谱在两端的累计指数均为 $1-p/2$。原格点选列还能要求[双向比较 (1)](anchor.md)，这里不要求每个半径都属于[普通纪录的正密度集](record.md)。结论涉及同一份连续场，不主张 $X_R$ 在全列有指数。

## 同时记录单臂损失

取任一无穷列 $5/4$ 纪录 $N$，存在性由[反射下界](../../os/reflection.md#所有尺度的幂次)得出。按[长段的平移选择](shift.md)取经验极限 $\nu$，同时记录所有 $\delta=1/(100m),\ m=1,2,\ldots$。沿用[实际轴值选腿](leg.md)的 $x_j,z_j,Z_j$，写
$$
  y_j=x_j-x_{j-1},\qquad v_j=Z_j-Z_{j-1}.
$$
$0\le y_j\le 2+C_0$，$-3\le v_j\le1$。记这两坐标在不变事件族上的条件均值分别为 $\lambda,\xi$。滑动红外给 $0\le\lambda\le2$。由[同一批格距的四点检验](density.md)，非高斯表具有正概率。具体可取固定非负光滑窗覆盖单位立方体，在格点有正比例的指标上其负四阶累积量有固定正下界。该闭条件传给经验极限。高斯与非高斯都在平移下不变。

有
$$
             \xi\le0
         \quad\text{在高斯且 }\lambda>0\text{ 的表上几乎处处}.      \tag{2}
$$
确实取固定有理数 $a>0$。在一张高斯表的任意两个指标 $i<j$ 若 $y_i,y_j>a$，逼近这张表的格点序列在对应两端都有 $g\asymp_a X/r^3$。在大端的固定窗四点亏损趋零，故[单臂有界间距比较 (4)](../ratio/arm.md#两种端点)及[截断单臂 (1)](leg.md)给
$$
                      \sum_{i<t\le j}v_t\le C_a .
$$
右侧不随 $j-i$ 变化。每对指标都是先固定再过格距极限，只共用可数多对。按遍历定理，$\lambda>0$ 时，几乎处处存在一个有理 $a>0$ 使 $y_t>a$ 正向出现无穷多次。固定首个这样的 $i$，沿其余的 $j$ 送到无穷即得 (2)。

## 三个最大值逃向无穷时的均值

在原表给一个有界步长序列 $e_j$，取
$$
              D_j=\max_{0\le i\le j}\sum_{i<t\le j}e_t ,
             \qquad D_0=0 .
$$
在极限表记录其紧化值，$I=\{D_0=\infty\}$ 为不变事件。则
$$
      \int_I e_0\,d\nu\ge0,\qquad
      \text{若原表的 }D_N=o(N)\text{ 则取等号}.                   \tag{3}
$$
确实
$D_j-D_{j-1}=e_j+(-D_{j-1}-e_j)_+$，右边是有界连续的坐标函数。原表上求平均得到 $D_N/N$，在极限表上对 $I^c$ 用截断后的 $D$ 取差，平稳性使其积分为零，截断可由有界增量去掉。在 $I$ 上右边只剩 $e_j$。

以下反设在 $\lambda\ge1$ 的表上几乎处处为高斯。则
$$
   \xi+\lambda\le2\quad\text{几乎处处}.
$$
这在 $\lambda\ge1$ 时用 (2)，$\lambda<1$ 时用 $\xi\le1$。于是对步长 $e=v+y-2.01$，由 (3) 知第三个最大值几乎处处有限。

对前两个最大值记
$$
 \begin{aligned}
   A_\delta &: \quad e=1-\delta-y \text{ 的最大值在根处无穷},\\
   B_\delta &: \quad e=v-(1-\delta-\delta^2)
                                         \text{ 的最大值在根处无穷}.
 \end{aligned}
$$
因为 $N$ 是 $5/4$ 纪录，第一个最大值在格点末端为零，而第二个只知非负。因此
$$
 \begin{aligned}
     \int_{A_\delta}(1-\lambda)\,d\nu
                     &=\delta\nu(A_\delta),\\
     \nu(B_\delta\cap\{\lambda\ge1\})
                     &\le(\delta+\delta^2)\nu(B_\delta).
 \end{aligned}                                                       \tag{4}
$$
第二式由 $\int_{B_\delta}\xi\,d\nu\ge(1-\delta-\delta^2)\nu(B_\delta)$、$\xi\le1$ 及 (2) 得到。

## 只有短偶极的亏欠还可能抵消低速部分

在 $(A_\delta\cup B_\delta)^c\cap\{\lambda>1\}$ 上，由反设可用[单一长度的保留率之和 (1)](shift.md)。令该事件为 $H$，则
$$
 \begin{aligned}
 0 &\ge \int(1-\lambda)\,d\nu+\tfrac12\int_H\lambda\,d\nu\\
   &\ge \delta\nu(A_\delta)
       -(\delta+\delta^2)\nu(B_\delta)
       +\int_{A_\delta^c}(1-\lambda)_+\,d\nu .                     \tag{5}
 \end{aligned}
$$
在 $A_\delta$ 上使用 (4) 第一式，在 $H$ 上 $1-\lambda/2\ge0$，余下出现负值的部分包含在 $B_\delta\cap\{\lambda>1\}$ 中，绝对值至多一。

让 $\delta\downarrow0$，则 $A_\delta$ 增至 $A$，$B_\delta$ 减至 $B$。单调关系在原表逐项成立，在共同极限中仍成立。由 (5) 的最后一项和 (4) 的第二式，
$$
                 B\subset\{\lambda<1\}\subset A
                      \quad\text{模零测集}.
$$
但 (5) 也给 $\nu(A_\delta)\le(1+\delta)\nu(B_\delta)$，故三个集合模零相同。由 (4) 第一式送 $\delta$ 至零，$\int_A(1-\lambda)\,d\nu=0$，所以 $\nu(\lambda<1)=0$。与非高斯表的正概率及反设矛盾。

于是非高斯且 $\lambda\ge1$ 的表有正概率。$\lambda=2$ 时，按[平稳表的端点](../spectrum/stationary.md#双向指数)必有纯无质量协方差，再由[调和性与可去奇点](../../os/vector/infrared.md)得到高斯场，故可要求 $\lambda<2$。

## 还可保留格点的两侧估计

取单位立方体内部的一个非零非负光滑测试。按[四阶判别](../../os/gaussian.md#判别)，可在上述事件内要求该测试的负四阶累积量大于固定 $b>0$，仍有概率 $a>0$。在原格点上，满足这个严格不等式就有 $d_j\ge\epsilon$，由四点逐项亏损的窗比较，$\epsilon$ 可取足够小。对这组 $d_j\ge\epsilon$ 用[同时往两边计数](anchor.md#同时向两边计数)，可把其中被舍弃的指标数压到每个充分大前缀长度的 $a/2$ 以下，只要将计数中的比例取得更小。

给原表补上所留集合的指示坐标，沿原经验测度收敛子列再取极限。投影仍为 $\nu$。负四阶累积量大于 $b$ 且根不在所留集合是开条件，其极限概率至多 $a/2$。故可选根在所留集合且 $1\le\lambda<2$、非高斯的支撑表，同时满足[正反向复返及盒和极限](return.md#用磁场律作为表中坐标)。此时所有逼近根最终都具有格点双向比较。取 $p=\lambda$，就有 (1) 及同一场的复返和谱结论。
