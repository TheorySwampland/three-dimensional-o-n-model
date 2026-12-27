# 稀疏点表的完整无向密度和有向密度的平方误差

**研究推导，待复核。** 取有限铁磁各向同性零场图，$N\ge2$，度数及入射边总强度有固定上界。以 $\mu,\sigma$ 记真律和单球面概率，$G_{ij}=\mu(s_i\cdot s_j)$。直接用[实色配对](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)、[多种零向量与对称缩放](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#每个中心各取一种零向量)、[邻点移动](../../../ising-to-o-n/work/continuity/cut.md#邻点移动)。[高阶矩](uppermode.md#每点-d-枚不同实色的无自环矩)已将固定个数的腿放在每个编号上。这里容许任意多条腿，先撤去第一条边以免提取系数时损失大阶乘。

## 结论

$A$ 为任意不同位置的表，取
$$
  B_{ij}=\mathbf1_{i\ne j}G_{ij}\quad (i,j\in A),\qquad
  a=\|B\|_{\rm HS},\quad b=\|B\|_{\rm op}.
$$
写 $f=d\mu_A/d\sigma^A$，$\bar f$ 为 $f$ 对每个位置独立作正负平均，即无向轴表相对独立均匀轴的密度。$b\le c$ 时
$$
 \boxed{\qquad
        \|\bar f-1\|_\infty\ \vee\ \|f-1\|_2^2
                   \ \le\ \exp(Ca^2)-1 .
       \qquad}                                                     \tag{1}
$$
常数只读 $N$ 和局部上界。无向轴允许再按任意各点独立的核降成平面长度等报告。$a$ 充分小时，(1) 同时给出这类报告的上下密度界。此处没有要求被观测的子图内无边。

## 任意阶数去第一步

给定非空 $E\subset A$，在 $i\in E$ 取一个归一实球谐 $h_i$，次数 $l_i\ge1$，归一只需 $\|h_i\|_1\le1$。有
$$
  \left|\mu\prod_{i\in E} h_i(s_i)\right|
   \le C^{\sum_i l_i}
       \inf_{r_i>0}\exp(r^\mathsf T B_E r)\prod_i r_i^{-l_i}.
                                                                    \tag{2}
$$
$B_E$ 表示相应主子阵。先将 $h_i$ 写成齐次无迹张量。其各分量模至多 $C_N^{l_i}$，因为再生核绝对值至多为维数 $O_N((1+l_i)^{N-2})$，多线性极化另损失 $l_i^{l_i}/l_i!$。在实配对中，同一位置的两枚外腿若经内部线连通就作一次迹而为零。对每个其余配对，收缩张量的绝对值至多 $C_N^{\sum l_i}$，内部无端圈的系数不变。

给每点独立横向均匀单位向量 $u_i\in S^{N-2}$，记 $z_i=(1,\mathrm i u_i)$，$Z_i(s)=z_i\cdot s$，$c_{ij}=z_i\cdot z_j=1-u_i\cdot u_j$，点积不共轭。每个无自配的端点图中，改用 $Z_i^{l_i}$ 后外腿收缩为 $\prod c_{ij}$，按重数相乘。这一积取 $u$ 平均至少为 $e^{-C_N\sum l_i}$，因 $N\ge3$ 时每条边的对数绝对一阶矩有限，对和用 Jensen 即可。因此只需对每个给定 $u$ 上控 $\mu\prod_i Z_i(s_i)^{l_i}$，改换的损失至多为 $C_N^{\sum l_i}$。

若 $N=2$，直接把 $h_i$ 按 $(s^1\pm\mathrm i s^2)^{l_i}$ 两个 Fourier 字符展开，系数模各至多一。此时只用 $u_i=\pm1$，不用独立平均，以下零向量二次上界仍由同一球面锥管及偶整函数乘积给出。

记
$$
      D_N(m)=\prod_{k=0}^{m-1}(N+2k),\qquad
      H_i=\sum_j J_{ij} Z_i(s_j).
$$
$J$ 是无对角的真实边强矩阵。取出多变量系数，有
$$
 \mu\prod_i Z_i(s_i)^{l_i}
 \le \prod_i\frac{l_i!}{D_N(l_i)}
      [t^l]\left\{
        \exp\Big(\sum_{i<j\in E}J_{ij}c_{ij}t_i t_j\Big)
                              \,\mu\exp\Big(\sum_{i\in E} t_i H_i\Big)
              \right\}.                                           \tag{3}
$$

为见此式，把每条普通边按泰勒展开，按副本编号在每个点作球面配对。原有 $l_i$ 枚外腿带不同编号，存活项中每枚都配普通边半腿。删掉所有被配中的普通边副本。有两种情形。

* 若一份副本两端均配原始外腿，则删掉两个配对，付 $J_{ij}c_{ij}$。
* 若仅一端在 $i$ 配原始外腿，则删掉这次配对，另一端的半腿原地改写成 $Z_i$ 外腿，保持它原先的配对，付 $J_{ij}$。这就是 $H_i$ 的一项。

若某条无向边上，双端命中的副本数为 $q$，两种单端命中的副本数为 $p,p'$，余下普通副本数为 $m$，则选择各类副本后，泰勒阶乘变成 $1/(q!p!p'!m!)$。各点把原来的 $l_i$ 枚编号分给该点命中的半腿给出 $l_i!$。由此正好得到右边的系数计数。删后某点尚有 $m_i$ 个配对，则该点原有 $m_i+l_i$ 个配对，球面矩分母的比满足
$$
             D_N(m_i)/D_N(m_i+l_i)\le 1/D_N(l_i).
