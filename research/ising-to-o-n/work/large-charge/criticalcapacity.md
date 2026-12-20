# 坏尺度上的固定幂容量与正源删点

**研究稿，待复核。** 取三维最近邻零场 XY 的自由态磁化率阈值 $\beta_\chi$，$G(x)=\langle s_0\cdot s_x\rangle$，$X_R=\sum_{Q_R}G$，$\mathcal B_R=\sum_{Q_R}G^2$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。本页把[正源障碍](positiveobstacle.md)和[占盒容量](boxcapacity.md)合成一个二分。特别地，命盒估计可损失一个半径比的对数，甚至再损失一个迭代对数。两支尚未排除。

令 $H=\{x_1>0\}$，$\vartheta$ 为关于格点面的反射。任意固定非零非负源 $w(t,z)=b(t)c(z)$，两因子分别为 $(0,\infty),\mathbb R^2$ 上的非负紧支光滑函数。格点取样记 $w_R(x)=w(x/R)$，其他函数相同。用计数内积，记
$$
 E(u)=\int_{[-\pi,\pi]^3}\frac{|\widehat u(p)|^2}{\widehat G(p)}
                          \frac{dp}{(2\pi)^3},\qquad
 G^-_{xy}=G(x-y)-G(x-\vartheta y)\quad(x,y\in H).
$$

## 结论

假设 $\sup_R R^3\mathcal B_R/X_R^2=\infty$。则存在闭长方体 $K\Subset H$（连续空间），$\operatorname{supp}w\subset\operatorname{int}K$，$\epsilon>0$，二进半径 $R=2^J\to\infty$ 及 $m_R\to\infty,\ m_R\le J$，使
$$
 \frac{X_R^2}{R^3\mathcal B_R}\to0,\qquad
 X_{R/2^k}\ge c\,2^{-3k/2} X_R\qquad(0\le k\le m_R).                 \tag{1}
$$
$K,\epsilon,c$ 均与列中半径无关。记 $K_R=RK\cap\mathbb Z^3$。在包住 $K_R$ 及其镜像的充分大反射对称自由盒上，按[单份折叠](../sector/fold.md)取 $t$，定义
$$
 A=\{x\in K_R:t_x<1\},\qquad D=K_R\setminus A .
$$
$G^D$ 是仅保留 $D$ 上最近邻边的自由二点，向外延零。令 $\mathcal Q_k$ 为连续空间内边长 $2^{-k}$ 的半开二进立方分割，$N_k$ 为与 $A/R$ 相交的盒数，记
$$
                    p_{R,k}=2^{-3k}\mathbb E N_k .
$$
它与 $K$ 上的平均命中概率在常数因子内可比。先固定半径，取有限集 $K_R$ 上的指示向量 $\mathbf1_A$ 在自由盒穷竭下的任意分布极限，避免把不连续函数代入 $t$ 的弱极限。下面两项至少有一项成立，均允许取子列。

**命盒概率大。** 有与尺度无关的 $C$ 使
$$
                  \sum_{k=0}^{m_R}\frac{2^{-3k/2}}{p_{R,k}}\le C .    \tag{2}
$$
更强地，以一致正概率，$A/R$ 上存在概率测度 $\mu$，满足
$$
        \sum_{k=0}^{m_R}2^{3k/2}
           \sum_{B\in\mathcal Q_k}\mu(B)^2\le C .                    \tag{3}
$$

**一个正源给出严格的删点反例。** 有确定集 $A_R\subset K_R$，$D_R=K_R\setminus A_R$，及非负格点势 $u_R$ 支于 $D_R$，使
$$
 \boxed{\quad
 \frac{2X_R\langle w_R,u_R\rangle-X_R^2 E(u_R)
               -\langle w_R,G^{D_R}w_R\rangle}{R^3 X_R}
           \ge\epsilon .\quad}                                      \tag{4}
