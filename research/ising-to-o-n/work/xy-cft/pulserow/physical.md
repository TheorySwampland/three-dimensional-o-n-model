# 物理网中的有限矩阵与薄口

**研究推导，待复核。** 取[物理 Lorentz 网](../armmotion/boost.md) $\mathcal F$ 及其平面网 $\mathcal R$。自由 XY 在 $\beta_\chi$，沿任一方差单位磁场收敛列、任一固定自由超滤。不需要选有特殊角费用的子列。使用[逐档几何费用 (11)](../selection/bootstrap.md#闭口与局部求和)和[全尺度真压强](../cofinal/bound.md)。在本页中信息、互补代数及真空循环均在物理真空生成空间 $\mathcal K_0$ 上取。

## 开区中的共同有限输出

每个时空开集 $V$ 的 $\mathcal F(V)$ 是[补部信息不等式](complement.md#从辅助槽返回原测试代数)所需的测试代数。取递增的有界紧内开集 $V_j$ 耗尽 $V$，只须对 $\mathcal F(V_j)$ 中的有限表证明[有限矩阵逼近](../armmotion/physical.md#物理矩形中的有限逼近)，输出在 $\mathcal F(V)$。确实，$V_j$ 在一只足够大的坐标矩形的发展内，故 $\mathcal F(V_j)$ 包含于该矩形紧内压缩代数的稍大版本中，由[水平投影](../armmotion/boost.md#水平投影与物理网)成立。由[全尺度压强](../cofinal/bound.md#压强和热迹)及[矩形正规核分解 (3)](../modular/transport.md#从单次压缩到单位球)，能带映射
$$
          A\longmapsto\mathbf1_{[0,b]}(H) A\Omega
$$
在 $\mathcal F(V_j)$ 上有核范数上界 $C_j\exp(C_j(1+b)^\delta)$，其中 $H$ 是物理能量，$\delta<1$。从整物理能量空间限制到 $\mathcal K_0$ 时用压缩表示的中央支撑提升。还可取 $r_j>0$ 使 $|t|<r_j$ 时 $\alpha_t(\mathcal F(V_j))\subset\mathcal F(V)$。故以 $\mathcal F(V)'$ 作另一端，[实时间留白公式与独立副本](../equality/phase.md#只要求实时间有一个空档)恰给所需有限矩阵逼近。构造等距时只需 $\mathcal F(V_j)\vee\mathcal F(V)'$ 的真空循环，由非空开集循环即可。空开集只需标量。核分解还说明 $\mathcal K_0$ 可分，取一只开矩形的代数，逐整数能带的像可分，而未截带的真空制备稠密。

于是可沿固定可数强星生成表逐份逼近。对有限组两两对易的开区代数，取每份的矩阵读数并作乘积，由[共同输出构造](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)仍给出同一性质。相应的链式公式、两端增量的对称性以及有限输出对侧的有界二次式估计都适用。可以把其中一部分作为不读出的底代数保留。

## 先选原格放置，再在同一物理空间回转

照[薄口几何](../armmotion/window.md#一次给定任意远区)，令
$$
  Q=(-4r,4r)\times(-2r,2r),\qquad
  D=Q\cap\{z<0\},\quad K=Q\cap\{z>0\},\qquad
  E=(-r,r)\times(0,d),\qquad 0<d\le r/4 .
$$
写
$$
               R^+(C)=\mathcal R((\overline C)^c)' .
$$
则
$$
        \boxed{\quad
               c(R^+(D),R^+(K)';\mathcal R(E))
                                \le C_0\,d/r .
              \quad}                                                \tag{1}
$$
常数与 $r,d$、聚点及超滤无关。这里 $R^+(D)\subset R^+(K)'$ 需处理两框的共同边。由[物理紧集对偶](convex.md#外部的补全)，$R^+(D)$ 包含于 $\mathcal R(z<\eta)$，任意 $\eta>0$。向下平移 $\eta$ 再送到零，得它包含于 $\mathcal R(z<0)$，同理 $R^+(K)\subset\mathcal R(z>0)$。在同一坐标中平移只须强连续。

先看原格上 $L(t)$ 的上界。[逐尺度估计 (11)](../selection/bootstrap.md#闭口与局部求和)已给 $V_j=O(1)$ 和 $B_0(u)\lesssim u^{-2}$ 于 $u\ge1$。故[截角局部式 (2)](../secant/corner.md#局部式)所用的阶梯、矩形、半圆盘及其尾积分都为 $O(1)$，包括固定倍数的半径更换。因而[原格薄口 (1)](../armmotion/window.md#一次给定任意远区)的 $L$ 可一致有界。这里先使用该原格公式的符号费用，再引用将符号费用上盖为常数的证明，未将本页的物理结论回用于该证明。

逆格距为 $N_j$。每个 $j$ 各自选取一个转角及格胞内平移，使真实条件互信息
$$
                I_j(E_j:Z_j\mid D_j)\le C_0\,d/r+1/j,
                    \qquad Z_j=Q_j^c ,
$$
由平均估计可行。可避开所有边上的格点。给定的超滤下转角趋于一固定角，物理平移趋零。用[物理协变性](../armmotion/boost.md#从一只真楔沿整个外部传播)把目标算子与坐标都先按此极限角放置，不改变 (1) 左侧。各区域的每一紧内支撑最终落在对应原格区域，闭支撑也最终在每个正增厚之内。以下所有渐近陈述均沿原超滤。

* 对 $E_j$ 上任意收缩列要求强实现的反向检验时，$E_j^c$ 上的每个收缩列的一次压缩都与 $\mathcal R(E)$ 对易。只须逐个严格内矩形用[同层对易](../cofinal/open.md#一个共同的小开盒)。故由[同时纯化](../action/recovery.md#同时搬动一组向量)，$\mathcal R(E)$ 的每个酉及伴随都在 $E_j$ 上强实现。由[矩阵单位的同一处理](../modular/matrix.md#同时实现所有矩阵单位)，任一给定的 $\Phi:M_k\to\mathcal R(E)$ 有保幺完全正实现 $\Phi_j$。
* $K_j$ 上任意收缩列的物理压缩都在 $R^+(K)$ 中，按每只紧含在 $(\overline K)^c$ 的小矩形检验对易。故 $R^+(K)'$ 的每个酉及伴随可以在 $K_j^c$ 上强实现。
* 同理，$D_j$ 内全部压缩均在 $R^+(D)$。这份负项只须上盖。

对这些同一份读数，用[有限输出互信息的两向不等式 (1)](../modular/matrix.md#有限读数)，把其中的 Hilbert 空间取为 $\mathcal K_0$，
$$
      I(\Phi:R^+(K)')-I(\Phi:R^+(D))
             \le\lim_{\mathscr U}
                     [I_j(\Phi_j:D_jZ_j)-I_j(\Phi_j:D_j)]
             \le C_0d/r .
$$
$D_jZ_j=K_j^c$ 是整补因子，正项只用强实现的有界二次式下界，故无穷外部同样适用。最后一步用条件信息对有限输出的数据处理。遍历 $\Phi$ 得 (1)。这里没有把一个固定转角的原格费用上确界换成转角平均，也没有在选转角时更换物理超滤。

## 区间内的背景

于是每个
$$
                   R^+(D)\subset U\subset R^+(K)'
$$
均可在 $\mathcal R(E)$ 中任意有限输出下互相比较，所有 $I(\Phi:U)$ 的振幅至多 $C_0 d/r$。特别取 $V=\mathcal R(z<0)$，$X\subset\mathcal R(E)$，有
$$
                    c(V,R^+(K)';X)\le C_0d/r .                     \tag{2}
$$
同样对按[光面背景的包含](frame.md#两种切口都在这一区间内)取得的 $U$ 有此振幅。该处的闭凸片楔交可换为 $R^+(D),R^+(K)$，因为紧内外的整个物理对偶及水平投影给出
$$
    R^+(C)\subset\mathcal F(W)
       \quad(W\text{ 为含 }\{0\}\times\overline C\text{ 的任一开楔}).
$$
只须选含闭片的稍大开平面邻域，其时间零面在 $W$ 内。更直接地，对严格类空于闭片的每份紧内时空测试，取足够小的平面增厚，局域性及[物理紧集对偶](convex.md#外部的补全)即给对易。
