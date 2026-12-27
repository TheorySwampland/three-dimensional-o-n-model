# 用同一套运动表递推有限臂的缺额

**原格结论及一般表的条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。按[任意方向的条带率 (5)](../comparison/tilted.md#条带率由磁聚点决定)，真条带缺额已由同列的磁场读出。本页将[周期延拓](../armmotion/period.md)的极限次序略作改变。即使只知道沿一列格距有限臂有界，也能用两种四步词把一个步长上的缺额递推到两倍步长。幂次下界先从下列运动表推出。XY 的真实表已有下节所列的各项输入。

## 一条格距列

设 $N_j\to\infty$，$Y_{\log N_j}\to P$ 为方差单位磁场。固定物理半径 $r=1$，用[直臂熵](../modular/sweep.md#直臂)与[条带率](../guard/strip.md)写
$$
       e_j(u)=E_{N_j}(N_j u),\qquad
       X(\log N_j)=N_j i(2N_j)\longrightarrow z=Z_P(2).
$$
$i$ 是各向平均，$Z_P$ 是 $P$ 的磁矩形率。$z$ 有绝对上界，由[条带缺额 (1)](bootstrap.md#单个方向的条带)。假定有某个 $v>0$ 使 $e_j(v)$ 有界。由递增性和凹性，
$$
                0\le e_j(u)\le\max(1,u/v)e_j(v).
$$
在任一远离零的正紧段上有共同 Lipschitz 上界，因此可再取列使 $e_j(u)\to e(u)$ 在正轴内局部一致。令 $e(0)=0$。对 $u,w>0$ 写
$$
          q(u)=e(u)/u,\qquad
          c(u,w)=e(u)+e(w)-e(u+w).
$$
$q$ 不增，$c$ 非负。这份 $c$ 是两有限直臂的真实格点条件信息极限。暂不需要 $e'_+(0)$ 有限或 $e(0+)=0$。直臂无穷远的线性项已由[沿端部扩格 (3)](../armmotion/reach.md#移动半径上的直臂)消去，下面连这点也不需要。

## 所需的运动表

对这样的列，用[周期延拓](../armmotion/period.md#条件及结论)的严格速度脉冲，$a=2r=2$，$h>0$ 为单步长，$0<\epsilon<1/4$，$\tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon)$。要求在所有充分小的 $h,\epsilon$ 有同一张表满足以下各项，步长及速度改变时表可变。

* 对路径的非负总量 $C$、水平路径上的修正 $I$ 和 $J=C-I$，要求[水平词和切口](../armmotion/growth.md#水平词间的切口)的假设。特别是两类局部差、纯词两端的续臂单调性、非负的拼接差 $d(p,q)=C(pq)-C(p)-C(q)$。$C(X)=C(Y)=C(D)=0$，$I(D^m)=0$。$D$ 为四步长的一段直线。直线仅需
  $$
                   d(D^m,D^n)\le c(4mh,4nh)\qquad(m,n\ge1).
                                                                    \tag{1}
  $$
* 对水平词的两侧剖面，要求[有序退让费用及局部上盖 (4)](../armmotion/growth.md#一张宽度下的剖面条件)，在所有二进宽度 $\rho=a2^j,\ j\in\mathbb Z$ 上可取 $G(\rho)\le C_0$，$C_0$ 对表和磁列一致。下文给较弱的幂次版本。
* 对平直剖面退让后的负项，要求[单边探针比较 (3)](../armmotion/line.md#读数)，或直接要求该页 (4) 的平带下界，取 $z=Z_P(2)$。这是表内条件，探针只在物理尺寸固定后使用。

在最后一项中，单边探针比较确实已足够。因为[逐尺度费用 (11)](bootstrap.md#闭口与局部求和)给该页的 (1)，[磁矩形率 (2)](../armmotion/rate.md#极限及上界)给该页的 (2)，而[完整斜矩形率 (5)](../comparison/tilted.md#条带率由磁聚点决定)使这个 $z$ 正是直臂同列的原格预算。也可直接用[每份磁平带率的平带下界](../armmotion/rate.md#平带下界可取的率)。不需要有限矩形全部量子读数等于磁读数。对每个固定 $h,\epsilon$ 得到平带下界即可，其所需的长宽和精度之间可以没有统一关系。

### 在 XY 中使用的表

取每个磁场聚点的同一[物理 Lorentz 网](../armmotion/boost.md)。下列证明在接入本页递推以前成立，因而可直接解除三项输入。

* [实际两臂的拼接 (7)、(8)](../armmotion/tube.md#条件信息及原格直臂)给续臂、四点法则和 (1)，[每对有限臂的费用](../armmotion/finite.md)给有限非负的全词总量。
* [单侧轨道费用](../screening/rail.md#剖面和结论)和[两轨交叉增量 (2)](../armmotion/balance.md#四个端点)给可加的有序费用，$G$ 取统一常数。[平直负项 (1)](../screening/strip.md#同一列的率)已给最后一项的完整 $z$。
* [两次同一放置](../pulserow/matched.md)及[等末端同步替换 (3)](../pulserow/replace.md#同步替换)给两类所需局部差，直线及单段的归一取该文约定。

所以 (7)、(8) 用于三维最近邻自由 XY 在 $\beta_\chi$ 的每一磁场列，无需先有 W 或初斜率的有限性。后一节对允许 $G$ 增长的扩展仍按条件推论读取。

## 从周期中取出短词

由 (1) 逐次在右端添一段 $D$，
$$
        C(D^n)\le\sum_{l=1}^{n-1}c(4lh,4h)
                        =n e(4h)-e(4nh)\le n e(4h).                 \tag{2}
$$
故在每个固定 $h,\epsilon$ 上有[单宽增长所需的直线界](../armmotion/growth.md#水平词间的切口)。由该处 (2)、(3) 得八段差为零。只须对一只足够小的固定横宽使用局部费用，不涉及关于 $h,\epsilon$ 的一致性。

记 $P_0=XYYX,\ P_1=YXXY,\ B_n=X^nY^{2n}X^n$。取正偶数 $n$，重复次数 $M$ 为任意正整数。由[配平三段公式 (4)](../fixed/pulse.md#两种替换)及局部差在其它水平词旁不变，
$$
                 J(B_n^M)=J(D^{nM})+nM J(P_0).
$$
具体地，同长水平纯词均能按[成对换步](../armmotion/growth.md#水平词间的切口)换成 $P_0$ 的重复，再逐个换成 $D$。故即使只对两类指定替换有局部性，也可逐周期用八段零差。由 $C(B_n^M)\ge0$ 和 (2)，有
$$
       0\le q(4h)+\frac{J(P_0)}{4h}
                         +\frac{I(B_n^M)}{4nhM}.                   \tag{3}
$$

对任意 $\delta>0$ 先取平带下界的参数 $A,D_*,L_0$。用[在主体内逐档退让](../armmotion/period.md#在主体内逐档退让)及该文 (7)，取周期长度 $T=4nh$，各档 $D_j=a2^j,\ s_j=a4^j$，$J_*$ 是第一个 $s_j\ge D_*+8T^2/a+a$ 的指标。要求 $T\ge a$。取 $\rho_j$ 为不超过 $\sqrt\eta D_j$ 的最大二进宽度。保持 $T$ 固定，先取 $M\to\infty$，得到
$$
 \begin{aligned}
   \limsup_{M\to\infty}\frac{I(B_n^M)}{4nhM}
        &\le -z+\delta+
                C\sum_{j=0}^{J_*}(\epsilon+D_j/T)G(\rho_j)/\rho_j\\
        &\le -z+\delta+C\left[\sqrt\epsilon+
                              \frac{1+J_*}{T\sqrt\epsilon}\right].
 \end{aligned}
$$
最后一步只用 $\sum_j D_j^{-1}=2/a$ 及 $\eta\asymp\epsilon$。此处脉冲宽度和步长均已固定，两头补齐所需的任意有限费用在 $M\to\infty$ 时除尽。再沿偶数 $n\to\infty$，$T\to\infty$ 而 $J_*=O_{D_*}(1+\log T)$，最后才送 $\delta\downarrow0$。由 (3) 得
$$
                  z\le q(4h)+\frac{J(P_0)}{4h}+C\sqrt\epsilon .
                                                                    \tag{4}
$$
不需在改变速度以前就固定好重复的周期有多长。

## 只用两种四步词

对 $P_0,P_1$ 以及任意两个这类词的拼接，有
$$
                     |I(w)|\le C h^2/\epsilon .                    \tag{5}
$$
确实最多八步，$|b_{\rm track}|\le8h/r$，高度积分和平方项均为 $O(h^2/a)$。两侧剖面相对平直表的变化支于长度 $O(h)$ 的区间，离两端至少 $\tau h$。在两张表上各自退至逐点共同较小值，取 $s=a$，二进宽度 $\rho$ 取不超过 $\epsilon h/16$ 的最大值。这里 $\rho\le\tau h$ 且 $\rho\le a\sqrt\eta$，所以[短词余量](../armmotion/period.md#合并脉冲)成立。具体地，两侧切线余项由 $2(y-x)^2/(a\eta)$ 控制，间隔用未退让的[精确间隔 (3)](../armmotion/period.md#两个标记之间的精确间隔)，尾部小法坐标处 $|B|\le8h/r$ 且 $|z-x|\ge\tau h$，故 $|B|q_{\rm tail}\le |z-x|/64$。没有此前档位的退让项。代入费用 $C_0/(a\rho)$ 乘两侧总面积 $O(h^3/a)$，得到 (5)。

在每个切口用如下续臂。
$$
 \begin{aligned}
        C(P_0)&=d(X,Y)+d(Y,X)+d(XY,YX)\\
           &\le d(P_0,P_1)+d(P_1,P_0)+d(P_1,P_1).
 \end{aligned}
$$
前两项只读各词的首末字母。第三项用 $P_1$ 的末两步 $XY$ 和首两步 $YX$。由[水平词拼接恒等式 (1)](../armmotion/growth.md#水平词间的切口)，右边每项等于 $d(D,D)$ 加上三个 $I$ 的有号差。因此由 (1)、(5)，
$$
       \frac{J(P_0)}{4h}
          \le\frac{3c(4h,4h)}{4h}+C h/\epsilon
             =6[q(4h)-q(8h)]+C h/\epsilon .                         \tag{6}
$$
这一项不需要对 $c(u,u)/u$ 的下降另作假设。

## 幂次下界和全时间窗

取 $\epsilon=h^{2/3}$，$D(u)=[z-q(u)]_+$。若 $q(4h)<z$，必有 $q(8h)<z$。结合 (4)、(6)，无论 $q(4h)$ 在 $z$ 哪一侧都有
$$
           D(4h)\le \frac67 D(8h)+C h^{1/3}.
$$
置 $\gamma=\log_2(7/6)<1/3$。迭代到 $2^l u$ 首次到达某个固定小正数，末项由 $D\le z\le C$ 支付，中间几何和由 $(6/7)2^{1/3}>1$ 支付。得到
$$
             \boxed{\qquad q(u)\ge z-C u^\gamma .\qquad}            \tag{7}
$$
只要求表存在的步长与速度门槛统一，连 $C(D^n)$ 的线性上盖都不需要对所有磁列一致。

现在假定[所需运动表](#所需的运动表)可用于每一份满足本页第一节条件的列。则对所有充分小的固定 $v>0$，
$$
     \boxed{\quad
        \liminf_{t\to\infty}\big[F_v(t)-X(t)\big]\ge-C v^\gamma .
     \quad}                                                         \tag{8}
$$
取实现该下极限的实时间列，$N_j=e^{t_j}$。若下极限有限，由条带统一上界，$e_j(v)=v F_v(t_j)$ 有界。再取磁场列和第一节的有限臂列，(7) 即给 (8)。这一步只要在物理半径一处使用表。对任意半径 $r$ 可换成格距 $1/(rN_j)$，无需在许多物理半径同时选取试验。

由 (8) 在整个时间尾部取下界，按[同一张表的两标签](transport.md#读数)及任意固定紧支时间窗平均，则
$$
              \liminf_{t\to\infty}G_v(t)\ge-2C v^\gamma .
$$
取几何臂长列即有[先固定实角再送格距](endpoint.md#只比较固定开角)所需的可和误差。该处的开角可按[局部输运](../secant/local.md#固定一列开角)预先固定。若只要定性结论，(4)、(6) 也可在 $q(0+)$ 有限时令 $h\downarrow0$ 后再让 $\epsilon\downarrow0$，得 $q(0+)\ge z$。若 $q(0+)=\infty$，这个不等式自动成立。

## 容许横宽费用小幅增长

也可将 $G(\rho)$ 的假设换成
$$
                G(\rho)\le C_\sigma(\rho^\sigma+\rho^{-\sigma}),
                               \qquad 0<\sigma<1 .
$$
在 (4) 的周期合计中，含 $\epsilon$ 的和至多 $C_\sigma\epsilon^{(1-\sigma)/2}$。另一部分至多
$$
            C_\sigma T^{-1}
               [\epsilon^{(\sigma-1)/2} D_{J_*}^{\sigma}
                           +\epsilon^{-(1+\sigma)/2}],
$$
固定 $\epsilon,\delta$ 后仍随 $T$ 趋零。短词项 (6) 的末项只须改为 $C_\sigma h^{1-\sigma}\epsilon^{-1-\sigma}$。取 $\epsilon=h^{2(1-\sigma)/(3+\sigma)}$，两项同为 $O_\sigma(h^{(1-\sigma)^2/(3+\sigma)})$。于是 (7)、(8) 对任何严格小于 $\min\{\log_2(7/6),(1-\sigma)^2/(3+\sigma)\}$ 的正指数成立。这个推广只改变宽度输入。不论用哪一种，仍须在同一运动表上实现局部替换、续臂和直臂比较、剖面费用及单边探针比较。
