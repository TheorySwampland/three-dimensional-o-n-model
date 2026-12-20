# Q1　三、四分量的局部变温与低谱区间

取 $N=3,4$，偶环面边长 $n$ 取二的幂，$h=n^{-1/2}$。沿用[平衡热响应](slow.md)、[局部撤场](band.md)的记号和 $T$ 的范围。记 $J$ 为固定正紧逆温区间。下证
$$
              \boxed{\quad \int_J |F_T(\beta)|\,d\beta
                                           \le C T^{7/4}.\quad}   \tag{1}
$$
若 $m_a>0=m_b$，$[a,b]\subset J$，仍记 $L_n=\log[M_n(a,h)/M_n(b,h)]$，则有一个不随逆温改变的阈值满足
$$
      \boxed{\qquad \lambda_n\asymp L_n^{-4/7},\qquad
            \int_a^b S(\beta,\lambda_n)\,d\beta\le-L_n/2 .\qquad}  \tag{2}
$$
由 (1) 得 (2) 时取 $T=cL_n^{4/7}$，再按[单个谱区间的选取](slow.md#五只看一个谱区间)截断。只在下一节的四腿估计用三、四分量限制。

## 一　局部温差与一个带场单点

取 $1\le r\le n^{1/7}$。令 $W$ 为半径 $O(r)$ 盒中某些单位立方体的能量之和，每个立方体计十二条棱的点积和除以四。这些立方体的顶点集为 $B$。将全图权重另乘 $e^{tW}$。若原始磁化 $M\le r^{-1/2}$，则
$$
       \sup_x \langle X_x\rangle_t\le 2 M,\qquad
                                  |t|\le c_0 r^{-2}.               \tag{3}
$$
常数可依赖盒半径与 $r$ 之比。取 $c_0$ 足够小，一切键均保持铁磁。

引入一个公共球面点 $g$，通过强度 $h$ 的边实现齐次场。增广零场图上写 $q_{xy}(t)=\langle s_x\cdot s_y\rangle_t$，有 $q_{xg}(t)=\langle X_x\rangle_t$。用[全阶聚簇的式 (1)](../os/vector/cluster.md)对两对点积逐颜色展开，每项至多用两个颜色，故
$$
         |q_{xy}'(t)|\le
         \sum_{ij} w_{ij}(q_{xi}q_{yj}+q_{xj}q_{yi}) ,
$$
$w_{ij}\in[0,1]$ 为 $W$ 中该边的系数。令
$$
       A(t)=\max_{x\ne g}\sum_{i\in B}q_{xi}(t),\qquad
       B_1(t)=\max_{x\ne g}q_{xg}(t).
$$
则 $|A'|\le C A^2,\ |B_1'|\le C A B_1$ 几乎处处，第一式对 $y\in B$ 求和，第二式取 $y=g$，再用度数界。

在 $t=0$，由[纵横比较](kernel.md)有 $q_{xi}\le M^2+N K_{xi}$，$K$ 是未增广正场模型的横向二点。这里
$$
                     \sup_x\sum_{i\in B} K_{xi}\le C r^2.          \tag{4}
$$
给出细节以免用到无速率的选态极限。记 $\widehat K(p)$ 为协方差矩阵的 Fourier 本征值。周期红外界在此处给 $\widehat K(p)\le1/(\beta\lambda_p)$，$p\ne0$，其中 $\lambda_p$ 为正格 Laplace 算子的本征值。确实在梯度平方中将 $s_i-s_j$ 换为 $s_i-s_j-(v_i-v_j)e_Y$，保留齐次纵场。对半整数镜面作反射 Cauchy–Schwarz，跨面核 $e^{-\beta|x-y|^2/2}$ 正定。配分至多为将各半边分别反射复制所得配分的几何平均。也可在有限个 $v$ 值的排列表（允许任意重复）中选配分最大的一个，再最小化不相等的邻点对数。若有一条跨面不等边，复制后两图均须仍为最大，且不等边数的平均严格下降，矛盾。因此常值最大。沿 $v$ 作二阶变分即得所称界。零模由旋转恒等式给 $\widehat K(0)=M/h$。

先估计 $B$ 上行和。具体地取包住 $B$ 的立方体 $Q$，由逐项非负及平移不变性，
$$
    \sum_{i\in Q}K_{xi}
    \le |Q|^{-1}\sum_{y\in Q}\sum_{i\in Q-Q+x}K_{yi}
$$

因为可取 $i=x+y-j$，$j\in Q$。再对双和用半正定 Cauchy–Schwarz。对任一边长与 $r$ 可比的盒 $Q'$，$\sum_{y,i\in Q'}K_{yi}$ 的非零动量部分至多 $Cr^5$，在 $|p|\le1/r$ 用 $|\widehat{\mathbf1}_{Q'}|\le C r^3$，其余用 Parseval。零动量部分至多 $C r^6/(h n^3)$。合并即得 (4)。

所以 $A(0)\le C(r^3M^2+r^2)\le C' r^2$。先积分 $A$ 的微分不等式，再积分 $B_1$ 的，取足够小的 $c_0$ 即得 (3)。

## 二　条件能量标准差在外部开路上的代价

令 $D=\Lambda_r$ 为[逐层定位](slow.md)中的盒。取 $W$ 为所有至少有一个顶点落在 $D$ 的单位立方体能量之和，则 $W-U_D$ 只依赖外部。令 $t=c_0/r^2$，写 $p_n$ 为原模型每点压强，在下面保持正场不变，置
$$
  P_\pm(\beta)= k\,[p_n(\beta\pm t)-p_n(\beta)\mp t p_n'(\beta)],
$$
$k\le C r^3$ 为上述立方体个数。则
$$
  \log\mathbb E_h e^{\pm t(W-\mathbb E_h W)}\le P_\pm(\beta),\qquad
             \int_J(P_++P_-)\,d\beta\le C r^3 t^2.                 \tag{5}
$$
第一式是单位立方体的棋盘估计。用通过格点的镜面，立方体方向反射不改变其能量，基本块允许共用面上的自旋。可按如下方式直接证明。将每一立方体上是否插入 $e^{\pm t U_x}$ 记为二值表，将该表的对数期望减去插入数乘 $p_n(\beta\pm t)-p_n(\beta)$。镜面反射 Cauchy–Schwarz 给该差至多为两份复制表的差的平均。选差最大而不同标记的相邻立方体对数最少的表，和上一节一样必为常值。两种常值的差皆为零。扣去一阶项即得第一式。第二式由凸性与 $|p_n'|\le3$ 对平移差积分得到。

暂设 $M\le r^{-1/2}$。像[外部保留场腿](band.md#一小场下只在外部保留场腿)一样，去掉 $\Lambda_{5r}$ 中的场，在所得律 $\widetilde\mu$ 上给第一轴符号开边，固定正点由外部场实现。令 $\mathcal E$ 表示 $S_{3r}$ 上某个点能完全在 $\Lambda_{3r-1}$ 外沿开路到达固定正点，$S_l$ 是无穷范数恰为 $l$ 的壳。它只读 $D$ 外的自旋与开边随机数。对任意只读 $D$ 外邻层且第一轴反射为奇的 $G$，有
$$
        |\widetilde\mu G|\le\widetilde\mu[\mathbf1_{\mathcal E}|G|].
$$
在事件补集上，所有碰到外邻层的簇都不连接固定正点，可以同时翻转。

记 $p=\widetilde\mu(\mathcal E)$，则对 $Z=W-\mathbb E_h W$ 有
$$
   p\le C M r^2,\qquad
   \widetilde\mu[\mathbf1_{\mathcal E}e^{\pm t Z}]
                         \le C M r^2 e^{P_\pm(\beta)}.             \tag{6}
$$
确实，乘权以后只有 $W$ 涉及的键改变强度。若个别小半径使这些边靠近所选壳，可直接从 $r\ge4$ 开始，小半径用[式 (10)](slow.md)估计。所有外部开路使用的边强保持原值，因此该事件的条件开边概率无需改变。归一化后，在新模型中用整图连到固定正点的概率对壳层求和。给定振幅，将盒内已撤的场恢复只增大每个点的条件符号磁化。撤场与恢复场的振幅边缘之比有界，因为 $h r^3\le C$。恢复后每点的平均符号磁化至多为相应真实磁化乘固定常数，用[条件均值比较](slow.md#四相对界与极限)，该证明不要求边强齐次。最后用 (3)。归一化常数用撤场前后密度比及 (5) 控制。$p$ 的上界同理不加倾斜即可。

设 $\sigma_0(\xi)^2=\operatorname{Var}_{\mu_0^\xi}U_D$，这里 $\mu_0^\xi$ 只把 $D$ 内场取为零，边强仍为原值。给定 $D$ 外的自旋和事件所用随机数，$\widetilde\mu$ 的盒内条件律正是 $\mu_0^\xi$。用 $\cosh(t\sqrt y)$ 在 $y\ge0$ 的凸性以及 $e^x\le 2\cosh x$，
$$
   t\sigma_0(\xi)\le\log\mu_0^\xi[2\cosh(t Z)] .
$$
对事件条件化，应用 Jensen 及 (6) 得
$$
 \widetilde\mu[\mathbf1_{\mathcal E}\sigma_0]
     \le \frac p t\left[\log\frac{C M r^2}{p}+P_++P_-\right]
     \le C M r^4(1+P_++P_-).                                      \tag{7}
$$
$p=0$ 时直接取零。这一步使得极小的 $M$ 不会在取对数时带来 $\log(1/M)$ 的损失。


## 三　对能量只用一次条件标准差

令 $R=\lceil\sqrt T\rceil$，继续沿用[逐层定位式 (5)](slow.md)。对任意 $p>0$，
$$
     |g_{r,0}(\xi)|\le C_p\sqrt T R^{-3/2}
                         (r/R)^{-p}\,\sigma_0(\xi).                \tag{8}
$$
事实上，两个谱函数之差杀掉常数，可以先将 $U_D$ 用条件均值中心化，再用 Cauchy–Schwarz。将 $\phi(y^2)$ 写成核为 $k(w)$ 的余弦积分。除第一步外，$|w|\sqrt T\le\eta r$ 的部分由[梯度波式 (4)](cone.md)给出两波之差在平方均值中指数小的界。其余部分对 $E=D,D'$ 分别用
$$
 \|(1-\cos(w\sqrt{T H_E}))X\|_2
        \le |w|\sqrt T\,\|H_E^{1/2}X\|_2
        \le C |w|\sqrt T R^{-3/2}.
$$
这里 $X$ 是窗口平均，第一步对所有 $w$ 用此式。积分用 $k$ 的快速下降，即得 (8)。

当 $M\le r^{-1/2}$，由 $g_{r,0}$ 的奇性、(7) 与 (8)，
$$
 \frac{|\widetilde\mu g_{r,0}|}{M}
      \le C_p\sqrt T R^{-3/2}(r/R)^{-p}r^4(1+P_++P_-).
$$
由[局部撤场第一节](band.md#一小场下只在外部保留场腿)，恢复原律产生的误差除以 $M$ 后至多为
$C r^{3/2}\|g_{r,0}\|_\infty\le C_p r^{3/2} T(r/R)^{-p}$。
在 $M>r^{-1/2}$ 的区域直接在原律用 $1/M\le\sqrt r$ 和相同的上确界。积分时用 (5)，在 $r\le n^{1/7}$ 的二倍半径上求和，取 $p>5$，得到
$$
 \int_J\sum_{r\le n^{1/7}}\frac{|\mathbb E_h g_{r,0}|}{M}\,d\beta
      \le C\big(\sqrt T R^{5/2}+T R^{3/2}\big)\le C' T^{7/4}.
                                                                    \tag{9}
$$

## 四　在余弦积分内求场导数

下面补上局部场从零到 $h$ 的变化。这一步对任意有限 $N\ge3$ 成立，避免[先对整个谱函数求导再插值](band.md#三恢复外层衰减)损失的幂。仍记 $\mathcal V=n^{-3}\operatorname{Var}_h U$。对 $r\le n^{1/7}$ 证明
$$
 \frac{\mathbb E_h|g_{r,h}-g_{r,0}|}{M}
       \le C_p T r^{3/2}(r/R)^{-p}(1+\sqrt{\mathcal V}) .          \tag{10}
$$

以 $s$ 记盒内场，把定义 $g_{r,s}$ 的 $\phi(T H_E)$ 换成 $\cos(w\sqrt{T H_E})$，所得函数记为 $g^w_{r,s}$。用[局部场导数证明](band.md#二条件函数关于局部场的平均导数)的记号，现用
$$
 \begin{aligned}
 f_{2,w}(y)&=\frac{1-\cos(wy)}{y^2}
           =\int_0^{|w|}(|w|-z)\cos(zy)\,dz,\\
 f_{1,w}(y)&=y f_{2,w}(y)=\int_0^{|w|}\sin(zy)\,dz .
 \end{aligned}
$$
零点取连续值。于是 $\|f_{2,w}\|_\infty\le w^2/2$，且由 Duhamel 积分，
$\|\partial_s f_{1,w}(\sqrt T\,\mathcal D)\|\le Cw^2\sqrt T\,r^{3/2}$。
这里 $\mathcal D$ 在固定乘积空间中。带入同一双梯度公式及[该文式 (4)](band.md)，对 $0\le s\le h$ 得
$$
 \mathbb E_h|\partial_s g^w_{r,s}|
    \le C w^2 T(r/R)^{3/2} r^{3/2}
           (1+\sqrt{M/h}+\sqrt{\mathcal V}).
$$
确实，两端求导只用 $f_{2,w}$ 的范数界。中间求导时把能量一端的 $\mathcal D$ 移到中间，使用
$\mathcal D\partial_s f_{2,w}(\sqrt T\mathcal D)
=T^{-1/2}\partial_s f_{1,w}(\sqrt T\mathcal D)
-(\partial_s\mathcal D) f_{2,w}(\sqrt T\mathcal D)$，
故与[原式 (5)](band.md)相比只多 $Cw^2$ 的因子。

第一步对全部 $w$ 积分，其他步先对 $|w|\sqrt T>\eta r$ 积分。核 $k$ 的尾部提供任意次幂衰减。剩下的短时间部分，$\|g^w_{r,s}\|_\infty\le Cr^3 e^{-c r}$ 对 $|s|\le2$ 一致成立，仍用[梯度波式 (4)](cone.md)。场的二阶导数上确界只按 $r$ 的固定幂增长。事实上在固定乘积空间直接对 $\cos(w\sqrt T\,\mathcal D)$ 求导两次，上界为
$C(|w|\sqrt T r^{3/2}+w^2 T r^3)$，两端密度平方根的一、二阶导数范数至多 $Cr^3,Cr^6$。取步长 $e^{-cr/2}$ 作一次差商，得到一阶导数仍指数小。现对 $s$ 从零积到 $h$，除以 $M$，用 $h/M\le C$，得 (10)。

因为 $\int_J\mathcal V\,d\beta\le6$，(10) 积分后按二倍半径求和至多为 $C T R^{3/2}$。在 $r>n^{1/7}$ 直接用[远层界](slow.md#四相对界与极限)的 $C_p T r^3(r/R)^{-p}$，$R$ 至多为 $\log n$ 的固定幂，所以此和有界。结合 (9) 与逐层分解即得 (1)。

仍须给 (2) 中低谱响应的负部以足够强的限制，本文没有推出它的符号。
