# 三分量的两窗能量协方差

任意有限铁磁图，单位球面自旋 $s_i=(X_i,Y_i,Z_i)\in S^2$，实同轴场 $\sum_i h_i X_i$，允许 $h_i$ 任意变号。取
$$
 C_{ij}=s_i\cdot s_j,\qquad K_{ij}=\langle Y_iY_j\rangle,\qquad
 \Delta_{AB}=\sum_{i\in A,j\in B}K_{ij}.
$$
给定除 $Y$ 外的投影，$Y$ 的符号是零场铁磁 Ising，故 $K\ge0$ 逐项。

## 结论

对两个窗内的坐标单项式 $F,G$，总次数为 $k\ge2$，有
$$
 \boxed{\quad
 |\operatorname{Cov}(F,G)|\le128 k^3 4^k\,\Delta_{AB}.
 \quad}                                                                  \tag{1}
$$
允许重合标签，窗可相交，$A,B$ 分别包含两词支撑。特别地，若 $F,G$ 分别为单个坐标或一个点积，则
$$
 |\operatorname{Cov}(F,G)|\le C\,\Delta_{AB}                               \tag{2}
$$
且常数绝对，无需控制图的度数、耦合或场的大小。这补上[能量协方差](energy.md)中的 $N=3$。文末直接处理[有限改动](../../embedding/defect.md)的两段路径，包括积分掉辅助点后的缺陷权。

## 对外腿取二态矩阵

在 $k$ 个带标号的外腿上记格点为 $i_1,\ldots,i_k$，分属两个非空标签组 $I,J$。用 Pauli 矩阵取
$$
 D(s)=\tfrac12(I_2+X\sigma^3+Y\sigma^1+Z\sigma^2),\qquad
 R=\left\langle\bigotimes_{\ell=1}^k D(s_{i_\ell})\right\rangle .
$$
则 $R$ 半正定，迹为一。其指标为二进制串 $\sigma,\tau$。以下性质是关键。
$$
 R_{\sigma\tau}\ge0,\qquad R_{\sigma\tau}=R_{\tau\sigma},\qquad
 R_{\sigma\tau}=0\text{ 若 }|\sigma|\ne|\tau| ,
$$
$$
 P(x,y)=\sum_{\sigma,\tau}R_{\sigma\tau} x^\sigma y^{\mathbf1-\tau}
 \quad\text{是齐次实稳定的多重仿射多项式}.                                \tag{3}
$$
这里的实稳定指各变量同时在开上半平面时无零点。

