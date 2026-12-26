# 正场横核的分区与分块记录

研究推导，待复核。给[随机分区](partition.md)的有限铁磁球面图加固定背景 $b_i X_i$，$b_i\ge0$，其中 $X$ 是一根内轴，仍包含实际半径。以下 $N\ge3$，$Y,Z$ 为两根空轴，写
$$
     z_i=Y_i+\mathrm i Z_i,\qquad
     F_Q(i,j)=\langle z_i\bar z_j\rangle_{Q,b}
             =2\langle Y_iY_j\rangle_{Q,b},\qquad
     m_Q(i)=\langle X_i\rangle_{Q,b}.
$$
记号 $0,*$ 表示初图和末图，背景系数始终不变。

## 结论

对任意 $g,h\ge0$，$f=g-h$，有随机图 $Q_*\le Q_0$ 及分区 $D,D^c$，跨边无效，$F_*(i,f)$ 在两侧分别非负和非正，并且
$$
    \boxed{\quad
         \mathbb E F_*(f,f)\ge F_0(f,f),\qquad
         \mathbb E\Pi_*^b\le\Pi_0^b .
       \quad}                                                       \tag{1}
$$
$\Pi^b$ 是任意固定组指定配对的普通桥测度，桥不接场腿，全部桥在同一张带场图上扣量，余图配分及原图配分都带场。因而[无背景的损失界 (2)](partition.md#有号源分区)在同一正场下仍成立。以 $b$ 作为一端的权时 $F_Q(i,b)=2m_Q(i)$，所以该图列也在期望中逐点压低纵轴磁化。

普通桥还可以和任意多条从场腿到场腿的路径一起指定。在配对下对这些不同场腿的选取求和，相应的**阶乘矩测度**也满足 (1)。这不把原图的所有未指定场腿一同固定。

## 两种跳跃

初始图参数、连续降边、$\psi$ 的条件均同[无场过程](partition.md#连续降边和整条桥的跳跃)。记 $\mu^b_{xy}$ 为一条质量 $F_Q(x,y)$ 的普通桥，$\Pi^b_{\psi b,\psi b}$ 为两条此规范的指定桥，终端分别按同一张 $b$ 求和。取下列两种整组扣量率
$$
               d\mu^b_{\psi\psi},\qquad
                           \frac1{2N}\,d\Pi^b_{\psi b,\psi b}.
$$
总率恰为
$$
     \frac2N\langle|s_\psi|^2\rangle_{Q,b}
        =\frac2N\sum_i\psi_i^2q_i+
                \frac4N\sum_{i<j}\psi_i\psi_j
                                \partial_{J_{ij}}\log Z_Q(b).       \tag{2}
$$
确实 $\langle X_\psi^2-Y_\psi^2\rangle_{Q,b}$ 中，彼此配到的两枚外腿相消，只余分别配到两枚场腿的图。抽出这两枚带编号的场腿，场系数的阶乘刚好消去，桥规范每条多一个二，故此差等于 $\Pi^b_{\psi b,\psi b}(1)/4$。同理抽一枚即得 $F_Q(i,b)=2m_Q(i)$。

带场路径密度仍按[绝对时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)计算，只须在余图中保留全部未指定场腿及它们的实际半径。因此交换路径次序和 (2) 给出的生成元与[无场 (3)](partition.md#连续降边和整条桥的跳跃)完全相同。每条路径只付所用时间和所走步数。多条场腿路径的阶乘矩按上面同样的标号计算，每条多一个固定规范因子及两端的 $b$，均不受降边影响。

再用两枚空轴标记。以 $P$ 表示 $\psi,\psi$ 互配、$f,f$ 互配的单实色指定权，$B$ 为两份 $\psi,f$ 指定权，$C$ 为 $f,f$ 互配而两枚 $\psi$ 均另接场腿的单实色权。则
$$
     \langle|s_\psi|^2|z_f|^2\rangle_{Q,b}=2N P+4B+2C,\qquad
                 \langle z_\psi^2\bar z_f^2\rangle_{Q,b}=8B.
$$
两种跳跃给 $F_Q(f,f)$ 的正项是 $4P+4C/N$。与负项及连续部分合并，得到
$$
        \mathcal L_\psi^b F_Q(f,f)
            =-\frac1N\langle z_\psi^2\bar z_f^2\rangle_{Q,b}
            \ge -\frac2N F_Q(\psi,f)^2 .
$$
最后用[实负荷下的半正定二次型](../disorder/interlacing.md#保留两条路)，纵场与两空轴正交。后续的极值和弱极限同[零场分区](partition.md#取极值时只用有限步的闭包)，这就证明 (1)。

## 两根空轴的记录

第一块取 $Y,Z$，其平方半径为 $r$，真实边缘律写作 $\rho_Q^b$。有同一分区下的耦合，使
$$
    r_0\sim\rho_{Q_0}^b,\qquad
    \mathcal L(r_*\mid Q_*,D)=\rho_{Q_*}^b,\qquad
    r_*\le r_0,\quad q_*-r_*\le q_0-r_0.
$$
特别[按初始条件角核支付的 (6)](partition.md#在两块振幅上逐样本降量)仍成立，初始振幅按当前正场抽。给定表后该圆周图本身是无场的。

为核对耦合，仍将第一种跳跃以 $2/N,(N-2)/N$ 分配给两块，第二种跳跃**全部**放到带 $X$ 的块，率仍为其条件两桥测度乘 $1/(2N)$。两块总率中边导数按各自的配分相加，第二块单独带场，故无跳区间的振幅密度照旧更新。跳时的[两块卷积](../../../ising-to-o-n/work/non-gaussianity/traceaxis/color.md#一份公共的底层测度)在第二块保留全部 $X$ 场腿即可。即使第二块只有一个实轴，指定桥仍计两倍指定单实色配对，要求不接入未指定场腿。给定合并历史及每次跳跃的种类，第一种跳跃的块标记仍相互独立，且与末表独立。

例如在任意有限步演化中，$T^{(j)}$ 表示第 $j$ 次跳的全部扣量，$\mathcal J_b$ 表示第二种跳的编号，则每点有
$$
   \boxed{\quad
    c_{2,0}(i)=\mathbb E c_{2,*}(i)+
                     \mathbb E\sum_{j\in\mathcal J_b} T_i^{(j)},
     \qquad c_{2,Q}(i)=\langle X_i^2-Y_i^2\rangle_{Q,b}.
      \quad}                                                       \tag{3}
$$
事实上 $\mathbb E_{\rho_Q^b}r_i=(2/N)(q_i-c_{2,Q}(i))$。将此式分别用于初末图，并用 $r_0-r_*$ 的均值只计第一种跳跃扣量的 $2/N$，即得 (3)。取弱极限时第二种总扣量可作为 $[0,1]^V$ 中另一个变量一起保留。背景为零时没有第二种跳跃，退回[初表单点均值不变](partition.md#在两块振幅上逐样本降量)。
