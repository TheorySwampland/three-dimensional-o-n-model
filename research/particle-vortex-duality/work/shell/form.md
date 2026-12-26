# 余振幅上重算端角的旋转分部积分

**有限图推导，待复核。** 将[普通桥的旋转分部积分](../../../phase-diagram/work/xy/stein.md#任意线性记录)用于正场，并让测试在每张余图上按实际振幅重新计算[连续端角预测](../../../ising-to-o-n/work/xy-cft/charge/circle.md#等变函数)。当柱曲率大过尺度对数时，反对称二阶项指数小，旋转响应必须来自真实单臂。这里保留单臂的径向导数，未把它换成在原图上测试的误差。

## 带正场的微分式

有限铁磁 XY，端场 $h=u+v\ge0$，两者对齐。$s_i=(X_i,Y_i)$，$J$ 在本节表示逆时针直角旋转。令 $f$ 为单位闭圆盘乘积邻域上的光滑复函数，满足共同旋转时乘 $e^{\mathrm i t}$。$\partial_{ia}$ 是两个实坐标的普通偏导，$\nabla_i$ 为二者组成的向量。$\mu_{ij,h}$ 为单色横向实路径测度，质量是 $K_h(i,j)$。$p$ 是抽去这条路后的余振幅。余图平均 $\langle\cdot\rangle_{p,h}$ 中，测试及其导数均在**实际向量** $p_i s_i$ 处取值，不再乘额外的链式振幅。则
$$
 \boxed{\begin{aligned}
    \langle |f|^2\rangle_h&=\mathcal A(f)+\mathcal S(f),\\
    \mathcal A(f)&=\operatorname{Im}\sum_{i,j}\int
        \left\langle (J\nabla_j\bar f)\cdot\nabla_i f\right\rangle_{p,h}
                                                        d\mu_{ij,h},\\
    \mathcal S(f)&=\operatorname{Im}\sum_i\int
        \left\langle\bar f\,\partial_{i2}f\right\rangle_{p,h}
                                                        d\mu_{ih,h}.
 \end{aligned}}                                                     \tag{1}
$$
确实，对任意光滑 $g$ 有
$$
       \langle s_{ia}g\rangle_h
        =\sum_j\int\langle\partial_{ja}g\rangle_{p,h}\,d\mu_{ij,h}
             +\mathbf1_{\{a=1\}}\int\langle g\rangle_{p,h}\,d\mu_{ih,h}.
$$
展开指数测试，指定的一枚实色腿可接到测试腿，或第一色时接到场腿。抽出后余图仍带原场，正好给上式。一般函数先在略大邻域光滑截断，再作 Fourier 反演。对等变恒等式 $\sum_i (Js_i)\cdot\nabla_i f=\mathrm i f$ 乘 $\bar f$，代入后，含 Hessian 的项因交换路径两端和 $J$ 反对称抵消。这给 (1)。在 $f$ 局部取值于单位圆之处，全部实偏导都为同一复切向量的实倍数，故 $\mathcal A$ 的被积函数虚部为零。

## 一个对所有振幅的测试

以下普通边强记为 $\beta_{ij}$。假设每点总邻强及 $u_i+v_i$ 都至多为 $D$，点数记 $N$。取一张分隔两端的点集 $S$，即添自由幽灵点 $U,V$ 后，删去 $S$ 使 $U,V$ 不连通。给出闭圆盘上的一张表 $x$，把 $S$ 内点固定为 $x_i$，其余格点自旋的长度设为 $|x_i|$。计算 $U,V$ 均自由时 $z_U$ 的条件均值 $g(x)$，两端边及内边使用当前实际自旋。在 $S$ 外 $g$ 只依赖长度，且只需 $U$ 所在的分量。

此函数光滑，包括 $x_i=0$。外部角积分的分子、分母对各外部长度均为偶解析函数，分母在实点严格为正。每个坐标求导得到与相应作用导数的协方差，故 $\sup_i\|\nabla_i g\|_\infty\le C_D$。对 $g$ 作固定光滑径向映射得到 $f$，要求映射在模至少 $2/3$ 时取单位方向，在零附近为恒等，像留在单位圆盘内。$f$ 等变，仍有同一常数型的单点梯度上界。这里没有对图作随机选择，定义给出单个圆盘函数。

给定任意幅度表 $p$，记 $T_p$ 为对齐的两标签角曲率。则
$$
       \Pr_{p,h}\{|g|<2/3\}\le C_D (1+N)^2 e^{-c T_p}.              \tag{2}
$$
先让两角 $A,B$ 都自由。给出 $S$ 的记录后，$A,B$ 独立，且 $\mathbb E[e^{\mathrm i A}\mid S]=g$。故在目标事件上，
$\mathbb E[1-\cos(A-B)\mid S]\ge1/3$。该事件概率至多为 $C$ 倍 $\Pr(1-\cos(A-B)>1/6)$。相对角密度相对均匀角为 $H_p(\cos\varphi)/r^p_0$，见[荷系数 (5)](sector.md#荷系数的相邻比)，且 $H_p\le e^{-T_p(1-\cos\varphi)}$。于是得到 $C\sqrt{1+T_p} e^{-T_p/6}$。回到对齐场时，事件对共同旋转不变。将相对角固定为模至多 $(1+D N)^{-1}$ 的任意值，图上作用与对齐处相差至多一。该区间在自由端点的角律下质量至少为 $c/(1+D N)$，因为未归一密度在零角最大。合用并吸收多项式即得 (2)。若取有限多个割面，对其各自的预测先平均再作径向映射，仍有 (2) 的指数型界，仅多付割面数。此时可对每面先用条件独立和 Jensen 控制与 $e^{\mathrm i B}$ 的固定偏差，再用并集界。

## 只剩单臂项

对任意 $i,j$，有
$$
       \boxed{\qquad
         \mu_{ij,h}\{T_p\le T/4\}\le C e^{-cT}.
       \qquad}                                                       \tag{3}
$$
按[有向插入路 (2)](relative.md#按取向选择插入路)取中性词 $z_i\bar z_j$，取一个固定小角，所有接场权实部非负，直接互配在目标事件上的倍率至少是 $e^{cT}$，而转角后的中性矩实部至多为一，这就得到 (3)。这里未要求保留可任意小的真实 $K_h(i,j)$ 因子。

由 (2)、(3)、逐点梯度上界和 $\mu_{ij,h}(1)\le1$，在 (1) 中
$$
     |\mathcal A(f)|\le C_D(1+N)^4e^{-c T},\qquad
     1-\langle |f|^2\rangle_h\le C_D(1+N)^2 e^{-cT}.
$$
故
$$
     \boxed{\qquad
       |\mathcal S(f)-1|\le C_D(1+N)^4 e^{-cT}.
     \qquad}                                                        \tag{4}
$$
这不要求两类端子等强、柱有反射对称或存在临界极限。对单臂测度 $\mu_{ih,h}$，[接场腿权的降损尾 (6)](sector.md#接场腿权下的大幅降损)取单腿即有 $C e^{-c T}m_i$ 的上界，$m_i=K_h(i,h)$。因此 (4) 可将各项限制在 $T_p>T/4$ 和 $|g|\ge2/3$ 上。

## 单臂所需的控制

写 $I$ 为任意点集，取 $m_i>0$ 的归一单臂测度 $\mathbb P_i=\mu_{ih,h}/m_i$。定义
$$
       Z_I=\sum_{i\in I:m_i>0}
                  \int\langle|\nabla_i f|^2\rangle_{p,h}\,d\mathbb P_i .
$$
由 Cauchy，$\mathcal S$ 中 $I$ 的贡献绝对值至多
$(\sum_{i\in I}m_i^2)^{1/2}Z_I^{1/2}$。例如在[临界柱曲率的无界纪录](../../../ising-to-o-n/work/xy-cft/charge/soft.md)处，若有非零全格距磁场极限，取 $I$ 为柱中段，则第一因子至多 $C R^{3/2}a_R T^\theta$，其中 $a_R=R^{-\Delta+o(1)}$，$\Delta>1/2,\ \theta<1/2$。因而在 $T/\log R\to\infty$ 的纪录上，若外段贡献为 $o(1)$，必须有
$$
                  Z_I\ge c R^{-3} a_R^{-2} T^{-2\theta}.
$$
它与 $O(R^{-2}/T)$ 相差严格幂。后一个尺度出现在[活动切口的慢变量](../../../ising-to-o-n/work/xy-cft/charge/circle.md#等变函数)的原图平均中。各单臂给的是依赖 $i$ 的不同余图。即使同一个割面只读该面的角，$i\notin S$ 时 $\partial_{i2} f$ 仍可通过重算的外部长度产生径向导数。这里没有估计外段贡献，也没有把原图梯度估计移到这些余图。
