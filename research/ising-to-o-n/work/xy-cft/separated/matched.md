# 只读匹配报告的共形判据

**条件定理，研究推导待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$ 取标度协变磁场子列极限 $\Phi$，实分量二点为 $\delta_{ij}|x-y|^{-2\Delta}$，$1/2<\Delta<1$。下列三项给出全磁场的初级共形律。

1. [标准柱曲率的固定比例删边比较](../smoothing/visible.md)。
2. [原格双切自由环的匹配检验](../smoothing/report.md#匹配检验)，采用下述 Poisson 报告。只需两种单环设计，均由一份真实样本给出。
3. [齐次表上特殊共形得分的三阶纯迹条件 (T)](palm.md#纯迹的单个谱条件)。例如，可见伸缩展开在空间与内部正交不变标量通道没有正实根 $b^{-3}$ 即足够。$b$ 是[离散伸缩](spectrum.md#直接插值行列式)的固定倍率。条件 (T) 只检验一个指定读数，允许该根存在。

三项均未在临界 XY 从标度律单独导出。这里没有在同一个似然中拼接两份磁场，也不用给定连续真场环带后的条件独立。相对于[另一种 Poisson 检验](../screen/poisson.md)，第二项只看模型下的条件平均，另须第三项。证明分为有限表恒等式、局域化、[体积项与单点接触](contact.md)三步。

## 观测和变形

沿用[径向磁窗](../screen/poisson.md#一种齐次试验)和加独立二维 Laplace 型噪声的报告。取 $q=2\Delta$，$1/q<\alpha<\beta<1$，$a>0$ 足够大，$L=N^a$，令
$$
           d(z)=\sqrt{1+|z|^2},\qquad r_z=d(z)/N .
$$
在 $B_L$ 取强度 $r_z^{-3}dz$ 的 Poisson 表 $D$，每点独立标以 $[1,2]$ 上均匀的 $\lambda_i$。记 $l_i=r_i\lambda_i$，以 $i$ 同时表示格点表中点的位置。固定表时
$$
 X_i=l_i^\Delta\Phi(\psi_{i,l_i}),\qquad Y_i=X_i+\xi_i,\qquad
 p(\xi)=c\exp(-\sqrt{1+|\xi|^2}).
$$
测试 $f_k$ 为支撑在 $B_{1/8}$ 内且支撑两两正距分离的实光滑紧支函数，分量 $a_k\in\{1,2\}$。取偶数 $n\ge2$，
$$
   F_N(Y)=\prod_{k=1}^n\sum_{i\in D}r_i^3 l_i^{-\Delta} f_k(i)Y_i^{a_k},
   \qquad F=\prod_{k=1}^n\Phi^{a_k}(f_k).
$$
给定点表时以下期望均对真场及噪声，最后再对点表平均。$E$ 也用于两重期望，$E[\cdot\mid D]$ 表固定带宽度的表。$F_N$ 的所有固定阶矩一致有界，见[先位置平均再取导数](../screen/poisson.md#先位置平均再取导数)。

令 $K=K_e$ 为特殊共形速度，$\sigma(x)=v+\rho x$。以 $\mathcal D_u$ 表对真场作无穷小变化
$$
          L_u\Phi=u\cdot\nabla\Phi+(\Delta/3)\operatorname{div}u\,\Phi
$$
时的导数。测试函数、点表、噪声都保持不变。$V_i=\mathcal D_\sigma X_i$。记 $S_D(y)$ 为[固定表的特殊共形得分](laplace.md#一张有限的观测表)，
$$
 W_K=\sum_j \frac{\xi_j\cdot\mathcal D_K X_j}{\sqrt{1+|\xi_j|^2}},
 \qquad S_D(Y)=E[W_K\mid Y,D].
$$
取中心化局部项与向量项
$$
 \begin{aligned}
 C_{i,D}&=\nabla_{y_i}S_D(Y)\cdot V_i
               - E[\nabla_{y_i}S_D(Y)\cdot V_i\mid D],\\
 R_{i,D}&= E[\mathcal D_K V_i\mid Y,D]+
                    \operatorname{Cov}(W_K,V_i\mid Y,D).
 \end{aligned}                                                       \tag{1}
$$
$C$ 在内部正交群下不变，$R$ 按内部向量变换。给定一张固定表，两式中的 $K$ 都可移心到 $i$。对 $S_D$ 来自相似不变。对 $R$，它是模型变形后 $V_i$ 的后验均值在零点的导数，同时令 $V_i$ 读变形后的场。任何无穷小相似对整个 $(X_j,V_i)$ 的联合律导数为零。

## 一条恒等式同时校准所有单点接触

有精确等式
$$
 \boxed{\quad
 \rho E[\mathcal D_K F_N]=
       -\sum_i E[C_{i,D}F_N]+\sum_i E[R_{i,D}\cdot\nabla_{y_i}F_N].
 \quad}                                                             \tag{2}
$$
对随机表，右侧指对整项求和后再平均。先在固定表证明。相似不变性给
$$
    E[S_D\mathcal D_\sigma F_N\mid D]
              =-\sum_i E[C_{i,D} F_N\mid D],
$$
因为 $E[\mathcal D_\sigma S_D(Y)\mid D]=0$。把左边的 $S_D$ 换成 $W_K$，增加的正好是 (1) 条件协方差与数据梯度的配对。对噪声积分一次，$W_K$ 中的似然导数移到 $\nabla F_N$ 上，$V_i$ 不依赖噪声。补上 $\mathcal D_K V_i$ 的项即得
$$
        E[\mathcal D_K\mathcal D_\sigma F_N\mid D]
          =-\sum_i E[C_{i,D}F_N\mid D]
             +\sum_i E[R_{i,D}\cdot\nabla_{y_i}F_N\mid D].
$$
对真场的方向导数满足
$[\mathcal D_K,\mathcal D_\sigma]=\mathcal D_{[\sigma,K]}$，其中 $[\sigma,K]=(\sigma\cdot\nabla)K-(K\cdot\nabla)\sigma$。在单腿上这是 $L_\sigma L_K-L_K L_\sigma$，再用乘积法则。$[\sigma,K]-\rho K$ 是相似速度，且最外面的 $\mathcal D_\sigma$ 在期望下给零，得 (2)。所有积分都只涉及有限表上光滑磁窗、固定阶导数和全矩噪声。[数据界](laplace.md#得分及其单格梯度有一致数据界)保证分部积分合法。

由点表阶乘积分和测试支撑分离，
$$
         E[\mathcal D_K F_N]\longrightarrow E[\mathcal D_K F].       \tag{3}
$$
确实，单个测试变为 $\int f_k(i)\int_1^2\psi_{i,\lambda r_i}\,d\lambda\,di$，在 $C^1$ 中趋于 $f_k$。这一步在位置平均后进行，无须单表的导数求积精度。

## 两种匹配单环

按[双切检验 (2)](../smoothing/report.md#匹配检验)取固定充分大的半径比 $A$，段为 $J_s=Q_{3As/2}\setminus Q_{3s/2}$，给定的报告包括 Poisson 位置、宽度和真报告。$Q$ 为立方体。两端固定比例完整环保留原格自旋。用下列两种设计，均先固定物理尺度及观测密度送格距趋零，再加密观测。

* 齐次环上强度 $r^{-3}$、宽度 $\lambda r$，$s/r\to\infty$。允许平移，要求沿所需位置尺度一致。
* 以原点为心的远环上强度 $r_y^{-3}$、宽度 $\lambda r_y$，$L^\alpha\le s\le L/16A$，$N\to\infty$。只需所用几何级数半径的环。此项用于总域最外端可能没有完整局部保护环的点。

在每一设计中，要求双切后的两端给定报告的平均条件总变差趋零。对于齐次环上的局部应用，若中心 $z$ 在 $B_{L/4}$，以 $r_z$ 作单位，半径 $M$ 内实际位置和宽度标记与齐次设计相差的总变差至多 $C M^4/N$。这是[标记 Poisson 耦合](../screen/poisson.md#全域表与先验放大)，对固定输入的真实磁场也成立。因两边设计独立于真场而且在报告中明示，平均条件总变差是各固定设计下数值的平均，故此误差可直接加入单段上界。取 $M\asymp N^\nu$，$0<\nu<1/4$，局部各段仍满足所需定性条件。另加固定个数的指定点只损失固定段数。

### 内部裁剪

写 $D_{i,M}=\{j\in D:|i-j|\le Mr_i\}$，总域与窗口用同一实际输入。在 (1) 中把模型改成此窗口，固定表中心化也随之改给局部表，得 $C_{i,M},R_{i,M}$。对 $i\in B_{L/4}$、上述 $M$ 和任意固定 $p,k$，
$$
        \|C_{i,D}-C_{i,M}\|_p+\|R_{i,D}-R_{i,M}\|_p
                                  \le C_{p,k,a,\nu} N^{-k}.        \tag{4}
$$
这里及以下范数包含根分布的随机位置和宽度，根的位置另行固定。$C$ 的梯度比较用[真实报告梯度](../coboundary/gradient.md#局域化结论)及[自由环放大](../smoothing/report.md#匹配检验)，再乘 $\|V_i\|_{2p}\le C_p N(|v|+|\rho|)$。$R$ 用同一证明。它的首项是根上一个二次运动导数测试的后验均值，其余逐项为根 $V_i$ 与远处 $w_j\cdot\mathcal D_K X_j$ 的后验协方差。比较距根小于 $\sqrt M r_i$ 的读数时，先给窗口报告，用完整内环至外端的条件总变差控制新增报告。更远点在两模型中分别用根至 $\sqrt M r_i$ 的多环屏蔽。对两个无界端按[变差 Hölder](../coboundary/gradient.md#投影和协方差)只损失固定分数幂。点数及全表一二阶运动导数的固定阶矩只含 $N,L$ 的固定次幂，故任意 $M$ 负幂足够。有限格距各窗导数只用对应的确定测试函数，固定表后按[有限表极限](laplace.md#回到格点)传递。

### 外边界

对 $|i|\ge L/4$，只需处理 $C$，因为探针导数为零。将点表改成 $D^*=\{j:|j|>L^\alpha\}$。对 $|j|\le L^\beta$ 的协方差，用 $2L^\beta$ 到 $L/8$ 之间的远环；对余下项及根的均值，先给 $D^*$，用 $2L^\alpha$ 至 $L^\beta/2$ 之间的环控制其余内报告。按[最外圈比较](../coboundary/gradient.md#最外圈与增长的半径比)，两个半径比都是 $N$ 的固定正幂。故 (4) 中 $C_{i,M}$ 换为 $C_{i,D^*}$ 后仍成立。

$C_{i,D^*}$ 只读 $B_{L^\alpha/2}$ 外的场与噪声。其固定 $L^p$ 范数至多 $C_p N^8 L\log^2(2L)$，用全表 $K$ 速度 $O_p(NL)$、[后验数据界](laplace.md#得分及其单格梯度有一致数据界)、点数矩及 $V_i$ 的界。$F_N$ 的支撑有界，对每份表它在内部反号下为偶。中心化后对它用[单端真场界](spectrum.md#直接插值行列式)，两组噪声先分别积分。点表平均用 Hölder，根的期望总数为 $O(N^3\log(2L))$，故最外端总费用至多
$$
                   C N^{11}L^{1-\alpha q}\log^3(2L)+o(1)=o(1) .
$$
取 $a(\alpha q-1)>12$ 即可。由此 (2) 的右侧可全换为 $B_{L/4}$ 内的 $C_{i,M},R_{i,M}$，取任意充分小的固定 $\nu>0$。

## 接触的统一系数

由[局部接触计算](contact.md)，对充分小的 $\nu$，(2) 右侧的极限有下式，$c$ 是与 $n$、测试、分量、$e,v,\rho$ 都无关的实常数，
$$
 c\sum_{j=1}^n
  E\left[\Phi^{a_j}((e\cdot\sigma) f_j)
                   \prod_{k\ne j}\Phi^{a_k}(f_k)\right].           \tag{5}
$$
取 $\sigma=e$ 为固定单位平移，(2) 左侧为零。取 $n=2$、同分量、非负非零的两个互离测试。正二点使 (5) 迫使 $c=0$。再取 $\sigma(x)=x$，由 (3) 得 $E[\mathcal D_K F]=0$。全部奇词由反号不变自动为零。最后按[分离核与共形变换积分](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)，即得全部磁场共形协变。
