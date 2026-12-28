# 从远端热响应到任意局部中性磁词

**研究推导，待复核。** 用[单侧热预算](budget.md#结论)的 $U_t,V_R,A_R,C_t(R)$，取 $t>0$，$C_t(R)\ge c R^{-M}$。令 $p$ 到外端各点至少 $\kappa R$。以 $U$ 简记 $U_t$。本页的 $R$ 全在连续磁场，原格长度 $n$ 的极限先于所有 $R$ 极限。

## 结论

$X$ 为以 $p$ 为心固定半径球内互离的 $m$ 腿平衡单位荷表，$F_X$ 为其中性余弦，$d_i=1\wedge\min_{j\ne i}|x_i-x_j|$。任意有限 $D>0$ 和任意 $\epsilon>0$，有
$$
     \boxed{\qquad
       0\le V_R(F_X)\le C_{\epsilon,D,m}R^{-3+\epsilon}
                         \prod_{i=1}^m d_i^{-\Delta}
                           \qquad(\min_i d_i\ge R^{-D}).
     \qquad}                                                       \tag{1}
$$
常数还依赖外词腿数、互离几何、局部半径、$c,M$ 和剂量。特别在[无质量支](../dose/mass.md#结论)，本式适用于任意大的 $R$ 和任一互离形状的有限外磁词，几何在紧集时一致。取互离形状的多个外偶极实部之积也可，展开为中性余弦的正组合，归一化后 $V_R$ 是各自 $V_R$ 的凸组合。

采用[局部中性词](../../../../particle-vortex-duality/work/crossover/interior.md)的迭代。这里补出单个聚点、任意多外腿、任意有限的 $M$ 和单侧预算的用法。

在下文 (3)、(4)、(7) 及相应的窗式中，带与不带 $A_R$ 的内团使用同一组消去系数。可在[临界系数](shell.md)一开始就列入两种外测，或将两份保留主项的缩距多项式相乘，系数在一处的和仍为一，重叠的根保留所需重数。缩窗后如原正距 $R^{-\delta}$ 只保留一半，估 (4) 时先用 $2\delta$ 的距离预算再选择实际 $\delta$。


## 放大局部的近团

记 $\mathcal P(s)$ 表示将 (1) 中三换成 $s$，对所有 $m,D,\epsilon$ 成立。正号一律用 Ginibre。由[磁 Wick](../../os/cluster.md#结论)及外端分母的下盖，$\mathcal P(-M)$ 成立。在 $-M\le s\le3$ 内，只要对每个 $m,\epsilon$ 有某个 $a>0$，使
$$
                V_R(F_X)\le C R^{-s+\epsilon}
                         \qquad(\min_i d_i\ge R^{-a}),              \tag{2}
$$
便有 $\mathcal P(s)$。

确实在有 $d_i<R^{-a}$ 时，取末项为 $a$、相邻比八的递增列，段数多于 $m^2$。必有一段 $(R^{-8\alpha},R^{-\alpha})$ 未出现互距。由短边 $\le R^{-8\alpha}$ 连通分组，取非单点组 $J$，以组内一点为心，宽度 $h$ 为组径的八倍，$h\le8mR^{-8\alpha}$。作二倍放大至 $h_0\asymp R^{-5\alpha}$。所有组外点距组心至少 $R^{-\alpha}$，满足[短距消去 (1)](transfer.md#结论)所需的 $C_0h_0^{1/4}$ 间隙。将组内形状不变、宽度改为 $r$ 的表写成 $X(r)$。令 $E(r)=r^{|J|\Delta}V_R(F_{X(r)})$，把余弦拆成复词，分别作用在带 $A_R$ 和不带 $A_R$ 的核。由[稳定递推](../../../../particle-vortex-duality/work/crossover/extrapolation.md#一个稳定的递推)，
$$
          |E(h)|\le C_A\max_{0\le j<l}|E(2^{-j}h_0)|
                           + C_A R^{M+2K_0D}h_0^A .                \tag{3}
$$
$l$ 只与消去多项式有关。所有形状间距及组外互距至少为 $R^{-D}$ 乘常数，$K_0$ 不随 $A$ 增大。可使误差 $O(R^{-10})$。

将 (3) 乘 $\prod_{i\in J}(d_i/h)^\Delta\prod_{i\notin J} d_i^\Delta$。主项恰按新表最近点距计费至常数，因为同组最近邻不变，外部距离只变固定倍数。每次放大后，所有截一的两点距离之积至少增加 $R^{\min\alpha}$ 倍。确实组内短距增加至少 $R^{2\alpha}$ 倍，其余各距离至少原值一半。所有跨组距离远大于 $R^{-D}$，初始乘积至少 $R^{-Dm^2}$，故每条分支仅经固定次数已满足 (2)。期间局部半径允许增加一，$a$ 一开始就为该稍大半径选取。于是加权界成立。

## 一枚热标与一张局部表

假设 $\mathcal P(s)$，设 $X$ 的最小间距至少 $R^{-D}$，$z$ 在同一固定球内，$\operatorname{dist}(z,X)\ge R^{-\delta}$。对任意 $\tau>0$ 和充分小的 $\delta>0$，
$$
        |V_R(Y_t(z)F_X)|
              \le C R^{-s+\tau}\prod_i d_i^{-\Delta}.             \tag{4}
$$
取 $Y_t$ 的当温中心化，左端取绝对值之前等于
$$
        \frac{\operatorname{Cov}_t(Y_t(z),A_RF_X)}{C_t(R)}
                       -\operatorname{Cov}_t(Y_t(z),F_X).
$$
以宽度 $\rho=R^{-5\delta}$ 用[单热标的磁替换 (2)](transfer.md#结论)。误差至多 $C_A R^{M+K_0D}\rho^A$，主项是有限个
$$
              V_R(P_{r_j}F_X)-U(P_{r_j})V_R(F_X).
$$
其中 $r_j=2^{-j}\rho$。磁包的两腿间距至少常数倍 $r_j$，与 $X$ 相隔至少 $R^{-\delta}/2$。应用 $\mathcal P(s)$，新增两腿连同系数只付 $C_A\rho^{-e}$，原近点费用最多另乘 $C R^{m\Delta\delta}$。先将 $\mathcal P(s)$ 中的损失取为 $\tau/4$，再取 $\delta$ 小，最后取 $A$ 大，即得 (4)。此步允许增加局部腿数以及 $D$。

## 正二次式

设
$$
       H(z,X)= U(F_X)V_R(Y_t(z)F_X)-U(Y_t(z)F_X)V_R(F_X).
$$
对任意 $\tau>0$，可取 $\delta>0$ 使 $z,X$ 的全部互距至少 $R^{-\delta}$ 时
$$
             |H(z,X)|\le C R^{-s'+\tau},\qquad s'=(3+s)/2 .       \tag{5}
$$

在每个局部位置放一个半径 $l=R^{-2\delta}$ 的光滑小窗，联合实密度 $f$ 可变号，上确界至多 $C l^{-3m}$。写 $X'$ 为独立位置表，$\odot$ 为对称张量积，$F_{X\pm X'}$ 为相应的合并余弦。用[双角正性 (1)](../../../../particle-vortex-duality/work/crossover/transfer.md#一个正性条件)得
$$
 \begin{aligned}
   &(V_R\otimes U-U\otimes V_R)\big((Y_t^1(z)-Y_t^2(z))\,
       [1+2u\int f(X) F_X\otimes F_X\,dX\\
   &\hspace{42mm}{}+u^2\iint f(X)f(X')
                      F_{X+X'}\odot F_{X-X'}\,dX\,dX']\big)
                   \ \ge\ 0\qquad (u\in\mathbb R).                \tag{6}
 \end{aligned}
$$
原格上的 $A_R$ 是任一余弦，正因子 $C_t(R)^{-1}$ 可留到最后。两角变换下，外差和热差分别给同一正弦在两角的乘积，扰动取同一实函数在两角的乘积，逐边展开后得到平方和。展开扰动并在两个副本分别作内部反射平均，正是 (6)。

为将 (6) 传入，先固定 $R$。在原格临界单位上有 $v_r/v_n\le C(n/r)^{\Delta'}$，其中 $\max_Q\Delta(Q)<\Delta'<3/4$。由[聚点集的共同余量](../temperature/crossing.md)和[每个倍率上的单位换算](../dose/unit.md#实际热键输入)，如[全轴相对幂](../temperature/unit.md#全轴相对幂)沿二进段相乘即得。两表的对应点距离 $a_i=|x_i-x'_i|$，同格点取步长。每层按[当温分盒](../dose/actual.md#核的唯一性)只付每近对 $C_R a_i^{-2\Delta'}$，两层乘积可积，热键与两表保持正距。故可先删近对，再送格距，最后恢复近对。这里 $\Delta'$ 用于原列的临界单位，不对第二次放大后的磁指数作限制。

常数项为 $2V_R(Y_t(z))$，由[点热预算 (2)](budget.md#结论)至多 $C R^{-3+\tau/2}$。一次项为 $4\int f(X) H(z,X)\,dX$。对二次项，若所有 $a_i\ge R^{-D}$，在 $V_R$ 所在层用 (4) 或 $\mathcal P(s)$，另一层用分盒。合计至多
$$
              C R^{-s+\tau/4+C_m\delta}\prod_i a_i^{-4\Delta}.
$$
若有 $a_i<R^{-D}$，在 $V_R$ 层也用粗分盒，将 $-s+\tau/4$ 换成 $M$。在已经取完格距极限的点核，近对磁费用用准确的 $\Delta$，因每个近对壳的比例都先固定。积分收取 $C l^{-4m\Delta}$，后者另获 $(R^{-D}/l)^{3-4\Delta}$。取 $D$ 使 $D(3-4\Delta)>M+5$，再取 $\delta$ 充分小，二次项至多 $C R^{-s+\tau/2}$。由判别式得到一次项的界。

现在选光滑小窗消去给定高阶以下的非零矩，质量一。[有隙导数 (6)](budget.md#大间距上的位置导数)给 $H$ 的 $j$ 阶导数至多 $C_j R^{M+(L+j)\delta}$。故可把窗误差压到 $O(R^{-10})$。得 (5)。

## 移动一枚磁腿

任给 $\tau>0$，取 (5) 的损失为 $\tau/4$，所得分离幂为 $\delta$，设 $\rho=R^{-\delta/2}$。仅在 $\min d_i\ge R^{-a}$ 上操作，$a<\delta/8$ 待取。在 $z=x_i+r_jv$ 处令 (5) 乘[一热一磁窗 (3)](transfer.md#结论)，$r_j=2^{-j}\rho$，$v$ 在单位环的固定紧集。先作用于 $F_X$，再作用于 $A_R F_X$，后者除以 $C_t(R)$。所有窗距原标号至少 $R^{-\delta}$，且 $r_j^{e-1}\le1$。于是
$$
        |U(F_X)\nabla_{x_i} V_R(F_X)
              -\nabla_{x_i}U(F_X)\, V_R(F_X)|
                  \le C R^{-s'+\tau/4}+ C_A R^{2M+a K'_A}\rho^A .
$$
这里用了 $|U(F_X)|\le C R^{a m\Delta}$ 及 $|V_R(F_X)|\le C R^{M+a m\Delta}$，把固定幂并入 $K'_A$。先取 $A$ 使 $R^{2M+1}\rho^A\le R^{-10}$，再取 $a$ 使 $aK'_A<1$ 且[分母下盖 (4)](budget.md#固定外词的分母)的平方只损失 $\tau/2$。因此
$$
           \left|\nabla_X \frac{V_R(F_X)}{U(F_X)}\right|
                               \le C R^{-s'+\tau}.                 \tag{7}
$$

## 固定积分常数

取 $0<\epsilon<1$，以 $\tau=\epsilon/3$ 使用 (7)。只要求原表的最小间距至少 $R^{-a'}$，$0<a'<a/4$ 待取。记 $X(r)=(p+r u_i)$，$X=X(r_0)$，$|u_i|\le1/8$，$r_0$ 按局部半径固定。取 $h=R^{-a/4}$，$r_j=2^{-j}h$。沿 $r_0$ 到任意固定个 $r_j$ 的线段满足 (7)，故商 $q(r)=V_R(F_{X(r)})/U(F_{X(r)})$ 的变动至多 $C R^{-s'+\epsilon/3}$。

按[短距消去的常数项](transfer.md#结论)取 $Q_0(T)=\sum q_jT^j$。用 $R^{M+a'K_0}h^A$ 为误差费用，取 $A$ 大，得
$$
   \begin{aligned}
       \sum q_j r_j^{m\Delta}V_R(F_{X(r_j)}) &= O(R^{-10}),\\
       \sum q_j r_j^{m\Delta}U(F_{X(r_j)}) &= U_0(F_{(u_i)})+O(R^{-10}).
   \end{aligned}
$$
第二行临界项按同一分母下盖至少 $cR^{-a'K_m}$，各项绝对值至多 $C R^{a'm\Delta}$。在第一行写出 $q(r_j)$ 并换成 $q(r_0)$，再除以第二行，最后乘回 $U(F_X)$。取 $a'$ 充分小使 $a'(K_m+2m\Delta)<\epsilon/2$ 即得 (2) 对 $s'$ 成立。这里 $Q_0$ 消除的正是有限构形积分留下的常数问题，无需让梯度估计持续到重合点。

故 $\mathcal P(s)$ 给 $\mathcal P((3+s)/2)$。以 $-M$ 为起点，任一固定的指数损失只需有限步。每步为全部固定腿数及 $D$ 同时成立的命题，归纳中增加局部腿数和分离幂均合法。这样得到 (1)。