$$
而且可以要求 $0\le u_R\le v_R$，其中 $v$ 是固定非负紧支光滑函数，$\operatorname{supp}v\subset K$，并有
$$
 \frac{X_R}{R^3} C_+(A_R)\to0,\qquad
 \frac{X_R}{R^3} E(v_R-u_R)\to0 .                                   \tag{5}
$$
$C_+$ 是全格二点的正容量。若第一支沿任何子列都不成立，则可在每个充分大的列中半径上从概率一致正的样本中选取 (4) 的删点集。

## 同时选择纪录和向内下界

沿用[正源障碍 (2)–(4)](positiveobstacle.md)的高斯加权和 $S_R\asymp X_R$，记 $D_i^*=2^{-3i} S_{2^i}^2,\ B_i=\mathcal B_{2^i},\ a_i=D_i^*/B_i$。该文给出 $B_{i+1}-B_i\le C D_i^*$，临界折叠下界给 $B_i\to\infty$。从 $a_i$ 一次很小的历史新低出发，固定 $0<\delta<1$，只要下一项小于当前的 $1-\delta$ 倍就再走一步。不会一直走下去，否则 $\sum_i a_i<\infty$，由增量界 $B_i$ 有界。停止在 $j$ 时仍为历史新低，且 $a_{j+1}\ge(1-\delta)a_j$。

令新低趋零，$\delta\downarrow0$。对每个固定 $l$，有 $a_{j-l}\le C_l a_j$，故 $B_{j-l}/B_j\to1$。取 $J=j-1$，则 $\limsup S_{2R}/S_R\le\sqrt8,\ \liminf S_{4R}/S_{2R}\ge\sqrt8$。可取 $m_R\to\infty$ 使 $B_{J-m_R}\ge B_j/2$，于是对 $0\le k\le m_R$，
$$
 D^*_{J-k}\ge a_j B_{J-k}\ge D^*_j/2 \gtrsim D^*_J.
$$
这正给出 (1)。再由正源障碍，取子列后可固定一个 $v\ge0$ 及 $\epsilon>0$，使
$$
  2X_R\langle w_R,v_R\rangle-X_R^2 E(v_R)
       -\langle w_R,G^-w_R\rangle\ge 4\epsilon R^3 X_R .             \tag{6}
$$
取 $K$ 的内部包住 $v,w$ 的支撑。

## 固定幂容量

不能把 (1) 的下界逐项差分。这里对支于 $K_R$ 的任意正测度 $\lambda$ 证明
$$
 \boxed{\quad
 \langle\lambda,G\lambda\rangle\ge
 c_K\frac{X_R}{R^3}
     \sum_{k=0}^{m_R}2^{3k/2}\sum_{B\in\mathcal Q_k}
                       \lambda(RB)^2 .\quad}                        \tag{7}
$$
记 $r_k=2^{-k}R$，$P_r$ 为 $Q_r$ 上均匀概率。用 (1) 的几何下界自身作权，则
$$
 X_R\sum_{k=0}^{m_R}2^{-3k/2}|\widehat P_{r_k}(p)|^4
      \ \lesssim\  \widehat G(p) .
$$
令 $l=\max(1,\lfloor1/|p|_\infty\rfloor)$。在 $r_k\le l$ 的区间权重之和由首项控制，在 $r_k>l$ 上用 $|\widehat P_{r_k}|\lesssim l/r_k$，由末项控制。前者至多 $CX_l$，后者由 (1) 与滑动上界 $X_r\lesssim(r/l)^2 X_l$ 也至多 $CX_l$。用[频率比较](../infrared/scale.md)即可。积分时 $P_r^{*4}$ 非负且在 $Q_r$ 至少为 $cr^{-3}$，保留同盒项就得到 (7)。

置 $Z_R=(X_R/R^3) C_+(A)$，其中
$$
 C_+(A)^{-1}=\min_{\lambda\ {\rm 为}\ A\ {\rm 上概率}}
                                    \langle\lambda,G\lambda\rangle .
