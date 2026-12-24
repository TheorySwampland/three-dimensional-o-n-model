# 三分量定向圈的宏观分拆

取三维最近邻 $N=3$ 的零场铁磁，三维偶周期立方体趋于无穷，体积 $V$，允许 $\beta_V\to\beta>0$。用[自旋量定向圈](spinor.md)，记 $m=m_*(\beta)$，$n_i$ 为点 $i$ 的入度，$n_i(\gamma)$ 为定向圈 $\gamma$ 对 $i$ 的访问数，$\ell_\gamma$ 为其箭数。置
$$
             p_\gamma=V^{-1}\sum_i n_i(\gamma)/(n_i+2).
$$
以下为研究推导，待复核。

## 结论

将两列按 $p_\gamma$ 降序排列，在逐坐标拓扑中有
$$
     \boxed{\qquad
        (p_\gamma,\ell_\gamma/V)_\gamma
                          \Longrightarrow (m D_i,12\beta m D_i)_{i\ge1},
        \qquad D\sim\mathrm{PD}(0,2).
      \qquad}                                                       \tag{1}
$$
不足补零。$D$ 为独立 $B_i\sim\mathrm{Beta}(1,2)$ 的 $B_i\prod_{k<i}(1-B_k)$ 降序排列。单看真实长度时也可直接按长度排序。这是自旋量每边两支反向箭的置换模型，宏观质量正比于**一次磁化**，参数为二。[原单元的普通三分量闭环](../../../ising-to-o-n/work/phase-diagram/partition.md)使用不同的点配对，宏观质量正比于近邻二阶球谐，参数为 $3/2$。

证明只对同一点上两支入箭交换后继。为确定大圈内部相距宏观长度的两段在同一点相遇的权，先在一条圈的两个远标记间翻转颜色。这一步利用了真实球面上横向复坐标的乘积。

## 由经验球谐读两条圈的相遇

对任意两簇互不相交的入箭 $A,B$，令 $n_i(A)$ 是 $A$ 在 $i$ 的箭数，$p_A$ 的定义同 $p_\gamma$。记
$$
       D(A,B)=V^{-1}\sum_i
                      \frac{n_i(A)n_i(B)}{(n_i+2)(n_i+3)} .
$$
该式也可按双线性型用于有符号的计数表。任一 $D(A,B)\le p_A$，且全箭表与自身的 $D$ 至多为一。

