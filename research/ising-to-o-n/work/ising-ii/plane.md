# 平面的 Markov 性、平方根态与熵

## 结论和证明来源

设 $s_x\in K=S^{N-1}$，$m$ 为均匀概率测度，$H=\beta\sum_{x\sim y}s_x\cdot s_y$ 为概率权重的指数，$0<\beta<\infty$。以下对任意整数 $N\ge1$、维数 $d\ge2$ 证明三项结论。

1. 任一全平移不变的最近邻 Gibbs 态，在任一坐标方向上按**整个无限平面**排列，是一步平稳 Markov 链。
2. 关于时间零平面对称的自由盒，若其局部极限是一个平移不变态，则平面平方根态的每个固定局部约化密度算子依迹范数收敛到无限平面律的规范平方根态，且 von Neumann 熵收敛。每个单点熵有体积一致上界。对任意固定有限平面区域及固定自旋值进行钉扎也成立。
3. 若平面律尾平凡，平方根态为纯态，钉扎后也为纯态。[固定块混合证明](mixing.md) 在三维临界 XY 自由态中给出该前提。

作为副产品，还得到固定内区和远处自旋给定整个缓冲区后的平均条件互信息趋零。以上结论不含内区与间隔同时增长时的尺度一致速率。

第一项沿用 [Kuik 的有限自旋可逆转移矩阵定理](https://doi.org/10.1007/BF01224126)及 [Goldstein、Kuik、Schlijper 的熵方法](https://doi.org/10.1007/BF02125696)。下文给出适于连续自旋的自足论证。关键是转移核须能区分概率测度，无需其算子逆有界。不能单由有限体积 Markov 性或尾平凡交换条件期望和极限。第二项把这条论证接到 Ising II 的格点熵问题，免去了对所有缓冲区自旋取值的一致外部比值界。

## 整层 Markov 性

### 保留两层并证明所得态仍为 Gibbs 态

记 $X_j=(s_{(j,i)})_{i\in\mathbb Z^{d-1}}$，$\mu$ 为全平移不变的 Gibbs 态。令 $\nu$ 为以 $\mu_{X_0}$ 为平稳分布、以 $\mu(dX_1\mid X_0)$ 为一步核的双向平稳 Markov 链。层空间是标准 Borel 空间。因 $\mu$ 空间平移不变，其转移核与空间平移交换到零测集，故 $\nu$ 也是全平移不变的。两态具有相同的相邻两层联合律。

相对于 $m$ 的条件熵记为 $h(s_0\mid\mathcal F)=-\mathbb E\int q\log q\,dm$，其中 $q$ 为条件密度。在 $\mu$ 下，单点 DLR 密度在 $[e^{-4d\beta},e^{4d\beta}]$ 内，关于任意不含该点的坐标条件化仍有同一界。令 $P$ 为时间优先的字典序中原点的过去，$P_1\subset P$ 仅保留上一整层和同层字典序靠前者。按 Markov 构造，

$$
h_\nu(s_0\mid P)=h_\mu(s_0\mid P_1)\ge h_\mu(s_0\mid P). \tag{1}
$$

$\nu$ 给定 $P$ 的单点密度同样有上述界，故给定任意有限的字典序过去也有该界。对 $\lambda=\nu,\mu$ 及立方盒 $\Lambda_n$，

$$
\lim_n\frac{-D(\lambda_{\Lambda_n}\Vert m^{\Lambda_n})}{|\Lambda_n|}=h_\lambda(s_0\mid P).
$$

事实上，展开有限盒熵的条件链式公式，各项都以上式右侧为下界，离边界至少 $r$ 的项以 $h_\lambda(s_0\mid P\cap\Lambda_r)$ 为上界。先令 $n\to\infty$，再用有界密度的鞅收敛令 $r\to\infty$，即得公式。这里 $D$ 是相对熵。

以 $\gamma_{\Lambda_n}^f$ 记自由边界有限体积 Gibbs 律。$\mu_{\Lambda_n}$ 相对它的密度介于 $e^{-2\beta |\partial_E\Lambda_n|}$ 和 $e^{2\beta |\partial_E\Lambda_n|}$ 之间，$\partial_E$ 数跨边。两态的盒内能量期望相同，因每条边至多涉及相邻两层。结合 (1) 得

$$
0\le \limsup_n\frac{D(\nu_{\Lambda_n}\Vert\gamma_{\Lambda_n}^f)}{|\Lambda_n|}\le0. \tag{2}
$$

为直接由 (2) 得到 DLR，固定有限块 $A$，取 $B$ 为含 $A$ 和所有邻点的任意固定有限块。在 $\Lambda_n$ 内放置正密度的平移副本 $B_j$，彼此间隔至少一层，$A_j$ 为相应的内部块。给定 $C=\Lambda_n\setminus\bigcup_j A_j$，自由 Gibbs 律在 $A_j$ 上是规范条件律 $\gamma_{A_j}$ 的乘积。相对熵链式公式、相对乘积律的超可加性以及条件 Jensen 给出

$$
D(\nu_{\Lambda_n}\Vert\gamma_{\Lambda_n}^f)
\ge\sum_j\mathbb E_\nu D(\nu(ds_{A_j}\mid s_C)\Vert\gamma_{A_j})
\ge\#\{j\}\,\mathbb E_\nu D(\nu(ds_A\mid s_{B\setminus A})\Vert\gamma_A).
$$

由 (2) 最后一项中的期望必为零。扩大 $B$，对柱函数取鞅极限，得 $\nu$ 满足全体有限块的 DLR 方程。

### 相邻两层决定完整的态

设 $\mu,\nu$ 在 $[-n+1,0]$ 的 $n\ge2$ 个整层上同律。要识别下一层，固定第零层有限点集 $A$，记 $x=(X_{0,i})_{i\in A}$，$z$ 是已知 $n$ 层的其余数据，$y=(X_{1,i})_{i\in A}$。记 $V(x,z)$ 为所有与 $A$ 相接且完全留在已知层内的边指数之和。按 $m^A$ 取 $x$ 相对于 $z$ 的密度 $p(x\mid z)$，两态相同，且上下有严格正的有限常数界。对 $\lambda=\mu,\nu$，由 DLR 取两个 $A$ 上取值 $x,x'$ 的密度比，再对未知数据积分，得到

$$
\frac{p(x'\mid z)}{p(x\mid z)}
=e^{V(x',z)-V(x,z)}
\mathbb E_\lambda\!\left[\exp\!\left(\beta\sum_{i\in A}(x_i'-x_i)\cdot y_i\right)\biggm|x,z\right]. \tag{3}
$$

式 (3) 右端对 $x'$ 连续，故共同的几乎处处等式可在几乎每个 $(x,z)$ 上延至全部 $x'$。此时取两态的 $y$ 条件律之差，乘严格正权重 $e^{-\beta\sum x_i\cdot y_i}$ 得实有符号测度 $\xi$。它满足 $\int e^{\beta u\cdot y}d\xi(y)=0$ 对每个 $u\in K^A$ 成立，内积指拼接后的欧氏内积。故

$$
0=\iint e^{\beta u\cdot y}d\xi(y)d\xi(u)
=\sum_{k\ge0}\frac{\beta^k}{k!}\left\|\int y^{\otimes k}d\xi(y)\right\|^2 .
$$

紧性允许逐项积分。每个多项式矩为零，Stone–Weierstrass 给出 $\xi=0$。于是下一层的每个有限维条件律相同，两态在连续 $n+1$ 层上同律。由 $n=2$ 归纳，$\mu=\nu$。这也表明时间方向的反射对称性只需在相邻两层上核实。$\beta=0$ 时由 DLR 直接为乘积律。

## 平面平方根态的局部实现

### 约化密度矩阵元可由三层读取

记平面边缘为 $\pi$，对有限平面集 $A$，$z$ 表示其余平面数据。令 $p_A(x\mid z)$ 为平面条件密度。规范平方根态的约化算子作用在 $\mathcal H_A=L^2(K^A,m^A)$，核为

$$
\rho_A(x,x')=\int\sqrt{p_A(x\mid z)p_A(x'\mid z)}\,\pi_{A^c}(dz). \tag{4}
$$

这是单位向量投影的混合，正且迹为一。分解条件密度可见其对部分迹相容。自由盒的对应对象是整平面向量 $\sqrt{d\pi_n/dm^{P_n}}$ 的约化，$P_n$ 表示盒中的时间零平面。以下设极限态还对时间零反射不变，正如对称自由盒极限。

写 $W(x,z)$ 为与 $A$ 相接的平面内边指数，$y_\pm$ 为 $\pm1$ 层与 $A$ 对应的自旋，$r(y)=e^{\beta(x'-x)\cdot y}$。对 $A$ 上的平面密度用 (3) 的同一推导，保留第零层，两侧均视为未知，则

$$
\frac{p_A(x'\mid z)}{p_A(x\mid z)}
=e^{W(x',z)-W(x,z)}\mathbb E[r(y_+)r(y_-)\mid X_0=(x,z)]
=e^{W(x',z)-W(x,z)}\mathbb E[r(y_+)\mid X_0=(x,z)]^2 .
$$

最后一步使用整层 Markov 性和反射。有限对称盒中它直接来自给定整层的条件独立。以 $q_A(x\mid s_{A^c})$ 记**体内**的 DLR 条件密度，$A^c$ 此时包括其余各层。代入 (4) 并改写条件期望，可得

$$
\rho_A(x,x')=\mathbb E_\mu\!\left[
 q_A(x\mid s_{A^c})\,
 e^{(W(x',z)-W(x,z))/2}\,r(y_+)
\right]. \tag{5}
$$

此处用到 $p_A(x\mid z)\mathbb E[F\mid x,z]=\mathbb E[q_A(x\mid s_{A^c}) F\mid z]$，其中 $F$ 仅依赖 $A$ 外数据和给定的参数 $x,x'$。式 (5) 只含固定邻域内有界连续的经典观测。对于足够大的自由盒，完全同一式成立，故局部极限给出核收敛，因参数空间紧且被积项一致连续，收敛还是一致的。

这特别给出弱算子收敛。因极限与各项均正且迹为一，有迹范数收敛。具体地，选有限秩投影 $P$ 使 $\operatorname{Tr}((1-P)\rho_A)$ 小，则同样的尾迹对大盒也小。非对角块迹范数由 Hilbert–Schmidt Cauchy–Schwarz 控制在尾迹的平方根以内，有限块则由弱收敛控制。

### 固定有限钉扎

给定平面固定有限集 $B$ 上的值 $b$。平面条件律 $\pi^b$ 取版本

$$
\pi^b(dz)=\frac{p_B(b\mid z)}{\int p_B(b\mid w)\pi_{B^c}(dw)}\,\pi_{B^c}(dz).
$$

这里 $p_B$ 可以通过对 $q_B$ 关于平面补集的条件期望取连续版本，关于 $b$ 有统一模连续性和双侧严格正的界。对 $A\cap B=\varnothing$，钉扎后的 (4) 可直接用 $p_{A\cup B}(x,b\mid z)$ 和 $p_{A\cup B}(x',b\mid z)$ 的几何均值积分，再除以 $b$ 的边缘密度。因此其核正是 (5) 对 $A\cup B$ 在 $(x,b),(x',b)$ 取值、再除以相应的 $b$ 边缘密度。此式由连续性对每个 $b$ 成立，核收敛对固定 $A,B$ 上的值一致。该论证没有允许 $B$ 随盒增长。

### 单点熵与局部熵收敛

$N\ge2$ 时令 $L_A=\sum_{i\in A}(-\Delta_{K,i})$ 为球面正 Laplace 算子之和。给定其余平面自旋，$p_A$ 是 DLR 条件密度关于其余体数据的混合，混合测度不依赖 $x$，故

$$
|\nabla_i\log p_A|\le 2d\beta,\qquad
\operatorname{Tr}(\rho_A L_A)\le |A|d^2\beta^2 . \tag{6}
$$

第二式由 (4) 中向量的 Dirichlet 能量给出。对固定平面钉扎，条件密度等于 $p_{A\cup B}(x,b\mid z)$ 除以 $x$ 的归一化积分，故同界成立。令 $Z_K(t)=\operatorname{Tr}e^{t\Delta_K}$，由球谐谱知每个 $t>0$ 时有限。Gibbs 熵界给出

$$
0\le S(\rho_A)\le |A|\left(td^2\beta^2+\log Z_K(t)\right). \tag{7}
$$

对 XY，$Z_K(t)=\sum_{k\in\mathbb Z} e^{-tk^2}$。$N=1$ 则直接用 $\log2$。

迹范数收敛加上 (6) 令局部熵也收敛。为说明无限维细节，记 $E=|A|d^2\beta^2$，用 $L_A$ 的谱在 $M$ 处分成有限低频块和高频块，高频质量 $p\le E/M$。两块去掉交叉项所增加的熵介于 $0$ 与二元熵 $h_2(p)$ 之间。上界由把块标签等距写入两维辅助空间再用 Araki–Lieb 得到。高频条件态熵乘 $p$ 不超过 $tE+p\log Z_K(t)^{|A|}$，由 Gibbs 熵界即得。有限低频块连续，先令 $M\to\infty$ 后令 $t\downarrow0$，误差一致消失。子模性、次可加性、Araki–Lieb 三角界都可从有限维相同结论以局部谱截断取极限。用积谱截断时，归一化后的每个固定子区能量仍一致有界，因为截断投影与其正能量算子对易。

### 尾平凡推出量子纯性

在 $L^2(\pi)$ 上取常向量 $1$。映射

$$
(U_A f)(x,z)=\sqrt{p_A(x\mid z)}\,f(x,z)
$$

是到 $L^2(m^A)\otimes L^2(\pi_{A^c})$ 的酉映射，因条件密度严格为正。将局部代数 $\mathcal B(\mathcal H_A)$ 表成 $U_A^{-1}(T\otimes1)U_A$。条件密度的乘法规则保证包含关系相容，向量态恰为 (4)。作用于 $1$ 的对角柱函数已稠密。任何与局部代数全体交换的算子先由对角乘法代数的极大交换性知是乘法 $M_h$。再与 $A$ 上常向量的一维投影交换可知 $h(x,z)$ 对几乎所有 $z$ 在 $x$ 上常量。沿可数穷竭，用反向鞅定理知 $h$ 是尾函数。因此尾平凡时交换子代数只有标量，循环表示不可约，量子态为纯。反之每个尾函数乘子都在交换子代数中。有限固定钉扎律与未钉扎外部边缘互相绝对连续，故尾平凡也传给每个固定钉扎律。

## 条件信息的附加推论

同一自由盒中令 $A\subset B\subset P_n$，$q$ 表示 $A$ 给定 $P_n\setminus A$ 的平面条件密度，$p=\mathbb E[q\mid X_{B\setminus A}]$。两者均在 $[M_A^{-1},M_A]$ 内，可取 $M_A=e^{4d\beta |A|}$。令 $J(q)=(\int\sqrt q\,dm^A)^2$。对零均值扰动 $v$，

$$
-J''(q)[v,v]=\tfrac14\iint\sqrt{q(x)q(y)}
 \left(\frac{v(x)}{q(x)}-\frac{v(y)}{q(y)}\right)^2 dm^A(x)dm^A(y)
\ge\frac{\|v\|_2^2}{2M_A^2}.
$$

这里以 $q(x)q(y)/M_A$ 作为几何均值的下界。由强凹性和 $D(q\Vert p)\le\int (q-p)^2/p$，

$$
I(X_A;X_{P_n\setminus B}\mid X_{B\setminus A})
=\mathbb E D(q\Vert p)
\le4 M_A^3\big(\mathbb E J(p)-\mathbb E J(q)\big). \tag{8}
$$

$\mathbb E J(q)$ 就是 (4) 在常单位向量上的矩阵元，按 (5) 收敛到无限平面矩阵元。固定 $B$ 时，$\mathbb E J(p)$ 由 $B$ 上联合密度确定，该密度由 DLR 和局部弱收敛一致收敛。再令 $B$ 趋于整平面，以条件鞅收敛得相同极限。因此 (8) 左端在先 $n\to\infty$ 取上极限、再 $B$ 穷竭时为零。此为平均的经典条件互信息，不能直接替代量子条件互信息的尺度上界。

## 对 Ising II 的适用范围

* 在 [Lattice/PlaneConvergence.lean](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/PlaneConvergence.lean) 中，固定区域的矩阵元、熵、固定三块条件互信息及有限纯态的外部熵恒等式均可用上述论证获得。在这里不需调用原证明 [Lattice/PlaneMixing.lean](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/PlaneMixing.lean) 的任意钉扎比值界。
* [Lattice/PlanePure.lean](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/PlanePure.lean) 的纯性由尾平凡推出。XY 的局部无限维问题由 (6) 与 (7) 处理。
* [Lattice/Pinned/Disk.lean](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Pinned/Disk.lean) 需要半径 $R$ 的圆盘和间隔 $w$ 外部间的量子互信息 $O(1+R/w)$。此处没有该上界，固定块混合和 (8) 也不含这样的尺度速率。
