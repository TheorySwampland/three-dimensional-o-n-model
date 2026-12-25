# 在起点温度的同一族算子上作真实增温度参数

研究推导，待复核。目标是对 $N=3,4,6$ 从较小的逆温 $\beta$ 比较到较大的逆温 $\theta$，两端不预设同属一个有序分支。这里只在**起点**取一次[共同的迹类算子](../anisotropy/wishart.md)。给它们增加高斯向量并压到正交补，即可实现有限或任意多次实际增键。压缩的数目没有单个位置上的限制。这样可以把温度变化和磁腿分开安排先后次序。尚缺最后的单侧估计。

## 插入任意一列非负权

有限连通铁磁指数图，设 $o$ 是一个额外的固定方向点。把 $s_o$ 取为 $X$ 轴，原图其它点允许有非负场，作为连到 $o$ 的边。以下 $\nu$ 都在起点温度。令 $\zeta_i=X_i+\mathrm iY_i$，$Y$ 是一条横轴，$B=(B_i)_{i\ne o}$ 及 $\mathbb F$ 用[迹类表示](../anisotropy/fredholm.md#结论)，取本维数对应的数域。置 $\delta=\dim_{\mathbb R}\mathbb F$，$\gamma=2/\delta=N/2-1$，$B(c)=\sum_i c_i B_i$。

对非负表 $c$，给定 $B$ 取协方差 $B(c)$ 的中心 $\mathbb F$ 高斯向量 $v$。标准向量的每个实坐标方差为 $1/\delta$。写 $u=|v|^2$，$B\!\downarrow_v$ 表示各算子同时压到 $v^\perp$。设
$$
  D_c F(B)=\mathbb E_v\,u^2 F(B\!\downarrow_v),\qquad
  L_c F(B)=\mathbb E_v\,u F(B\!\downarrow_v).
$$
读数只用酉共轭类，压到子空间后仍可补零。$u=0$ 时取零。对坐标列 $c=e_i$ 将下标简写为 $i$，这就恢复[单点高斯压缩](../anisotropy/palm.md#两个不同次数的正算子)。同一类中的算子两两交换，且 $L_iD_c F\le D_cL_i F$ 对 $F\ge0$ 成立。证明是先独立取各个未压缩的向量，再按出现次序正交化；交换两向量时，Gram 行列式不变，夹角正弦的平方放在第二个向量的长度平方里。

任取非负表 $c_1,\ldots,c_k$，可重复，作用在普通点上。定义
$$
       \Psi_{p,q}(B)=\det(I+B(p))\det(I+B(q)),
       \qquad s(c)=\sum_{i\ne o}c_i s_i .
$$
则对于任意复表 $p,q$，
$$
 \boxed{\quad
    \mathbb E D_{c_1}\cdots D_{c_k}\Psi_{p,q}
       = \nu\!\left[
        \prod_{l=1}^k |s(c_l)|^2
               \exp\left(\sum_i p_i\zeta_i+q_i\bar\zeta_i\right)
                              \right].
      \quad}                                                       \tag{1}
$$
左边的算子律、数域与 $k$ 及各表无关。未增加外源时，(1) 的右边也就是原来的零场图上未选方向的旋转不变量。特别 $D_i$ 每次都不改期望；把 $i$ 换成 $c$ 时，(1) 还保留压缩以后的全体平面源。将 $B(c)$ 在 $D_c$ 中归一成迹一会丢掉这个性质。

## 从有限阶到 (1)

先在[高斯行的有限阶表示](../anisotropy/wishart.md#一个随机算子族)中工作。设 $z=\zeta/\sqrt2$，$A_{o,r}=I_r$，$A_{i,r}=G_r B_i G_r^*$，$G_r$ 为 $r$ 行标准高斯。记 $P_r(A;p,q)=\det A_r(p)\det A_r(q)$，此处 $p,q$ 可以在 $o$ 非零。对 $r=0$ 读为一。所需的有限阶式是
$$
 \mathbb E D_{c_1}\cdots D_{c_k}
               \left[\mathbb E_G P_r(A;p,q)\right]
    =\frac{\nu_0[\prod_l |s(c_l)|^2\,z(p)^r\bar z(q)^r]}
                   {\nu_0|z_o|^{2r}},                               \tag{2}
$$
其中 $\nu_0$ 先不固定 $s_o$。注意方括号里的 $G$ 行在所有 $D$ 之后才取。

用[降阶的复制逼近](../inequality/compress.md#同一压缩关系)，令每点有 $m$ 行，协方差为 $(2mI+\mathcal L)^{-1}$ 按点复制，$\mathcal L$ 是图的电导 Laplace。在协方差中新增
$$
                 \sum_{l=1}^k \frac{t_l c_l c_l^{\mathsf T}}{(2m)^2}
$$
后仍按点复制。取各 $t_l\ge0$。高斯积分还原到物理点时精度改为
$$
            2mI+\mathcal L-\sum_l t_l c_l c_l^{\mathsf T}
                        +O(m^{-1}).
$$
在固定的有界参数集，行列式归一常数比趋于一，原来的独立半径平方是形状 $m+N/2$、率 $m$ 的 Gamma 型，故极限权多出 $\exp(\sum_l t_l |s(c_l)|^2/2)$。固定次数的源不改这个极限。更具体地可用[球面还原](../inequality/frame.md#还原单位球面)中的平移，平移表约为源除以 $2m$，高斯常数项趋于一，物理源多出的矩阵乘子为 $I+O(m^{-1})$。这些陈述也在原点的固定复圆盘成立，用精度的 Neumann 级数及半径平方的指数矩即可。因此取 $t_1\cdots t_k$ 系数，右边多出的是 $2^{-k}\prod_l |s(c_l)|^2$。

在两份行列式的展开中，取该系数就是各添一列，协方差按物理点为 $c_l/(2m)$ 的独立行高斯。每类列只指定一次，故列排序数与列阶乘相消。原表从 $r+k$ 阶开始，每添一列降一阶。若从 $s$ 阶降到 $s-1$ 阶，按该阶锚点合同后的矩阵 $A_{i,s}$，取协方差为 $A_s(c_l)$ 的高斯 $w$。投到 $w^\perp$，同时乘
$$
                           (2m)^{-2}|w|^4 .
$$
这正是[换锚点计算](../anisotropy/nonnull.md#无余项的锚点公式)，其中协方差由单标签的 $M_i$ 换为线性组合 $M(c_l)$。从 $s$ 阶锚点总质量换到 $s-1$ 阶时，另乘两者的比；由[复制质量 (2)](../inequality/compress.md#同一压缩关系)及
$\nu_0|z_o|^{2s}=s!/[2^s(N/2)_s]$，该比除以 $(2m)^2$ 趋于
$$
                           \frac1{2s(s+\gamma)} .
$$

这里在固定阶 $r+k$ 送 $m\to\infty$ 没有额外矩假设。具体地，先不用锚点合同，在未改权的 $M$ 表上计算。若 $W$ 是所有新列在原零空间上的坐标，已提出 $(2m)^{-1/2}$，则一份读数是在
$$
              \det\left(M(p)+\sum_l u_l W_lW_l^*\right)
$$
中取 $u_1\cdots u_k$ 的系数。它等于 $\det(W^*W)$ 乘余空间上 $M(p)$ 压缩的行列式，包括秩不足时为零。另一份用 $q$。两份相乘再积分高斯，关于有界的 $M$ 是连续有界函数。极限中才做锚点合同，利用[严格正定性](../anisotropy/nonnull.md#无余项的锚点公式)。因此前面的 $k$ 次投影及质量比可以直接在极限的高斯行表示上使用。

在该表示中，$w=G_s v$。给定 $B,v,w$ 后，投影到 $w^\perp$ 的 $G_s$ 在 $v^\perp$ 上给独立的 $s-1$ 行标准高斯。又
$$
             \mathbb E_G|w|^4=s(s+\gamma)|v|^4 .
$$
所以每次投影恰恢复 $\tfrac12D_c$，从而与物理系数比较得到 (2)。系数比较、压缩降阶和选取子列在这里都只用同一张起点图。

最后令 $p_o=q_o=1$，其它位置改用 $p_i/r,q_i/r$，再送 $r\to\infty$。物理侧按 $|z_o|^{2r}$ 改权，正对锚点方向的极限仍成立，因为新增权是有界旋转不变量。矩阵侧先取 $p,q\ge0$，对压缩后的任一固定 $B$ 展开两份行列式。虽然两份共用 $G$，仍可直接把高阶尾和交叠行的贡献去掉。对任意一阶 $j$，第一份中取 $j$ 行的主子式，其 $D_{c_1}\cdots D_{c_k}$ 权下二阶范数至多
$$
             \Big(\prod_l\|c_l\|_1\Big)\|p\|_1^j .
$$
这是 (2) 取 $r=j$、两份都用普通点的 $p$，再对 $z(p)$ 作三角不等式及 Hölder。故阶乘尾可和。固定两阶下两组行有交叠的项占比 $O(1/r)$，不交者按行独立，恢复两份 Fredholm 系数。参见[两份行列式的极限](../anisotropy/fredholm.md#从锚点到正场)。由非负系数再用 $|p|,|q|$ 即得复表。

## 真实温度步

对每条普通边 $e=ij$ 取 $c_e=(e_i+e_j)/2$，于是
$$
     |s(c_e)|^2=(1+C_e)/2,\qquad C_e=s_i\cdot s_j .
$$
令 $T=\sum_{e}D_{c_e}$，和只用普通边，不改场强。对任意 $t\ge0$，写 $f_t(B)=e^{tT}1$，按非负级数定义。由 (1)，
$$
 \begin{aligned}
       \mathbb E f_t&=\nu e^{t\sum_e(1+C_e)/2},\\
  \frac{\mathbb E e^{tT}\Psi_{p,q}}{\mathbb E f_t}
       &=\nu_{\beta+t/2}\exp\Big(\sum_i p_i\zeta_i+q_i\bar\zeta_i\Big).
 \end{aligned}                                                       \tag{3}
$$
各边也可有各自的时间。尤其在右端的实际场保持固定时，取 $t=2(\theta-\beta)$ 就到了目标温度。这里先取条件高斯压缩，再按 $f_t$ 重权，不能把 $e^{tT}$ 当成保常数的转移核。

在 (3) 的正展开中，给定 $B$，每条边抽独立的均值为 $t$ 的 Poisson 数，每份取独立的协方差 $B(c_e)$ 的向量。所有这些向量组成列阵 $W$，令 $P$ 是其张成空间正交补的投影。把原联合律按 $\det(W^*W)^2$ 重权归一，记作 $\widehat{\mathbb E}_t$。加一个新向量 $v$，取自 $B_i$ 的条件高斯，独立于 $W$。则
$$
  \boxed{\quad
        \widehat{\mathbb E}_t |Pv|^2=\nu_{\beta+t/2}X_i,
        \qquad \widehat{\mathbb E}_t |Pv|^4=1 .
       \quad}                                                       \tag{4}
$$
第二式用 $D_i$ 与 $T$ 交换且保积分。该式还给出端点积分的一条直接路线。若起点 $\beta$ 有序，对某个固定 $\theta>\beta$，能在 $t=2(\theta-\beta)$ 处控制 (4) 的二次读数在四次方改权后仍紧，就得目标温度有序。紧性只需在体积趋于无穷、随后正场趋零的一列上成立。若目标温度无序，则对每个固定 $A$，
$$
       \widehat{\mathbb E}_t[|Pv|^4\mathbf1_{\{|Pv|^2\le A\}}]
                  \le A\,\nu_\theta X_i\ \longrightarrow 0 .
$$
此时四次质量全部逃走。投影本身只能缩短向量；原向量的抽样律在 (4) 中也有改变。

## 插入次序中的一个有利项

记 $\mathbb E^\circ$ 为起点的 $(B,v)$ 律，$u=|v|^2$。同一份热列放在磁腿之后，所得的正权 $f_t(B\!\downarrow_v)$ 逐样本不超过 $f_t(B)$，因为每一个 Gram 行列式都只能减小。由 (3)、(4) 及交换顺序的角因子，
$$
 \boxed{\qquad
    \nu_{\beta+t/2} X_i
       \ \ge\ \frac{\mathbb E^\circ[u f_t(B\!\downarrow_v)]}
                          {\mathbb E f_t(B)},\qquad
       \mathbb E^\circ[u^2 f_t(B\!\downarrow_v)]=\mathbb E f_t(B).
       \qquad}                                                      \tag{5}
$$
其中第一式的差恰为
$$
       \widehat{\mathbb E}_t\left[
                |Pv|^2\left(1-\frac{|Pv|^2}{|v|^2}\right)
                                \right] .
$$
确实把 $v$ 先放时，热列 Gram 行列式与未压缩时的比是 $|Pv|^2/|v|^2$，这里列阵的满秩由无限秩及各 $c_e\ne0$ 得到。第二式也可直接用 $D_i$ 保积分。因而要排除重入还可以只看起点的测度 $u^2\,d\mathbb P^\circ$。在此测度下猜测 $1/u$ 与 $f_t(B\!\downarrow_v)$ 的正关联并不稳妥；将热算子换成单点 $D_i$ 时前者已经是非正关联，见[单点次序](../anisotropy/palm.md#两个不同次数的正算子)。这里还没有排除目标温度处 (4) 的四次质量逃走。
