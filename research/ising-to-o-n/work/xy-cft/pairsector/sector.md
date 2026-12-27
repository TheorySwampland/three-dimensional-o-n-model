# 用两只盘的相反荷消去局部平移的相位

**研究推导，待复核。** 在[第一色应力与搬运](translate.md)的条件及记号下，第一色收缩的平移公式可在**全部物理荷**上成立。取水平单位方向 $e$，按前页 (3) 取 $r'>r$ 及 $b_0,\delta>0$，则有
$$
 \boxed{\begin{aligned}
   &S_\theta(b)=\tau_\theta(S_0(b))\in\mathcal A(D_{r'}),
       \quad\|S_\theta(b)\|\le1,\quad \omega(S_0(b))\ne0,\\
   &S_\theta(b)Z=\alpha_b(Z) S_\theta(b)
                         \quad\big(Z\in\mathcal R(D_r)\big),
             \qquad 0\le b<b_0,\quad |\theta|<\delta .
 \end{aligned}}                                                     \tag{1}
$$
因而[两盘的第一色期望](../hitting/separate.md#远移及乘积真空)本身满足
$$
      \boxed{\qquad
         T_R=\pi_R^{-1}E\pi_R\quad
         \text{在 }\mathcal R(D_1)\bar\otimes\mathcal R(D_2)
         \text{ 上对充分大的 }R\text{ 恒定} .
      \qquad}                                                       \tag{2}
$$
只在磁空间上使用无界应力和能量界。证明 (1) 时允许临时添加一只远盘，再用它的相反荷消去。处理相位的关键是相同荷型的两份制备相乘，一份先取伴随，所得乘积在两盘上分别中性。

## 局部荷作用在成对的物理制备上

先取闭包正离的任意两只有界水平开盘 $D_1,D_2$。记
$$
   R_j=\mathcal R(D_j),\qquad N_j=R_j^G,\qquad
   R=R_1\vee R_2,\qquad N=R^G .
$$
$N_j,N$ 在磁空间 $\mathcal H$ 上均忠实，因为物理真空分离一只更大的盘。两盘[正距分裂](../pulserow/annular.md#两个严格分开的边界)，故 $N$ 中可对各槽分别算平移导数，取小平移时用略大的两盘。

取 $G$ 的一份出现的特征标 $\chi$。取 $X\in R_1$ 为荷 $\chi$ 的算子，$Y\in R_2$ 为荷 $\bar\chi$ 的算子。先限于严格支在各自双锥内部、对实时间及空间平移在范数中光滑的制备。它们对各自的荷空间在有界集上强星稠密。确实先用紧内双锥穷尽，在各自代数作紧群平均取出所需特征标，再用短的时空平移作光滑平均。平移同群对易，群保持每只内盘及其平移。用 $\mathcal Z_\chi$ 表这些 $Z=XY$ 的线性包。它们在 $\mathcal H$ 上保持 $\mathcal D_\infty$，因为总荷为零且迭代时间交换子有界。记 $\partial_1 Z=(\partial_e X)Y$，即仅平移**第一槽**的导数，仍取在 $\mathcal H$ 上。

选第一盘的中心为坐标原点，半径为 $r_1$。对给定的有限张表，设其第一槽严格支在 $|t|+|y|<u<r_1$。取实光滑窗 $\lambda=1$ 在 $|y|\le u+\eta$，支于 $|y|<r_1-\eta$，$g$ 支于 $|t|<\eta$、积分一，$\eta>0$ 可充分小。在磁空间取
$$
       Q=\int g(t)\lambda(y)T_{0e}(t,y)\,dt\,d^2y,\qquad
       D_1(Z)=i[Q,Z]-\partial_1 Z
                                      \quad\text{于 }\mathcal D_\infty .
                                                                    \tag{3}
$$
以下 $D_1(Z)$ 表差算子，$D_1$ 单独写时仍指第一盘。

此定义与窗无关。先固定空间窗，缩窄时间窗。两个时间窗之差有同区紧支原函数，由实时间守恒，荷之差是带 $\nabla\lambda$ 的空间流涂抹，严格类空于两个槽。再在共同足够窄的时间窗下换空间窗，其差也严格类空于两槽。对这些差，可分到有限个与两槽类空的小双锥内，用[磁应力的同区从属 (2)](shear.md#结论)及[有界磁算子的物理提升](../fixed/lift.md#连通开区的单次压缩)得到与 $Z$ 的交换。这里虽 $X,Y$ 未必保持 $\mathcal H$，$Z$ 却是两槽物理乘积的不动元，所以与各个小双锥的全部不动元在 $\mathcal H$ 上交换。$Z$ 保持图域，故也与该域上的应力涂抹交换。对任意有限张表可统一选窗，因而 (3) 线性且无表示歧义。

对 $U\in N_1,\ V\in N_2$ 同样严格紧内且平移光滑，有
$$
             i[Q,U]=\partial_e U,\qquad [Q,V]=0 .                  \tag{4}
$$
第二式仍为类空交换。第一式先由[原磁腿 Ward (4)](translate.md#单色代数内的搬运)对磁指数的有限积作短的时空平均取得。为明确延拓到所有 $U$ 的步骤，先在稍大的紧内双锥中用有界的磁指数多项式强星逼近 $U|_{\mathcal H}$，见[磁外网等于原网](../fixed/equal.md)。保留固定宽度的短时空平均，平移导数可落到平均核上，故连同所需各阶导数强收敛。这使光滑向量的像在图拓扑收敛。再让宽度趋零，利用 $U$ 的范数光滑性，得 (4)。上述证明也适用于分别中性的有限和 $U V$。

## 同一荷型上的斜对称算子

由 (3)–(4)，在共同图域中
$$
 \begin{aligned}
       D_1(U Z V)&=U D_1(Z)V,\\
       D_1(Z')^* Z+Z'^*D_1(Z)&=0
                      \qquad (Z,Z'\in\mathcal Z_\chi).
 \end{aligned}                                                       \tag{5}
$$
第一行中 $U,V$ 均可取为两盘分别中性的光滑有限积。第二行因为 $Z'^*Z$ 是两盘分别中性的有限和，且 (3) 两项都按乘积法则作用并保持伴随。伴随等式只须作光滑域上的配对。

在 $\mathcal H$ 中定义
$$
         C_\chi\sum_l Z_l \xi_l=\sum_l D_1(Z_l)\xi_l,\qquad
               Z_l\in\mathcal Z_\chi,\quad \xi_l\in\mathcal D_\infty .
                                                                    \tag{6}
$$
左端输入稠密。事实上[一只小盒内各荷的支撑 (5)](../armmotion/boost.md#用一只重叠开盒补入各荷)给
$\bigvee_X\operatorname{supp}XX^*=\bigvee_Y\operatorname{supp}YY^*=1$，
其中可分别用上述光滑制备，由有界强星逼近即知。两槽交换，故同时被一切 $Y^*X^*$ 消去的向量为零。对 $\mathcal H$ 中向量，$Y^*X^*$ 仍取值于 $\mathcal H$，得所需稠密性。由 (5) 第二行，(6) 右端同另一组输入的配对等于本组输入同另一组输出的配对取负。因此定义良好，且为可闭的斜对称算子。

其闭包从属于 $N|_{\mathcal H}$。为此任取 $W\in(N|_{\mathcal H})'$，由[对易代数的压缩 (2)](../fixed/lift.md#共同小盒)，它可取为 $(R')^G$ 中算子的限制，因 $\Omega$ 对 $R$ 循环。固定 (6) 中一组有限输入，选统一的紧内荷 $Q$。把 $W$ 作充分短的光滑时间平均 $W_\epsilon$，则 $W_\epsilon$ 保持图域，并与这组 $Z_l,\partial_1 Z_l,Q$ 交换。对 $Q$ 用其支撑的紧内余量和从属。故
$$
 C_\chi W_\epsilon\sum_l Z_l\xi_l=W_\epsilon\sum_l D_1(Z_l)\xi_l .
$$
令 $\epsilon\downarrow0$，得到 $W\oplus W$ 保闭图，对伴随亦然。此步只对每组固定输入选取时间余量，没有假设在整个开盘对易代数上可作共同的非零平滑。

另一方面，由 (5) 第一行，闭包同 $(N_1\vee N_2)|_{\mathcal H}$ 交换。先对紧内光滑算子使用 (6)，再利用其有界强星稠密性及闭图即可。由[单盘相对对易子 (2)](../fixed/chartgroup.md#一只盘上的相对对易子)，$R_j\cap N_j'=\mathbb C1$。分裂张量积中先后对两槽作正规切片，得
$$
                      N\cap (N_1\vee N_2)'=\mathbb C1 .
$$
限制到磁空间保持这个等式，由 $N$ 的忠实性即知。因而 $\overline C_\chi$ 是纯虚标量。具体对闭算子的有界变换 $C(1+C^*C)^{-1/2}$ 应用刚才的相对对易子，所得标量模严格小于一，再反解并用斜对称性即可。

## 时间反演

[物理时间反演](../fixed/inversion.md#磁层与完整模共轭) $\Theta$ 保持每只水平盘，且 $\Theta g\Theta=g^*$ 对 $g\in G$ 成立，见[伸缩与反演](../fixed/chartgroup.md#两种伸缩一致)。因为它反线性，$\Theta X\Theta$ 仍有荷 $\chi$，$\Theta Y\Theta$ 仍有荷 $\bar\chi$。它与空间平移交换，保持磁光滑能量域。在 (3) 取实偶时间窗，$\Theta Q\Theta=-Q$。确实[从欧氏实核到实时间](wightman.md#时间约定和能量块)时，混合分量带一个 $-i$，平面复共轭保留欧氏实核并反转实时间。可先在两组正热隙实磁词的配对中使用，再由图连续性延拓。

因此 (6) 的初始图在 $\Theta\oplus\Theta$ 下不变，闭包的纯虚标量也必须为实数，只能为零。证得严格的单侧 Ward 等式
$$
       \boxed{\qquad i[Q,X Y]=(\partial_e X)Y
                         \quad\text{在 }\mathcal D_\infty\subset\mathcal H .
             \qquad}                                               \tag{7}
$$
这条等式同时对前述全部允许的时间窗成立。对于小的时间移动，左边对窗参数求导，右边不变，故 $i[H,Q]$ 的相应小平移与 $XY$ 交换。

## 搬动一盘后去掉另一盘

在[单色搬运的构造](translate.md#单色代数内的搬运)中取 $r=1$，令上面第一盘为 $D_4$，第二盘为离开它的一只任意远盘。令 $X$ 是 $D_1$ 内的荷 $\chi$ 制备，这里下标表示半径。取 $Y$ 在远盘内，荷 $\bar\chi$。令 $Z(u)=\alpha_u(X)Y$，$0\le u\le b$，先取紧内光滑制备。由 (7) 及其时间窗导数，对前页的同一耗散生成元在磁空间上有
$$
                      [\tau_\theta(L),Z(u)]=Z'(u).
$$
这里 $|\theta|<1/16$，所用窗与各槽的余量仍足够。由[图域交织 (9)](damping.md#在共同图域上构造半群)，
$$
             S_\theta(b)XY=\alpha_b(X)Y S_\theta(b)
                                           \quad\text{在 }\mathcal H .
$$
两边均为同一更大盘中的有界不动元，遂在 $\mathcal K$ 相同。$S_\theta(b)$ 与 $Y$ 交换，故 $(S_\theta(b)X-\alpha_b(X)S_\theta(b))Y=0$。这一收缩及其选择完全不依赖远盘的 $Y$。再次用远盘中该荷的像支撑为一，便可去掉 $Y$。对 $X$ 撤去光滑性限制，再用紧交换群各荷算子生成整个盘代数，即得 (1)。

最后照[两盘的独立平均](translate.md#两次独立平均)的证明，保留 $\pi_R^{-1}$ 而略去 $F_G\bar\otimes F_G$，使用 (1) 代替原来的磁交织式。这样对任意两盘算子 $A,B$，两份 $T_R,T_{R+b}$ 的差在搬到同一位置后消去 $1\otimes S_\theta(b)$。在乘积真空上用第二槽时间正谱及 $\omega(S_0(b))\ne0$ 去掉收缩。乘积真空分离，再分段并用正规性即得 (2)。
