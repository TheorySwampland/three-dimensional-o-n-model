# 随机抽点的角密度幂及全部交换荷

取三维最近邻临界 XY 的全空间自由态，点积核为 $G$。记 $N=R^3$、$X=X_R=\sum_{Q_R}G$，在固定有界长方体按 $R$ 放大后的格点中独立抽点，概率表为 $P=\operatorname{diag}(p_i)$，$0\le p_i\le T/X$，$T$ 固定。$S$ 表示抽到的集合。假设
$$
   X_s/X\le C_0(s/R)^{3/2}\quad(1\le s\le R),\qquad
   X/\sqrt N\to\infty,                                              \tag{1}
$$
且沿该列方差定标磁场所有子列极限均高斯。固定整数 $d\ge2$，置 $b=d-1$，
$$
              C=P^{1/2} G P^{1/2},\qquad
              J_{ac}=\mathbf1_{\{a\ne c\}}\quad(1\le a,c\le d).
$$
令 $f_S$ 为真实自旋在 $S$ 上相对于独立 Haar 概率 $m_S$ 的密度。[真实似然](../posterior/likelihood.md)控制从真实分布看到的对数密度。本页问它的高次幂，允许由罕见角度或罕见集合贡献质量。

## 极点内

假设 $b\|C\|_{\rm op}\le1-\epsilon$，$\epsilon>0$ 固定。有
$$
   Z_d(S)=\int f_S^d\,dm_S,\qquad
   D_d(C)=\det(I-J\otimes C)^{-1}
           =\frac1{\det(I-bC)\det(I+C)^b},
$$
$$
         \boxed{\qquad
         \mathbb E_S\left|\frac{Z_d(S)}{D_d(C)}-1\right|\to0 .
                \qquad}                                            \tag{2}
$$
所以将抽点概率按 $Z_d(S)$ 倾斜后归一化，所得点集概率与原概率在总变差下趋近。这并不要求 $\operatorname{tr}C^2$ 有界。$d=2$ 时即 $\det(I-C^2)^{-1}$。

在[相认展开 (5)](identify.md)中，给各点的荷取零和向量 $q_i\in\mathbb Z^d$，未抽中点置零。按展开质量归一化。下述两个结论分别给定抽中集合，以及把集合也按 $Z_d(S)$ 倾斜后积掉。

* 给定 $S$，写 $W_S=G_{SS}-I_S$。以趋一概率有 $b\|W_S\|<1$，使用强度 $\sum_{j\ge2}\operatorname{tr}((J\otimes W_S)^j)/j$ 的独立 Poisson 圈，在每个位置将换层的入出记为净荷。所得荷表与真实展开的总变差距离依概率趋零。
* 先对 $S$ 和展开一起求和，再用 $\mathbb E Z_d(S)$ 归一化。所得荷表概率在总变差下趋近同样的圈规则，用 $C$ 取代 $W_S$。