$$
空集取容量零。由 (7) 在 $k=0$ 得 $Z_R\le C_K$。只要有某个 $\eta>0$ 使 $\Pr(Z_R\ge\eta)\ge\eta$ 沿子列成立，取极小测度并缩放即得 (3)。在此事件上用同盒 Cauchy–Schwarz 得 $\sum_k 2^{3k/2}/N_k\le C_K/\eta$。在该事件上取条件期望并用 Jensen 不等式，便有
$$
 \sum_k\frac{2^{3k/2}}{\mathbb E N_k}\le C_K/\eta^2 .
$$
这就是 (2)。

(3) 还有一个几何推论。选择任意满足 (3) 的样本列，若 $A/R$ 按 Hausdorff 距离收敛到紧集 $F$，则 $F$ 必支撑有限 $3/2$ 次 Riesz 能量的概率测度。事实上 $|x-y|_\infty\le2^{-k}$ 的点对在同盒或相邻盒中，故其质量至多为该层盒质量平方和的 $27$ 倍。对任意固定层数先用开集 $|x-y|_\infty<2^{-k}$ 取测度弱收敛子列的极限，再对层数用单调收敛，即有
$$
             \iint |x-y|_\infty^{-3/2}\,d\mu(x)d\mu(y)<\infty .
$$
因此 $F$ 甚至不能有 $\sigma$ 有限的 $3/2$ 维 Hausdorff 测度。确实几乎处处 $\mu(B(x,r))/r^{3/2}\to0$，由有限势的局部积分即得。对任意有限 Hausdorff 测度子集，限制到上述比值在 $r<1/n$ 一致小于 $\delta$ 的点，用任意充分细覆盖，每个相交的覆盖集取交点作球心并以两倍直径作半径，得到质量至多为常数乘 $\delta$ 和该子集的 Hausdorff 测度。先令 $n\to\infty$ 再令 $\delta\downarrow0$ 即可。

## 小容量时的正源损失

余下情形 $Z_R\to0$ 依概率成立。由[折叠 (2)](../sector/fold.md)和 Ginibre 单调性，
$$
  \mathbb E\langle w_R,G^D w_R\rangle
       \le \langle w_R,G^-w_R\rangle .                               \tag{8}
$$
因为 $D$ 上 $t=1$，在其余点再削弱到零只会使非负源二次型减小。用 (6) 可见把 (4) 中的 $u_R$ 暂时换成 $v_R$，所得随机变量的均值至少为 $4\epsilon$。该量有一致上界，直接由 $2R^{-3}\langle w_R,v_R\rangle\le C$ 可知。故其至少为 $2\epsilon$ 的概率有一致正下界。

可在此事件中选出 $Z_R=o(1)$ 的样本，所保留的事件概率仍有一致正下界。对每个样本按[非负纠正 (2)](boxcapacity.md)取 $u_R$，得 (5)。因 $X_R E(v_R)/R^3=O(1)$ 且 $\langle w_R,Gw_R\rangle=O(R^3X_R)$，对能量与线性项分别作 Cauchy–Schwarz 得改动为 $o(1)$，故 (4) 成立。证毕。

## 可承受的损失

若能对上述 $K$ 在每个固定的大 $k$ 证明
$$
       \limsup_{R\to\infty}p_{R,k}\le C 2^{-3k/2} L(k),
       \qquad \sum_{k\ge1}L(k)^{-1}=\infty ,                        \tag{9}
$$
则先对固定有限多项使用 (2)，再令项数趋于无穷即可排除第一支。允许 $L(k)=(1+k)\log(2+k)$。这里的 $k$ 为半径比的二进对数。也可只在倒数和发散的子集上证明。已有[折叠命盒 (2)](foldbox.md)有绝对尺度的对数与幂律包络常数，不能代入 (9)。

若能再排除 (4)–(5)，就得到全尺度平方泡图比较。后一个目标只需在容量趋零的确定性孔集上控制一个固定正源，允许归一化后的 $o(1)$ 误差。[方格反例](signedfailure.md)表明不宜把它放大成一般图上的有符号矩阵序。上述二分没有给出任一支的无条件排除。
