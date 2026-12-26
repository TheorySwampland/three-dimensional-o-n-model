# 真整面一侧的条件协方差算子

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，设有[非零全格距磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。全篇在原格，记 $x\in\mathbb Z^2$ 为切向坐标，$z\in\mathbb Z$ 为法向坐标，$X_t=(s_{x,t})_{x\in\mathbb Z^2}$ 为第 $t$ 层的全体真自旋，$X=X_0$。记
$$
       G(y)=E[s_0\cdot s_y],\qquad \chi_r=\sum_{Q_r}G,\qquad
                 g_r=\sqrt{\chi_r/r^3}.
$$

## 磁窗阵列

取整数 $r\ge1$，$R\ge2$，以及 $\Lambda\subset Q_R^\parallel\cap\mathbb Z^2$，其中 $Q_R^\parallel$ 是切向最大范数球。对每个 $i\in\Lambda$，$F_i$ 为固定次数的实磁窗乘积，窗支在
$$
          (ri+Q_{C_0 r}^\parallel)\times[0,r].
$$
每窗 $\sum_y h_y\cdot s_y$ 满足
$$
          g_r\sum_y |h_y|\le C_0,\qquad
          \sum_{y,y'}|h_y||h_{y'}|G(y-y')\le C_0.                 \tag{1}
$$
这允许 $O(1/(r^3g_r))$ 的体密度和单层上 $O(1/(r^2g_r))$ 的面密度，由[正规变化和磁迹](../normalization.md#由格点直接取低维磁迹)及 $q=2\Delta<2$ 得到。次数有统一上界即可，窗可随 $i$ 改变。设 $\mathcal C_F(X)$ 为给定 $X$ 的向量 $F=(F_i)_i$ 的条件协方差矩阵。则任意 $\epsilon>0$，
$$
      \boxed{\quad E\|\mathcal C_F(X)\|_{\rm op}
                          \le C_{\epsilon,C_0}R^{3/4+\epsilon}.\quad} \tag{2}
$$
常数还依赖模型及次数。估计同样适用于有界项数和有界系数的多项式，由合并二阶型的 Cauchy 不等式即可。

## 反射乘积

取固定小 $\delta>0$，写 $b=R^\delta$，$U_i$ 为 $F_i/b$ 截到 $[-1,1]$ 的结果。由[逐色 Wick](../../os/cluster.md#结论)和 (1)，$F_i$ 的每个固定阶矩一致有界，故 $U_i-F_i/b=O_{L^p}(R^{-\infty})$，即任给 $p<\infty$ 和 $D>0$ 都是 $O_{p,D}(R^{-D})$。切换协方差时可按元素作该替换，总共至多 $O(R^4)$ 个元素。

在任意非空子表 $I\subset\Lambda$ 上取 $n=|I|$，星号表示关于 $z=0$ 的格点反射。令
$$
          V_i=U_iU_i^*-E[U_iU_i^*],\qquad S=\sum_{i\in I}V_i .
$$
则有常数 $c,C>0$ 与 $I,r,R$ 无关，使
$$
                    E\exp(c S^2/n)\le C.                           \tag{3}
$$
为证此式，先验 $V_i$ 有界并局限在半径 $C_1r$ 的格盒中。固定 $1<q'<q$。由[普通二点正规变化 (4)](../normalization.md#标度和指数)有 $G(y)\le C g_r^2 (|y|_\infty/r)^{-q'}$，$|y|_\infty\ge r$。在 $F_i F_i^*$ 和 $F_j F_j^*$ 的[跨组配对](../../os/cluster.md#正交方向与跨组配对)上至少有两条跨边。每条跨边在 $|i-j|_\infty>4C_1$ 时按 (1) 第一项付 $C |i-j|_\infty^{-q'}$，组内边用第二项及 Cauchy。截断误差小于任意指定负幂。故 $|E V_iV_j|$ 的绝对行和一致有界，因为切向只有两维。于是任意二阶归一系数表的线性组合一致紧。应用[任意系数的局部亚高斯界](../smoothing/weight.md#结论)即得 (3)，其中自由小盒的单项条件只用有界性。

以下在 $I$ 上把 $U,U^*$ 当作向量。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，给定 $X$ 后它们独立同分布。记 $m=E[U\mid X]$，$D=U-m$，$D^*=U^*-m$。有
$$
       D\cdot D^*=S-E[S\mid X,U]-E[S\mid X,U^*]+E[S\mid X].
$$
故缩小 $c$ 后
$$
       M(X)=E[\exp(c|D\cdot D^*|^2/n)\mid X],\qquad E M\le C.       \tag{4}
$$
给定 $X$ 后，对任意单位实向量 $v$，同一份条件律同时满足
$$
 \begin{aligned}
    E[(v\cdot D)^{2k}\mid X]
       &\le\|E[D^{\otimes 2k}\mid X]\|_{\rm HS}\\
       &=\big(E[(D\cdot D^*)^{2k}\mid X]\big)^{1/2}
          \le M^{1/2}(n/c)^{k/2}\sqrt{k!},\qquad k\ge1 .
 \end{aligned}
$$
将平方的指数展开，再用凹幂 Jensen，可取
$$
   B_X=C n^{1/4}\sqrt{1+\log M},\qquad
   E[\exp((v\cdot D)^2/B_X^2)\mid X]\le2,\qquad
   \|B_X\|_p\le C_p n^{1/4}.                                      \tag{5}
$$
特别是 $\|\|\mathcal C_{U,I}\|_{\rm op}\|_p\le C_p\sqrt n$，其中下标 $I$ 表示主子阵。这一步尚未用到切向大块的几何。

## 加读的条件代价

对任意加读 $Y$ 写
$$
 \begin{aligned}
 d&=E[U\mid X,Y]-m,\qquad A_X=\|\mathcal C_{U,I}\|_{\rm op},\\
 \kappa&=\operatorname{KL}(\mathcal L(U\mid X,Y)\Vert\mathcal L(U\mid X)),
                  \qquad a=E\kappa= I(U:Y\mid X).
 \end{aligned}
$$
右端的 $I(\cdot:\cdot\mid\cdot)$ 表互信息。则
$$
 \boxed{\begin{aligned}
         E|d|^2 &\le C_J\sqrt n\log R\,a+C_J R^{-J},\\
         E|d| &\le C \sqrt{E A_X\,a}+C n^{1/4}a^{2/3}
 \end{aligned}}                                                     \tag{6}
$$
对任意固定 $J>0$ 成立，向量模长为欧氏范数。事实上，给定 $X$ 的中心化和 (5) 给出 $\log E[e^{\lambda v\cdot D}\mid X]\le C\lambda^2 B_X^2$。当 $|\lambda|B_X\le1$ 时还可用 Taylor 得到
$$
       \log E[e^{\lambda v\cdot D}\mid X]
                \le \tfrac12 A_X\lambda^2+C |\lambda B_X|^3 .
$$
对每份 $(X,Y)$ 用熵不等式，以 $v=d/|d|$ 取向，$\lambda>0$ 时有
$$
                \lambda |d|\le\kappa+\log E[e^{\lambda v\cdot D}\mid X],
$$
右端对条件于 $X$ 的参考律积分，$v$ 在积分中固定。第一界优化给 $|d|\le C B_X\sqrt\kappa$。在 $M\le R^{J+3}$ 上平方取期望，补集用 $|d|^2\le4n$ 和 (4) 即得 (6) 第一行。若 $0<\kappa\le1$，另取 $\lambda=\min\{\sqrt{\kappa/A_X},\kappa^{1/3}/B_X\}$，零分母按无穷解释。得到
$$
                  |d|\le C\sqrt{A_X\kappa}+C B_X\kappa^{2/3}.
$$
$\kappa>1$ 时前一粗界已够，$\kappa=0$ 时两律相同。取期望用 Cauchy、Hölder 与 (5) 得 (6) 第二行。

## 选择一张硬角盖

取 $4\le u\le R$，$Y_t$ 为第 $t$ 层上切向半径 $c_2 Rr$ 的方片真角，$c_2>0$ 固定。存在整数 $t\in[ur,2ur]$ 使
$$
                I(U:Y_t\mid X)\le C_{c_2} R^2/u^3                  \tag{7}
$$
同时适用于上述全部窗。记 $a_t=I(X:Y_t)$。在 $ur/2\le t\le2ur$ 内有 $a_t\le C_{c_2}(R/u)^2$。确实在 $Y_t$ 外距约 $ur/8$ 处作长方体切口，距两份记录均为 $\gtrsim ur$。按[删边权的面积计数](../entropy/nearly.md#原格上的权与代价)，切口端点可由 $O_{c_2}((R/u)^2)$ 个直径 $\delta_0 ur$ 的片覆盖。用 H 和[任意记录的删边界](../../ising-ii/annulus/twist.md#任意记录与删边集合)，两记录联合律受删边后乘积律的 $\exp(C_{c_2}(R/u)^2)$ 倍支配。对任一乘积参考律的相对熵是互信息上界。整面可先取有限记录再放开，$ur$ 有界时用逐边有限能量。

由整层 Markov 性及平移，
$$
     I(U:Y_t\mid X)\le I(X_r:Y_t\mid X)=a_{t-r}-a_t .
$$
对 $t$ 从 $\lceil ur\rceil$ 到 $\lfloor2ur\rfloor$ 平均，首端只剩至多 $r$ 项，给出 (7)。选取 $t$ 不依赖 $U$。

## 夹层与远端两项

取 $u=R^{3/4}$，$c_2=4$，只需考虑充分大的 $R$。对整张阵列按 (7) 选盖，分解
$$
 \begin{aligned}
  \mathcal C_U(X)&=P_X+Q_X,\\
    P_X&=E[\operatorname{Cov}(U\mid X,Y_t)\mid X],\qquad
    Q_X=E[d d^\top\mid X].
 \end{aligned}
$$
两项均半正定。由 (6) 第一行和 (7)，
$$
           E\|Q_X\|_{\rm op}\le E|d|^2
               \le C R^3 u^{-3}\log R+C R^{-1}.                     \tag{8}
$$

令 $l=\lceil u\log^2 R\rceil$。若 $|i-j|_\infty>4l$ 则
$$
                     E|(P_X)_{ij}|=O(R^{-\infty}).                  \tag{9}
$$
核实这一步只需两张硬面。对 $F_i,F_j$ 各一条窗内的端点 $y,y'$，考虑不碰 $X,Y_t$ 所在点的[普通桥](../separated/aperture.md#条件比较中的桥)。若有端点已在面上则回避质量为零。否则在从 $y$ 起的切向半径 $lr$ 以内始终有上下两面。由[夹层内的串联](../membrane/slab.md#在夹层内串联)的原格部分，回避质量至多
$$
             C(1+l/u)^3 g_{\lceil 2ur\rceil}^2 e^{-c'l/u}.
$$
具体地，在切向半径 $lr/2$ 处只取两面之间的边框。该框分隔两端，且每个框片距两端和两张面的切向边缘都至少为 $c lr$。由[接线串联 (4)、(7)](../separated/plate.md#消去上一步的接线)从框片向两端各走 $\lfloor c'' l/u\rfloor$ 步即足，途中分隔只用夹层，终点各付一次 $C g_{\lceil2ur\rceil}$。这里不要求两面在整张格上平行延伸。用 (1) 对两端积分，$g_{\lceil2ur\rceil}/g_r$ 一致有界，故 [实指数的条件协方差 (2)](../separated/aperture.md#条件比较中的桥) 对两组窗各自任意有界线性组合的实指数给任意负幂。对每个磁窗变量分别以步长 $R^{-D}$ 在零作一次差商，所得乘积逼近的二阶误差为 $O(R^{-D})$，由 Wick 指数矩及 Taylor 得到。任取 $D$，有限次差商的幂损失仍可吸收。最后恢复截断，即得 (9)。

将指标平面分成边长 $l$ 的方块，每块仅保留距它至多 $4l$ 的块对。所删部分的算子范数期望按 (9) 的元素绝对值求和可忽略。由半正定性，块 $I,J$ 间的子算子范数至多为相应两对角块范数的几何平均。每行保留的块数有固定上界，且 $0\le P_X\le\mathcal C_U$，所以
$$
       E\|P_X\|_{\rm op}\le C E\max_I \|\mathcal C_{U,I}\|_{\rm op}
                           +O(R^{-\infty})
                      \le C_p R^{2/p}l+O(R^{-\infty}).              \tag{10}
$$
末步用 (5) 和块数不超过 $C R^2$。由 (8)、(10) 得 $\mathcal C_U$ 的界，乘回 $b^2$，先选 $\delta$ 充分小、$p$ 充分大即可得 (2)。这里的真面不能直接换成有限方片，因为 (4) 中要用给定同一整面后的独立副本。
