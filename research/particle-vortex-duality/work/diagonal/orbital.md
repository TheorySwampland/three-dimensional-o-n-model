# 积分孔团相位后的局部作用

**研究推导，待复核。** 承接[逐站解除的分解](release.md)，以 $b$ 表可变键，$C$ 表坏盒的一个连通分量，$d_\square$ 按物理边长 $d$ 的盒计距。采用[相位支撑和角坐标](../current/patch.md#冻结的标量与可变的键)。以下外部平均只用不同指定坏盒同时出现的概率上界 $p_g^k$，$p_g$ 比 $g$ 的任意幂小。允许在固定 $N,h$ 时的常数和空间速率依赖两层。下节给[零周期条件下的概率输入](zero.md)。

## 逐项 Ward 公式与局部性

记
$$
   U^\alpha=U\exp\left(\mathrm i\sum_C\alpha_C\chi_C\right),\qquad
   d\nu_{\tau,U}(\alpha)\propto
           e^{-\tau\Psi(U^\alpha,0)}\prod_C d\alpha_C/(2\pi),
                      \quad 0\le\tau\le1 .
$$
$\chi_C$ 为[孔团相位梯度](../convex/phase.md#同步相位与正测度)，站表在团上为一、其它团为零。在这里选逐盒常值的整数站表。令
$$
                 A_x(U)=\int_0^1
                  \mathbb E_{\nu_{\tau,U}} Q_x(U^\alpha)\,d\tau .
$$
对 $\tau$ 的积分来自相位配分的对数导数，故有
$$
         \Psi_{\rm eff}(U)=c_{\rm ext}+\sum_x A_x(U).                \tag{1}
$$
每项与其任意指定一、二、三枚可变键的角偏导均有上界 $C_N$。事实上[逐项界](release.md#所需的局部性)对 $U^\alpha$ 仍成立，因为终点面不变。对相位概率求导时还用到 $\Psi$ 的至三阶指定角导数，它们在固定两层下由[真实正积分的导数](release.md#递归起点与正则性)直接控制。没有按体积求和估计这些导数。

对任一圆周站规范，在每团冻结点、相应保留余地内分别为常数，且梯度支在 $\mathcal I$，每个 $A_x$ 单独不变。确实减去各团常数乘相应站表后，余下部分对 $Q_x$ 不起作用，各团常数本身用相位 Haar 平移消去。特别对这类实站表 $\lambda$ 及任意可变键向量 $w$，
$$
                     A_x''(D\lambda,w)=0 .                          \tag{2}
$$

对给定离散孔表，固定其它数据。若 $U,U'$ 在以 $x$ 为心的 $R$ 盒邻域相同，则存在只依赖孔表的随机上界 $J_{x,R}$，使
$$
              |A_x(U)-A_x(U')|\le J_{x,R},\qquad
              \mathbb E J_{x,R}\le C_N e^{-c_N R}.                 \tag{3}
$$
不同周期的 $U,U'$ 也可比较。输入只需各自的好区域界，确定性上界对所比较的数据和体积一致。于是，令 $x_b$ 为键起点所在盒，
$$
        \mathbb E\,|\partial_b\partial_{b'}A_x(U)|
              \le C_N e^{-c_N\max(d_\square(x,x_b),d_\square(x,x_{b'}))}.
                                                                    \tag{4}
$$
取键时允许乘相应存在指标，所有确定性估计均以紧一点的门槛为起点，并在略放宽的域内作局部变化。当读到的 $U$ 随孔表改变时 (3)、(4) 不变。

## 带两个局部读数的孔团递推

在比较 $\nu_{\tau,U}$ 与 $\nu_{\tau,U'}$ 时，使用势
$$
      \mathcal V(\alpha)=\tau\left[(1-\theta)\Psi(U^\alpha,0)
                                   +\theta\Psi((U')^\alpha,0)\right],
                                   \qquad 0\le\theta\le1 .
$$
这是**两个实函数的凸组合**，没有在两套角数据间选线段。由[相位导数 (9)–(10)](../convex/phase.md#把孔的导数移到良域)，
$\partial_{\alpha_C}\mathcal V$ 可写成支在团边缘的角导数之和。每一枚的再相位导数满足[相位混合的输入 (2)](../current/mixing.md#几何和假设)，常数为固定的 $g^{-A}$，速率 $\delta>0$ 与 $N,h$ 无关。这个条件对整个 $\theta,\tau$ 区间成立。

若两读数 $L_x,L'_y$ 各自有 $C_N$ 上界，且
$$
       \operatorname{osc}_{\alpha_C} L_x
              \le C_N\sum_{w\in C}e^{-c_Nd_\square(x,w)}
$$
及 $L'_y$ 的同一上界，则相位协方差有只依赖孔表的确定性上界 $B_{xy}\ge0$，满足
$$
 \left|\operatorname{Cov}_{\mathcal V}(L_x,L'_y)\right|\le B_{xy},
                 \qquad \mathbb E B_{xy}\le C_N e^{-c_Nd_\square(x,y)}.
                                                                    \tag{5}
$$
这里速率可减小。证明用[消去一枚相位](../current/mixing.md#消去一个相位)的同一条件振幅 $a_i(U)$。当 $L_x$ 只给出振幅界时，比较第 $i$ 角的两个值，先固定其中一个的读数，只变条件概率，再把读数换成另一个。于是其递推首项改成给定的 $\operatorname{osc}_i L_x$，其余各边仍只用 $\partial_i\mathcal V$ 的角读数变化。最后一端对 $L'_y$ 按以 $y$ 为心的盒球截断相位，尾由振幅求和，原式的协方差界照旧。得到无重复团路径和。只有两端使用 $C_N,c_N$，内部的每一步仍只付
$g^{-A_1}\sum_{w\in C,w'\in C'}e^{-\delta' d_\square(w,w')}$。
因此在[逐个大分量的求和](../current/mixing.md#将大分量计入概率)中，先提出首尾距离乘一个小于三种速率一半的指数，只在首尾求和付依赖 $N$ 的常数。内部公比仍是 $g$ 的固定负幂乘 $\sum_{k\ge1}k C_*^k p_g^{k/2}$，$h$ 的门槛不用依赖 $N$。把这个逐表路径上界与 $2\|L_x\|_\infty\|L'_y\|_\infty$ 取小即得 (5)。

## 背景的变化

$Q_x(U^\alpha)$ 满足上节的振幅界，因为改一团的相位只改其边缘键，用[固定相位的局部性](release.md#所需的局部性)即可。比较 $A_x$，先在读数中换 $U$，误差至多 $C_Ne^{-c_NR}$。再沿 $\mathcal V$ 比较相位平均，导数为与
$$
              \tau\sum_y[Q_y((U')^\alpha)-Q_y(U^\alpha)]
$$
的协方差，略去符号。距 $x$ 小于 $R/2$ 的 $y$，用方括号的上确界 $C_N e^{-c_N R/2}$。其余用 (5) 的逐表上界。求和再取平均，得 (3)。这一步也适用于空团表。

最后取 $b,b'$ 中距 $x$ 更远的一枚，只变该键时 (3) 适用。对实际角作两次步长 $s$ 的实差商，余项按三阶单项界至多 $C_Ns$。允许两次改同键。差商的分子至多 $2J_{x,R}$，$R$ 取到该远键的盒距减二。令 $s=e^{-c_NR/3}$ 乘足够小的定层常数，给 (4)。这样只在单份背景内部取局部导数，跨周期的比较仅用了取值。
