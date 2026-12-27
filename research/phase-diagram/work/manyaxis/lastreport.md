# 保留事件比时只需一维的最后高斯观测

**研究推导，待复核。** 用[迹有界报告](omit.md)中的记号和创新公式。本页把有限预算在每次秩降低时重新分配。依赖的条件终端性质仍是[互补观测](uncouple.md)，分离推论用[两份终端报告的亲和度](affinity.md)。

## 有限秩停止

设 $U$ 为任意有界随机向量，$S=BU\in\mathbb R^n$，$F=(F_1,\ldots,F_k)$ 为任意有界实标签，可以还读 $U$ 以外的未知量。有只读 $S$ 和额外独立噪声的预备报告 $\mathcal A$。报告中的 $a\in\mathbb R^n,\ 0\preceq R\preceq I$ 满足
$$
       \boxed{\qquad
        \operatorname{rank}R\le k,\qquad E[F\mid\mathcal A]=EF,\qquad
          d\mu_{\mathcal A}\propto
            \exp\left(a\cdot S-\tfrac12 S^{\mathsf T}(I-R)S\right)d\mu .
             \qquad}                                                \tag{1}
$$
补足报告后终端为 $H=a+R S+R^{1/2}\zeta$，$\zeta$ 是独立标准高斯。给定原有全部未知量，$H$ 为以 $S$ 为均值的标准高斯。给定 $\mathcal A,H$ 后的未知量后验仅取决于 $H$，指数为 $H\cdot S-|S|^2/2$。

令 $\epsilon>0$，初值 $a_0=0,R_0=I$。当 $R_t$ 秩为 $j>k$ 时，取其像空间正交投影 $P$，在当前这段保持 $P$ 不变。以当前后验算
$$
     V=P\,\operatorname{Cov}_t(S,F),\qquad
      L=P-V(\epsilon I+V^{\mathsf T}V)^{-1}V^{\mathsf T}.
$$
这里 $V$ 有 $k$ 列。作连续高斯报告
$$
           da_t=L S\,dt+L^{1/2}dW_t,\qquad dR_t=-L\,dt,
$$
直至 $R_t$ 在该子空间上第一次出现零特征值。在新像空间上重新开始，秩至多 $k$ 时停止。每段 $0\preceq L\preceq P$，$\operatorname{tr}L\ge j-k\ge1$，故停止总时长至多 $n$，且至多 $n$ 段。每段在固定子空间上扩散系数有正下界，后验关于 $(a,R)$ 的导数由有界性局部有界，有所需的适应解。后验指数由高斯似然相乘或有界停时的漂移变换给出。由预测鞅公式，$E_t F$ 的矩阵括号率为 $V^{\mathsf T}L V\preceq\epsilon I$。故停止时标签预测的均方变化至多 $nk\epsilon$。

