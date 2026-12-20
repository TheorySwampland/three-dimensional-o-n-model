# 仅用最近邻自旋差恢复自旋场

## 一个局部多项式

取单位球面 $S^{N-1}$，$N\ge2$。在有限图取零外场铁磁 Gibbs 律，边强 $J_{ij}$ 有共同的耦合度上界。记 $C_{ij}=s_i\cdot s_j$，$j(i)$ 为 $i$ 的一个固定邻点。要写下的估计要求图无孤立点，图度有界。也可取无穷格上任意零外场 Gibbs 态，不要求遍历、平移或内部对称。定义
$$
 \begin{aligned}
 D_i&=s_{j(i)}-s_i,\\
 B_{ij}&=-(N-1)C_{ij}
     +\sum_{k\sim i}J_{ik}(C_{jk}-C_{ij}C_{ik}),\\
 P_i&=\frac{D_i}{N-1}\sum_{j\sim i}J_{ij} B_{ij}.
 \end{aligned}                                                       \tag{1}
$$
$P_i$ 是 $i$ 处所有邻差的一个次数至多五的向量多项式。确实
$$
 C_{ij}=1-\tfrac12|s_j-s_i|^2,\qquad
 C_{jk}=1-\tfrac12|(s_j-s_i)-(s_k-s_i)|^2.
$$
有局部恒等式
$$
 \boxed{\quad \mathbb E[s_i-P_i\mid s_l,\ l\ne i]=0 .\quad}           \tag{2}
$$

**证明。** 给定 $i$ 以外全部自旋，以 $H_i=\sum_{k\sim i}J_{ik}s_k$ 记固定的条件场，$\Pi_i=I-s_i s_i^{\mathsf T}$。按单点条件密度 $e^{s_i\cdot H_i}$，球面微分算子
$$
 \mathcal L_i=\Delta_{S^{N-1}}+(\Pi_i H_i)\cdot\nabla_{S^{N-1}}
$$
满足 $\mathbb E_i(F\mathcal L_i G)=-\mathbb E_i(\nabla F\cdot\nabla G)$，下标 $i$ 表示只对该点求平均。特别
$$
 \mathcal L_i C_{ij}=B_{ij},\quad
 \mathcal L_i s_i=-(N-1)s_i+\Pi_i H_i,\quad
 \mathbb E_i[D_i B_{ij}]=\mathbb E_i[\Pi_i s_j].
$$
最后一步逐分量用 $\nabla D_i^a=-\Pi_i e_a$。乘 $J_{ij}$ 对 $j$ 求和，用 $\mathbb E_i[\mathcal L_i s_i]=0$ 即证。

设 $f=(f_i)$ 是有限支撑实向量值系数，写 $\langle f,s\rangle=\sum_i f_i\cdot s_i$，$\|f\|_2^2=\sum_i|f_i|^2$。由 (2) 有
$$
         \log\mathbb E e^{\langle f,s-P\rangle}\le C\|f\|_2^2 .       \tag{3}
$$
确实以有界种颜色给图着色，使同色点不相邻。给定每个有限同色集合外的自旋，集合中各项残差独立、均值零且有共同上界。用单变量有界中心化变量的次高斯界，再对颜色作 Hölder 即可。这里 $C$ 只依赖分量数、图度及耦合度上界。特别在长波系数的计算中，$P_i$ 与 $s_i$ 的差只会造成计数 $\ell^2$ 尺度的误差。

## 梯度高斯记录与后验磁化率

每条边任选一个方向，$\nabla s$ 为该方向的自旋差，无向边只记一次。在每条边每个坐标上取独立标准布朗运动，整组记为 $W_t$，与自旋独立。对 $t>0$ 定义
$$
                   Y_t=t\nabla s+W_t.
$$
给定全部记录 $Y_t$，记条件期望为 $\mathbb E_t$，协方差矩阵记为 $\operatorname{Cov}_t$。对有限图，配方直接给出
$$
 \mathbb P(ds\mid Y_t)\ \propto\
   \exp\left(\sum_{ij}(J_{ij}+t)C_{ij}
                   +\langle\nabla^*Y_t,s\rangle\right)d\sigma(s).   \tag{4}
$$
其中 $d\sigma$ 是独立球面先验，求和遍历图的无向边。这里对应边耦合增强 $J_{ij}\mapsto J_{ij}+t$ 与逐点和为零的向量场。给定终值后此前记录的桥与信号独立，故也可给定 $0\le u\le t$ 的全部记录。无限格上每个有限窗同样满足 (4) 的条件核，条件时要保留接触该窗的边及其另一端自旋。这由给定窗外自旋后，窗外不接触该窗的记录与窗内条件独立即得。

