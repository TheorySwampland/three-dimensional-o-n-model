# 沿无条件游走抽取停止点，控制远处记录后的磁化下尾

三维最近邻单位球面，$N\ge3$，逆温度在正紧区间，场 $0<h\le1$ 沿 $T$。在偶周期盒先固定 $h$，令 $M=\mu T_i$ 为周期均值，$K^0_{ij}=\mu(Y_iY_j)$，$Y$ 是一根横轴。下文的 $o_V(1)$ 表示保持其它参数固定时随体积消失，允许对记录方案取上确界。以下为研究推导，待复核。

## 允许的记录

令 $\mathcal R$ 为附加记录。要求给定记录后，原自旋条件律是某张有限、各向同性球面铁磁图在原顶点上的边缘，场非负且同沿 $T$，图可依赖记录。要求 $i+Q_{R+2}$ 中各点在条件图上仍有原来的场及全部相邻作用，且无额外相邻作用。删去记录后原自旋严格恢复原周期律。图外可以有新自旋。比如在远处一组匹配上记录[高斯向量的长度](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)。写
$$
    m_j=\mu(T_j\mid\mathcal R),\qquad K_{jk}=\mu(Y_jY_k\mid\mathcal R).
$$
取 $u\ge\log(2/M)$，$A$ 为充分大的固定常数。则
$$
 \boxed{\qquad R=\lceil A M^{-2}u^2\rceil
       \quad\Longrightarrow\quad
       \Pr(m_i<c M^9 u^{-9})\le e^{-u}+o_V(1).\qquad}             \tag{1}
$$
可先以体磁化替换 $M$ 选定 $R$，只须放大 $A$、缩小 $c$。结论在较小的磁化阈值上提供任意高幂的尾界，区别于[稀疏探针](../center/probe.md)中对 $M/2$ 处的一阶强度估计。它允许在整个远处作记录，不适用于直接固定任意方向的远处自旋。

## 原图的三条估计

