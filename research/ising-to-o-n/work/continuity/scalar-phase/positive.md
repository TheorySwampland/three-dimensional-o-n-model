# 混号 Ising 外场的协方差差是完全正矩阵

在有限图上取铁磁 Ising 模型，权为
$$
 \exp\!\left(\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j
                       +\sum_i h_i\sigma_i\right),\qquad J_{ij}\ge0 .
$$
用 $m(h),C(h)$ 记均值向量和截断协方差矩阵，$C(h)_{ij}=\langle\sigma_i\sigma_j\rangle_h-m_i(h)m_j(h)$。实对称矩阵称为**完全正**，若可写成有限多个逐项非负实列向量的外积之和。以下记此锥为 $\mathcal C$。

**定理。** 任意两张实场表满足 $H_i\ge |h_i|$ 时，
$$
               \boxed{\qquad C(h)-C(H)\in\mathcal C .\qquad}          \tag{1}
$$
这同时给出逐项序和半正定序。原图不要求平移不变，允许任意强度的非负边。证明只用单点条件律和非负矩阵运算。后文说明其在[给定振幅的符号核](../../embedding/association/split.md)中的应用。

## 预备

$\mathcal C$ 在加法、乘非负常数、补零行列以及 $D\mapsto TDT^{\mathsf T}$ 下保持，最后一项要求 $T$ 逐项非负。这些性质都直接作用于外积中的向量。该锥中矩阵的每一列非负。

任意实场下，各个 $C(h)_{ij}$ 非负。这里给出有限图归纳。小一顶点的图上若已知结论，则在该图上增大外场会使各点均值不减，由沿线段积分其导数即得。固定一个顶点 $v$，令其自旋分别为正和负，其余点的场差是逐项非负的 $2J_{vi}$。于是两种条件均值向量的差非负。它乘上 $2p(1-p)$ 即为原模型协方差的第 $v$ 列，其中 $p$ 是 $\sigma_v=1$ 的概率，两个条件向量均包括 $v$ 自己。单点情形直接成立，归纳完毕。由此和反号对称，$H\ge |h|$ 意味着
$$
              -m_i(H)\le m_i(h)\le m_i(H).
$$

记 $e$ 为位置 $v$ 的单位向量。给定任意一份原场，省略场参数，写 $x=m_v$，$C^+,C^-$ 为钉住 $\sigma_v=1,-1$ 后的协方差，均在第 $v$ 行列补零。则
$$
 C=\frac{1+x}{2}C^+ +\frac{1-x}{2}C^-+
                  \frac{(Ce)(Ce)^{\mathsf T}}{1-x^2}.              \tag{2}
$$
这是全协方差公式，因为钉正与钉负的条件均值差为 $2Ce/(1-x^2)$。所有场和耦合先取有限值，所以 $-1<x<1$。

在 $v$ 加正场 $t>0$，置
$$
 c=\tanh t,\qquad
 \lambda_x=\frac{1-c}{1+cx},\qquad
 a_x=\frac{c(1-c)}{(1+x)(1+cx)^2}.
$$
新律为原律与钉正律按 $\lambda_x,1-\lambda_x$ 混合。事实上，负号概率乘上 $\lambda_x$，给定任一符号的条件律都不变。钉正均值与原均值的差为 $Ce/(1+x)$。故加场后的协方差恰为
$$
 C_t=\lambda_x C+(1-\lambda_x)C^+
                       +a_x(Ce)(Ce)^{\mathsf T}.                     \tag{3}
$$
末项系数也即 $\lambda_x(1-\lambda_x)/(1+x)^2$。

## 同时加场

对顶点数作外层归纳，空图无事可证。假设小一顶点的图上 (1) 已成立。在当前图上写
$$
           H=u+w,\qquad h=u-w,\qquad u,w\ge0 ,
$$
对 $u$ 的正支撑大小再作归纳。$u=0$ 时两场相反，协方差相同。以下把已得到结论的两场记为 $h,H$，在 $v$ 同时加 $t>0$。每步可取 $u_v=0$，从而覆盖全部情形。

