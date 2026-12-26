# 读过全部旧桥后选取贯穿线

**研究推导，待复核。** 采用[临界质量指数](dust.md)的全部假设，特别是 W、可积二荷纪录和 $G(r)=r^{-a+o(1)}$ 于短距，$1\le a<3/2$。三维最近邻零场单位球面，固定有限 $N\ge3$，先在偶周期磁化率阈值取该温度的周期极限。以下 $\limsup_R$ 先送体积再送格距。在固定有限批体窗的[同图指定配对](../arrival/linear.md#结论)下读取全部旧桥的步列与实际时间，允许任意附加独立随机数。然后在扣去这些时间的余图重新抽零场自旋，及一根实轴的全图 FK 簇。各端均为非负非零光滑紧支固定体窗，配对律按总质量归一。

## 结论

在固定紧盒 $K$ 中，读过旧桥后任意选一条最近邻贯穿线 $\Gamma_R$，要求除以 $R$ 后直径至少 $d>0$。允许自交，特别可以选取某一条旧桥上的一段。选线时不看余图自旋和开边。记余图实色为 $X_i$，含 $\sqrt2$ 和余图实际半径。固定非负光滑紧支 $f$，在 $K$ 的一个邻域等于一。对簇 $C$ 记
$$
 \mu_C=\frac1{R^3\sqrt{g_R}}\sum_{i\in C}|X_i|f(i/R)\delta_{i/R},
                     \qquad F_C=\mu_C(1).
$$
以 $A_R$ 表 $\Gamma_R$ 经定标的点集。则
$$
   \boxed{\quad
     \lim_{\delta\downarrow0}\limsup_{\epsilon\downarrow0}\limsup_R
     \Pr\left\{
          \nexists\, C:\ F_C\ge\delta,\quad
             \operatorname{dist}(A_R,C/R)\le\epsilon
          \right\}=0 .
          \quad}                                                     \tag{1}
$$
更准确地，将 $\mu_C$ 按总质量递减编号，平局不用簇符号。取任一共同分布极限 $A,(\mu_j)_j$，对点集用 Hausdorff 距离，对测度用逐编号弱拓扑。几乎必然
$$
       \boxed{\qquad
           \exists j,\quad
            \dim_{\rm H}(A\cap\operatorname{supp}\mu_j)
                                       \ \ge\ 1-a/2 .
                  \qquad}                                           \tag{2}
$$
若要求的段只在一个旧桥事件上存在，可在补集选任意一条满足条件的线，再把结论限制到该事件。对于恒正概率下界的筛选，也可先筛选再取概率律。与[预先选线](wire.md)不同，(1) 不假设选线和所用簇表相互独立，但保留先固定正宽度再送格距的次序，尚无格距上的真交。

## 给定旧桥的磁矩

给定旧桥，用 $\langle\cdot\rangle_q$ 表余图期望，$q$ 是余表；$\mathbb E$ 计所有随机性。给定半径后实色符号仍依各簇独立等概。对定标空间中的实光滑紧支密度 $w$，写
$$
        X(w)=\frac1{R^3\sqrt{g_R}}\sum_i w(i/R)X_i,\qquad
             V_q(w,h)=\langle X(w) X(h)\rangle_q .
$$
若固定多个 $w$ 处于同一支撑紧集上、在一致范数下预紧的测试族内，给定旧桥的联合磁矩以 $G$ 为核满足 Wick 公式，误差在任一固定次平均下趋零。测试可由旧桥任选。

事实上以固定非负光滑大窗覆盖所有端点和测试，按[亲和度 (3)](../arrival/linear.md#结论)，余图的大窗四阶亏损及所有固定子窗的二点误差在平均下趋零，还有任意固定幂权的界。子窗可各自另取一枚含大窗的非负和窗，先作非负线性组合，再极化。由同轴实场的零点乘积，固定阶的高于二次的偶累积量由四阶亏损和方差幂上控，故得所述结论。取有限网后，余下误差由大窗的各阶矩及二点逐项非负上控；对高阶也可直接用开链展开的逐项非负性。于是可取上确界。该论证只要求先固定测试族，例如下文的平滑宽度。

## 一条线的簇质量幂和

沿一根坐标轴取一段层，每层选线所经过的至多一个点。设其定标坐标为 $y_i$，下标仅作编号，所选轴为 $e$。固定光滑概率密度 $\phi\ge0$，支在单位球内，$\phi_\epsilon(x)=\epsilon^{-3}\phi(x/\epsilon)$。对轴上任意长 $h\le1$ 的区间 $I$ 置
$$
 w_I(x)=\frac1R\sum_{e\cdot y_i\in I}\phi_\epsilon(x-y_i),
          \qquad L_C(I)=\mu_C(w_I).
$$
取 $\epsilon$ 小，使 $f$ 在这些支撑上为一。所有选择均可依赖旧桥。对 $a<b<3/2$ 及任意偶整数 $p\ge4$，有
$$
       \boxed{\qquad
           \limsup_R\mathbb E\sum_C L_C(I)^p
                         \lesssim_{b,p} h^{p(1-b/2)}
                 \qquad (0<\epsilon\le h\le1).
            \qquad}                                                  \tag{3}
$$
常数与 $\epsilon,h$ 无关。证明的递归仅在固定 $\epsilon,h$ 下取有限次，故允许假定每一步中支撑、位置、所选层和点均按上段取一致估计。

具体地取充分大的固定整数 $M$。若 $h\le4M\epsilon$，先用给定表的独立符号，
$$
      \mathbb E\sum_C L_C(I)^p
                             \le\mathbb E X(w_I)^p .
$$
右侧上极限至多 $C_p(h^2\epsilon^{-b})^{p/2}$，因为 $G(t)\lesssim_b t^{-b}$，平滑概率窗之间的二点至多 $C\epsilon^{-b}$，总权上极限至多 $h$。这给递归底端。

若 $h>4M\epsilon$，将 $I$ 等分成 $M$ 段。按[线质量的分段](../../xy-cft/channel/line.md#分开的标签与一小段内的聚集)，若某段质量占某簇全段质量的 $1/(6p)$ 以上，就用 $(6p)^p$ 乘该段质量的 $p$ 次方支付。否则每选一段就删去该段及相邻两段，如此连续选择 $p$ 次，每次总能留下至少一半质量。故全段质量的 $p$ 次至多 $2^p$ 乘所有互不相邻的有序 $p$ 段质量之积的和。各积先对簇求和，以上述独立符号非负展开，用 $p$ 段磁读数的混合矩上控。相隔的两段在平滑后距离仍至少为 $h/(2M)$，故每份磁矩的上极限至多 $C_{p,M} h^{p(1-b/2)}$。于是若左端的上确界上极限记为 $B_p(h)$，则
$$
          B_p(h)\le C_{p,M} h^{p(1-b/2)}
                            +(6p)^p M B_p(h/M).
$$
由 $p(1-b/2)>1$，可取 $M$ 使递归因子 $(6p)^p M^{1-p(1-b/2)}<1$。这就证明 (3)。

## 与体簇的配对

在 $p=4$ 时，(3) 的共轭指数恰好足够。确实由 $a<3/2$ 有
$$
                   6/(6-a)<4/3 .
$$
于是可在[余图小簇 (1)](dust.md#同图旧桥)中取 $\gamma>2/3$。对固定 $\epsilon>0$ 先将 $F_C$ 限在 $\lambda<F_C\le\delta$，对 $F_C^{4/3}$ 按二进分档求和，得
$$
      \limsup_R\mathbb E\sum_{\lambda<F_C\le\delta}F_C^{4/3}
                                     \lesssim\delta^{\gamma-2/3}.
$$
$F_C\le\lambda$ 部分在 $\sum F_C L_C(I)$ 中的贡献以 Cauchy 上控，期望上极限至多 $C_\epsilon\lambda^{\gamma/2}$，因 $\mathbb E\sum L_C(I)^2=\mathbb E X(w_I)^2$ 于固定宽度有界。在第一部分按 $4/3,4$ 用 Hölder 后令 $\lambda$ 趋零，对任意固定 $h$ 得
$$
         \limsup_{\epsilon\downarrow0}\limsup_R
                \mathbb E\sum_{F_C\le\delta}F_C L_C(I)
                 \ \lesssim\ \delta^{(3\gamma-2)/4}.                  \tag{4}
$$
因此即使整根线的磁方差发散，仍可按与线配对的体质量截断。没有把 $\limsup_R$ 移入无限个质量分档。

## 多段测试

用[多段选线](wire.md#多段同时测试)的方法。在一根坐标上位移至少为 $d/\sqrt3$ 的两点之间选 $n$ 个首达层，中心彼此按编号差相隔至少 $c_d |i-j|/n$。每个中心处沿原线走到最大模距离首次达到 $s$，在走出的某根轴上逐层取一点，得到长度 $s$ 的一段线。取这段线对应的 $w_I$ 除以 $s\sqrt{G(s)}$，记为 $w_j$。在中心的一根坐标外移 $4s$ 处取边长 $s$ 的小盒，在其中放一枚固定母窗的缩放平移，非负，总积分为 $1/\sqrt{G(s)}$，记为 $v_j$。这里 $n$ 先固定，$s\ll d/n$，可取到任意小，$f$ 在全部小盒上也为一。选 $s$ 使
$$
            G(2^{-l}s)\le 2^{(l+4)b}G(16s)\quad(l\ge0)
$$
如[线和体窗 (4)](wire.md#线和体窗的混合二次矩)，这只需 $a<b$。以下令 $\epsilon\ll s$，在给定 $\epsilon$ 后送格距。置
$$
         Z_j=\sum_C\mu_C(w_j)\mu_C(v_j),\qquad
         m_j=V_q(w_j,v_j).
$$
给定旧桥，$m_j$ 是 $Z_j$ 的期望。由前面磁矩结论和两测试的分离距离在 $[s,16s]$ 中，$\Pr\{\min_j m_j<c_0\}\to0$，其中 $c_0>0$ 不依赖 $n,s,\epsilon$。

单份 $Z_j$ 仍有二次矩的一致上界。对线重复 (3) 的 $p=4$ 证明，这次把小盒放大到单位尺度，核用 $G(sx)/G(s)$，宽度用 $\epsilon/s$。所选 $s$ 使该核在固定紧区由 $C |x|^{-b}$ 上控，故
$$
            \limsup_R\mathbb E\sum_C\mu_C(w_j)^4\le C
$$
一致。体窗第四幂和由磁四阶矩得到相同上界。给定旧桥，对线窗和体窗应用[方差恒等式 (5)](wire.md#线和体窗的混合二次矩)，其中混合四阶累积量在固定 $s,\epsilon$ 时依一次均值趋零，$m_j$ 的二阶矩上极限有一致上界。方差项只需余图实轴四阶亏损逐图非负和上述两个第四幂和。故 $\limsup_R\mathbb E Z_j^2\le C$。

两份之间给定旧桥用符号展开，
$$
      \mathbb E[ Z_i Z_j\mid\text{旧桥}]
       \le\langle X(w_i) X(v_i) X(w_j) X(v_j)\rangle_q .
$$
扣去 $m_i m_j$ 后，W 给出的其余两项各至多 $C_d(n s/|i-j|)^2$ 加一次均值趋零的误差，用 $rG(r)$ 不增。于是
$$
     \limsup_R\mathbb E\left(\frac1n
                        \sum_{j=1}^n(Z_j-m_j)\right)^2
                                      \lesssim_d n^{-1}.              \tag{5}
$$
这里按给定旧桥的条件均值中心化，不要求随机位置所给的 $m_j$ 彼此接近。

由 (5)，先取 $n$ 大，再取 $s$ 小，平均 $n^{-1}\sum Z_j$ 以任意高概率大于 $c_0/2$。此后 $n,s$ 皆固定，$v_j\lesssim_s 1$，按 (4) 和 Markov 可在此平均中删去全部 $F_C\le\delta$ 的项。再按 $F_C$ 排序，因 $\sum F_C^2$ 有一致期望界，可只留前 $J$ 个编号，并要求各 $F_C\le M_0$，其中 $J,M_0$ 随目标误差固定。故对任意 $\eta>0$，可选择上述 $n,s,\delta,J$ 和 $\delta'>0$，使
$$
 \liminf_{\epsilon\downarrow0}\liminf_R
 \Pr\{\exists j\le n,\ l\le J:\ F_l\ge\delta,\
                         \mu_l(w_j)\ge\delta'\}\ge1-\eta .             \tag{6}
$$
这给出 (1)。

## 从宽度趋零到支撑相交

取上述 $n,s$，并把各段所选点的正测度
$$
               \lambda_{j,R}=\frac1{s R\sqrt{G(s)}}
                        \sum_{y_i\text{ 属第 }j\text{ 段}}\delta_{y_i}
$$
以及所选轴也留在联合极限中。这些选择不用 $\epsilon$。维持任意先给定的 $A,(\mu_l)_l$ 极限律，必要时再取子列。由紧性得极限 $\lambda_j$ 支在 $A$ 上。对固定 $\epsilon$，定义
$$
       \nu^\epsilon_{jl}(dy)
               =\lambda_j(dy)\int\phi_\epsilon(x-y)\mu_l(dx).
$$
其总量是 $\mu_l(w_j)$ 的极限版本。由 (6) 及闭集上极限，沿 $\epsilon\downarrow0$ 仍以至少 $1-\eta$ 的概率下极限有某对 $j,l$ 使总量至少为 $\delta'$。由 (3) 全长版本及有限个段，这些正测度连同原有变量有联合分布极限，记测度为 $\nu_{jl}$。再用闭集上极限，仍有同一概率下界。

几乎必然 $\nu_{jl}$ 支在 $A\cap\operatorname{supp}\mu_l$。对 $A$ 由闭性直接得到。对第二个支撑，取确定性开球 $B$ 及紧支于 $B$ 内的连续非负 $v$。当 $\mu_l(B)=0$ 时，所有足够小 $\epsilon$ 均有 $\nu^\epsilon_{jl}(v)=0$。在联合极限里可保留这个指示函数与 $\min(1,\nu^\epsilon_{jl}(v))$ 的乘积均值，因为 $\mu_l$ 的边缘分布与 $\epsilon$ 无关，指示函数能在这固定的分布下以有界连续函数作一次逼近。可数覆盖即得。

最后对每个偶数 $p\ge4$，由 (3)，所有长 $h\le1$ 的开区间 $I$ 在所选轴 $e$ 上满足
$$
          \mathbb E \nu_{jl}\{y:e\cdot y\in I\}^p
                        \le C_{p,b,s} h^{p(1-b/2)} .
$$
确实先对格点上相应选点测度用 (3)，再两次用开集下极限。以二进网格和稍大开区间覆盖，Markov 及 Borel–Cantelli 给出，对任一 $c<1-b/2-1/p$，几乎必然所有小球上的质量都有随机常数乘半径 $c$ 次的上界。依次取 $p\to\infty$ 和 $b\downarrow a$。只要某对 $j,l$ 的总量为正，由质量分布原理相交集维数至少为 $1-a/2$。这在原 $A,(\mu_l)_l$ 边缘律下有至少 $1-\eta$ 的概率。令 $\eta\downarrow0$ 即为 (2)。

这里的相交是同一余图中极限簇磁质量的拓扑支撑与整条线的相交。它尚未给出这些点上旧桥的实际停留时间，也没有将靠近的余图簇必然接回旧桥所属簇。
