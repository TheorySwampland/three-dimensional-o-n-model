# 同一张有限表实现磁密度和局部读数

**研究定理，推导待复核。** 接[零重心读数表](palette.md)。这里要在任意细的宏观划分上使用同一张有限表，磁密度按每个小区的平均**精确**匹配。各处局部观测始终为固定物理窗。

## 任意有界磁密度

固定 $t$ 和 $k$ 个实有界 Lipschitz 柱函数 $G=(G_1,\ldots,G_k)$，$M$ 为 $|G|$ 上界。给定 $B_0,K>0$ 和 $\eta>0$。取[可复制数据 (1)](palette.md#结论)的 $a_j,D_0,h$ 次序，得到同一张有限表，行 $i$ 的磁密度、局部读数和代价为 $b_i,y_i,c_i$。所有周期 $P_i$ 可以同时超过在选定 $h$ 后的任意下限，$c_i\ge-\eta$。这张表适用所有满足
$$
 \begin{aligned}
       & |B|\le B_0,\qquad |y|\le M,\qquad 0\le c<\infty,\\
       & p(t,H,s\cdot G)-P(t)\ \ge\ H\cdot B+s\cdot y-c
                                  \quad\text{对所有 } H,s
 \end{aligned}                                                       \tag{1}
$$
的三元组。具体说，可选非负权重 $\alpha_i$，使
$$
 \boxed{\qquad
       \sum_i\alpha_i=1,\qquad
       \sum_i\alpha_i b_i=B,\qquad
       \bar c+K|\bar y-y|^2\le c+\eta ,
       \qquad}                                                      \tag{2}
$$
横线表示按 $\alpha_i$ 求和。行数、各行的密度和代价界均无需依赖 $c$ 的上界。

在[有限方向的支持式 (4)](palette.md#有限个方向)中取 $|s|\le 2KM+1$。按[大恒源二次式](../insertion/burden.md#结论)，可选 $T$ 使 $|H|=T$ 时
$$
    p(t,H,s\cdot G)-P(t)-H\cdot B
                                      \ge(2KM+1)M+2
$$
对全部 $B$ 同时成立。为每个目标将支持式左右各减去 $H\cdot B$，对 $H$ 在此球内极小化。极小点仍在内部，活跃行的磁密度凸包含 $B$。由 (1) 和精度小于 $\eta$ 的支持式，得到
$$
     \max_{\bar b=B}\{s\cdot\bar y-\bar c\}\ge s\cdot y-c-\eta.
$$
在同一凸组合约束下极小化 $\bar c+(K/2)|\bar y-y|^2$，选 $s=K(y-\bar y)$，按[约束重心](palette.md#约束重心)同一证明即得 (2)。使用的 $T$、网格精度及窗口与目标无关。

## 可变的局部律

给定[位置测度](mosaic.md#位置和读数) $\Gamma(dx,dX)=dx\,\nu_x(dX)$，设
$$
            I_*=\int I(\nu_x)\,dx<\infty,\qquad B(x)=B_{\nu_x},
                      \qquad\operatorname{div} B=f ,
$$
其中 $I$ 为无源全周期经验率，$f$ 满足[点阵散度条件](bulk.md#条件和读数)。取一只固定立方 $Q$ 包住全部所测位置系数的支撑并留余地，记 $z(x)=\nu_x[G]$。只需在 $Q$ 内逼近这些局部读数。

给定任意 $\tau>0$。可选有界紧支 $v$，$\operatorname{div}v=f$，$\|v-B\|_2<\tau$，再选包含 $Q$ 及 $v$ 支撑、所有缩小点位置和所需余地的大立方 $D$。可按 $Q$ 和 $D\setminus Q$ 分别铺成宏观小立方 $D_j$，取 $Q,D$ 有理端点即可。用 $v_j$ 记 $D_j$ 上 $v$ 的平均。可在最后决定小立方的尺度，对任一这样的铺分，均能选取三元组 $(v_j,y_j^*,c_j^*)$ 满足 (1) 及
$$
       \sum_j |D_j| c_j^* \le I_*+\tau,\qquad
       \sum_{D_j\subset Q}|D_j|
              \left|y_j^*-\fint_{D_j} z(x)\,dx\right|\le\tau .      \tag{3}
$$
这里 $B_0$ 仅需大于 $\|v\|_\infty$。

事实上由[有限费率逼近](../insertion/frost.md#有限费率目标)，可让 $\|v-B\|_2$ 任意小，并有 $\int A(t,v)\to\int A(t,B)$。取几乎处处收敛的子列，由非负和积分收敛还有 $A(t,v)\to A(t,B)$ 于 $L^1$。在 $D\setminus Q$，对每份 $v_j$ 取一份[指定密度切态](slice.md#局部联合律)，其代价恰为 $A(t,v_j)$。由 Jensen，这些代价的总和至多 $\int_{Q^c}I(\nu_x)\,dx$ 加任意小量。

在 $Q$ 内记 $B_j=\fint_{D_j}B$。先取 $\theta>0$ 小，再要求 $v$ 逼近得足够好。把 $\nu_x$ 在 $D_j$ 的平均和一份指定密度
$$
                          B_j'=B_j+(v_j-B_j)/\theta
$$
的切态按权重 $1-\theta,\theta$ 组合。用该组合的局部读数作为 $y_j^*$，代价上界取
$$
               c_j^*=(1-\theta)\fint_{D_j} I(\nu_x)\,dx+
                                              \theta A(t,B_j').
$$
它满足 (1)，因[全压强变分式 (4)](affine.md#恒源与指定密度)逐点给支持下界。第二项的总费用用 $A(t,u)\le C(1+|u|^2)$ 和 Jensen 至多
$$
            C\theta (|Q|+\|B\|_2^2)
                           +C\theta^{-1}\|v-B\|_2^2 .
$$
读数总误差至多 $2M|Q|\theta$，得 (3)。此处没有要求 $\nu_x$ 选择为给定密度的最省代价律，也没有用未证明的可测极小化选择。

## 用表的次序

固定 $v,D$ 后取 $K$ 充分大、$\eta$ 充分小，选一张 (2) 的表。对任意以后选取的细划分，在每个 $D_j$ 用 (3) 选取一份组合，记 $\bar y_j,\bar c_j$。则
$$
 \begin{aligned}
     \sum_j |D_j|\bar c_j&\le I_*+\tau+\eta|D|,\\
     \sum_{D_j\subset Q}|D_j|
                 \left|\bar y_j-\fint_{D_j}z(x)\,dx\right|
           &\le\tau+
               \left(\frac{|Q|(I_*+\tau+2\eta|D|)}K\right)^{1/2}.
 \end{aligned}                                                       \tag{4}
$$
这是由 (2)、(3) 和逐行 $\bar c_j\ge-\eta$ 求和后使用 Cauchy。加回周期类本身在[读数式 (1)](palette.md#结论)中的宽度至多再付 $\eta|Q|$。于是总费用和局部读数可分别逼近要求的上界和目标。各组合同时保留 $\bar b_j=v_j$ 的精确等式，便于加入旋度时保持散度。若需要限制所用行数，可在 $\mathbb R^{3+k+1}$ 中保持三项的重心，按仿射相关性消元，每个 $D_j$ 至多使用 $5+k$ 行。
