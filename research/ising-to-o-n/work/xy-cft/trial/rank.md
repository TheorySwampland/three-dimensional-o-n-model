# 秩一穿越需要一枚指定区间内的非磁底荷

**研究推导，待复核。** 三维最近邻零场临界自由 XY。以 $K$ 表固定方差单位的磁聚点集，$W$ 表其为单点。[全轴不动](../equator/global.md)已给 $K=F$。$r_P$ 为 $P$ 处内部和立方不变的磁三次实重数。$D(P)$ 是[从三起的非磁底能下确界](rate.md)。则
$$
 \boxed{\qquad
      \exists P\in K:\quad r_P\le1,\qquad
                          D(P)>3+\frac{3}{\sqrt2}
         \quad\Longrightarrow\quad W .
       \qquad}                                                       \tag{1}
$$
所以只要有一份完整物理空间等于磁空间的聚点，且其磁三次重数至多一，就有唯一性。不要求三点数、四点有限部分或更高响应非零。允许另有非磁荷从三以下开始，即使它们在区间内有激发。这里的常数只来自两次体积估计，没有谱分类意义。

## 从基点到内部固定参照

反设 $W$ 不成立。因聚点全体都不动，$P$ 在任意小邻域内都能同段到达另一不动场。确实取从趋近 $P$ 到首次离开固定小球的晚期段，在球面取子列即可，参见[同一次访问](../comparison/choose.md#同一次访问的局部障碍)。$r_P=0$ 时已由[低底荷排除后的静止](../extended/height.md#每个峰使用的高度)矛盾。$r_P=1$ 时由[秩一选择](../analytic/selection.md#结论)取任意小邻域内的一段实际非退化弧。

取 $3+3/\sqrt2<\alpha<D(P)$，在 $P$ 的[两端估计邻域](rate.md)中选上述段。缩小后，三附近磁带由[整邻域磁谱](../analytic/spectrum.md#低磁谱的秩也由更新式控制)控制。取[有限内部群](../analytic/anchor.md#选择有限内部群)后，弧的切向给出唯一的不变磁三次方向。

用弧上一枚固定内部点及其不动字母律 $q$。对数时段、原格一步、标记柱和相对距离均按[固定参照](../rarity/lift.md)选取。明确这里需要的局部条件。

* 在 $P$ 的邻域用[秩一内部速度](../analytic/distance.md#同一参数及中央区间)和[相邻整步 (2)–(3)](../analytic/chain.md#结论)。这些估计以原访问的基点 $P$ 及其模板建立，只用 $P$ 没有非磁三次正底。所需的单律势和相邻步分别由[全阶共同上盖](../analytic/absolute.md)及[保留原函数的传递](../analytic/commute.md)给出。故[同参估计](../analytic/anchor.md)开头的局部输入已足够，不使用全轴无非磁三次底的假设。
* 固定 $a\ge4$，$1<\rho<2$ 充分靠近一，$d$ 用[对数盒峰](../rarity/peak.md)的加权距离，在选定的实柱穿过 $q$ 数值的相邻整数步取一端。$d\to0$，且 $d>0$，因若 $p_0=q$ 则 $p_1=q$，与内部一步速度下界矛盾。先由该下界得 $w\le C d$，故所用任意固定倍 $\mathscr L=\log(e/d)$ 皆在同一邻域深处，留到两端的余量除以 $\mathscr L$ 趋于无穷。由[速度估计 (1)](../equator/velocity.md#结论)、[整盒配对 (1)](../equator/reverse.md#结论)及固定柱的单射，$w+|J_3 V_0|\le C d^\gamma$ 可取任意预定 $1<\gamma<\rho$。用[同一律的全部代表](flux.md#势的分解)时结论相同。由[相邻步叠加 (1)](../rarity/peak.md#同一参照下的任意对数长度)，所有所需的 $d_j\le C d$。

取任意预定的充分小 $\theta>0$，所用 $\gamma$ 最后可任意靠近 $\rho$。由[稀有事件 (2)](../rarity/peak.md#只留下很小的事件)，有 $N\le C\mathscr L$ 及零层 $B_N$ 上的事件 $\Gamma$，满足
$$
       \pi=\tfrac12(p_0+q)(\Gamma)\ge d^{\rho+o(1)},\qquad
             |E_\mu[g_\Lambda\mathbf1_\Gamma]|
                                                   \ge d^\theta\pi .
                                                                    \tag{2}
$$
这里第二式已提升到任一能用共同通道生成 $\Gamma$ 的祖先盒，$\mu$ 为该细层两律等权混合后再运行通道的联合律。由条件期望即得，不要求祖先盒在原有的小负幂范围内。

## 两个半径

在 $\alpha$ 的条件下，
$$
             \frac1{2(\alpha-3)}+\frac1{2\alpha}<\frac13 .
$$
故可固定
$$
 \frac{\rho}{2(\alpha-3)}<x,\qquad
          x+\frac{\rho}{2\alpha}<y_0<y<\frac\rho3 .
$$
取 $k=\lceil x\log_b(1/d)\rceil$，$H=b^k$，$p=p_{-k}$，$R_0=\lfloor d^{-y_0}\rfloor$，$R=\lfloor d^{-y}\rfloor$。用[加权比较 (1)](weight.md)的 $\Lambda=B_{8R}$。$\Gamma$ 的祖先只占 $B_m$，$m=C H\mathscr L$。在该页选 $\kappa>0$ 充分小，$M$ 充分大。以下两边分别写 $P_1=p,q$，(1) 中基点的概率符号不与 $P_1$ 混用。

先按[远外圈的方法](../extended/exterior.md#任意外部)，以 $\Gamma$ 作内读数。在[内端估计 (1)](rate.md)第一行用 $R_0/m$，因
$$
           (m/R_0)^\alpha\sqrt\pi=o(\pi),
$$
得到 $m_{R_0}(\mathbf1_\Gamma)\le C\pi$。取其中 $A$ 足够大，右端深度费用小于任意预定 $d$ 幂。原格半径统一乘上细格胞原宽，固定倍的取整及支撑余量不计。再按[扣真空传播 (2)](rate.md)至 $R$，得到
$$
       P_1(\Gamma\cap O)\le C\pi\left(d^{\rho-3y-3\kappa}
                                    + d^{(y-y_0)\delta_0}\right).
                                                                    \tag{3}
$$
这里 $O$ 只读 $B_{2R}$ 外。对 $q$ 将两次壁估计一并在原格作完再过固定形状的极限。

下面以任一 $V_i$ 作内读数，支撑半宽 $l=C L^4$。若 $|i|_\infty\le2m$，从 $\Gamma$ 投掉距 $i$ 不到 $2H$ 的所有末层胞，至多固定多个。投影事件的概率至多 $C\pi$，因给定上一层各字母后，末层条件独立且有共同正底，见[最后一步的投影](../rarity/guard.md#两种可丢弃的坏事件)。此时整份外读数离 $i$ 至少 $cH$，不用判断是否环绕该处。其余 $|i|_\infty>2m$ 的位置直接用 $\Gamma$，距离为 $c|i|_\infty$ 以上。得
$$
     P_1(V_i\mathbf1_\Gamma)
      \le C\left(d^{\rho-\kappa}\pi+
             d^{(\rho-\kappa)/2}(l/u_i)^\alpha\right)+d^{M},
          \qquad u_i=
             \begin{cases}
                H,& |i|_\infty\le2m,\\
                |i|_\infty,& |i|_\infty>2m .
             \end{cases}
$$

用的是[两端式 (1)](rate.md)第二行，$A$ 可按所需 $M$ 增大。由 $\alpha>3$，
$$
       \sum_{i\in I}(l/u_i)^\alpha
             \le C (1+\mathscr L)^C H^{3-\alpha}.
$$
整和除以 $\pi$ 至多
$$
     C d^{\rho-3y-\kappa}
      +d^{x(\alpha-3)-\rho/2-\kappa/2-o(1)}
      +d^{M-3y-\rho-o(1)} .                                       \tag{4}
$$
所以取 $\kappa$ 充分小、$M$ 足够大后，(3)–(4) 的各项都带严格正幂。再取 $\theta$ 小于这些幂及 $\kappa$，最后按 $\theta,\kappa$ 预设 $\gamma,\gamma_0$ 及所需的固定矩、共同段长。用[加权比较](weight.md)得 $E_\mu[|g_\Lambda|\mathbf1_\Gamma]=o(d^\theta\pi)$，与 (2) 矛盾。

这里没有从固定壳的逐原子收敛推出增长壳上的误差率。增长表的每项概率估计先在原格按共同常数证明，固定场只取有限形状的极限。非磁荷只用[低底扇区的有限高度排除](../extended/restriction.md)，从三开始的底能仍受 (1) 的约束。
