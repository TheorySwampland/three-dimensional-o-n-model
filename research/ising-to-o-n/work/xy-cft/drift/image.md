# 小盒质量尺度上的镜像公式与普通桥

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。记 $G$ 为全格点积二点，$a_R=X_R/R^3$，$D_R=X_R^2/R^3$。普通桥是[单份有向流开迹](../../switch/visit/ordinary.md)，$\mu_{xy}$ 的总质量为 $G(x-y)$，$M$ 为其访问集。对任意诱导子图 $A$，用上标 $A$ 表示该子图的自由态读数。所有原图的有限盒先穷竭，再送 $R$。本页不用尺度协变、磁场唯一或平方泡图比较。

## 结论

取一组两两垂直的法向 $n_i$，每个为带号坐标轴或两条带号坐标轴之和。令
$$
   H_i=\{x:n_i\cdot x>c_i\},\quad c_i\in\mathbb Z,\qquad
   A=\bigcap_{i=1}^k H_i,\qquad
   I_A(x,y)=\sum_{J\subseteq\{1,\ldots,k\}}
            (-1)^{|J|}G(x-\vartheta_J y),
$$
$\vartheta_J$ 为相应边界面反射的乘积。固定 $L<\infty,\eta>0$，取 $|c_i|\le LR$。有仅依赖模型的 $\sigma>0$，使 $0<\delta<\eta/16$ 且 $\delta R\ge2$ 时
$$
  0\le G^A(x,y)-\mu_{xy}\{M\subset A\},\qquad
  |G^A(x,y)- I_A(x,y)|+
  |\mu_{xy}\{M\subset A\}- I_A(x,y)|
       \lesssim_{L,\eta} a_R(\delta+\delta^{-3}R^{-\sigma}D_R).     \tag{1}
$$
这里 $x,y\in A\cap Q_{LR}$ 距每个镜面至少 $\eta R$，且 $|x-y|\ge\eta R$。也允许把一个或两个端点分别以逐点不超过 $R^{-3}$ 的非负权在同一内区求和，这时取消 $|x-y|\ge\eta R$。绝对值在求和之前。若仅一枚点腿，仍要求它在该内区。

特别，若 $D_R\le R^{\sigma/2}$，则取 $\delta=R^{-\sigma/8}$ 后，右端为 $O_{L,\eta}(a_R R^{-\sigma/8})$。所有坐标平面和面对角平面的单侧避面读数都由真实二点的奇反射给出，允许规范方差下的二点另有接触项。沿这种列，[全阶 Wick 上界](../kelvin/tree.md)还给出磁场的高斯性，可将该页的 $\sigma$ 与这里的 $\sigma$ 取成同一个较小常数。

## 不损失的方向

先取关于某个过点镜面 $P$ 对称的图 $B$，$H$ 为一侧开半空间，$x,y\in C=B\cap H$，反射记为 $\vartheta$。以下夹逼没有误差，
$$
    G^B(x,y)-G^B(x,\vartheta y)
       \le\mu^B_{xy}\{M\subset C\}\le G^C(x,y) .                   \tag{2}
$$
第一式在[同号预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)取观测集 $P$。给出镜面自旋后，两半条件独立且互为反射，两个同侧端的条件均值乘积的期望恰为交叉二点。该文用的单分量球面路与此处的普通路有相同的归一步列律，两者由[逐步权 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)给出，单实分量整体多 $1/2$。第二式用保留的每条步列在删除其外部边后权不减，来自 Ginibre 真空配分比。

