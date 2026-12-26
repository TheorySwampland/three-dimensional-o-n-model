# 任意形状的留域桥及变动区域

**研究推导，待复核。** 取[镜像公式](image.md)的三维最近邻零场自由 XY、$\beta_\chi$，用其中全格的 $G,H,a_R,D_R,\mu_{xy},M$。另记 $b_j=\langle z_0^2\bar z_{je_1}^2\rangle^{1/2}$。对格点集 $A$ 写 $A^{+d}=\{x:\operatorname{dist}_\infty(x,A)\le d\}$。

## 留域上下界

对有限格点集 $A$，$x,y\in A$，任意 $d\ge1$，
$$
 \boxed{\quad
  \mu_{xy}\{M\subset A\}\le G^A(x,y)
          \le \mu_{xy}\{M\subset A^{+d}\}
                +C b_d\sum_{z\in A} H^A_{xy}(z).
 \quad}                                                            \tag{1}
$$
更精确地，允许把 $A^{+d}$ 换成任意包含 $A$ 的集合 $B$，并把每点费用 $C b_d$ 换成
$$
          C\mu_{zz}\{M\not\subset B\}
          \le C' b_{\max(1,\operatorname{dist}(z,B^c)-1)} .
                                                                    \tag{2}
$$
$B$ 为全格时按费用零读。与[外部削弱](shield.md)不同，此处先在较大区域内要求路径留下，目标是在原区域 $A$ 中控制**自由二点本身**，没有预先要求其链避开近边界层。

第一条是保留步列的权比较。第二条用[任意时间衰减的随机削弱](../../non-gaussianity/interior/damping.md)。先取足够大的全格自由逼近盒。在 $B$ 外施加强度 $t$ 的时间杀死，得到随机半径 $p$，令 $F^p$ 为当前图的二点乘两端半径。取 $t\to\infty$，由该文 (3) 有
$$
  \mathbb E F^p_{xy}=\mu_{xy}\{M\subset B\},\qquad
  \mathbb E(1-p_z^2)=\mu_{zz}\{M\not\subset B\}.
$$
此处先按有限图记号理解，每次经过某点的实际时间几乎必然为正。也可在有限 $t$ 用指数权，最后单调收敛。今取 $p$ 在 $A$ 的限制，$F^{p,A}$ 为相应的自由子图二点。由[单点导数 (2)](../../non-gaussianity/intersection/response.md#单点导数)及 Ginibre，
$$
      G^A(x,y)\le F^{p,A}_{xy}+C\sum_{z\in A}(1-p_z^2)H^A_{xy}(z)
          \le F^p_{xy}+C\sum_{z\in A}(1-p_z^2)H^A_{xy}(z).
$$
取期望即得第一种费用。令自由盒穷竭，有限路径事件按[普通桥紧性](image.md#不损失的方向)传递。

对 (2) 第二种费用，若 $z+Q_l\subset B$，从 $z$ 回到 $z$ 的链出 $B$ 前必触及 $z+Q_l$ 的某个面。对每面用[实场配对路 (4)](../../continuity/real-wick.md#反射图和二阶球谐)的根闭迹界，触面质量至多 $b_{2l}$。各面可分别取对称的自由盒穷竭。故 $l\ge1$ 时至多付 $6 b_{2l}$；$l=0$ 用概率上界一。这证明 (2) 和 (1)。

## 低盒质量的尺度

若 $A\subset Q_{LR}$，$x,y$ 为相距至少 $\eta R$ 的点或至少一枚为内区磁窗，沿用[镜像公式](image.md)的端点权约定。有 $\delta_0,\sigma>0$ 使 $1\le d\le R$ 时 (1) 的误差至多
$$
          C_{L,\eta} a_R(R/d)^{3+\delta_0}
                       R^{-(\sigma+\delta_0)}D_R.                  \tag{3}
$$
这是[内区求和](image.md#向外移动一面)和[二荷幂降](power.md) $b_d\lesssim d^{-\delta_0}a_d$ 的乘积，用 $a_d\le(R/d)^3a_R$。因此只要 $R^{-(\sigma+\delta_0)}D_R\to0$，即可取 $d=o(R)$ 使误差为 $o(a_R)$。这里的指数条件只用于留域比较，镜像奇反射仍用其自身的尺度条件。

取 $x_R/R\to x\ne y\leftarrow y_R/R$，考虑全格普通桥 $\mu_{x_Ry_R}/a_R$ 的 $M/R$ 在非空紧集的 Hausdorff 拓扑下的任意极限 $\lambda$。此族有限测度紧，因越出 $Q_{LR}$ 的质量至多 $C/L$，由六面触及上界及滑动红外；将步列点连成线段只改变 $O(1/R)$。极限故集中在含 $x,y$ 的紧连通集上。若 $U$ 是有界开集，$x,y\in U$，且
$$
               \lambda\{F:F\subset\overline U,\ F\not\subset U\}=0 ,
$$
则对 $A_R=R U\cap\mathbb Z^3$ 有
$$
       G^{A_R}(x_R,y_R)/a_R\longrightarrow\lambda\{F:F\subset U\}.
                                                                    \tag{4}
$$
由 (1) 下界对开集取下极限，上界对 $\overline U$ 的闭 $\epsilon$ 邻域取上极限，再令 $\epsilon\downarrow0$ 即可。并且自由子图桥与全格留域桥之差在同一单位下总变差趋零，因为两测度有逐步列的支配。任意固定有界闭集的开 $t$ 邻域在除可数个 $t>0$ 以外都满足上述零测条件，只需排除 $F$ 内最大距离的原子。

若加强到 $R^{-\sigma}D_R\to0$，则对任意有限个坐标或面对角开半空间的有界交，均满足零测条件，无需两两垂直。确实，对一张允许的面，在其位置邻域中，$F$ 的对应方向最低投影的分布函数由[单面镜差](image.md)及分离核连续性给出。具体可在稍内和稍外的平移面取上、下夹逼，故只要 $x,y$ 离面有正距离，在该面位置就无原子。有限并集仍为零测。这里并未把非正交的多面体核写成镜像和。

## 随机外部先于路径选择

另有一项保留任意先验的比较。若在抽取路径前已选定 $A$，且路径所在图 $J$ 在 $A^{+d}$ 内不变，外部任意削弱，则[外部削弱 (2)](shield.md#代价只按内路径计)给
$$
       \int_{M\subset A}|d\mu^J_{xy}-d\mu_{xy}|
         \le C a_d\sum_{z\in A}H_{xy}(z) .
$$
与 (3) 相比，代价少了真二荷的幂降，但不必先向外扩大路径允许的集合，也没有对外部所配的削弱律作任何要求。这里可先条件于此前资料再读剩余桥，只要该资料确定的余图在所需内区仍完整。若切口自身也在已削弱的边界上，不能直接用此式。
