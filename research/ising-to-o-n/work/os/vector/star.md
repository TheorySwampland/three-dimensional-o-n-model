# 单横轴观测、局部星形变形与一个有限矩阵判据

沿用[有序态长波](escape.md)中固定共同子列上的 $L_X$，也可取任意在每个有限窗的 $L^2(\nu)$ 上连续且满足线性 DLR 恒等式的实泛函 $L$。所谓线性 DLR 恒等式即对固定有限区域 $D$ 和有界局部 $F$，
$$
                      L(F)=L(\gamma_D F),                              \tag{1}
$$
$\gamma_D$ 为该区的原 Gibbs 条件核。$L_X$ 确有此性质，因与区外的 $X_k$ 配对时，条件更新不改协方差，固定区内的项在长波极限中消失。以下取 $Y$ 为一条横轴，令 $s_i=(Y_i,U_i)$，其中 $U_i\in\mathbb R^d$，$d=N-1$，$r_i=|U_i|$。

本页研究假设
$$
           L(F(Y))=0\qquad\text{对全部有界局部单横轴观测}.             \tag{2}
$$
这是对整个横轴过程的有限窗测试，并非只测试各点的幂。由连续性，只测试局部多项式即足够。特别应区别于仅有 $[Y]=0$ 或横轴均值为零。对 $L_X$，同时翻转全部 $Y$ 的奇观测本就为零。

## 有限星形变形

取任意正数 $t_i$，只在有限集内允许 $t_i\ne1$。则 (2) 蕴含
$$
 \boxed{\quad
 L\left(F(Y)\exp\left\{\beta\sum_{ij}(t_i t_j-1)
                                  U_i\cdot U_j\right\}\right)=0 .
 \quad}                                                               \tag{3}
