# 二部图上的六分量与五分量实高斯表示

**研究推导，待复核。** [四分量的槽表示](determinant.md)在二部图上还可把复高斯换成实高斯。这给六个实分量。五分量的情形可以再用[实根余弦逼近](../interface/cosine.md)消去一轴，仍保留逐记录的一阶角导数为零。在三维最近邻模型，普通自由盒和偶周期盒都符合底图要求。

## 六个分量

先给定六轴外投影，记剩余半径 $r_i>0$，只用条件图。取
$$
             c_{ij}=\beta_{ij}r_i r_j/2,\qquad u_i=h_i r_i/2
$$
和每点 $d_i\ge0$ 个槽，$U$ 为底点 $i$ 上各槽的对角元均为 $u_i$ 的对角阵。$B$ 是实对称矩阵，在底点相邻的每对槽间取独立中心实高斯，方差 $c_{ij}$，其余取零。记 $\mathcal Z$ 为剩余六轴在 $h_i X_i$ 场下的条件配分，单点先验是给定半径的均匀概率。则
$$
    \boxed{\qquad
      \mathcal Z=\sum_{d\ge0}
        \frac{\mathbb E_0|\det(U+\mathrm iB)|^2}
                         {\prod_i d_i!(3)_{d_i}},
        \qquad (x)_d=x(x+1)\cdots(x+d-1).
          \qquad}                                                     \tag{1}
$$
$\mathbb E_0$ 是对基础独立变量的期望，空积为一。以 (1) 右侧归一的概率记 $\mathbb E$，正场下写 $G=(U+\mathrm iB)^{-1}$，$P=(G+G^*)/2$。则
$$
 \boxed{\begin{aligned}
     \langle X_i\rangle &= r_i \mathbb E\sum_{a:i(a)=i}P_{aa},\\
     \langle Y_iY_j\rangle
              &=\frac{r_i r_j}2\mathbb E\!
                    \sum_{a:i(a)=i,\ b:i(b)=j}|G_{ab}|^2,\\
     \langle X_i X_j-Y_iY_j\rangle
              &=r_i r_j\mathbb E\!
                    \sum_{a:i(a)=i,\ b:i(b)=j}
                              (P_{aa}P_{bb}-|P_{ab}|^2).
 \end{aligned}}                                                       \tag{2}
$$
$Y$ 是与 $X$ 正交的任一保留轴，允许 $i=j$。

## 先按有向圈核对 (1)