与[原来的紧性论证](omit.md#一份切向高斯报告)一样，只保留终点 $(a,R)$，送 $\epsilon\downarrow0$。可把 $S$ 及 $F$ 作为有限维有界变量同时取弱极限，其余变量按给定 $S$ 时的原条件律补回。后验公式对于未知量任意有界可测读数的条件均值都连续依赖 $(a,R)$，而秩至多 $k$ 的集合闭。于是 (1) 成立。补足时先在近似过程的末段添独立噪声，使噪声部分的总布朗括号为 $I$。给定全部未知量后仍成立。故补足报告有上述边缘并可取极限。给定 $(a,R)$ 时补入的似然即使 $R$ 奇异也只在其像空间上计算，乘回得到所称后验。秩约束依靠每次重选像空间。

## 补齐一根实数

对两个正概率事件 $A,D$，概率 $p,q$，取单个标签 $\mathbf1_A/p-\mathbf1_D/q$。则两事件下预备报告的分布完全相同，记为 $\gamma$。令 $R=v v^{\mathsf T}$，$|v|\le1$，零阵取 $v=0$，特征向量符号可测地选定。只需补入
$$
                       z=v\cdot S+\xi,\qquad H=a+v z,
                                                                    \tag{2}
$$
$\xi$ 为独立标准一维高斯。

回到[互补观测](uncouple.md#先观察再使用终端)的自旋图，$U$ 是 $P\oplus Q$ 外的全体投影，$B^{\mathsf T}B=M\otimes I$。记 $h=B^{\mathsf T}a,\ w=B^{\mathsf T}v$，故 $ww^{\mathsf T}\preceq M\otimes I$。给定预备报告后只余互补分量的一项 $+(w\cdot U)^2/2$，补入 $z$ 后成为实际逐点场列
$$
                              H_{\rm spin}(z)=h+z w.
$$
这时互补分量之间没有耦合。[两份报告分离](affinity.md#任一条件耦合上的下界)因而可加强到某一个实方向。即使预备阵原来有很大的秩，(2) 中同一根 $w$ 对所有同预备报告下的两事件条件耦合适用。

## 隔离时出现的整段斜率

在[亲和度](affinity.md#后验相交概率)的三维零磁化设定，沿用费用门槛 $2\le L\le n$，$\log^2 L\ge C_\delta\log(en)$，$\delta$ 固定，周期充分大。设 $p,q\ge e^{-D_0}$，$D_0=L^{o(1)}$，两事件的有向费用处处大于 $L$。存在固定 $\eta>0$ 使除 $\gamma$ 概率至多 $C e^{-c L^{\eta/2}}$ 外，在同一张预备报告上有两个补足值 $z_A,z_D$，令 $I$ 为两者间区间，满足
$$
 \boxed{\quad
       |I|\ge L^\eta,\qquad
       \left|\frac1{|I|}\int_I \operatorname{Var}_z(w\cdot U)\,dz-1\right|
                                               \le C L^{-\eta/2}.
       \quad}                                                       \tag{3}
$$
$\operatorname{Var}_z$ 只在完整的终端条件图上计算。还可同时使 $A$ 在 $z_A$、$D$ 在 $z_D$ 的后验概率分别至少是 $e^{-L^{\eta/2}}$。这里没有将有向费用换成原事件的补集。

具体由[终端亲和度上界 (3)](affinity.md#后验相交概率)，取两端同一份 $\mathcal A$，各自取两个事件条件独立的 $\sigma_A,\sigma_D$，则
$$
           E\exp\left(-|w\cdot(U_A-U_D)|^2/8\right)
                                                \le e^{-L^{\eta_0}}
$$
某个 $\eta_0>0$。确实同报告下两份标量平移高斯的重叠不超过混合后的重叠，将报告及标量推到 $H$ 还只会增加亲和度。$\eta$ 取充分小，以压倒 $D_0$。补入两枚独立一维高斯后，所抽两端相距小于 $L^\eta$ 的概率仍指数小。各自事件概率在其条件律下小于 $e^{-L^{\eta/2}}$ 的概率至多 $e^{D_0-L^{\eta/2}}$。

对一张预备报告记 $m(z)=E_z(w\cdot U)$。在未以事件改权的报告律上，$\xi=z-w\cdot U$ 的条件均值为 $z-m(z)$，故 $E e^{(z-m(z))^2/4}\le\sqrt2$。转到两个事件后，两个端点都满足 $|z-m(z)|\le L^{\eta/2}$，例外概率至多 $2\sqrt2 e^{D_0-L^\eta/4}$。配分微分给出 $m'(z)=\operatorname{Var}_z(w\cdot U)$，所以在抽到的好端点之间必有 (3)。以上对预备报告的例外只需共用最慢的指数。

(3) 只说明整段的平均响应。逐预备报告下若以真实边缘密度而非均匀段长加权，则
$$
      E[\operatorname{Var}_z(w\cdot U)\mid\mathcal A]
               =1-E[(z-m(z))^2\mid\mathcal A]\le1.
$$
这是独立噪声 $\xi$ 的条件方差分解。真实加权和整段均匀平均不能直接替换。