按[定向图的单点后验](spinor.md#两种颜色和一枚箭的记号)，圈色 $\varepsilon_\gamma$ 为独立公平符号。令 $t_i=\sum_\gamma \varepsilon_\gamma n_i(\gamma)$，则给定图和颜色后 $T_i$ 条件独立，且
$$
       \mathbb E(T_i\mid\cdot)=\frac{t_i}{n_i+2},\qquad
       \mathbb E(T_i^2\mid\cdot)
              =\frac1{n_i+3}+\frac{t_i^2}{(n_i+2)(n_i+3)} .
                                                                  \tag{2}
$$
记 $S=\sum_\gamma \varepsilon_\gamma p_\gamma$。由[全盒磁化方向及局部平均](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)，$S$ 趋于 $[-m,m]$ 上均匀律，$m=0$ 时取零。确实 $S$ 与 $\bar T=V^{-1}\sum_i T_i$ 在二阶范数中至多差 $V^{-1/2}$。特别地
$$
                  \mathbb E\sum_\gamma p_\gamma^2\longrightarrow m^2/3.
                                                                  \tag{3}
$$
若 $m=0$，已由[长度与时间 (4)](spinor.md#一条圈的长度与局部时间)得到 (1)。

下设 $m>0$。沿 $T$ 的定向纯态中，记 $a=\nu(T_0^2-Y_0^2)>0$，$Y$ 为横轴。令 $c=(1-a)/3$，$\lambda=a/m^2$。同一经验态结论给
$$
     Q=V^{-1}\sum_i T_i^2-c-\lambda\bar T^2
                                         \longrightarrow0\quad\text{于 }L^2.
                                                                  \tag{4}
$$
用 (2) 将左侧改为
$$
      Q_* = V^{-1}\sum_i\left(
             \frac1{n_i+3}+\frac{t_i^2}{(n_i+2)(n_i+3)}\right)
                                 -c-\lambda S^2 ,
$$
仍在 $L^2$ 趋零。把 $Q_*$ 在圈色上展开，$\varepsilon_\gamma\varepsilon_{\gamma'}$ 的系数为 $2[D(\gamma,\gamma')-\lambda p_\gamma p_{\gamma'}]$，$\gamma\ne\gamma'$。不同无序对正交，故
$$
           \mathbb E\sum_{\gamma\ne\gamma'}
              |D(\gamma,\gamma')-\lambda p_\gamma p_{\gamma'}|^2
                                                     \longrightarrow0 .
                                                                  \tag{5}
$$

## 一条圈内的两个弧

每支入箭 $e$ 指向点 $i$ 时给长度
$$
                         w_e=1/[V(n_i+2)] .
$$
圈沿箭方向成为周长 $p_\gamma$ 的有向圆。对其两支箭 $e,f$，令 $A(e,f)$ 为在 $e$ 后出发、直到并包括 $f$ 的弧，$B(e,f)$ 是其余弧。则
$$
 \boxed{\quad
   \mathbb E\sum_\gamma \sum_{e,f\in\gamma} w_e w_f
       |D(A(e,f),B(e,f))-\lambda p_{A(e,f)}p_{B(e,f)}|^2
                                                \longrightarrow0 .
       \quad}                                                       \tag{6}
$$
重合箭的项可直接置零。

令 $\zeta_i=Y_i+\mathrm i Z_i=2\bar v_{i,+}v_{i,-}$。在 (4) 的自旋律中，用
$$
                  V^{-2}\sum_{i\ne j}\zeta_i\bar\zeta_j Q^2
$$
作测试。期望绝对值至多 $\mu Q^2\to0$。说明里面每个 $i\ne j$ 的项都有正的带标记表示。给 $i,j$ 各加一份单点插入，在原有每点的双射上看成新的一对指标。额外的一个指标迫使颜色从正到负，另一个迫使从负到正。每个新插入若自成一圈则为零。删去新插入并接回原双射，恰在 $i,j$ 各标记一支入箭 $e,f$，两者必须在同一条原圈上。反向在标记后插入对应的颜色变化即可。原圈从两个可能颜色变成唯一的两弧反色，其余圈仍独立公平。两枚复坐标各给因子二，原圈颜色数需除以二，点分母各多一个 $n_i+2$ 或 $n_j+2$。因此计入 $V^{-2}$ 后，相对原图的权恰为 $2w_e w_f$。将 $Q^2$ 换成任意可测的非负 $T$ 测试，这一表示也成立。具体地，先固定每点模方再积相位，只在入出同色数平衡时有贡献。把相同颜色的指标按全部相容双射求和，给定带标记的图后模方仍逐点取 Beta 后验。除去 $i,j$，其参数正是翻色后各点的颜色数加一。

在两个标记点不必追踪后验均值，删除两处在 $Q$ 中的贡献只改 $O(1/V)$。其它点按翻色后的 (2) 估计，故将 $Q$ 换成相应的 $Q_*^{e,f}$ 后仍有
$$
            \mathbb E\sum_\gamma\sum_{e,f\in\gamma}
                    w_e w_f\, \mathbb E_{\rm col}|Q_*^{e,f}|^2\to0 .
$$
这里 $\mathbb E_{\rm col}$ 对其余未标记圈色平均。同一点到达的两箭原来不在和内，但其权总和至多 $\sum_i (n_i/[V(n_i+2)])^2\le1/V$，可以补回。未翻色的 $Q_*$ 也满足同一带权界，因为权和至多一。对给定标记，将 $Q_*^{e,f}$ 对未标记圈色平均，再减去 $Q_*$ 对所有圈色的平均，恰得
$$
               -4[D(A(e,f),B(e,f))-\lambda p_A p_B].
$$
这里两弧的自项不变，互项由正变负，其余混合项一律消失。Jensen 给出 (6)。

## 去掉靠近对角线的相遇

将每条正长度圈缩放为单位圆，任取一枚箭之后为原点，记 $s_e$ 为在 $e$ 之后的位置。对这条圈在单位圆平方上放对称测度
$$
        \omega_\gamma=\frac1V\sum_i\frac1{(n_i+2)(n_i+3)}
            \sum_{e,f\in\gamma\ \text{到达 }i}\delta_{(s_e,s_f)} .
$$
此处可包括 $e=f$。其两个边缘均逐原子受 $\sum_{e\in\gamma}w_e\delta_{s_e}$ 控制。若圈长 $p_\gamma\to x>0$，右侧按周长作 Riemann 和收敛到 $x\,ds$，因为最大步长不超过 $1/(2Vp_\gamma)$。

对任一子列，按降序取 $p_i$ 和各圈 $\omega_i$ 的联合分布收敛子列。$\sum_i p_i\le1$、各测度质量至多一，故可取；对不存在的圈用零。可在同一概率空间实现逐坐标几乎处处收敛，并使 (5)、(6) 的非负误差和几乎处处趋零，必要时再取子列。记极限圈长仍为 $p_i$。在 $p_i>0$ 时，极限 $\omega_i$ 的边缘无原子。由 (6)，对单位圆上任一弧 $I$ 均有
$$
               \omega_i(I\times I^c)=\lambda p_i^2 |I|(1-|I|).
                                                                  \tag{7}
$$
确实按两枚切点的 $w_e w_f$ 权，对应的是两点均匀弧长取样。每个有限图把连续取样点向前舍入至所在箭之后，误差趋零。若两连续切点不同，移动切点所得矩形的边界在极限测度下无质量，故由弱收敛得到该弧切口的极限。由 (6) 和有界收敛，等式先对几乎处处切点成立，边缘无原子又给全部切点。

(7) 决定了对角线外的测度，
$$
           \omega_i\big|_{s\ne t}=\lambda p_i^2\,ds\,dt\big|_{s\ne t}.
                                                                  \tag{8}
$$
对相邻两弧 $I,J$，用两弧的切口和减去并弧的切口，恰为 $2\omega_i(I\times J)$。对中间有间隔的两弧再作一次减法。用分离矩形生成对角线外的 Borel 集即可。这里未把同点的短返回当成均匀相遇，对角线质量不需确定。

## 一次换接的详细平衡

给定入箭数，在同一点 $i$ 选两支不同的有序入箭 $e,f$，赋权 $[V(n_i+2)(n_i+3)]^{-1}$，交换它们的后继出箭。这一操作是对合，不改入箭数和两支标号。若原来在不同圈，则两圈合成一圈。反之，同圈分成正好两弧，其长度分别为两切点间的有向距离及补长。因图权中每条圈给二，故两圈一侧的权是合圈后的一圈一侧的两倍。

对任意有界连续 $F(x,y,\mathbf z)$，要求在 $\min(x,y)$ 充分小时为零，$\mathbf z$ 是其余圈长的降序表，采用逐坐标拓扑。对有限图在两种状态间应用上面的对合，两圈一侧的求和权为 $D(\gamma,\gamma')$，一圈一侧为 $2\omega_\gamma$。只需考虑有限个大圈。将 (5) 和 (8) 代入，左右消去 $\lambda>0$，得到极限分拆的恒等式
$$
   \boxed{\begin{aligned}
   &\mathbb E\sum_{i\ne j}p_i p_j
                   F(p_i,p_j,\mathbf p_{\widehat{i,j}})\\
      &\qquad=2\mathbb E\sum_i p_i
                      \int_0^{p_i} F(u,p_i-u,\mathbf p_{\widehat i})\,du .
   \end{aligned}}                                                   \tag{9}
$$
确实 (8) 下两点的有向距离在 $(0,p_i)$ 均匀，靠近对角线时测试为零。同长圈的次序不影响其余表，删指定坐标后其余表逐坐标收敛。有限图的两种权和均有统一常数上界。故上述极限在期望中也成立。此后按测度唯一性，(9) 可取任意非负可测测试，定义域为 $x,y>0$。

## 识别总质量与分拆

记极限总质量 $r=\sum_i p_i\le1$。式 (9) 的两端保留的 $x+y+\sum z_i$ 都是 $r$，故可按 $r$ 条件化。以下对几乎每个 $r>0$ 讨论。令
$$
    \mu_j=\mathbb E\left[
           \sum_{i_1,\ldots,i_j\ \text{互异}}
             p_{i_1}\cdots p_{i_j}
                      \delta_{(p_{i_1},\ldots,p_{i_j})}\ \middle|\ r\right]
$$
为正坐标上的测度。由 (9) 对剩余表再按大小选 $j-1$ 个互异坐标，即得
$$
      \int f\,d\mu_{j+1}
          =2\int \mu_j(dx,d\mathbf z)
                  \int_0^x f(u,x-u,\mathbf z)\,du .                 \tag{10}
$$
对 $j=1$，在左端积掉第二坐标得到 $(r-u)\mu_1(du)$，故
$$
             (r-u)\mu_1(du)=2\mu_1((u,r])\,du \qquad(0<u<r).
$$
尾函数在 $(0,r)$ 局部绝对连续，解为 $\mu_1((u,r])=(r-u)^2/r$，初值用 $\mu_1((0,r])=r$。这也排除了 $r$ 上的原子。由 (10) 归纳，
$$
            \mu_j(d\mathbf x)=\frac{2^j}r
                    (r-\textstyle\sum x_i)_+\,d\mathbf x .
$$
依次按剩余质量比例无放回抽取，前 $j$ 个读数的联合密度是此式除以 $r(r-x_1)\cdots(r-x_1-\cdots-x_{j-1})$。把每个 $x_i$ 换成其占此前余量的比例，得到独立密度 $2(1-u)$。各步总质量为一，余量均值按 $(2/3)^j$ 下降，故得到 $r\,\mathrm{PD}(0,2)$。

最后要排除随机的 $r$。有限图的 $S$ 在给定长度后是独立符号和。因 $\sum_{i>k} p_i^2\le1/(k+1)$，可把这个表示传给任意逐坐标极限。条件于极限长度，符号和分布支撑的上端恰为 $r$，令前有限项同时为正即可逼近。因此由 $S$ 的均匀律有 $r\le m$ 几乎处处。又由 $\mu_1$ 的公式，
$$
               \mathbb E\sum_i p_i^2 =\mathbb E r^2/3 .
$$
由 (3) 和同一平方尾得到 $\mathbb E r^2=m^2$，所以 $r=m$ 几乎处处。各子列极限相同。最后用[长度与时间 (4)](spinor.md#一条圈的长度与局部时间)，最大坐标误差趋于零，得 (1)。
