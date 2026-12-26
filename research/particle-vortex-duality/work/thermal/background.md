# 整空间升温的磁流联合生成函数

**条件推导，待复核。** 仍在三维零场最近邻 XY，取自由盒耗尽。仅假设上端 $\beta_c=\beta_\chi$ 的[标准柱曲率一致有界](../insertion/period.md)，先对任意 $0\le J_e\le\beta_c$ 推导磁与相位的整空间截断。这个步骤无需热单位。最后用[紧支温变的全阶响应](partition.md)取得同一条列上**所有**有界非正剖面的实际变温极限。

## 结论

给定 $R\to\infty$，采用临界磁单位 $z_R\asymp v_R^{-1}$，固定有限组紧支光滑实磁窗及流窗，记
$$
   \begin{aligned}
      \mathcal Z_R^J(\zeta,t)
       &=\mathbb E_J\left[\exp\Big(\sum_a\zeta_a\Phi_R(f_a)\Big)
                           U_J\Big(\sum_\nu t_\nu A_\nu\Big)\right],\\
       A_\nu(e)&=R^{-1}a_{\nu,i}(w_e/R),\qquad
       U_J(A)=\exp\sum_e J_e
               \big[\cos(\nabla_e\theta+A(e))-\cos\nabla_e\theta\big].
   \end{aligned}                                                     \tag{1}