**证明。** 用[三分量 Heisenberg 的二态矩阵拼接及经典极限](../../continuity/heisenberg.md#二态矩阵的拼接)，把该页的纵轴放到这里的 $X$，两平面轴取 $Y,Z$。在每点取 $m$ 位，$S^a=m^{-1}\sum_{\ell=1}^m\sigma_\ell^a$。将经典指数换为相应矩阵 $H_m$，在每点取全对称子空间的投影之积 $Q_m$。归一化的 $Q_m e^{H_m}$ 为实对称半正定矩阵，因为 $H_m$ 与 $Q_m$ 交换。其核以输入输出都不取补的约定，在开右半平面乘积上稳定，矩阵元非负且保持总数。具体地，各向同性两位生成元是交换算子的两倍减去单位阵，实纵场是一位实对角作用。上述拼接论证给出这些基本指数、对称投影、Lie 乘积极限及部分迹的稳定性。

在每个外腿格点选一位，同一格点的多条腿取互异的位，迹掉其余位。所得矩阵仍实对称、非负、保持总数，核仍右半平面稳定。对每个外腿插入单位阵或任一 Pauli 矩阵。由各点的置换对称，读数等于在各点从 $m$ 位无放回取所需标签的平均。与有放回的平均相比，差为 $O(k^2/m)$，因每个词的算子范数至多一。有放回平均是 $S^a$ 的有序单项式，故由[对称子空间的经典极限](../../continuity/heisenberg.md#对称子空间与经典极限)趋于相应经典坐标矩。Pauli 张量积确定矩阵，所以部分迹的极限恰是上式的 $R$。核的稳定性由 Hurwitz 传递，迹为一排除恒零。再将每个输入变量换成倒数并乘回该变量，保持开右半平面稳定，得到 $P$。总数守恒使 $P$ 齐次，故把所有变量同时乘 $-\mathrm i$ 即给开上半平面稳定性。证毕。

## 两组占数的失衡

记 $T=P(\mathbf1,\mathbf1)$，则 $1\le T\le2^k$。下界用对角和，上界是对全一向量用 $0\preceq R\preceq I$。用 $R_{\sigma\tau}/T$ 给 $(\sigma,\mathbf1-\tau)$ 赋予概率，以下记期望为 $\mathbb E$。设
$$
 U=|I|+|\sigma_I|-|\tau_I|,\qquad
 V=|J|+|\sigma_J|-|\tau_J|=k-U .
$$
由 (3)，该概率是强 Rayleigh 的。故不交变量组的递增函数负关联，见 [Borcea、Brändén、Liggett 定理 4.9](https://arxiv.org/pdf/0707.2340#page=24)。

写 $p_d=\Pr(U=|I|+d)$。由 $R$ 对称，$p_d=p_{-d}$。在 $P$ 中将 $I$ 的两组变量全取 $z$，其余变量取一，得到 $U$ 的一元生成多项式，所有根实且非正。由 Newton 不等式，其系数对数凹且无内零。因此 $p_d\le p_1$ 对所有 $d\ge1$，从而
$$
 \operatorname{Var}U\le 2 k^3 p_1 .                                       \tag{4}
$$
若 $U=|I|+1$，则翻转集 $D=\{\ell:\sigma_\ell\ne\tau_\ell\}$ 在两组内的大小均为奇数。对任意这样的 $D$，
$$
 \sum_{\sigma,\tau:\,\{\ell:\sigma_\ell\ne\tau_\ell\}=D}R_{\sigma\tau}
 =\operatorname{Tr}\!\left(R\prod_{\ell\in D}\sigma_\ell^1\right)
 =\left\langle\prod_{\ell\in D}Y_{i_\ell}\right\rangle
 \le\Delta_{AB}.                                                         \tag{5}
$$
事实上，给定除 $Y$ 轴外的投影后，用零场条件 Ising 的 FK 簇实现符号。只有每簇所含标签个数均为偶数时有贡献。因两窗分别有奇数条腿，至少有一簇从 $A$ 接到 $B$。对可能的两个实际端点 $i,j$ 作并集界，所有幅度的积不超过 $|Y_iY_j|$，再平均给 $K_{ij}$。若 $i=j$，使用两组各一条标号。结合矩阵元非负，
$$
 T p_1\le2^k\Delta_{AB}.                                                   \tag{6}
$$
对于每窗只有两个标号的点积，这里还有直接的读法。出现单位失衡时每窗恰有一位翻转，(5) 只须用两点函数。

## 从负关联回到矩阵迹

若 $f,g$ 分别是两个变量组上的实函数，绝对值不超过一，则 $2U\pm f$、$2V\pm g$ 分别递增。取同号的两条负关联相加，再取异号的两条相加，得到
$$
 |\operatorname{Cov}_{\mathbb E}(f,g)|\le4\operatorname{Var}U .
$$
对模不超过一的复函数按实虚部展开，常数换成十六，此处协方差按双线性取。

以 $\mathcal F,\mathcal G$ 分别记两个坐标词的 Pauli 张量积，令 $f_1=(\mathcal F)_{\tau_I,\sigma_I}$，$g_1=(\mathcal G)_{\tau_J,\sigma_J}$，令 $f_0,g_0$ 用相应单位阵的矩阵元。各函数模至多一，且
$$
 \big(\mathbb E[f_i g_j]\big)_{i,j=0,1}
 =\frac1T\begin{pmatrix}1&\langle G\rangle\\
                \langle F\rangle&\langle FG\rangle\end{pmatrix}.
$$
每个矩阵元与秩一矩阵 $(\mathbb E f_i\,\mathbb E g_j)$ 的对应元相差至多 $16\operatorname{Var}U$。两矩阵元素的模都不超过一，所以行列式之差至多 $64\operatorname{Var}U$。故
$$
 |\operatorname{Cov}(F,G)|
 \le64 T^2\operatorname{Var}U
 \le128 k^3 T\,2^k\Delta_{AB}\le128 k^3 4^k\Delta_{AB}.
$$
这就证明了 (1)。任一词为空时协方差为零。

## 缺陷权及两段路径

按坐标单项式把 $F$ 写为 $\sum_\alpha c_\alpha s^\alpha$，记
$$
 \|F\|_8=\sum_\alpha |c_\alpha|8^{|\alpha|}.
$$
只用给定展开，无需最小化表示。此量对乘积满足次乘性。因 $\sup_{k\ge1} k^3 2^{-k}<\infty$，(1) 给
$$
 |\operatorname{Cov}(F,G)|\le C\|F\|_8\|G\|_8\Delta_{AB}.                  \tag{7}
$$
两个范数有限就可逐项求和，无须任一系数同号。

在[有限改动](../../embedding/defect.md)中，取一个有限旧点窗 $A$。令 $W_A$ 为改变窗内旧边、增加新边及两段路径后，相对原模型的权比，所有本次新加入的辅助点均已积分。旧边改量可变号。设指数增量中所有系数绝对值之和不超过 $D$，计入各段新边及允许的辅助点实同轴场。因点积的范数至多 $3\cdot8^2$，先保留全部辅助坐标作指数展开，积分每个辅助点的单项式绝对值至多一，故
$$
 e^{-D}\le W_A\le e^D,\qquad \|W_A\|_8\le e^{192D}.
$$
例如一条强度 $\sqrt\epsilon$ 的两段路径给
$\int e^{\sqrt\epsilon (s_i+s_j)\cdot z}\,d\omega(z)$，此估计直接适用。除以正的常数只改变相应的范数，以下对数交叉比不变。

特别地，令其它缺陷已经任意指定，得到一张仍为铁磁且场实同轴的基图。保留其它缺陷上的辅助点，对本次两个未加入的缺陷使用不相交的新辅助点。假设同时改动的指数相加，故总权比为 $W_A W_B$。则
$$
 \boxed{\begin{aligned}
 |\operatorname{Cov}(F,W_B)|&\le C_D\|F\|_8\,\Delta_{AB},\\
 |\operatorname{Cov}(W_A,W_B)|+
 \left|\log\frac{\langle W_A W_B\rangle}
                   {\langle W_A\rangle\langle W_B\rangle}\right|
   &\le C_D\,\Delta_{AB}.
 \end{aligned}}                                                           \tag{8}
$$
这里 $F$ 支在 $A$，尤其允许旧点积、横向二点单项式或任意固定坐标词。对数项只须用两个取对数的正数都至少为 $e^{-2D}$。右侧 $K_{ij}$ 完全在该基图上测量，两端均为旧点，不出现本次辅助点。常数不依赖已加入哪些其它缺陷或这些缺陷的数量。允许两个旧点窗重叠。若对同一条旧边同时改动，取各自的加性改量，不重复计原耦合。

## 任意两窗的联合密度

假设 $A,B$ 不交，接触两窗的全部边强及窗内各实场的绝对值之和至多 $D$。在球面先验的乘积下记两窗的联合密度和边缘密度为 $p_{AB},p_A,p_B$。则
$$
 \boxed{\qquad
 \left\|\frac{p_{AB}}{p_A p_B}-1\right\|_\infty
 \le C_D\sum_{i\in A,j\in B}K_{ij}.
 \qquad}                                                               \tag{9}
$$
这里不要求边强有统一正下界，也无需限制窗外邻点的数目。于是任意分别依赖两窗的可积函数的协方差绝对值至多为右端乘两者 $L^1$ 范数的积。这去掉了[一般两窗估计](../../continuity/window.md)在三分量中的指数损失，并允许带符号的实同轴场。

**删窗。** 删除窗中顶点和接触窗的边，在余图的单独 Gibbs 律下用下标 $\circ$ 表示读数。写余图点集为 $H$，并给定两窗自旋 $v,w$。在余图上置
$$
 F_v=\exp\left(\sum_{i\in A,\ x\in H}J_{ix}v_i\cdot s_x\right),\qquad
 G_w=\exp\left(\sum_{j\in B,\ y\in H}J_{jy}w_j\cdot s_y\right).
$$
则
$$
 |\operatorname{Cov}_\circ(F_v,G_w)|
 \le C_D\sum_{i\in A,j\in B}\sum_{x,y\in H}J_{ix}J_{jy}K^\circ_{xy}.
$$
确实，将每个指数的常数项扣掉后保留一个指定因子，使用
$e^P-1=P\int_0^1 e^{tP}dt$。在 (1) 右侧把支撑间的和放大为带标号的槽间和，按每一对槽求和时它们分别给出 $J_{ix},J_{jy}$，其余槽的权由 $D$ 控制。具体地，阶数 $m,n\ge1$ 时有 $mn$ 对槽，消去两个阶乘的一阶，余下级数由
$$
 C\sum_{m,n\ge1}\frac{(m+n)^3(4\sqrt3)^{m+n} D^{m+n-2}}
                         {(m-1)!(n-1)!}
$$
控制。这里允许 $x=y$。因此在未归一化的联合密度中，删去直接跨窗边的指数，再把余图期望 $\langle F_vG_w\rangle_\circ$ 换成两期望之积，相对误差至多为
$$
 C_D\sum_{i\in A,j\in B}
 \left[J_{ij}+\sum_{x,y\in H}J_{ix}J_{jy}K^\circ_{xy}\right].               \tag{10}
$$
替换后密度按两窗分解。所有涉及窗的指数绝对值均受 $D$ 控制，归一化、取边缘及以实际边缘之积作分母只改变常数。

**恢复两个端点。** 对 (10) 中的每个 $i,j$，用原模型的 $K_{ij}$ 控制方括号。先让两窗成为无场孤立点，余图保留。与原模型相比，给定除 $Y$ 外的全部投影后，恢复接触窗的边在符号 Ising 中等于加上相应的 FK 边。记 $a_x=|Y_x|$。投影律的密度比至少 $e^{-2D}$。给定投影，在余图原 FK 边和各新增独立 Bernoulli 边的乘积律上，转为完整 FK 律时只须乘 $2^{\Delta k}$ 再归一，其中 $\Delta k\le0$。新增边只开一条或两条的事件上，此因子至少是 $1/4$，归一化分母至多一。

取以下两类互不相交的事件。一类只开新增边 $ij$。另一类只开新增边 $ix,jy$，并要求 $x,y$ 在余图连通。即使 $x=y$ 仍有两条不同新增边。所有新增边全闭的 Bernoulli 概率至少 $e^{-2D}$，将指定边改为开时乘以 $e^{2J_{ix}a_i a_x}-1\ge2J_{ix}a_i a_x$，其余同理。每类事件都使 $i,j$ 连通。再乘 $a_i a_j$ 后，原孤立点的两个平方幅度平均各为 $1/3$。故
$$
 K_{ij}\ge c_D\left[J_{ij}+\sum_{x,y\in H}J_{ix}J_{jy}K^\circ_{xy}\right].
$$
代回 (10) 得 (9)。
