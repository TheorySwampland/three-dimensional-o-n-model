# 一次横向插入的条件重构

设 $s_i=(X_i,U_i)$，$U_i\in\mathbb R^d$，$d=N-1\ge1$，$Y_i$ 表示 $U_i$ 的第一分量。在三维最近邻单位球面模型上，任一有界可测、支撑固定的局部向量读数 $F$，若满足
$$
              F(X,O U)=O F(X,U)\qquad(O\in O(d)),
$$
则对任意充分大的同心 $\ell^1$ 格球 $D$ 及每个 $\epsilon>0$，存在一组 $X_D$ 的多项式 $P_i$ 使
$$
 \boxed{\quad
    \sup_\zeta\left|\gamma_D^\zeta\left(
              F^1-\sum_{i\in D}Y_iP_i(X_D)\right)\right|\le\epsilon .
 \quad}                                                              \tag{1}
$$
这里 $\gamma_D^\zeta$ 是零场 Gibbs 核，$\beta>0$ 固定。这是[单轴条件重构](../../embedding/association/projection.md)的一次向量版本。使用有符号的 $X_D$，不需要另作星形符号恢复。

## 高斯化后的线性系数

沿用[投影定理](../../embedding/association/projection.md#证明)的 $D=I\sqcup B$ 及 $S\subset I$，$S$ 为内区邻接外环的点。取一份消去全部 $\gamma_D^\zeta(Y_iP_i(X_D))$ 的有限实符号外界测度。固定几乎处处的 $X_B$，将剩余外邻居和
$$
             H_j=\sum_{k\in B}J_{jk}U_k,\qquad j\in S
$$
的符号测度记为 $\eta$，$H$ 写作 $|S|\times d$ 矩阵，第一列记为 $H_Y$。具体地将原核的分母、外环和其余外界变量的权并入测度，除去纯 $X$ 的内区指数，完全如[自由配置半径](../../embedding/association/resolvent.md#自由配置内点半径)。用 $X_D$ 的测试稠密性先固定几乎处处的全部 $X$，然后按实解析延拓让内点半径独立变化。插入的 $Y_i$ 正是实际内向量 $r_i n_i$ 的第一分量，随半径一起变动。

按该文的高斯半径积分，假设对每个 $i\in S$ 给出
$$
       \int (R_{SS}H_Y)_i
       \exp\{\tfrac12\operatorname{tr}(R_{SS}HH^{\mathsf T})\}
                                        \,d\eta(H)=0,\qquad
        R=(D_0-J_{II})^{-1}.                                          \tag{2}
$$
这是因为带线性插入的高斯均值正是 $R H_Y$，$H_Y$ 在 $I\setminus S$ 补零。先用实正定，再沿复直线延拓。

对充分大的 $D$，[端口判据 (8)](../../embedding/association/resolvent.md#消去多重根条件的一种图结构)成立，见[局部片](../../embedding/association/patch.md)及[余维下降](../../embedding/association/descent.md)。照该判据的极限变形，(2) 对 $R_{SS}=VV^{\mathsf T}$ 成立，$V$ 遍历非空开集；再按解析性得全部实 $|S|\times d$ 矩阵。对缩放 $V$ 取系数并用 $\ker VV^{\mathsf T}=\ker V^{\mathsf T}$，得到
$$
       V^{\mathsf T}\int H_Y
              \langle VV^{\mathsf T},HH^{\mathsf T}\rangle_{\rm HS}^k
                                       \,d\eta(H)=0 .
$$
取 $V$ 为另一份 $H'$，读第一分量并对 $d\eta(H')$ 积分，得到
$$
             \left\|\int H_Y\otimes(HH^{\mathsf T})^{\otimes k}
                                             \,d\eta(H)\right\|^2=0.   \tag{3}
$$

## 向量与矩阵列空间

固定真实内半径及全部 $X$ 后，插入 $F$ 的方向积分是 $H$ 的向量函数 $B(H)$，满足 $B(H O^{\mathsf T})=O B(H)$。固定 $H$ 的所有正交变换也固定 $B(H)$，所以 $B(H)$ 在 $H$ 各行所张成的子空间中。可写成
$$
 B(H)=H^{\mathsf T}b(HH^{\mathsf T}),\qquad
 b=(HH^{\mathsf T})^+ H B(H),
$$
上标 $+$ 是 Moore–Penrose 逆。右侧关于 Gram 矩阵可测，因为相同 Gram 的全体代表只差一次共同正交变换，且可由 Gram–Schmidt 取可测代表。$b$ 不必有界；先乘 $\mathbf1_{|b|\le M}$，按 (3) 与紧支矩确定性得第一分量的积分为零，再由 $B$ 有界送 $M\to\infty$。乘回纯 $X$ 的权并积分，原符号测度消去 $\gamma_D^\zeta(F^1)$。Hahn–Banach 证明 (1)。

## 有序态的向量长波空间

现在 $N\ge5$，$\nu$ 为平移遍历态，磁化 $me_X$，$m>0$。只用空间立方对称的局部读数。$\mathcal H$ 表示 $Y_i P(X_D)$ 的有限实线性组合经空间立方平均后，由极限长波内积取商再完备化得到的实 Hilbert 空间。对 $F,G$ 记
$$
    ([F],[G])=I^{-1}\lim_{R\to\infty}\nu(V_R(F)V_R(G)).
$$
这些极限存在，且任意有限组读数的长波联合收敛到按此内积配对的无质量高斯自由场。事实上给定 $Y$ 轴以外的全部投影，$Y$ 符号单项式的条件均值非负，先在有限同轴场图上取极限即可。对任一读数的任意偶次涂抹矩，展开后将 $P$ 换成绝对值上界，所有标量系数换成绝对值。因此由[任意符号高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，固定紧集上的 $p$ 阶范数至多 $C\sqrt p\|f\|_\infty$。此处只要求固定测试支撑的矩估计。

各读数的方差紧性、坐标及面对角反射正性在极限都成立，因窗口固定且测试支撑有正的反射间隙。由 [Qiu 定理 1.1](https://arxiv.org/pdf/2612.26587v1#page=3) 联合极限空间旋转不变。对每个实线性组合，取大于窗直径固定倍数的子格步长，按[子格谱夹逼及采样](nested.md#子格谱的矩阵下界)，子格读数乘步长平方根后的低频极限与原格相同。故用窄锥定出牛顿二点，再按[反射零范数](../../continuity/ergodic.md#四反射零范数与聚簇给出全部-wick-式)得出全尺度联合高斯矩极限。这也适用于同时取几根正交横轴，联合矩估计只须逐轴应用 Hölder。

对任一固定有限窗的向量 $F$，按 (1) 和[有限窗误差](../../embedding/association/axis.md#三维长波的局部重构)，其第一分量的长波可在二阶矩中任意精确地由上述读数逼近。空间对称时可再作同一立方平均。因此其 Gram 向量属于 $\mathcal H$。更一般地，对任一空间立方不变、在 $Y$ 反号下为奇且对其余横轴反射为偶的固定局部多项式，按[横向表示的限制](shear.md#横向表示的限制)，只须保留横向标准表示的第一分量。其余项在这个尺度的二阶范数趋零。故该读数也给出 $\mathcal H$ 中的向量。这里的高斯分布结论对二阶逼近项只需用弱收敛和方差传递，不主张所有有界可测向量的高阶矩自动一致有界。

最后，$D_Y$ 表示在 $X,Y$ 面上共同旋转的导数，$D_Y Y=X$。对上述局部多项式有唯一 $w\in\mathcal H$ 使
$$
           (w,[F])=\nu(D_Y F),\qquad
           \|w\|^2\le c=\beta\nu(X_0X_{e_1}+Y_0Y_{e_1}) .
                                                                         \tag{4}
$$
确实用[格点 Ward 得分](palm.md#由-ward-恒等式得到绝对连续的一部分)及同一牛顿势优化，对任意固定局部多项式成立，窗内角速度换成参考点角速度的误差趋零。因此该泛函连续，可在完备化上表示。其它横轴的向量空间以相应的整体旋转等距识别。
