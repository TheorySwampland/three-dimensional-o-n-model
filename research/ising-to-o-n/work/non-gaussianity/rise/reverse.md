# 活动点的平方权下，远处的响应变化是小量

**研究推导，待复核。** 用[终点单臂](terminal.md)的三维零场最近邻单位球面，$N=3,4$，偶周期磁化率端点原温度极限。这里走的是整个 $w\to f$ 普通桥。设 $p=9/8$，故 $\lambda=15/8$，$a_D=D^{-\lambda+o(1)}$，用[三四分量等幂](../fock/row.md)。不要求 W。非负体窗 $w,f$ 如上页，取 $G(w,f)\asymp1$ 的列。桥按自身质量归一。先在原温度送体积。正积分可在无限图的有限步列上读取，见[两次访问及留盒](../harmonic/late.md#两枚指定的有序访问)。具体地，给定两个真端，触到越来越远的盒面的质量由[六面比较](../twoplane/cut.md#跨盒桥)趋零，固定盒内访问总数由[单点次数](../harmonic/infinite.md#非爆炸与局部访问)的有限桥证明控制。只改有限个位置的初始平方半径时，相对于原桥未归一密度有固定上界，故同样成立。有限图中只依赖固定步数、固定位置的当前磁矩可由有限处改权传到极限，非负上界则可先对每个固定位置组使用。所有时段需留盒的地方都另行指出。

## 平方权与相对变化

用原始时间 $t$、位置 $i=I_t$、终时 $T$，记
$$
    q_t=\mathbf1-T_{[0,t)},\qquad p_*=q_T,\qquad
    d\ell_t=\frac{dt}{q_t(i)},\qquad
    h_t=\frac{G_{q_t}(i,f)}{q_t(i)},\qquad
    A=\mathbb E\int_0^T h_t^2\,d\ell_t .
$$
对 $s\ge t$ 取
$$
             P_{t,s}=\frac{G_{q_s}(I_t,f)}{q_t(I_t)} .
$$
分母停在 $t$，所以 $P_{t,t}=h_t$。则 $A$ 有限，至多为 $R$ 的固定幂，且
$$
 \boxed{\begin{aligned}
      \mathbb E\int_0^T P_{t,T}^2\,d\ell_t
                          &\lesssim_* R^{-1/8},\\
      \mathbb E\int_0^T h_t\,d\ell_t
          \int_{\substack{t<s<T\\ |I_s-I_t|_\infty\ge R^\eta}}
                                  |d_s P_{t,s}|
                          &\lesssim_{\eta,M} R^{-\xi}A+R^{-M}.
       \end{aligned}}                                              \tag{1}
$$
$\lesssim_*$ 允许任给小幂，$\eta>0$ 和 $M>0$ 任给，$\xi>0$ 可依赖两者。次行还允许将内层换成
$$
           \int_{\substack{t<s<T\\ |I_s-I_t|_\infty\ge R^\eta}}
                       \frac{B_{I_s}^{q_s}(I_t,f)}
                            {q_t(I_t)\,q_s(I_s)^2}\,ds ,
   \qquad B_j^q(i,f)=\tfrac12\langle z_j^2\bar z_i\bar z_f\rangle_q .
                                                                    \tag{2}
$$
这让较早时刻的权重 $h_t$ 留在原位，不用全程最大值。

## 起端和末端的二次可积性

先估 $A$。由[一星比较](../harmonic/ceiling.md#真实到达及停留)，$h_t\le C\|f\|_1$。在每个 $i$ 的总对数时间 $W_i=-\log p_*(i)$，它的固定阶矩都至多为访问概率的固定倍数，
见[一条路的单点时间](../traceaxis/slope.md#同一点的时间分布)。因此
$$
   \mathbb E W_i^k\lesssim_k\Pr(i\in V)\lesssim G(w,i)G(i,f),
     \qquad V=\{I_t:t<T\},\qquad k\ge1 .
$$
末式由单点时间均值及同号抽对。若 $|i|_\infty\asymp D\gg R$，右侧至多 $C_\epsilon R^{\lambda+\epsilon}D^{-2\lambda+\epsilon}$。$2\lambda>3$，故 $A$ 有多项式界。

对末端用[首步的零场界](terminal.md#事件概率还能带到哪一档)，有
$$
           P_{t,T}\le C\left(f_i+\sum_{u\sim i} G_{p_*}(u,f)\right).
$$
对 $i\in V$ 在 $O(R)$ 盒内，由[末表平方和 (1)](../harmonic/chainrow.md#起表活动表和末表)取二次幂，得期望和 $\lesssim_* R^{-1/8}$。确实给定完整桥后，末表的平面长度正是 $p_*$ 图的无源分布，故物理二点可在角图的平方之前用 Jensen。该证明的窗上界只须 $a_R=R^{-\lambda+o(1)}$，这里也可直接用下述逐边估计。

为计入外侧，记 $b_i=f_i+\sum_{u\sim i}G_{p_*}(u,f)$。在 $|i|_\infty\asymp D\gtrsim R$ 取 $u_D=R^{\lambda/2}D^{-\lambda}$，内盒统一取 $D=R$。则
$$
         \mathbb E\,\mathbf1_{\{i\in V\}} b_i^{m^2}
                                \lesssim_\epsilon D^\epsilon u_D^{2+m},
                                \qquad m=1,2.
$$
在 $i$ 删首个可用入步或出步，保留两段，再在末表添 $m$ 枚从 $u$ 到 $f$ 的腿。$m=2$ 先用平面振幅 Jensen 和[四次对二荷](../slow/angle.md#有限图)，多出的末表同窗二点只付 $D^\epsilon$ 及任意负幂加性误差。此点用[同一末表](../harmonic/chainrow.md#起表活动表和末表)证明中的初角窗高矩。也可直接对末图用同轴高矩，接回旧桥后以全同轴磁矩上控。删步后在物理表按[指定搭档](../returnpath/offset.md#按指定配对移动一步)移至 $i$，得到两根原腿和 $m$ 根新腿，全从 $i$ 去窗。每条付 $C_\epsilon D^\epsilon u_D$。$f_i$ 只在内盒出现，直接用 $f_i\lesssim_*u_R$ 及访问概率即可。一次与四次插值得二次费用 $D^\epsilon u_D^{10/3}$。每点再乘 $W_i$ 可先截在 $C\log D$，其余由单点对数时间的指数尾付任意负幂。故内盒及二进外档总和至多
$$
      C_\epsilon\sum_{D\ge R}D^{3+\epsilon}u_D^{10/3}
                              \lesssim_\epsilon R^{-1/8+\epsilon}
$$
（$\epsilon$ 充分小），得 (1) 首行。

## 对数时间上的远处核

写 $K_*(i,j)=G_{p_*}(i,j)$。给定大常数 $B$ 和 $M'>0$，在 $Q'=Q_{R^B}$ 内，除去概率 $O(R^{-M'})$，矩阵
$$
   \big(\sqrt{W_iW_j}\,\mathbf1_{\{|i-j|_\infty\ge R^\eta\}}
     K_*(i,j)/p_*(i)\big)_{i,j\in V\cap Q'}
$$
的算子范数至多为 $R^{-\xi}$。这里 $N=3$ 也可用。事实上 $W_i\le C\log R$ 可同时要求。上式的单端逆量可换成 $i$ 邻点的末图腿求和。再用以下更一般的一步。

给定走完的实际桥，在余图 $p_*$ 给出两根坐标的平面长度，读其条件角二点 $g_*$。对任一固定有界错位的迹点对，$g_*$ 有[正交块 (1)](../duplicate/orthogonal.md#迹上的平方和)的远距平方和界。该处原图的正交块实验要求第二个角平面。这里直接在末表开第一张角图。具体地，在该页 (3) 对 $g_*^2$ 同样用一荷的 $2/3$ 次和二荷的 $1/3$ 次插值。在每一份输出用[末表矩形 (2)](../returnpath/rectangle.md#分离位置)的四行合并。无论一荷还是二荷，输出整张角表接回真实配对以后，新腿都跟原有桥共表。删去计费位置的一步，移回有界错位，保留该处原来的两腿不自配，新增同号腿亦不得与原桥换接。故得到同一 (3)，取 $9/5<\lambda'<15/8$，该处每个计费位置的指数为 $5\lambda'/3>3$。如果某边长有界而不计费，该侧不删步，只移动新增腿或保留其有界错位。其余分格取样及各二进距离上的有界重叠分块完全相同，不涉及新平面的维数。最后对末表长度取条件均值，先将角图的例外概率任意提高以支付 $Q'$ 中位置数。由非负性，上界也适用于时间核
$$
     \mathbf1_{\{t<s,\ |I_t-I_s|_\infty\ge R^\eta\}}

       \,\frac{K_*(I_t,I_s)}{q_t(I_t)}
           \quad\text{在}\quad L^2(\mathbf1_{\{I_t\in Q'\}}d\ell_t).
                                                                    \tag{3}
$$
因为去掉时间次序并把分母压到末值时，按真点分组恰是上面的矩阵。

## 只在较晚的时间开条件期望

在 (2) 中固定较晚时刻 $s$，$i=I_t,j=I_s$。按[接回](../stair/energy.md#应用到径向变化)，
$$
           B_j^{q_s}(i,f)=q_s(j) h_s\,
                        \mathbb E[K_*(i,j)\mid\mathcal F_s].
$$
全部早时刻的 $h_t,q_t(i)$、位置及对数时间均已可读。故 (1) 以 (2) 代入后的左侧等于
$$
        \mathbb E\iint_{t<s,\ |i-j|_\infty\ge R^\eta}
             h_t h_s\,\frac{K_*(i,j)}{q_t(i)}\,d\ell_t\,d\ell_s .
                                                                    \tag{4}
$$
体积极限中的接回可在每张有限历史后直接用普通桥的有限路表示。没有用当前图二点去控制某个未来选中的位置。对 $i,j\in Q'$，(3) 即给所需的 $R^{-\xi} A$。例外上 $K_*(i,j)/q_t(i)$ 一致有界，$h_t,h_s$ 及所有位置的 $W_i$ 的固定阶矩至多多项式，可预增 $M'$。

最后，任意异点对在 (4) 的贡献至多
$$
         C\|f\|_1^2\,
          G(w,i)\, \pi[z_i^2\bar z_j^2]\, G(j,f).                  \tag{5}
$$
先用 $h_t,h_s\lesssim\|f\|_1$，再把两处分母在实际时间下换为 $p_*(i)^{-2}p_*(j)^{-1}$。添末图的一条 $i\to j$ 后，如[两处标记 (1)](../stair/energy.md#两次时间标记与一条额外的桥)固定全部配对，$p_*$ 在各根所含的份额至少有空槽及新增桥的一次接合。参数至少 $N/2+1>2$，两处逆矩只付两星度数的固定次幂，按该页 (4) 的放大两星法吸收。无分母的比较就是该页 (1)，得 (5)。

$\pi[z_i^2\bar z_j^2]\lesssim G(i,j)^2$，对位移可和。$G(w,\cdot),G(f,\cdot)$ 的二范数有多项式上界，限制到 $Q'$ 外则有 $C_\epsilon R^{\lambda/2+\epsilon}(R^B)^{3/2-\lambda+\epsilon}$ 上界。故只要有一端在外，用行和及 Cauchy 后可取 $B$ 足够大，使总贡献小于 $R^{-M}$。于是 (2) 版本成立。再由[两点半径导数](../traceaxis/slope.md#普通两点和一枚标记)得 (1)。