记 $B=i+Q_R$。以下式子的半径只取到 $5R+20$。由[非零频位移界](../anisotropy/posterior.md#非零频协方差)，对固定有限表 $a$ 有
$$
    \log\mathbb E e^{\sum_j a_j(m_j-M)}
       \le C\sum_{j,l}\frac{|a_j a_l|}{1+|j-l|}+o_V(1).
$$
确实先对真实自旋使用减去整图均值后的表，再用条件 Jensen。整图均值的方差至多 $M/(h V)$，保持表固定时可直接用有界性去掉。非零频的格林二次型收敛到三维格林核的二次型，核至多 $C/(1+|j-l|)$，例如见[纯态高斯支配的应用](../../../ising-to-o-n/work/continuity/radius.md)。同一估计对横轴 $Y$ 成立，均值换零。用到三处推论。

* 在任一固定最近邻游走从 $i$ 走到 $\partial B$ 时，每个最大范数半径 $r=1,\ldots,R$ 取首个到达点 $j_r$。因 $|j_r-j_s|\ge |r-s|$，
  $$
     \Pr\left(\sum_{r=1}^R m_{j_r}<3MR/4\right)
         \le e^{-c_1 M^2 R/\log(2R)}+o_V(1).                       \tag{2}
  $$
  在固定 $R$ 只有有限种点列，故误差一致。
* 对任何 $z$ 和 $1\le l\le 5R+20$ 有
  $$
               \sum_{k\in z+Q_l} K^0_{ik}\le C l^2+o_V(1).
  $$
  确实将盒指标用 $C l^{-3}(\mathbf1_{Q_l}*\mathbf1_{Q_l})$ 的平移上界，$K^0$ 逐项非负且正半定，故卷积和以平移到 $i$ 时最大。此时只须对 $Y$ 的盒和取方差。对任一单位格向 $v$，置 $H_j=\mathbf1_{j\in B}K^0_{i,j+v}$。壳求和得 $\sup_{j\in B}\sum_{l\in B} H_l/(1+|j-l|)\le CR+o_V(1)$，因而 $\sum_j H_j(m_j-M)$ 的次高斯方差参数至多 $CR^3$。对任一记录事件 $E$，写 $P=\Pr(E)$，若 $P\ge e^{-u}$，则
  $$
             \mathbb E\mathbf1_E\sum_j H_j m_j
                  \le C P (M R^2+R^{3/2}\sqrt u)+o_V(1)
                  \le C P M R^2+o_V(1).                           \tag{3}
  $$
  这里取条件事件后用指数 Jensen 即可。
* 把原图的场换成到同一个额外球面点 $o$ 的键，以 $G^0$ 表示这张零场图上任一分量的二点。在原点集上有 $N G^0_{kl}=\mu(s_k\cdot s_l)\le M^2+N K^0_{kl}$，用[纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。故
  $$
       \sup_{k\in B+Q_1}\sum_{l\in B+Q_1}G^0_{kl}
          \le C(R^2+M^2 R^3)+o_V(1)\le C R^2 u^2+o_V(1).           \tag{4}
  $$

## 条件图中连向磁化较大点的核

记条件期望为尖括号，$S_k=2\langle Y_iY_k T_k\rangle$。在[三阶接触界 (2)](contact.md#结论)取两枚终端重合，有
$$
     S_k\ge 2m_k K_{ik}\left(1-\sqrt{1-A_{kk}/m_k^2}\right)
           \ge m_k^3 K_{ik},\qquad A_{kk}=\langle T_k^2-Y_k^2\rangle . \tag{5}
$$
末步用 $A_{kk}\ge m_k^4$，见[同点荷下界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md#结论)。当 $m_k=0$ 只需 $S_k\ge0$。

若 $j\in B$ 且 $k\sim j$，则 $m_k\ge c_2 m_j$。给定 $T$ 以外投影，记 $a_x=|T_x|$，符号为带非负场的铁磁 Ising。由 Griffiths，两点符号相关至少为 $\tanh(\beta a_k a_j)$，而 $k$ 的符号均值至少为该相关乘 $j$ 的符号均值。因此带回振幅后下界为 $c a_k^2 a_j\langle\operatorname{sgn}T_j\rangle_{\rm sign}$。给定 $k$ 以外的投影时，末项随 $a_k$ 不减，$a_k^2$ 的条件均值有统一正下界，后一点由 $k$ 的单点作用有界。平均即得。

在记录事件 $E$ 上若 $m_i\le t\le1$、$P\ge e^{-u}$ 且 $\log(1/t)\le C_0 u$，则
$$
       \mathbb E\mathbf1_E\sum_{k\in B} S_k
                     \le C_{C_0} t P R^2 u^3+o_V(1).              \tag{6}
$$
下面给出所需的路径论证。每一张条件图都把场换成到同一个 $o$ 的球面边，取消选向。采用[标记游走](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/walk.md#两份场共用同一条游走)，$W$ 表示从 $i$ 到 $o$ 的路径权，已除以配分，未除以两点。其总质量为 $m_i/N$。记 $D$ 为接触 $B$ 的原格边，$l_D$ 计路径在这些边上走的步数。则
$$
                       \sum_{k\in B} S_k\le C_N\int (1+l_D)\,dW.  \tag{7}
$$
确实先在定向场图上看带一枚 $T_i$ 标签、总质量 $m_i$ 的展开。$k\ne i$ 时，$\langle Y_iY_k T_k\rangle$ 中的 $Y$ 段从 $i$ 到 $k$，$T_k$ 段通向实场。将两段在 $k$ 接起来，读为从 $i$ 到场的路径在 $k$ 作一次标记。缝合前比缝合后多用一对球面分母，故权至多是缝合后的权。反向按路径上标记访问的位置即可恢复。$k=i$ 时直接用 $S_i\le m_i$，由 $\langle (T_i+\mathrm iY_i)^3\rangle\ge0$ 及给定绝对值的符号非负性即可。定向场图的路径恰是 $N W$ 在首次到达 $o$ 处截断的律。逐条固定首次到达前的访问表 $v$，$v_o=0$。在游走权中先提出该表的分母及升维配分比，余下所有从 $o$ 到 $o$ 的游走质量是升维图在 $o$ 处的单轴二次矩 $1/N$。升维只在前 $N$ 轴中作用，按这 $N$ 轴的共同旋转把 $o$ 固定为 $T$，两份配分比正是定向场图的相应比。这也核对了首次到达时那一条场边的因子。$B$ 内非根的每次访问都用一条 $D$ 内的入边，故得 (7)。

关键是对 $W$ 先按记录平均，仍有指数矩
$$
        \mathbb E\int \left(e^{c_3 l_D/(R^2 u^2)}-1\right)dW
                              \le C R^3+o_V(1).                     \tag{8}
$$
用[三空轴的路径树界 (1)、(6)](../disorder/tree.md#逐条开路的长度与局部访问)，在零场图取两端表均为 $b=\delta_i+\delta_o$，只保留指定的 $i,o$ 顺序即可。说明为什么这一步可用原图的核。对路径上任意 $k$ 个不同标号步，删去对应副本，只在 $D$ 两端留下外腿，各因子都是固定的 $\beta$。在该文的[角差平方](../disorder/tree.md#角差平方)中，把指定接法的非负项上估为完整的 $2(k+1)$ 阶系数后，**先按记录平均这个系数**。全部源仅在原格点和 $o$，平均正好恢复原图加 $o$ 的零场系数，因为把共同选向再独立均匀转动即可。于是该文 (3) 右端开始就可用 $G^0$，继续其高斯平均、对标号步求和及阶乘展开，得到 (8)。在该证明中 $s_D\le C R^2 u^2$ 由 (4)，$\max_{e\in D} G^0(\mathbf1_x+\mathbf1_y,b)\le4$。只要求被标记步的边强统一有界，$o$ 的度数以及其它新边强均不进入删副本的常数。这里未在随机条件图中把随机核的高次乘积换成各自的均值。

最后在 $\mathbf1_E dW$ 乘记录律的测度上用 Jensen，其质量至多 $tP/N$。由 (8) 和 $\log(R^3/(tP))\le C_{C_0}u$，得一阶积分至多 $C t P R^2u^3+o_V(1)$。这证明 (6)。

## 随记录选停止集

固定记录值，每点 $j\in B$ 独立以概率 $1-e^{-q(m_j-M/2)_+}$ 选作停止点，取
$$
                q=\frac{B_0 u}{MR}
$$
其中 $B_0$ 为充分大的绝对常数。置 $U$ 为 $B$ 内未被选作停止点的集合。暂设 $m_i\le t<M/2$，故 $i\in U$。对每条 $ik$ 游走记 $w_0,w_1$ 为原图和这一记录的条件图中**定向场**下的权。以 $K^a_U(i,k)$ 为其中完全留在 $U$ 的权和，$a=0,1$。有
$$
       M-m_i\le 2\beta\sum_{k\in U,\ j\sim k,\ j\notin U}
                       \sqrt{K^0_U(i,k)K^1_U(i,k)}.                  \tag{9}
$$
事实上在两张图上分别再固定 $U$ 外自旋，内部只有边界场不同。用[两实场的逐路比较 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/walk.md#两份场共用同一条游走)。每条出界边贡献的场差至多 $2\beta$。对两份外自旋平均并作 Cauchy，内部游走的配分比恰恢复成未固定外自旋的同一路权，见[固定一端 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/terminal.md#一端可以任意重设横向场)。在这一步 $U$ 由给定记录及另取的随机数选定，两张图只共用这份确定的 $U$。特别原图一侧按其无记录律平均。

令 $E=\{m_i\le t\}$，在 (9) 乘 $\mathbf1_E$ 并平均，分两部分处理。

* 若 $j\notin B$，则 $k$ 在半径 $R$。固定一条原图从 $i$ 到 $k$ 的游走，完全留在 $U$ 要求 (2) 的 $R$ 点均未被选。其概率至多
  $$
         e^{-q MR/4}+e^{-c_1 M^2 R/\log(2R)}+o_V(1).
  $$
  因为在 (2) 的例外以外，正部之和至少为 $MR/4$。每个 $k$ 的原图全部游走质量 $K^0_{ik}\le1$，条件图也有 $K_{ik}\le1$。逐个端点用 Cauchy。取 $A,B_0$ 充分大，这部分贡献至多 $M e^{-u}/8+o_V(1)$，已计入表面积及常数。确实 $\log R\le C+\log A+4u$，故两个指数中的衰减率都可取为所需的固定倍数。
* 若 $j\in B$，则它已被选作停止点。把两边的受限核上估成各自完整横向核。给定记录对选点平均，用选中概率至多 $q m_j\mathbf1_{m_j>M/2}$。因此这部分至多
  $$
       C q\left(\mathbb E\mathbf1_E\sum_{j\in B,k\in B,\ k\sim j} m_j K^0_{ik}\right)^{1/2}
            \left(\mathbb E\mathbf1_E\sum_{j\in B,k\in B,\ k\sim j}
                            m_j\mathbf1_{m_j>M/2}K_{ik}\right)^{1/2}.
  $$
  假设 $P\ge e^{-u}$。第一项括号由 (3) 控制。第二项括号由邻点比较及 (5) 至多为 $C M^{-2}\mathbb E\mathbf1_E\sum_{k\in B} S_k$。于是 (6) 将本项上估为
  $$
                   C q P R^2\sqrt{t u^3/M}+o_V(1)
                    \le C' P R u^{5/2} M^{-3/2}\sqrt t+o_V(1).
  $$

取 $t=c M^9 u^{-9}$ 即可将末式压到 $M P/8+o_V(1)$。常数的选取不循环，(6) 中的 $C_{C_0}$ 只按 $1+C_0$ 增长，这里 $C_0\le C(1+|\log c|)$。因为左端至少为 $M P/2$，得到 (1)。

## 对真实温度方向的推论

对周期盒上任意实键权 $a_e$ 有
$$
 \boxed{\qquad
       \operatorname{Var}_\mu\sum_e a_e\,s_x\cdot s_y
          \le \big[C M^{-24}\log^{24}(2/h)+o_V(1)\big]\sum_e a_e^2,
                \qquad e=xy .\qquad}                               \tag{10}
$$
这里取 $u=C_1\log(2/h)$，因 $M\ge c h$ 可保证 $u\ge\log(2/M)$，单点下界由单点更新或 $h\sum_j K^0_{ij}=M$ 及 $K^0_{ii}\ge c$。按端点距离超过 $2R+10$ 将边分成 $O(R^3)$ 个匹配。每个匹配分别作[高斯长度替换](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)。对匹配中的 $e=xy$，先只读其余边的长度，恰是满足 (1) 的一份远处记录。

说明如何把条件量送入[一维积分 (8)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#三一维积分)。记加给 $e$ 的高斯所在点为 $z$，该文的 $b_*=\langle H_T\rangle_-$、$d_*=\langle H_+^2\rangle_-$ 采用删去 $z$ 后的图。只读其余长度时仍积分 $z$，故 $\mathbb E[ G_z\cdot T\mid\mathcal R ]=c_4h+\sqrt\beta(m_x+m_y)$。另一方面[两条件矩的上界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#二两个条件矩)给这个期望至多 $C b_*$，直接对长度积分即可。因此
$$
      b_*\ge c_5 m_x,\qquad
       b_*^2/d_*\le C\min\{b_*^{-2},h^{-2/3}\}.
$$
由 (1) 得 $\mathbb E[b_*^2/d_*]\le C M^{-18}u^{18}+o_V(1)$。在一维积分中保留此比值，先在其余长度上对 $b_*/\sqrt{d_*}$ 及能量项的平方根作 Cauchy，再对边作 Cauchy。按[平方公式及像稠密性](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#二长度变量的两次分部)与[一般分量的处理](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)，匹配上的长度和方差至多为 $[C M^{-18}u^{18}+o_V(1)]\sum_e a_e^2$。还原点积时附加的 $h$ 倍线性场读数只付 $O(h)\sum_e a_e^2$。最后在各匹配间用二范数三角及 Cauchy，付出 $O(R^3)$ 即得 (10)。

这里的 $h$ 代价只剩对数，但 $M^{-24}$ 在小磁化时很大。与[任意图的 $h^{-2/3}$ 界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)应取较小者。此结果尚不能决定 $\partial_\beta M$ 的符号，亦未排除有序集的有限右端。