圈规则将每一项迹按位置及层号展开，见[有向圈](link.md#高斯匹配和圈)。在上述两种意义下，以趋一概率每个位置非零时都只在两层各带一枚异号腿。两种圈律位于不同的空间尺度上，第一种保留实际点集。

## 抽点矩阵

按[随机子图的迹估计](../posterior/subgraph.md#随机矩阵的迹)，该处的 $K$ 直接取 $G$，$B$ 取 $C$，有
$$
          \operatorname{tr} W_S^k-\operatorname{tr} C^k
                        =o_{\mathbb P}(1)\qquad(k\ge2\text{ 固定}). \tag{3}
$$
所用的核界如下，$\zeta=(X/N)\log(2R)$，
$$
   \max_i\sum_j p_j G_{ij}^2=O(\zeta),\qquad
   \max_i\sum_j G_{ij}^4=O(1),\qquad
   \operatorname{tr}C^2=O(\log(2R)),\qquad
   \operatorname{tr}C^3=O(1).
$$
由 (1) 的逐壳求和、$G(x)\lesssim(1+|x|)^{-1}$ 和[宏观核的三重卷积界](link.md#高斯匹配和圈)得到。不用高斯极限。特别地，对任一满足上界的概率表，
$$
 \mathbb E\sum_{i\in S} r_i(S)^2
       \le C_T\big(N/X^2+(X/N)\log^2(2R)\big)\to0,\qquad
         r_i(S)=\sum_{j\in S\setminus\{i\}}G_{ij}^2.                 \tag{4}
$$
这里先把平方中两个下标相同的项分出。$X\lesssim R^2$ 保证第二项趋零。

取足够大的固定偶数 $k$，以 $b^k\operatorname{tr}C^k\le C_{d,T}(1-\epsilon)^{k-4}$ 和 (3) 控制最大特征值。故可固定 $\rho_0<1$，使 $b\|W_S\|\le\rho_0$ 以趋一概率成立。由四次迹有界及此谱隙可截断对数展开，得到
$$
                \log D_d(W_S)-\log D_d(C)=o_{\mathbb P}(1).          \tag{5}
$$
只有次数至少二的迹，因 $J$ 的迹为零。

## 每个位置至多一条连接

给 $B=C$ 或 $W_S$，在 $b\|B\|\le\rho_0<1$ 上用上述圈概率。记 $u_i=(B^2)_{ii}$。位置 $i$ 的平均访问数至多 $C_{d,\rho_0} u_i$，因为标一处后消去 $1/j$，$j\ge2$ 时 $|(B^j)_{ii}|\le\|B\|^{j-2}u_i$。分属不同圈而同址的访问对，其平均个数至多 $C_{d,\rho_0}\sum_i u_i^2$。对同一圈标两个不同位置，按两段正长度 $j,k$ 求和，其同址有序对的平均个数为
$$
     \sum_{j,k\ge1}\operatorname{tr}J^{j+k}
              \sum_i (B^j)_{ii}(B^k)_{ii}
         \le C_{d,\rho_0}\sum_i (B_{ii}+u_i)^2 .
$$
对 $W_S$ 用 (4)。对 $C$ 用 $C_{ii}=p_i$、$u_i\le O(\zeta)p_i$、$\sum p_i^2=o(1)$。所以这两个圈模型中出现重复访问的概率均趋零，随机模型的结论对 $S$ 依概率成立。

称每点至多一条有向连接的表为简单表，记真实展开中相应的总质量为 $Z_d^1(S)$，用单层 Wick 和代替各份矩的质量为 $D_d^1(S)$。由[逐荷上界](identify.md#指定点上的行列式)及上段，
$$
      Z_d^1(S)\le Z_d(S)\le D_d(W_S),\qquad
      D_d^1(S)/D_d(C)\longrightarrow1\quad\text{依概率}.             \tag{6}
$$
第一组在给定谱隙的事件上使用。单层简单表中永远不需要在同一个位置配两枚腿。

对 $S$ 求期望时，每个简单表恰付所用各点的 $p_i$ 之积。这也正是[弱连接](link.md)取 $\phi=z/\sqrt X$、$T_{ac}=J_{ac} X P$ 后简单表的指数展开系数。相应的高斯展开使用 $C$，其简单表概率趋一。因此
$$
       \mathbb E D_d^1(S)/D_d(C)\to1,\qquad
       0\le\mathbb E[D_d^1(S)-Z_d^1(S)]=o(D_d(C)).                   \tag{7}
$$
第二式由弱连接定理控制所有表的非负亏损。这是目前唯一需要高斯极限的步骤。(5)–(7) 给出 $Z_d(S)/D_d(C)\to1$ 依概率。对给定 $S$，逐荷的非负差除以高斯配分便控制归一荷表的总变差，得到第一种圈结论。

## 罕见点集上的幂积分

还需排除 $\mathbb E Z_d(S)$ 由异常点集主导。只用 (5) 不够。记按 $Z_d(S)$ 倾斜、归一后的点集律为 $\widehat{\mathbb P}$。先证
$$
       \widehat{\mathbb P}\{b\|W_S\|\le\rho_1,\quad
                \sum_{i\in S} r_i(S)^2\le o(1)\}\to1                 \tag{8}
$$
对某个固定 $\rho_1<1$ 成立。第二个小量可取适当的确定数列。

对 $i\notin A$，令 $g_i$ 为给定 $A$ 上全部角度的单点条件密度。由密度分解，
$$
       1\le\frac{Z_d(A\cup\{i\})}{Z_d(A)}
                \le \sup_{\theta_A}\|g_i\|_\infty^{d-1}\le C_d .
$$
末界用有界最近邻作用。若 $\operatorname{dist}(i,A)>l$，上界可改为 $1+\delta_l$，$\delta_l\to0$。确实，给定半径 $l$ 盒外的自旋，每个固定非零 Fourier 系数的绝对值至多为[全对齐外边界的同荷矩](../../continuity/order.md#正边界的极端性与四单位电荷)。该矩随 $l\to\infty$ 趋于零，由[端点零磁化](../../continuity/onset.md)和[正边界态旋转不变性](../../continuity/state.md)得到。单点条件角密度的二阶导数有一致界，故可以求和。只给定 $A$ 时再平均即可。

所以在 $\widehat{\mathbb P}$ 下给定其他全部指示，选 $i$ 的条件概率至多 $C_d p_i$。若附近无点，则至多 $(1+\delta_l)p_i$。第一项界经任意次序揭示和独立均匀变量耦合，给出由独立 $C_d p_i$ 支配，故 (4) 可用。固定小 $\delta>0$，取 $l$ 使 $\delta_l<\delta/2$。顺序揭示时若已选点距 $i$ 都超过 $l$，未揭示邻点中出现选中者的条件概率至多 $C_{d,l,T}/X$，用全条件上界再平均即可。因此这时选择概率至多 $(1+\delta)p_i$，对充分大 $R$ 成立。已选点离 $i$ 太近且此时又选了 $i$ 的总概率至多 $C_{d,l,T} N/X^2=o(1)$。用同一列均匀变量，除去该事件，所选集合包含在独立 $(1+\delta)p_i$ 的集合中。取 $\delta$ 使 $(1+\delta)(1-\epsilon)<1$，将 (3) 用于放大后的概率表。非负核的谱半径随集合增大，故有 (8)。

在 (8) 的集合上对每个 $i\in S$，先仅相认 $S\setminus\{i\}$。由[额外一点的高次荷界 (7)](identify.md#额外一点上的高次荷)，再相认 $i$ 时它的正荷总数至少二的条件概率至多 $C_{d,\rho_1} r_i(S)^2$。这里的条件指给定 $S$，荷表仍按整个展开归一。求并得
$$
        \frac{\mathbb E Z_d^1(S)}{\mathbb E Z_d(S)}
           =\widehat{\mathbb E}\frac{Z_d^1(S)}{Z_d(S)}
           \longrightarrow1 .
$$
由 (7) 得期望比趋一，结合依概率收敛及非负性即证 (2)。保留简单表上的每项质量，用 (7) 和刚证的两侧遗漏概率，得到第二种圈结论。

在不假设高斯极限时，(8) 及最后的简单表质量比仍成立，故仍有 $\mathbb E Z_d(S)\le(1+o(1))D_d(C)$。关于逼近极点和越过极点的下界见[极点检验](edge.md)。
