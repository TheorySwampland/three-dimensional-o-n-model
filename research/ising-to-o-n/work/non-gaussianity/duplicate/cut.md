# 一根符号轴保留任意已走时间，另两根轴换终窗

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$。取[偶周期磁化率端点](../../continuity/endpoint.md)及[该温度的周期热力学极限](../../continuity/sphere.md)，先热力学再格距。假设 W，沿 $1<\rho<3/2$ 的[可积二荷纪录](../polar/uniform.md)及[磁链共同子列](../tensor/apply.md)。允许一般的正 Yukawa 混合，不假定谱总质量有限，也不用二荷余核消失。

## 结论

用[球面实际时间切口](../tensor/cut.md#原格点恒等式)的单位。实色 $X,Y,Z$ 是三根不同坐标各乘 $\sqrt2$。$g_R=\langle X(0)X(Re_1)\rangle$，$b_R$ 是平面二荷二点的平方根，$m_R=R^3 b_R$。磁窗 $w$ 带 $R^{-3}/\sqrt{g_R}$，例如 $Z(w)=\sum_j w(j/R)Z(j)/(R^3\sqrt{g_R})$。对两根不同实色，
$$
             D_{ZX}(\phi)=\frac1{m_R}\sum_i\phi(i/R)Z(i)X(i).
$$
普通桥 $\mu_{w,h}$ 的质量为 $\langle Z(w)Z(h)\rangle$，$I_s$ 为实际停留点除以 $R$，$s,T$ 为已经过时间、寿命各除以 $m_R$。$G$ 为普通磁核极限，$\alpha>0$ 为磁链系数，$p_h=G*h$。

$w\ge0,h,\phi,\psi$ 都是固定光滑紧支实窗，允许重叠。对每一枚时间标记 $0<s<T$，令 $|J_s|\le1$ 只读从起点直至该标记的全部微观步列与实际时间。允许读 $s$，以及当前停留已经用掉的长度和位置，不读还剩的长度、是否末次停留或真实终点。测试随格距变化，可用另外的独立随机数。则
$$
 \boxed{\begin{split}
    &\int d\mu_{w,h}\int_0^T\phi(I_s)J_s
                                \int_s^T\psi(I_u)\,du\,ds\\
    &\qquad=\alpha\int d\mu_{w,\psi p_h}
                              \int_0^T\phi(I_s)J_s\,ds+o(1).
 \end{split}}                                                        \tag{1}
$$
误差对这些测试一致。两个时间标记和最后的磁窗与旧路都无需空间分离。第二枚标记在极限中能改为真实终端。对[留侧的换端](../onset/switch.md)，这里用可积纪录换取了完全任意的第一段。

## 固定实场下的读法

先设 $h,\phi,\psi\ge0$。在完整初图上乘 $e^{\lambda Y(h)}$ 再归一，$\lambda>0$ 固定，期望记作 $\mathbb E_\lambda$。给出除 $Z$ 轴以外的全部坐标，记 $a_i=Z(i)^2/2$。剩余方向是边强 $J_{ij}^{\rm bond}\sqrt{a_i a_j}$ 的无场 Ising。按[实色的共同底层测度](../traceaxis/color.md#一份公共的底层测度)读一条 $w\to i$ 普通桥，质量为该条件图的 $\widehat{\mathbb E}[Z(w)Z(i)]$，在末点保留实际停留。令
$$
        A_i(J)=\int J_s\,d\mu^a_{w,i},\qquad
               U_J=\frac1{m_R}\sum_i \phi(i/R) X(i) A_i(J).
$$
这里 $\mu^a_{w,i}$ 的末腿是未定标的单点实色，$s$ 为这份桥自身的总时间除以 $m_R$。只把这段读到结尾，接上另一根同点起步的腿时，两份停留合为一次，断点即该停留中的时间标记。

有
$$
   \boxed{\quad
       \mathbb E_\lambda |U_J|^2
       \le\mathbb E_\lambda |U_1|^2
       \le\mathbb E_\lambda[Z(w)^2D_{ZX}(\phi)^2] .
       \quad}                                                       \tag{2}
$$
确实 $|A_i(J)|\le A_i(1)$，且 $A_i(J)$ 只依赖 $a$。给定 $|X|,|Z|$ 和这两轴以外的坐标，$X$ 的符号仍是另一张无场铁磁 Ising，故 $X(i)X(j)$ 的条件均值非负。展开平方后逐项放大即得首式。$U_1$ 是 $Z(w)D_{ZX}(\phi)$ 给出 $Z$ 轴以外所有坐标后的条件均值，故次式由 Jensen 得到。这里没有对给定振幅后再加两条独立的真实前缀作共同扣量。

置
$$
        W_\psi=\lambda^{-1}D_{XY}(\psi)-\alpha X(\psi p_h).
$$
用 $\mu_{w,h}^{\lambda}$ 表原来的普通桥乘上
$$
                  Z_{q_*}(\lambda Y(h))/Z_{\mathbf1}(\lambda Y(h)),
$$
$Z_q$ 在此式指平方半径 $q$ 的归一磁配分，$q_*$ 是整条桥的真实余表。更换终窗时，实场仍用同一个 $h$。有限图上有精确等式
$$
 \begin{aligned}
      \mathbb E_\lambda[U_J W_\psi]
          ={}& \int d\mu_{w,h}^\lambda
                   \int_0^T\phi(I_s)J_s\!\int_s^T\psi(I_u)\,du\,ds\\
             &-\alpha\int d\mu_{w,\psi p_h}^\lambda
                          \int_0^T\phi(I_s)J_s\,ds .
 \end{aligned}                                                       \tag{3}
$$
为证，先将实场展开。指定的 $Z$ 轴前段在整图中是 $w\to i$，这是[实色卷积](../traceaxis/color.md#一份公共的底层测度)逐路应用于 $d=1$，$X,Y$ 的其余腿都在补块。给出已读 $Z$ 前段后，其余腿在相应物理余图按实际半径展开。在第二项，$i$ 处的 $X$ 腿必须接到磁窗 $\psi p_h$。在第一项，$i$ 处的 $X$ 腿必须接到第二枚标记的 $X$ 腿，该处的 $Y$ 腿接到一枚场腿。选出这一枚的重数恰好付给场的阶乘差，另有 $\lambda$ 消去 $W_\psi$ 中的倒数。余下的场腿全部在整路的末表上读。

每次拼接均在同点把前段末次停留、后段首次停留相接；保留标记时变换的 Jacobian 为一。即使两枚标记在同一点，以至于落在同一次完整停留中，也只是该停留内按序的两个切口。由[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，用 $\sqrt2$ 实色时没有额外的接合因子。每个标记的 $1/m_R$ 正好将时间改到定标单位。这就给出 (3)。特别地，左侧只给 $Z$ 轴以外的坐标时，测试不能询问前段已经用掉的 $Z$ 轴表以外的自旋资料；本页的路测试均满足这一点。

## 从场中撤去最后一枚标记

由[可积纪录的混色词](../polar/all.md#恢复全部含磁腿的词)及[平滑张量矩](../polar/uniform.md#平滑张量的矩)，在固定 $\lambda$ 时，任意有限个磁窗、无迹张量的带场矩在极限中按以下代换计算，
$$
          Y\mapsto Y+\lambda p_h,\qquad
          D_{XY}(\psi)\mapsto D_{XY}(\psi)+
                                  \lambda\alpha X(\psi p_h).
$$
$X,Z,D_{ZX}$ 不变。这里左、右两边的同名读数分别在带场与零场中取矩。确实含磁端的连通词按磁场及其 Wick 平方收缩，不含磁端的余项不受此场影响。先逐个场的 Taylor 阶数计算，尾用磁窗的次高斯矩及固定次数张量的二阶矩即可，允许所有窗重叠。因此在任何所取的共同极限上，
$$
 \limsup_R \mathbb E_\lambda[Z(w)^2D_{ZX}(\phi)^2]\lesssim 1,\qquad
 \limsup_R \mathbb E_\lambda |W_\psi|^2\lesssim \lambda^{-2},
$$
常数不依赖 $\lambda$。由 (2) 和 Cauchy，(3) 左边的绝对上极限至多为 $C/\lambda$。

对每个固定 $\lambda$，(3) 右边可用零场普通桥替代，误差趋零。根据[读完指定桥以后的磁配分 (1)](../saturation/center.md#结论)，密度差在零场桥下的二阶矩趋零，所乘读数至多为固定紧区内时间的一次或二次，故[零场时间高矩](../saturation/zero.md#宽纪录)足够。光滑性由 $p_h$ 可将导数移到 $h$ 得到。现在右边已与 $\lambda$ 无关，令 $\lambda\to\infty$ 即得 (1)。带号窗作非负分拆；$\phi$ 也可在 (2) 直接用非负包络。所有推导都只对预定有限批窗取极限，常数不依赖 $J$。