$$
也可用逐键积分。未除带相位后的配分函数。两组参数复化后 (1) 在复紧集上一致有界，常数与图无关。若 $J,J'$ 在 $Q_{MR}$ 内部键相同，取 $M$ 大于所用测试支撑半径的充分大倍数，则对任意固定阶导数、$\zeta$ 在复紧集、$t$ 在实紧集上有
$$
       \boxed{\quad
       |\partial_\zeta^{\mathbf k}\partial_t^{\mathbf m}
                 (\mathcal Z_R^J-\mathcal Z_R^{J'})(\zeta,t)|
                         \le C_\sigma M^{-\sigma},
                               \quad 0<\sigma<2\gamma ,
       \quad}                                                        \tag{2}
$$
其中 $\gamma>1/2$ 取自[严格小接线幂 (2)](collar.md#结论)。在 $t$ 的复紧集上也一致趋于零，此处不指定速率。因此原点各阶都有**严格优于一次**的截断速率。未要求两张图能逐键比较。

现在另取[磁尺度界](volume.md#尺度与输入) $\Delta_*<1$，可直接用[温度单位 (7)](unit.md#最小幂包络)，也可用[自由盒热预测条件](collar.md#结论)范围内的任意单位。给一致有界的非正表 $b_R(e)$，只要求对紧支测试
$$
         R^{-3}\sum_e b_R(e)\delta_{e^-/R}\rightharpoonup b(x)\,d^3x ,
             \qquad B_e=\beta_c+\lambda_R b_R(e)/R^3 .
$$
从给定磁列按[紧支全阶响应](partition.md)选一次共同列，即有
$$
       \boxed{\qquad
          \lim_R\mathcal Z_R^B(\zeta,t)
            =\mathcal Z^b(\zeta,t)
            =\lim_{M\to\infty}
                  \mathcal Z^{\,b\mathbf1_{[-M,M]^3}}(\zeta,t).
       \qquad}                                                       \tag{3}
$$
在任意有限组磁源、流源的复紧集上局部一致，允许对这些源任意次微分。各流阶保留[实际背景下的接触项](../insertion/limit.md#背景场与碰撞处方)。全部极限对同一有界范围内的非正剖面局部弱收敛连续。这里的整性是关于磁源和流源，不包含整空间温度参数。

## 复域的一致界

先在任意有限自由图上展开磁源及有向整数流。对复相位 $\sum t_\nu A_\nu$，取 $V=\sum\Im t_\nu A_\nu$。磁源在 $z_x,\bar z_x$ 的指数系数模可同时用 $h_x/2$ 上盖，其中 $h_x=z_R R^{-3}\sum_a|\zeta_a|\,|f_a(x/R)|$。故
$$
      |\mathcal Z_R^J(\zeta,t)|
         \le \frac{Z_{J,h}(iV)}{Z_{J,h}(0)}
                          \frac{Z_{J,h}(0)}{Z_{J,0}(0)} .
$$
第一因子是正磁场连到共同幽灵点后的虚偏移指数矩，第二因子是同向实磁场的配分比。固定 $h$，分别由[虚偏移增边单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)和 Ginibre，将两者同时放大到全格齐次临界。$V$ 在缺边处补写同一个完整窗。第一因子并未要求磁场远离相位。放大后的乘积是临界磁指数和流指数的联合值，由[任意两源的指数矩及多腿卷积 (6)](../insertion/fold.md#两个推论)和[无源指数矩](../insertion/torus.md#一个二阶输入)一致控制。具体中性项共有 $k$ 正腿、$k$ 负腿，至多 $k! C^k N(h)^{2k}$，磁指数系数含 $(k!)^{-2}$，而 $N(h)^2=\sum h_xh_yG_c(x-y)$ 有界。逐键积分可按每个方向在半格内平均测试，所需 Hölder 范数一致。固定 $R$ 先送有限图极限，整性和局部一致上界保留。

## 内部正实相位的任意矩

取外壳 $\Sigma=\partial Q_{LR}$，$L$ 固定大到全部磁与流窗离壳有固定正隙。$t$ 暂为实数向量，$A=\sum t_\nu A_\nu$。给出壳角 $\eta$ 后令 $F_\eta(s)=\mathbb E_J[U_J(sA)\mid\eta]$。它是正函数，$F_\eta(0)=1$。由[整壳的 Gram 下界](../shell/gram.md#给定整壳的流窗)，
$$
         s\longmapsto\log F_\eta(s)+s^2 K_{\rm w}(A)/2
                    \quad\text{为凸函数},
$$
其中 $K_{\rm w}$ 是内部全钉零的整数流方差，[有线壳指数矩](../shell/wire.md#结论)使其有界，一致于 $t$ 的紧集。于是每个 $p>1$，
$$
       F_\eta(1)^p\le e^{p(p-1)K_{\rm w}(A)/2}F_\eta(p),
           \qquad \mathbb E_J F_\eta(p)\le1.                       \tag{4}
$$
第二式是未条件化自由图的实相位配分比，为整数流特征函数。

在已经给定 $\eta$ 和实相位 $A$ 的内图，将磁指数展开成整数角色。各项由[任意实相位与对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)控制在内图无相位、边界全零角、磁源 $h_x$ 的指数矩下。增边至临界，再用[全钉边界的内区密度比较](../../../ising-to-o-n/work/large-charge/pinnedcharge.md#正边界)和无场磁 Wick 界，仍为常数。故实际磁流读数的条件均值 $D_\eta$ 满足
$$
                |D_\eta|\le C F_\eta(1),
       \qquad \|D_\eta\|_{L^p(\mathcal L_J(\eta))}\le C_p .         \tag{5}
$$
这里允许磁窗覆盖流窗。先取真实未偏移自由图的壳角律，不需要对任意给定角型证明 $F_\eta(1)$ 一致有界。

## 改变远处的代价

若 $M\gg L$，两图共用同一个条件函数 $D_\eta$。分别切去 $Q_{\lfloor MR/2\rfloor}$ 的出边，内部自由图相同。由[单端删边的总变差](collar.md#整块与整壳的总变差)及曲率补边比较，两种 $\eta$ 边缘的总变差至多 $C_L M^{-2\gamma}$。对差测度使用 (5)，得 (2) 中零阶版本，指数 $2\gamma(1-1/p)$。对 $\zeta$ 直接 Cauchy。对 $t$ 在实方向作高阶有限差分。若总微分阶数为 $d$、差分精度为 $k$，步长 $h$，则上界为
$$
       C_{d,k,p}\big(h^{-d}M^{-2\gamma(1-1/p)}+h^k\big) .
$$
可以沿各固定方向作单变量插值，再极化；余项由第一节复邻域的 Cauchy 界控制。平衡两项，先选 $p$ 再选 $k$ 充分大即可给 (2)。对全复参数的定性误差，局部有界的整函数族每个聚点在实片上为零，由逐变量解析唯一性即知在所有复紧集上趋零。

## 热表与极限次序

对紧支非正表先用[逐阶收敛 (1)](partition.md#结论及接触约定)。任一有限组源的所有 Taylor 系数已确定，复域上界及正常族遂给整份函数的局部一致收敛。对实际整空间表在 $Q_{MR}$ 截断温差，边界的有限方向和至多差一格，弱极限由表有界和盒壁 Lebesgue 零测保证。用 (2) 及其复域版本先固定 $M$ 取格距极限，再令 $M\to\infty$，得到 (3)。对一列收敛剖面，在固定热盒内用[普通标签的可积性 (3)](partition.md#确切的格点级数)与分离核的连续性，随后使用同样的截断，给出连续性。

特别对均匀升温 $\beta_R(q)=\beta_c-q/(3T_R)$，$q$ 在非负紧段上可移动，**全部流阶在同一列**收敛并对 $q$ 连续，包含与任意磁窗混合的所有接触。由[热磁二点保正](hot.md#小窗定量稳定性)及[非零流态](../insertion/limit.md#非零的分离流二点)，每个有限 $q$ 都有非零单位荷流。齐次性、反射正性及上端周期条件允许对每个 $q$ 接[互离解析](../insertion/chart.md)、[旋转和接触](../insertion/contact.md)、[共同重构](../insertion/reconstruction.md)、[强局域流酉](../insertion/strong.md)及[能带点流](band.md)。这里各参数对应自己的反射 Hilbert 空间，没有以参数连续性认同不同温度的希尔伯特空间。若另给[单胞热差检验](island.md)，正温差有正的物理磁隙下界，流所在偶部有其两倍的隙。上述推导没有认定临界热方向必非零，亦未把极限磁通律识别成指定的规范模型。