这些说法先在有限对称子图上成立。对任意固定 $x,y$，普通桥无质量逃到无限远，因穿出距端 $m$ 的大盒必访问某个边界点，权重至多为 $C m^{-\alpha}$，见[短腿比较 (4)](absorbed.md#隔开远边界的短腿)的证明。在固定盒内的路径按长度一致紧，由步列权 (3) 的逐点阶乘上界得到。单条有限路径的真空配分比有极限，因为只改变有限多个边。故 (2) 及任意访问集事件的步列比较可过自由穷竭。对 $B'\subset B$，$\mu^{B'}_{xy}$ 在留于 $B'$ 的步列上支配 $\mu^B_{xy}$，所以 (2) 的上界差还控制在全部这些步列上添加任何 $[0,1]$ 权的误差。

## 向外移动一面

设 $B$ 是此前若干正交切面留下的子图，当前法向 $n$ 与此前各轴正交。置 $q=\lceil\delta R\rceil$，在 $H=\{n\cdot x>c\}$ 之外用镜面 $n\cdot x=c-q$ 作折叠，记新反射为 $\vartheta'$。$B$ 对新面也对称。两种允许法向下，一步不会跨过格点面，故[单份折叠 (2)](../../sector/fold.md#有限图的折叠参数)可用。取新面一侧的参数 $t$，在 $C$ 之外另置零。逐边缩小耦合只会使折叠二点变小。由同一保留路径比较，
$$
 G^C(x,y)
    \le G^B(x,y)-G^B(x,\vartheta' y)
       +2\sum_{z\in C} g(n\cdot z-c+q) H_{xy}(z).                  \tag{3}
$$
其中 $g(j)=G(je_1)$，$H_{xy}(z)=\langle z_z^2\bar z_x\bar z_y\rangle$ 用全格矩。确实，只在 $C$ 内考察 $t_z<1$ 的点。避开这些点的路径连端点因子都不损失。按[触面单访](../../sector/residue/fold-moment.md#同点的全部阶)，该事件的单点概率至多 $2G^B(z,\vartheta'z)$，其上界用面对角或轴向的实际镜距。将 $C$ 图的单访质量用 Ginibre 放大到全格，即得 (3)。这一步允许其它镜面切到离 $z$ 任意近的位置。

证明 (3) 的和项在 (1) 所列约定下至多
$$
                 C_{L,\eta}a_R\delta^{-3}R^{-\sigma}D_R .           \tag{4}
$$
用[全部远腿的相对幂降](cone.md)取 $\alpha>0$，令 $D(z)=(1+|z|)^{-\alpha}$，$\sigma=\min(\alpha/2,1/3)$。有
$$
   H_{xy}(z)\lesssim (D(z-x)+D(z-y))G(z-x)G(z-y),\qquad
   \sum_{Q_{L'R}}DG\lesssim_{L'} R^{-\sigma} X_R .
$$
第二式在 $\sqrt R$ 内用 $X_{\sqrt R}\lesssim R\lesssim R^{-1/3}X_R$，见[反射下界 (5)](../../os/reflection.md#所有尺度的幂次)。在 $|z|\le L'R$，$L'$ 取足够大固定值，第一因子 $g$ 至多为 $C\delta^{-3}a_R$。两个分离点腿中至少一个距 $z$ 不小于 $\eta R/2$，另一枚腿求和。若至少有一枚窗腿，先对它求和付 $Ca_R$，带 $D$ 时多得 $R^{-\sigma}$。因此内区和至多 $C\delta^{-3}a_R^2 R^{-\sigma}X_R$，即 (4)。

对外部二进壳 $|z|\asymp l\ge L'R$，$H_{xy}(z)\lesssim l^{-\alpha}(X_R/(R^2 l))^2$，由滑动红外。每层至多 $C l^2$ 个点，而
$$
       \sum_{j=q}^{C l}g(j)\lesssim
           \frac{X_R}{R^2}\left[\delta^{-2}+1+\log(l/R)\right]
$$
在 $j\le R$ 用 $g(j)\lesssim X_R/j^3$，在 $j>R$ 用滑动红外。对 $l$ 求和得 $C\delta^{-2}R^{-\alpha}(X_R/R^2)^3$，也满足 (4)。

## 迭代

先切第一面，(2)–(4) 得到相差一个移动镜像的夹逼。镜像点与 $x$ 的距离至少为固定倍数的 $R$，故移动 $O(\delta R)$ 的代价为 $O_{L,\eta}(\delta a_R)$，用[分离核差分](../../ward/flux/chart.md)。对 $B$ 已有 $k-1$ 个切面时，将 $G^B(x,y),G^B(x,\vartheta y),G^B(x,\vartheta' y)$ 分别用已有镜像和代替。反射不改变点至前面各切面的距离，每个移动项仍与 $x$ 分离，故得 $G^C$ 及 $\mu^B_{xy}\{M\subset C\}$ 的 (1) 型误差。全格 $\mu_{xy}\{M\subset C\}$ 与后一项之差不超过
$$
         G^B(x,y)-\mu_{xy}\{M\subset B\},
$$
由 (2) 后的支配和归纳即得 (1)。在只有一枚窗腿的情形，移动的镜像仍可先对每个位置逐项估计。所有反射平移及有限次归纳只改变 $L,\eta$ 相关常数。