$$
删后的每个图都只涉及上面的非负双线性内积，放开剩余配对求和即得 (3)。两端单向删去的普通边若在同一条底边上，是不同副本，不与双端删除重算。

(3) 所取级数各项非负。对 $t_i\ge0$，按[零向量二次上界](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#每个中心各取一种零向量)，
$$
          \mu e^{\sum_i t_i H_i}
            \le \exp\Big(\frac1{2N}
                      \sum_{i,j\in E}c_{ij}(JGJ)_{ij}t_i t_j\Big).
$$
确实只需把每个邻点的零向量按 $J_{ij}t_i$ 加入，仍在同一锥内。由邻点移动，$J_{ik}G_{kj}\le C G_{ij}$，以 $\tanh J_{ik}\gtrsim J_{ik}$ 即可让边强趋零。故 $J_{ij}+(JGJ)_{ij}\le C G_{ij}$，使用度数上界。$c_{ii}=0$，$l_i!\le D_N(l_i)$，将正 $t_i$ 同时缩放固定常数后即得 (2)。

## 把半阶数作为位置重数

对正整数 $m_i$，$M=\sum_i m_i$，以 $B[m]$ 记把 $i$ 的行列都复制 $m_i$ 次的矩阵，同一位置的整个方块仍是零。有
$$
   \inf_{r>0}\exp(r^\mathsf T B_E r)\prod_i r_i^{-2m_i}
               \le C^M\frac{\operatorname{per} B[m]}{\prod_i m_i!}.
                                                                    \tag{4}
$$
先将 $B_E$ 增加全体元素均为 $\epsilon>0$ 的矩阵。在对数坐标最小化左边，极值满足 $r_i(B_Er)_i=m_i$，这里暂用增过的矩阵。给 $i$ 的每个副本权 $v_{i,a}=r_i/m_i$，则 $\operatorname{diag}(v)B[m]\operatorname{diag}(v)$ 双随机。用[积和式下界](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#两次同号给对称缩放)得
$$
          \prod_i (m_i/r_i)^{2m_i}\le e^M\operatorname{per} B[m].
$$
极值处指数项为 $e^M$，且 $m_i^{2m_i}\ge m_i!$。令 $\epsilon\downarrow0$ 即得 (4)，无需未增矩阵存在正缩放。

按各点实正交归一球谐基展开 $f$，非常数项有支集 $E$ 和次数 $l_i$。对 $\bar f$ 只保留全偶项，取 $m_i=l_i/2$，以 (2)、(4) 估其系数绝对值。基函数个数和上确界均只给 $C^M$。对 $f$ 的平方误差，按 Parseval 取 (2) 的平方，改取 $m_i=l_i$，指数里的二倍由缩放吸收，此时 (4) 仍适用。故两个量的共同上界为
$$
 \begin{aligned}
  \sum_{\varnothing\ne E\subset A}\sum_{m_i\ge1,\ i\in E}
      C^M\frac{\operatorname{per} B[m]}{\prod_{i\in E}m_i!}
    &=\sum_{M\ge1}\frac{C^M}{M!}
        \sum_{x_1,\ldots,x_M\in A}\operatorname{per}(B_{x_i x_j})_{i,j=1}^M\\
    &=\exp\left(\sum_{k\ge2}\frac{C^k}{k}\operatorname{tr}B^k\right)-1 .
 \end{aligned}
$$
第一等式先安排各位置副本的顺序，第二等式把置换分解为圈，位置可以重复，不能同位置相接。由 $0\le\operatorname{tr} B^k\le a^2 b^{k-2}$ 得 (1)，也证明无向密度的绝对一致收敛。将每项多乘一个固定 $K^{\sum l_i}$ 仍成立，相应缩小 $c$ 并放大 $C$ 即可。所有公式在固定点表的有限图局部极限仍成立，平方范数可用对偶传递。