给定实际六维半径后，取三对复坐标。单位球面上它们的模方是 $\operatorname{Dirichlet}(1,1,1)$，三个相位独立均匀。因此[有向圈计数](determinant.md#恢复球面偶矩)照用，每个圈有三个颜色，开路只用第一色，单点分母是 $d_i!(3)_{d_i}$。

另一方面，把 $|\det(U+\mathrm iB)|^2$ 写成[块行列式的平方子式和 (4)](determinant.md#为什么出现两种颜色)。高斯积分后，两份双射使用一对槽间无向边的总次数必须是偶数。若一份恰用一次，另一份也用一次。故只涉及一次使用的那些边构成相同的无向开路和简单圈。开路的方向由所缺行列决定，两份一致。每个简单圈在两份中可以同向，也可以反向，故原来第一色之外再多一种颜色。取逆圈不改双射符号。其余涉及换位的槽上，两份各有一套无向完美匹配。两套匹配交错成的每个至少四步的偶圈仍有两种有序选择，即一个另加颜色的两个方向。重合换位付实高斯四阶矩 $3c_{ij}^2$，正好给有向二圈三个颜色。所有简单圈都为偶圈，故以上计数一致。这就证明 (1)。

## 五个分量

此次给定五轴外投影，按剩余半径定义同样的 $c_{ij},u_i$。每点改取固定 $m$ 个槽。在不同底点间仍取上述实对称高斯元。对每个点独立取 $\phi_i$ 在圆周上均匀，$T_i$ 服从单位四维球面 $S^4\subset\mathbb R^5$ 的单坐标分布，彼此独立。取多项式
$$
      F_i(v)=\frac1{\sqrt2}\big[
              e^{\mathrm i\phi_i}(1+\mathrm i T_i v/m)^m+
              e^{-\mathrm i\phi_i}(1-\mathrm i T_i v/m)^m\big] .
$$
首系数记为 $b_i$。几乎必为 $m$ 次且全部根实，因为两项模相等要求 $v$ 实。将 $m$ 个根 $t_a$ 按序放在该点各槽。以 $\sigma_i=\pm1$ 为底图二部号，令 $B_{aa}=\sigma_{i(a)} t_a$，同点不同槽间仍为零。则五分量的条件配分满足
$$
   \boxed{\qquad
      \mathcal Z=\lim_{m\to\infty}
                  \mathbb E_0\left[
                     |\det(U+\mathrm iB)|^2\prod_i b_i^2\right].
     \qquad}                                                         \tag{3}
$$
对正场，(2) 全部成立，只须把 $\mathbb E$ 换成先按 (3) 右侧对每个 $m$ 归一期望、再取 $m\to\infty$ 的极限。此时 $P$ 是实对称正定阵，一般没有同异侧之间的零块。

## 同时使用左右乘的六个二形式

为证明 (3) 和两种情况下的 (2)，取[四元数表示](../interface/quaternion.md#三个二形式)的外代数，一个槽放四个反交换变量 $\eta_a$，有序基 $1,\mathbf i,\mathbf j,\mathbf k$。取 $L_p,R_p$ 依次为左乘、右乘三个虚单位的四阶实反对称阵。设
$$
       \Phi_a^p=\tfrac12\eta_a^{\mathsf T}L_p\eta_a,\qquad
       \Phi_a^{3+p}=\tfrac{\mathrm i\sigma_{i(a)}}2
                                \eta_a^{\mathsf T} R_p\eta_a,
                            \qquad 1\le p\le3 .
$$
左乘给自对偶二形式，右乘给反自对偶二形式。用 $\omega_a$ 记该槽的有序最高次元。六个二形式满足
$$
        \Phi_a^p \Phi_a^q=2\mathbf1_{p=q}\omega_a .
$$
确实在有序基上左乘的三个形式为 $12+34,13-24,14+23$，右乘为 $12-34,13+24,14-23$，这里各形式可有共同负号。未加因子的右乘形式的平方为 $-2\omega_a$，已用 $\mathrm i\sigma_{i(a)}$ 补上。因而以 $S_i^p=\tfrac12\sum_{a:i(a)=i}\Phi_a^p$ 代入单位六维自旋，取所有槽的最高次，再按 (1) 分母求和就得到原球面矩。具体地，每点 $2d_i$ 枚腿配对后，每一对分给一个槽，合计每套配对给 $d_i!/2^{d_i}$，再除以 $d_i!(3)_{d_i}$ 即可。

对每对底点相邻的槽取独立实高斯 $C_{ab}$，方差 $c_{ij}$，按反对称性置 $C_{ba}=-C_{ab}$，其余为零。对一对槽有
$$
        \mathbb E_0 e^{\mathrm i C_{ab}\eta_a^{\mathsf T}\eta_b}
             =\exp\left(\frac{c_{ij}}2\sum_{p=1}^6
                                         \Phi_a^p\Phi_b^p\right).
$$
事实上把指数内的线性项平方，交换变量的负号抵消 $\mathrm i^2$，只剩六个基础二形式的内积乘 $c_{ij}$。未加因子的左、右形式正交、模方为二。两点异侧使 $(\mathrm i\sigma_i)(\mathrm i\sigma_j)=1$。所以恰得到所写等式，相乘就是原图普通边。

## 只消去第六个分量

五分量的构造在每点取 $m$ 槽，并在取最高次前乘
$$
                    b_i^2\exp\left(-\sum_{a:i(a)=i} t_a\Phi_a^6\right).
$$
对 $S_i^p$ 的单点泛函用生成函数检验。写 $\rho^2=x_1^2+\cdots+x_5^2$。生成函数取自 $\exp(2\sum_{p=1}^5 x_p S_i^p+2v S_i^6)$，加上上述乘子以后的最高次为
$$
               b_i^2\prod_a \big[\rho^2+(v-t_a)^2\big]
                      =F_i(v+\mathrm i\rho)F_i(v-\mathrm i\rho).
$$
平均后变成
$$
    \mathbb E_{T_i}\big[1+2T_i\rho/m+T_i^2(\rho^2+v^2)/m^2\big]^m
                   \longrightarrow \mathbb E_{T_i} e^{2T_i\rho} .
$$
极限为单位五维自旋的生成函数，第六分量恒为零。左侧只有 $\rho$ 的偶次，逐系数非负，按 $\rho$ 换成 $\sum x_p$、$|T_i|$ 换成一，可由 $\exp(2\sum x_p+2v)$ 逐系数支配。故单点泛函的任意单项式的模至多为一，可在图的整个指数展开和固定次数求导中逐项取极限。固定 $m$ 时还可先积分普通边，因为实根只出现至二次，乘以 $b_i^2$ 后用 $b_i^2\prod_a(1+t_a^2)=|F_i(\mathrm i)|^2$ 控制。

## 最高次的值与场导数

两种表示都在取最高次时得到 Pfaffian。六分量时下式的 $T$ 取零，五分量时 $T$ 为槽上 $\sigma_{i(a)} t_a$ 的对角阵。普通矩阵在四维槽内按标量作用。写
$$
   \mathcal A= U L_1+\mathrm i C-\mathrm i T R_3,\qquad
   M=-L_1\mathcal A=U-\mathrm i L_1 C+\mathrm i L_1 R_3 T .
$$
复化后按 $L_1=\epsilon\mathrm i,\ R_3=\delta\mathrm i$ 的共同特征空间分开，每个符号对在每槽占一维，$M$ 分成
$$
                         U+\epsilon C-\mathrm i\epsilon\delta T .
$$
$U+C+\mathrm iT$ 经逐侧常数酉共轭就是 $U+\mathrm iB$，因为 $C$ 为实反对称二部阵。更换 $\epsilon$ 并保持 $\delta$，两个块互为伴随。由转置不改行列式，得到 $\det\mathcal A=|\det(U+\mathrm iB)|^4$。正场下各块的 Hermite 部分严格正，故从 $C=T=0$ 沿连续路径给出
$$
                \operatorname{Pf}\mathcal A=|\det(U+\mathrm iB)|^2 .
$$
结合上述单点与普通边积分便得 (3)。

令 $\mathscr R=M^{-1}$、$S=-\mathrm i L_3$，则 $S=S^*=S^{-1}$，它交换两个 $\epsilon$ 空间而保持 $\delta$，有 $S\mathscr R S=\mathscr R^*$。对底点表 $v_i$，写 $V$ 为槽上对应的对角表。分别给第一轴加 $2v_i$、第二轴加 $2\mathrm i v_i$ 的单位自旋场，$M$ 的增量是 $V$、$SV$。第一种的对数 Pfaffian 导数是 $\tfrac12\operatorname{tr}\mathscr R V=2\operatorname{tr}P V$。第二种一阶为零，负二阶导数为
$$
       \tfrac12\operatorname{tr}\mathscr R S V\mathscr R S V
              =\tfrac12\operatorname{tr}\mathscr R V\mathscr R^* V
              =2\sum_{a,b} |G_{ab}|^2 v_a v_b .
$$
最后一步用了四个块的逆都和 $G$ 有相同的逐元模，这是由逐侧酉共轭、复共轭和 $G$ 对称给出。恢复最初的半径得到 (2) 的前两行。

同时作两种增场，行列式引理给出 Pfaffian 的比值为
$$
                         \det(I+2PV).
$$
确实把 $\mathscr R$ 压到 $S$ 的正特征空间，左边每个 $\delta$ 的两块取平均，其矩阵就是 $P$ 经逐槽相位共轭后的结果。对于相反的 $\delta$，这两个结果相同，因为 $P$ 实对称。两份行列式相同，平方根按零处为一的支取。比较一、二阶偏导就得到 (2) 第三行。更一般地，任意个 $X+\mathrm iY$ 插入只须读对应的主子式，按有标签的腿在对应点单射到槽后求和。

本页的三式均在正场下先在每份条件图上成立，最后可恢复对四轴、五轴或六轴外投影的真实平均。含零场点时，和[块行列式证明](determinant.md#行列式的二次微分)一样，须先对未归一化的量取极限。
