# 稀疏远窗和局部测试的混合矩

研究推导，待复核。三维最近邻[两块作用](cut.md)，固定 $3\le N<\infty$，$tX$ 为活动实场。各系数在紧段，$\gamma$ 有正底。取 $t>0$ 的周期体极限 $\nu$，或其 $t\downarrow0$ 极限，$M=\nu X_0$。$t=0$ 时只在从正场撤下的态中读，允许有自发磁化。这里不需要严格易面。

令 $R\ge3$，$a$ 为有限支撑的非负概率表，满足
$$
            \sup_i\sum_j\frac{a_j}{1+|i-j|}\le C_0/R .
$$
记 $P_a=\sum_j a_j (X_j,Y_j)$，$W=\sqrt R(P_a-M e_X)$，$F$ 是与该表支撑不交的 $A$ 上任意实测试，$|F|\le1$。对 $\ell=\log(2R)$ 及任意 $1\le |b|\le\lfloor\ell\rfloor$ 的二元多重指标，
$$
 \boxed{\qquad
      |\operatorname{Cov}_\nu(F,W^b)|
                 \le \frac{C|A|}{\sqrt R}\,(C\ell^3)^{|b|}.
        \qquad}                                                     \tag{1}
$$
同时 $\nu e^{u\cdot W}\le e^{C |u|^2}$ 对每份实 $u$ 成立。常数允许读 $C_0$。可取一份距 $A$ 为 $O(R)$ 的规则稀疏表，$A$ 直径至多 $R$，在另一只边长 $R$ 的不交盒中等距取每向 $\lfloor R^{1/3}\rfloor$ 个格点，格距与 $R^{2/3}$ 可比，取其均匀权即可。壳上点数求和直接给所需上界。

## 无偏试验

先固定 $t>0$ 在偶周期上取极限。虽然各向异性及场都可以不为零，沿活动坐标作[反射位移](../../../ising-to-o-n/work/phase-diagram/chess.md#一局部温差与一个带场单点)只改动该坐标的平方差，余下作用与反射相容，故对零和权有梯度高斯支配。$a$ 减去周期均匀权的格点逆 Laplace 二次型在体极限至多为 $C/R$，由三维格林核上盖。周期全局平均依概率趋于 $M e_X$，因 $X$ 方差与 $Y$ 二阶矩每体积由 $1/t$ 控制，见[投影平方](cost.md)。先固定 $R,a$ 取极限，得所述次高斯界。正场周期收敛见[局部正规族](array.md#证明)。核 $K_{ij}=\nu Y_iY_j$ 非负且
$$
           K_{ij}\le C/(1+|i-j|),\qquad
                \sum_j a_j K_{ij}\le C/R.                          \tag{2}
$$
这用[去零模的整层比较 (2)](../stream/slide.md#先去掉可能存在的常数项)，零模在每个正场的体极限均为零。以上结论也可在固定 $R$ 下再撤场。

## 给远窗施加实场

令 $|v|\le1$、$\sigma=\sqrt{R/\ell}$。将 $\nu$ 乘 $e^{\sigma v\cdot (P_a-M e_X)}$ 再归一，记为 $\nu_v$。先在有限周期写新图的标记核 $K_v^\circ$。由于所有新增 $Y$ 场同向，
$$
                          K_v^\circ(i,j)\le E_v Y_iY_j .             \tag{3}
$$
确实在[实色配对](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)中，两个 $Y$ 标签经普通边相连给左侧，因 $Y$ 键就是 $\gamma$、二次势不读 $Y$。其余是两条路各到一枚 $Y$ 场腿，乘子同号。固定两条路后按合计访问数升维，余配分严格正。此处即使原 $X$ 场和新增 $X$ 场合计在不同点异号也成立。只在有限图使用 (3)，右侧为实际自旋读数。

有
$$
                    \sum_j a_j \nu_v Y_iY_j\le C/R .                \tag{4}
$$
证明给定所有点的 $|Y|$ 及其它坐标，在原图上再读 $Y$ 的零场 Ising 符号。令 $B_i=E_\sigma[Y_iY_a]$ 是这一条件二点，$Y_a=\sum a_jY_j$，本段 $E_\sigma$ 中下标指符号平均。$0\le B_i\le1$，且由 (2) 有 $\nu B_i\le C/R$。对每个整数 $k\ge0$，
$$
               E_\sigma Y_iY_a^{2k+1}
                     \le (2k+1)B_i\, E_\sigma Y_a^{2k}.
$$
按符号高温展开把 $i$ 的标号连到其一配偶，或用 Ising 两流换源。具体地，在带全部标号与无源的两流之和中，含 $i$ 的分支至少有另一枚标号，取并后把这两枚标号移到无源一份，去掉连通限制即得上界。重合标号同样处理。各个绝对值和窗权非负。乘幂级数相加，写 $z=\sigma v_Y$，得到
$$
 E_\sigma(Y_iY_a e^{zY_a})
        \le B_i E_\sigma[(1+zY_a)e^{zY_a}].
$$
给两边乘 $e^{\sigma v_X(X_a-M)}$ 再平均。分母至少一。用指数 $\ell/(\ell-1),\ell$ 的 Hölder，第一因子至多 $(C/R)^{1-1/\ell}$，第二因子由 $W$ 的次高斯界至多为常数，因为 $\sigma/\sqrt R=\ell^{-1/2}$，且 $\|W\|_{2\ell}\le C\sqrt\ell$。可先在有限周期对 $B_i$ 用 Hölder 再送极限，故不需无限条件符号规格的唯一性。得 (4)。

## 由实试验取矩

对 $j\notin A$，用[两窗 (1)](first.md)于新图，舍去回避及分母，由 (3)，
$$
           |\operatorname{Cov}_{\nu_v}(F,P_j)|
                     \le C\sum_{i\in A}\nu_v Y_iY_j .
$$
这里 $P_j=(X_j,Y_j)$。单点场一致有界，因 $a_j\le C_0/R$。有限周期先对实际读数用上界再过极限。由 (4) 沿实线积分，
$$
       \left|\nu[(F-\nu F)e^{u\cdot W}]\right|
               \le C |A|/\sqrt R\qquad(|u|\le\ell^{-1/2},\ u\text{ 实}).
$$
对该整函数在固定复双圆盘用次高斯界。截断至各自次数 $D=\lceil C_1\ell\rceil$ 的 Taylor 矩形，在实方块 $|u_i|\le(2\sqrt\ell)^{-1}$ 的误差至多 $C/R$，且所需各阶导数在零点没有误差。对该多项式逐次用实区间 Markov 不等式，每步费用至多 $2\sqrt\ell D^2\le C\ell^3$。得 (1)。撤场时仍先固定全部窗和阶数。