记
$$
 \begin{aligned}
 D&=C(h)-C(H),\qquad d=De,\qquad b=C(H)e,\\
 x&=m_v(h),\qquad y=m_v(H),\qquad d_v=y^2-x^2 .
 \end{aligned}
$$
由内层归纳 $D\in\mathcal C$，故 $d$ 逐项非负。预备结论给出 $b\ge0,\ |x|\le y$ 及 $\lambda_x\ge\lambda_y$。下面两个矩阵都完全正，
$$
 D^+=C(h)^+-C(H)^+,\qquad U=C(H)-C(H)^+ .                            \tag{4}
$$
第一项在删去 $v$ 的图上比较 $h_i+J_{vi}$ 和 $H_i+J_{vi}$，直接用外层归纳。第二项由 (2) 等于
$$
 U=\frac{1-y}{2}\big(C(H)^--C(H)^+\big)
                              +\frac{bb^{\mathsf T}}{1-y^2}.
$$
此处比较的场为 $H_i-J_{vi}$ 和 $H_i+J_{vi}$，仍可用外层归纳。

两次使用 (3)，得
$$
 \begin{aligned}
 D_t&=C(h+te)-C(H+te)\\
 &= (1-\lambda_x)D^+ +(\lambda_x-\lambda_y)U\\
 &\quad+\lambda_x D+a_x(d+b)(d+b)^{\mathsf T}-a_ybb^{\mathsf T}.
 \end{aligned}                                                       \tag{5}
$$
关键在最后一行。令
$$
 M=\lambda_xD+a_x dd^{\mathsf T},\qquad
 L=\lambda_x+a_xd_v,\qquad T=I+\frac{a_x}{L}b e^{\mathsf T}.
$$
$M$ 完全正，$L>0$，$T$ 逐项非负。由 $Me=Ld$，直接乘开可将 (5) 改写为
$$
 \boxed{\quad
 D_t=(1-\lambda_x)D^+ +(\lambda_x-\lambda_y)U
       +TMT^{\mathsf T}
       +\left(\frac{a_x\lambda_x}{L}-a_y\right)bb^{\mathsf T}.
 \quad}                                                             \tag{6}
$$
最后的系数非负。事实上
$$
 \frac{a_x\lambda_x}{L}
  =\frac{c(1-c)}{(1+cx)\,[\,1+(1+c)x+c y^2\,]}
  \ \ge\
   \frac{c(1-c)}{(1+y)(1+cy)^2}=a_y .
$$
方括号等于 $(1+x)(1+cx)+c(y^2-x^2)>0$。两个分母因子都随 $x$ 递增，故可同时取 $x=y$ 得到下界。由 (4)、(6) 完成两层归纳。

## 有限图上的后果

每步还给出定量下界。例如原两场在 $v$ 的均值为 $x<y$ 时，
$$
       D_t-\frac{\lambda_x-\lambda_y}{1-y^2}\,bb^{\mathsf T}
                                                    \in\mathcal C.   \tag{7}
$$
这里只保留 (4) 中 $U$ 的一项。在正耦合连通图上，若 $h$ 既不等于 $H$ 也不等于 $-H$，则 (1) 的每个条目都严格正。确实，可选 $u_v>0$ 这一步最后做，且 $w$ 某处严格正。删去这一步后 $y>x$，并且 $b$ 逐项严格正。用 (7) 即得所述结论。所用严格单调性也可在预备部分的归纳中得到。对 $i\ne v$ 选一条从 $v$ 到 $i$ 的正耦合简单路，删去 $v$ 后路径上第一点的场严格上升，沿余下路径由小图的严格正协方差传到 $i$。一个点的方差始终严格正。

另一个后果是对非负场 $H$ 和任意逐项非负方向 $q$，
$$
              -\left.\frac{d}{dt}C(H+tq)\right|_{t=0}
                                               \in\mathcal C.         \tag{8}