$$
由解析性 $t_i$ 亦可为任意实数。给 $F$ 乘上仅用 $Y$ 的相应边权即得全部自旋的点削弱，特别是[横向路径判据](escape.md#二择一)的假设 (5)。对 $t_i$ 在全一处求导，得到
$$
 L\left(F(Y)\sum_{j\sim i}s_i\cdot s_j\right)=0 .
$$
若 $L$ 还具有空间立方对称和平移不变性，则 $L(s_i\cdot s_j)=0$ 对每一条最近邻边成立。$L_X$ 对立方对称的继承来自 $\nu$，对固定平移的不变性来自 $V_R(F)$ 平移只改边界 $O_F(R^2)$ 个项。

为证 (3)，先作一次有限区积分。对任意有限 $D$，记 $J_D$ 为 $\beta$ 倍的区内邻接矩阵，$B$ 为 $D$ 中有区外邻居的点，令
$$
 H_i=\beta\sum_{j\sim i,\ j\notin D} U_j ,\qquad i\in B .
$$
把 $H$ 写成 $|B|\times d$ 矩阵。$Z_D^{\rm ext}$ 为固定外自旋时原 DLR 核的归一分母，取球面概率为先验，故分母和倒数都一致有界。对 $D$ 外的任意局部 $Y$ 测试 $f$ 定义有界有符号测度
$$
                     \Lambda_f(g)=L(f g(H)/Z_D^{\rm ext}) .
$$
存在性由有限窗连续性或 Riesz 表示直接得到。对 $i\in D$ 给定 $Y_i=y_i$，$U_i=r_i n_i$，$n_i$ 先验独立均匀于 $S^{d-1}$。在 (2) 测试中把所有触及 $D$ 的 $Y_iY_j$ 指数先抵消，再取任意 $y_D$ 的测试。由 (1) 得
$$
 \Lambda_f\left(\int \exp\Big\{
       \tfrac12\operatorname{tr}U_D^{\mathsf T}J_D U_D
                +\operatorname{tr} U_B^{\mathsf T}H\Big\}
                \prod_{i\in D}d\sigma(n_i)\right)=0 .                 \tag{4}
$$
先得几乎处处，连续性给全部 $r_i\in[0,1]$，整函数延拓给任意有限非负半径。

在 (3) 中取 $D$ 含 $t$ 改动集及其全部邻居。此时 $t_i=1$ 于 $B$。(4) 可用 $t_i r_i$ 替代半径，原 $Y$ 指数仍可作为观测乘回。外点与内点的 $Y$ 测试先取乘积分离，再用有界逼近，即得 (3)。

## 高斯积分与边界矩

设 $I=D\setminus B$，$J_I,J_B$ 是两个主子矩阵，$C=J_{B,I}$。取可变对角矩阵 $D_z=\operatorname{diag}(z_i:i\in D)$。把 (4) 对各半径按 $r_i^{d-1}e^{-z_i r_i^2/2}dr_i$ 积分并完成平方，得
$$
 \boxed{\quad
       \Lambda_f \exp\big\{\tfrac12\operatorname{tr}H^{\mathsf T} R_B H\big\}
       =0,\qquad R_B=[(D_z-J_D)^{-1}]_{B,B}.
       \quad}                                                         \tag{5}
$$
初始取 $D_z-J_D$ 实正定，其行列式因子不依赖 $H$，已约去。因 $H$ 有界，(5) 左边对矩阵 $R_B$ 的每一项为整函数。故 (5) 对所有可逆的实 $D_z-J_D$ 都成立，无需选行列式平方根的分支。具体地，在复参数空间内沿两组参数的复仿射直线延拓即可，该线上只有有限多个行列式零点。这里可以先逐变量用一元恒等定理从实开集进入复邻域。

下面给出一个足够的有限代数条件。对每一个满足下列两点的实对角阵 $D_0$ 和矩阵 $Q$，再取任意可逆实对角 $|B|\times|B|$ 矩阵 $A$。

1. $Q$ 有 $d$ 列，构成 $D_0-J_I$ 的核的一组基。
2. $Q^{\mathsf T} E Q$ 在实对角 $E$ 变化时张成全部实对称 $d\times d$ 矩阵。

若相应的
$$
                       V=A C Q                                         \tag{6}
$$
在 $\mathbb R^{|B|\times d}$ 中 Zariski 稠密，则
$$
                 \Lambda_f(g(HH^{\mathsf T}))=0                        \tag{7}
$$
对所有有界 Borel 函数 $g$ 成立。Zariski 稠密只要求没有非零多项式在所有这些 $V$ 上为零，通常开集是更强的充分条件。

**证明。** 在 $I$ 上取对角为 $D_0+tE$，在 $B$ 上取 $t^{-1}A^{-1}$，其中 $E$ 使 $S=Q^{\mathsf T}EQ$ 可逆。按核与正交补分块取逆，
$$
          (D_0+tE-J_I)^{-1}=t^{-1} Q S^{-1} Q^{\mathsf T}+O(1).
$$
即使所选 $Q$ 不是标准正交基，上式也相同。取外块 Schur 补，若 $S-Q^{\mathsf T}C^{\mathsf T} A C Q$ 可逆，则
$$
 \begin{aligned}
 R_B(t)&=t P+O(t^2),\\
 P&=(A^{-1}-C Q S^{-1} Q^{\mathsf T}C^{\mathsf T})^{-1}\\
  &=A+V(S-Q^{\mathsf T}C^{\mathsf T} A C Q)^{-1}V^{\mathsf T}.
 \end{aligned}                                                        \tag{8}
$$
这里同时让边界精度趋于无穷大，使探测矩阵 $R_B$ 趋于零，避免在指数奇点提取主部。

归纳设 $M=HH^{\mathsf T}$ 的所有低于 $n$ 次的矩在 $\Lambda_f$ 下为零。零次矩由 (4) 取全部半径零得到。(5) 展开至 $n$ 次，先按归纳假设消去低阶项，再按 $t^n$ 除并送 $t\to0$，给
$$
                         \Lambda_f((\operatorname{tr} PM)^n)=0 .
$$
对固定 $A,Q$，(8) 中夹在 $V,V^{\mathsf T}$ 之间的矩阵可遍历对称矩阵的一个开集，由第二条和两个可逆条件即可。故按该矩阵取最高齐次项并令其为 $I_d$，得到
$$
                 \Lambda_f((\operatorname{tr} V V^{\mathsf T} M)^n)=0 .
$$
由 (6) 的稠密性，此式对所有 $V$ 成立。张量 $\Lambda_f(M^{\otimes n})$ 位于 $(V V^{\mathsf T})^{\otimes n}$ 的实线性张成空间，因为每一个 $M$ 本身就是这种形状。刚才的等式说明它与这整个空间正交，所以它是零张量。这就完成归纳。紧支撑矩确定性给出 (7)。

## 回到自旋

在满足该判据的 $D$ 中，(1) 立即给
$$
                         L(s_i\cdot s_j)=0\qquad(i,j\in D).
$$
事实上在 (4) 的角积分中添入 $r_i r_j n_i\cdot n_j$，所得函数在 $H$ 的右正交作用下不变，故只依赖 $HH^{\mathsf T}$。原来的 $Y$ 作用和任意局部 $Y$ 测试可以逐一乘回。更一般地，任何仅用区内 $U$ 的 Gram 矩阵与全部 $Y$ 的局部观测均被湮灭。

若有一列这样的有限集穷竭全格，且 $L=L_X$，则 (2) 蕴含 $L_X(X_0)=0$。确实，$M_l=|Q_l|^{-1}\sum_{i\in Q_l}s_i$ 有 $L_X(|M_l|^2)=0$。而
$$
                 |M_l|^2=m^2+2m(e_X\cdot M_l-m)+|M_l-me_X|^2 .
$$
[高斯支配](../../continuity/ergodic.md)给末项二阶范数 $O(1/l)$，块界给其 $L_X$ 读数为 $O(l^{-1/2})$。取 $l\to\infty$ 即得结论。

[端口构造与余维下降](../../embedding/association/projection.md)已经由另一种有限矩阵判据证明 (2) 足以推出全部上述消去结论。普通立方体不满足这个版本，因为其棱角上有 $C$ 的零行，(6) 不可能稠密。对格球，用端口法允许先取辅助矩阵极限。仍须证明一般 $N$ 上的 (2)。(3) 及单边结论无需矩阵判据。