设 $P_i$ 取 (1) 中的差多项式，以有向边坐标表示。在 $Y_t/t$ 上作高斯去偏，
$$
  \widehat s_i(t)=\left(e^{-\Delta_{\rm edge}/(2t)}P_i\right)(Y_t/t),
                                                                         \tag{5}
$$
其中 $\Delta_{\rm edge}$ 是多项式所用的独立实边变量上的欧氏 Laplace 算子。指数级数只取到二阶。于是
$$
 \mathbb E[\widehat s_i(t)\mid s]=P_i,\qquad
 \left\|\langle f,\widehat s(t)-s\rangle\right\|_p
     \le C p^{5/2}(1+t^{-5/2})\|f\|_2\quad(2\le p<\infty).            \tag{6}
$$
第一式用高斯卷积正好抵消 (5) 的算子。对第二式，先给定自旋，$\widehat s_i(t)-P_i$ 是中心化的次数至多五的高斯多项式。写 $Y_t/t=\nabla s+\xi/\sqrt t$，每个局部多项式的二阶范数至多 $C(1+t^{-5/2})$，因真自旋差有界，去偏中每个 $t^{-1}$ 都至少消去两次多项式次数。不相邻点的所用噪声不交，故和的条件二阶范数至多 $C(1+t^{-5/2})\|f\|_2$。再用高斯多项式的超收缩不等式，次数至多五时 $p$ 阶范数至多为二阶范数的 $(p-1)^{5/2}$ 倍。亦可直接展开 Wick 词，给每个 $d\le5$ 次齐次混沌的 $2m$ 阶矩按至多 $(2md)^{md}$ 个跨词配对求和，每个固定配对的缩并不超过系数张量二范数的 $2m$ 次幂。后者是每个被求和指标恰在两个因子出现的逐指标 Cauchy–Schwarz。最后由 (3) 控制 $P-s$ 即得。

由条件期望的二阶最优性，有限图和无穷格均有
$$
 \boxed{\qquad
      \mathbb E\operatorname{Var}_t\langle f,s\rangle
              \le C(1+t^{-5})\|f\|_2^2 .
 \qquad}                                                             \tag{7}
$$
无穷格上也只要观察接触 $\operatorname{supp} f$ 的边。对任何 $p\ge2$，后验标准差的 $p$ 阶范数也至多为 (6) 右侧，这是先用后验二阶最优性再用条件 Jensen。此处控制的是对每个确定性 $f$ 的平均后验误差，不能把所有 $f$ 的上确界先取入期望。

在边长 $L$ 的均匀零场周期图，$V=L^3$，$\chi_L$ 为点积磁化率。取 $F=V^{-1/2}\sum_i X_i$，有 $\operatorname{Var}F=\chi_L/N$。故
$$
 \frac{\mathbb E|F-\mathbb E_t F|^2}{\operatorname{Var}F}
       \le C\,\frac{1+t^{-5}}{\chi_L}.
$$
若 $\chi_L\to\infty$，即使 $t=t_L\downarrow0$，只要 $t_L^5\chi_L\to\infty$，全部记录已经能恢复渐近全部的归一化零模。相比[一条长线上的三次读数](gradient.md#二自旋差的三次读数)，(5) 只需最近邻星，且误差上界对所有图和确定性读数一致。

## 长波尺度上的两种读法

固定三维最近邻零场平移遍历 Gibbs 态，在各点固定 $j(i)=i+e_1$。对实 Schwartz 测试 $\varphi$，取 $f_i=R^{-5/2}\varphi(i/R)v$，其中 $v$ 为单位向量。由 (3) 和 (6)，
$$
 \begin{aligned}
 &\left\|R^{-5/2}\sum_i\varphi(i/R)\,v\cdot (P_i-s_i)\right\|_p
                                       \le C_{p,\varphi}R^{-1},\\
 &\left\|R^{-5/2}\sum_i\varphi(i/R)\,v\cdot (\widehat s_i(t)-s_i)\right\|_p
                         \le C_{p,\varphi}(1+t^{-5/2})R^{-1}.
 \end{aligned}
$$
因此在 $t^{5}R^2\to\infty$ 时，中心化自旋场与去偏记录在这些测试上的差趋于零，并同[任意局部读数的自由场极限](../continuity/local-wave.md)及[全矩估计](../continuity/factorial.md)中的任意固定有限组有界局部读数联合收敛，全部混合矩也一致收敛。协方差振幅是自旋场本身的振幅，允许为零。

更一般地，无论这个振幅是否为零，只要 $\operatorname{Var}\langle f,s\rangle/\|f\|_2^2\to\infty$，在固定 $t>0$ 的方差单位下 (6) 的二阶误差就趋于零。因此每个自旋场的方差定标弱极限都能用固定强度的梯度记录和显式的局部多项式取得。这里只作有限个确定性测试，不对任意依赖记录的测试系数声称同一误差。
