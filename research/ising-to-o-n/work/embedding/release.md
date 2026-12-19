# 逐个放开端口与中性压强的对角表示

给定有限铁磁 XY 图，取端点集 $D$，其角固定为零，其他点自由积分。把配分函数写为 $Z(D)$，整数流的端点净荷写成 $Q_i$。记
$$
 S_i(D)=\mathbb E_D Q_i^2,\qquad i\in D .
$$
仍有 $S_i(D)=\partial_{\phi_i}^2\log[Z(D)/Z(D;\phi_i)]|_{\phi_i=0}$。删除一个端口表示仅将该点的角放开积分，点和边都保留。以下结果补充[独立热核的连续插值](../ising-i/heat.md)，用逐个精确条件化替代同时改变软场。

## 两个端口

固定 $i\ne j$ 属于 $D$，记
$$
 \delta_{ij}(D)=\log\frac{Z(D)Z(D\setminus\{i,j\})}
 {Z(D\setminus\{i\})Z(D\setminus\{j\})}.
$$
设这两个点各有至多 $d$ 条邻边，各邻边耦合至多 $J_*$。其余图、其余端点数和其它边权可以任意。则
$$
 \boxed{\quad
 0\le\delta_{ij}(D)
 \asymp_{d,J_*} \operatorname{Cov}_D(Q_i^2,Q_j^2)
 \asymp_{d,J_*} S_i(D)-S_i(D\setminus\{j\}).
 \quad}                                                          \tag{1}
$$

设 $p_i=\Pr_D(Q_i=0)$，$p_{ij}=\Pr_D(Q_i=Q_j=0)$。由精确条件化，
$$
 e^{\delta_{ij}}=\frac{p_{ij}}{p_i p_j},\qquad
 S_i(D)-S_i(D\setminus\{j\})
 =-\frac{\operatorname{Cov}_D(Q_i^2,\mathbf1_{Q_j=0})}{p_j}.
                                                                    \tag{2}
$$
只改变一个角使哈密顿量变化至多 $2dJ_*$，故 $p_i,p_j\ge e^{-2dJ_*}$。

### 双定向与配对

沿用[整数电流的双定向](../continuity/cumulant.md)。合并两份流，给定带编号的无向重图 $M$，和向与差向是两套独立同律定向，均只在内点平衡。以 $W_i$ 表示和向在端点 $i$ 的净量，以 $\mathbb E_M$ 表示给定 $M$ 后的期望。给和向各内点均匀配对进口、出口，所有端点不配对。忘去方向后，每段可独立选择两种方向。写 $N_{ij}$ 为连接这两端点的段数，$N_i$ 为从 $i$ 到其它端点的段数，同端段不计。设
$$
 R_{ij}=\mathbb E_M N_{ij}=-\mathbb E_M W_i W_j .
$$
用两份独立样本的差乘积表示协方差，对每份差使用和、差角公式，得
$$
 \begin{aligned}
 2\operatorname{Cov}_D(Q_i^2,Q_j^2)&=\mathbb E R_{ij}^2,\\
 -\operatorname{Cov}_D(Q_i^2,\cos(2b Q_j))&=
 \mathbb E\big[\mathbb E_M W_i\sin(b W_j)\big]^2,\\
 \operatorname{Cov}_D(\cos(2a Q_i),\cos(2b Q_j))&=
 2\mathbb E\big[\mathbb E_M\sin(a W_i)\sin(b W_j)\big]^2 .
 \end{aligned}                                                      \tag{3}
$$
各行右端的外层期望作用在平方上，$R_{ij}$ 是重数的函数。取 $a,b$ 在 $[0,\pi/2]$ 上独立均匀积分，后二式左端分别成为 (2) 中的负协方差和 $p_{ij}-p_i p_j$。

暂固定一套无向配对，取方向均值。第二行内读数成为
$$
 -N_{ij}\sin b\,(\cos b)^{N_j-1},
$$
第三行内读数成为
$$
 \tfrac12(\cos a)^{N_i-N_{ij}}(\cos b)^{N_j-N_{ij}}
 \left[(\cos(a+b))^{N_{ij}}-(\cos(a-b))^{N_{ij}}\right].
$$
当 $N_{ij}=0$，两式均为零。其绝对值分别至多 $N_{ij}\sin b$ 和 $N_{ij}\sin a\sin b$。这已给出 (1) 中两种差量对应的上界。若 $a,b\in[\pi/16,\pi/8]$ 且两端总半边数至多 $L$，两式均非正，绝对值均至少为 $c_L N_{ij}$。这里利用 $\cos(a+b)\ge\cos(\pi/4)>0$ 及幂差展开。故在总半边数受限的 $M$ 上，求配对均值没有抵消。

### 碰撞权下的端点次数