$$
取 $t\downarrow0$ 的差商即得。这里用到有限阶完全正锥闭。具体地，$k$ 阶矩阵可在分解中只保留至多 $k(k+1)/2$ 个外积。超过时取非平凡线性关系，适当减去它的一倍，使全部系数仍非负而至少一项消去。各向量长度平方之和等于迹，于是对收敛矩阵列可逐项取子列。特别地，固定一个点的磁化作为全部非负场的函数，其 Hessian 的负矩阵完全正，因磁化和协方差分别是对数配分的一阶、二阶导数。

## 冻结振幅后的非平稳核

在任意可数局部有限图上给定非负边强，$P$ 是零场正边界极限，$K$ 是同一规格下沿确定外符号的有限盒极限。对任一有限点集 $F$，
$$
            \boxed{\quad
                 (C_K-C_P)|_{F\times F}\in\mathcal C .
                            \quad}                                   \tag{9}
$$
在有限盒中，外部固定符号所生的场逐点被全正外符号所生的场支配，故 (9) 由 (1) 和闭性直接得到。对极端态，沿其典型外符号的有限更新由逆鞅收敛到原态，故亦满足 (9)。

对一般混合态，先给定外符号后用 (1) 再平均，得到条件协方差的平均减去同盒正边界协方差仍完全正。但全协方差还包含条件均值向量的协方差，它只保证半正定。因此对任意混合态上述证明只给出半正定序。若图有两个互不相连且各有非零磁化的分量，将两分量的正负边界态取相反定向，再对共同反号等概率混合。两个分量之间的截断协方差即为负数，而正边界下为零。

在非平稳 XY 纯态中，[给定振幅和符号尾](../../embedding/association/split.md#符号的极端条件核)恰好产生上述固定外符号可逼近的极端符号核。因此无需任何空间平移假设，(9) 对每种颜色成立。

对一个这样的 $K$，记 $m_i=K(\sigma_i)$，$M_i=P(\sigma_i)$。若每个 $M_i>0$，置
$$
 z_i=m_i/M_i,\qquad \Delta_{ij}=P(\sigma_i\sigma_j)-K(\sigma_i\sigma_j).
$$
则存在同一概率空间上的非负平方可积函数 $f_i$，使得
$$
 \boxed{\qquad
 1-\frac{\Delta_{ij}}{M_i M_j}=z_i z_j+\int f_i f_j,\qquad
                         \int f_i^2=1-z_i^2 .
 \qquad}                                                            \tag{10}
$$
在每个有限窗上，右侧余核就是按 $M_i M_j$ 归一的 (9)。为同时选取全图的函数，给点编号 $i\ge1$，用 $w_i=2^{-i}$。在前 $n$ 点上取非负向量分解 $\sum_l b_l b_l^{\mathsf T}$。给第 $l$ 项质量 $\rho_l=\sum_{i\le n}w_i b_l(i)^2$，读数为 $b_l(i)/\sqrt{\rho_l}$，删去零质量项。在其余点读零。因各对角元至多一，可在零向量补足单位质量。所有坐标取值均在 $[0,w_i^{-1/2}]$ 中，故在这个紧乘积空间上取一个概率弱聚点即可同时实现 (10)。

在[单位球表示](../../embedding/association/hessian.md#两色力矩的向量读数)中因而可以取 $p_i=(z_i,f_i)$，除第一坐标外全部非负。例如任意有限实数列 $a_i$ 满足
$$
 \left\|\sum_i a_i f_i\right\|_2^2
   =\sum_{ij}a_i a_j\frac{(C_K-C_P)_{ij}}{M_i M_j}.
$$
更一般地，若实对称阵 $B$ 对所有逐项非负向量 $a$ 满足 $a^{\mathsf T}Ba\ge0$，则
$$
               \sum_{ij} B_{ij}\frac{(C_K-C_P)_{ij}}{M_i M_j}\ge0       \tag{11}
$$
对每个有限窗成立，按外积逐项使用假设即可。(10) 仍有一个带符号的坐标。它尚未排除非平移不变的 XY 界面态。