以下说明可以固定 $L=L(d,J_*)$ 使上述受限部分至少保留 $\mathbb E R_{ij}^2$ 的一半。只需处理该期望非零的情形，按权 $R_{ij}^2$ 偏置 $M$ 的概率。对每条碰到 $i$ 或 $j$ 的边 $e$，有
$$
 \mathbb E_{\rm bias}\big[(M_e-4)_+(M_e-5)_+\big]\le (2J_e)^2.   \tag{4}
$$

具体看固定重数 $m$ 的系数。令 $I_m(\phi)$ 为每边 $\cos(\theta_x-\theta_y)^{m_e}$ 乘积的内角积分，端角给 $\phi$。无向底图权正比于
$\prod_e(2J_e)^{m_e}/m_e!$ 乘 $I_m(0)^2$。端角求导给
$\partial_i\partial_j I_m(0)=I_m(0)R_{ij}$；若没有合格定向，两边取零。故偏置后只须把 $I_m(0)$ 换为 $\partial_i\partial_j I_m(0)$。

在每一份导数中，分别给 $i,j$ 选一个关联边副本求导。若选同一副本，则它是直接的 $ij$ 边，混合导数为一。若选不同副本，遇到两端均固定的边时单次导数为零，其他选中的边各给邻居角的正弦。所有未标边作实坐标展开，积分项为零或非负偶矩。两份导数合计至多标四个副本。在边 $e$ 上删有序的两个未标副本，它们在两份中均只给余弦或常数，因为 $e$ 触及固定端点。删除偶次幂不减积分，故新权总和可上界原权乘可删数。反向插回时有 $m_e(m_e-1)$ 种位置，抵消这条边的阶乘比，仅余 $(2J_e)^2$。求和即得 (4)。这和[局部强场的删边技巧](../ising-i/face.md#正项与局部次数)一样只需控制观测所在端点。

由 (4) 得两端总半边数在偏置律下有一致有限期望。取足够大的 $L$，(3) 在上述角区间的积分即给两种差量的下界，结合 (2) 和 $p_i,p_j$ 的下界得到 (1)。证明也涵盖端点相邻的情形。

## 一整板的望远镜化

取不交顶点集 $A,B$，以及可空的背景端点集 $D_0$，与前两者都不交。记
$$
 \mathcal D(A,B)=\log\frac{Z(D_0\cup A\cup B) Z(D_0)}
 {Z(D_0\cup A) Z(D_0\cup B)} .
$$
给 $A=\{i_1,\ldots,i_a\}$ 任意排序，写 $A_l=\{i_l,\ldots,i_a\}$。若 $A,B$ 上各点满足上述统一局部条件，则

$$
 \boxed{\quad
 \mathcal D(A,B)\asymp_{d,J_*}
 \sum_{l=1}^a \left[
 S_{i_l}(D_0\cup A_l\cup B)-S_{i_l}(D_0\cup A_l)
 \right].
 \quad}                                                          \tag{5}
$$

事实上，对 $B$ 也排序成 $j_1,\dots,j_b$，令 $B_k=\{j_k,\dots,j_b\}$。由对数比的两次望远镜化，
$$
 \mathcal D(A,B)=
 \sum_{l,k}\delta_{i_lj_k}(D_0\cup A_l\cup B_k).
$$
逐项用 (1)，固定 $l$ 后将 $k$ 求和，便得 (5)。这一步可以刻意选择先稀疏后稠密的次序，也可以作均匀随机排序。所有比较常数都不依赖次序。

特别地，把 $A,B$ 选为[两平板](../ising-i/heat.md#两组热核)且 $D_0$ 为空，(5) 右侧只需依次处理一个平板上的单点端角曲率，另一个平板始终完整地钉住或完整地放开。若把每个顶点从其所在层独立以概率 $p$ 留为固定端点，写 $A(p)$ 为保留集合，则任取 $i\in A$ 时用 $A^{(i)}(p)=\{i\}\cup A(p)$。给各顶点独立均匀优先级，按优先级递增放开并对当前优先级条件化，可得同一比较的积分形式
$$
 \mathcal D(A,B)\asymp
 \int_0^1\sum_{i\in A}\mathbb E\left[
 S_i(D_0\cup A^{(i)}(p)\cup B)-S_i(D_0\cup A^{(i)}(p))
 \right]dp .
$$

逐点增量矩阵 $L_{D\setminus j,D\setminus j}-L'$ 是半正定且逐项非负，见 (3) 第二式将 $W_i^2$ 改成 $W_i W_k$ 后的乘积形式；固定 $b\in[0,\pi/2]$ 时两个内读数同号。由此 (5) 考察的是释放整个 $B$ 时的对角改变量。对一个给定的剩余集合 $A_l$，全部 $A_l$ 上的改变量之和还包括非对角项，总和是两组间的角曲率（无背景端点时）。当 $A_l$ 很大时，若能排除改变量的对角集中，便可能得到比总和小的压强代价。此处尚未证明临界点所需的一致控制。
