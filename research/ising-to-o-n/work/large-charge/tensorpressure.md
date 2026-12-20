# 任意有限分量的无迹二次场指数矩

设有限无自环图上的单位球面自旋 $s_i\in S^{N-1}$ 取零场铁磁律，相对于球面均匀概率的乘积，密度正比于 $\exp(\sum_{ij}J_{ij}s_i\cdot s_j)$，每条边计一次，$J_{ij}\ge0$。无固定自旋。包含自由盒和周期盒。用上标表示分量。置
$$
 G_{ij}=\langle s_i^1s_j^1\rangle,\qquad
 q_i=s_i^1s_i^2,\qquad K_{ij}=\langle q_i q_j\rangle,\qquad
 B(h)=\sum_{ij}|h_i h_j|G_{ij}^2 .
$$
$G_{ii}=1/N$。以下 $h$ 是任意实权。单点的 $q_i$ 是二阶球谐函数，在第一、二轴平面内是荷二分量。记所有矩的范数均相对于原始零场律。

**定理。** 每个整数 $2\le N<\infty$ 有常数 $C_N<\infty$，对任意上述图、权及 $p\ge1$ 有
$$
 \boxed{\quad
 \left\|\sum_i h_i q_i\right\|_p+
 \left\|\sum_i h_i\left((s_i^1)^2-1/N\right)\right\|_p
 \le C_N p\sqrt{B(h)} .\quad}                                        \tag{1}
$$
特别地，$h\ne0$ 时两项中的每一个随机变量 $A$ 都满足
$\langle\exp(c_N|A|/\sqrt{B(h)})\rangle\le2$。固定无迹实对称矩阵的二次型亦可用 (1)，常数再乘特征值绝对值之和。换成各点不同的无迹实对称矩阵 $D_i$，取 $h_i=\|D_i\|_{\rm op}$，按固定基逐项求和仍得 $C_N p\sqrt{B(h)}$。

证明的主要情形是 $N\ge5$。在只压低一个分量的模型中，旋转公式把压强斜率写成混色平方。给其中一条链换色后，可用横向二点平方和控制斜率。该平方和的对数导数又由压强二阶导数的平方根控制，因而可在固定的单侧区间内闭合。这里不使用一般球面两键的 Ginibre 不等式，也不假设带权后横向二点不增。

## 单轴二次权与横向四腿

先取 $N\ge4$ 和 $h_i\ge0$，$h$ 不全零。选四条正交单位轴 $W,X,Y,Z$，以字母自身表示对应分量。令
$$
 A=\sum_i h_i(1/N-W_i^2),\qquad P(t)=\log\langle e^{tA}\rangle,
 \quad \langle\,\cdot\,\rangle_t=\frac{\langle\,\cdot\, e^{tA}\rangle}{\langle e^{tA}\rangle},\quad t\ge0.
$$
写 $T_{ij}=\langle X_iX_j\rangle_t$，$U_{ij}=\langle W_i W_j\rangle_t$，$T$ 也等于任意未加权的横向分量的二点矩阵。对任意 $a,b$，有
$$
 \left(T_{ai}T_{bj}+T_{aj}T_{bi}
 -\langle X_aX_iY_bY_j\rangle_t-\langle X_aX_jY_bY_i\rangle_t\right)_{ij}
 \succeq0.                                                          \tag{2}
$$
具体地，在此律上再加实线性源 $u\sum_i f_i X_i$，$f$ 可变号。以同时包含 $W,X$ 且垂直于 $Y,Z$ 的空间作纵向空间。单点权 $e^{-t h_i W_i^2}$ 在投影球上连续、正、对数凹，因此[球面协方差支配 (6)](../ising-ii/lorentz.md#任意分量数的协方差支配)适用。于是
$\langle Y_aY_b\rangle_{t,u}-\operatorname{Cov}_{t,u}(X_a,X_b)\ge0$，
在 $u=0$ 取等号。沿用[四腿比较](../continuity/cut.md)的二次求导，横向旋转不变性给
$$
 \langle X_a X_b X_i X_j\rangle_t
 =\langle X_a X_b Y_i Y_j\rangle_t+
   \langle X_a X_i Y_b Y_j\rangle_t+
   \langle X_a X_j Y_b Y_i\rangle_t.
$$
代回二次导数即为 (2) 在 $f$ 上的二次型。

所有坐标单项式的矩都非负。确实，去掉常数后可把权改写为
$$
 \exp\left(t\sum_i h_i\sum_{\alpha\perp W}(s_i^\alpha)^2\right)
$$
其中内和对补空间的一组标准正交基求和。按各项及铁磁边展开，使用球面偶矩配对，每个系数非负。由 (2) 对角及二阶主子式，
$$
 \begin{aligned}
 0\le \langle X_iY_i X_jY_j\rangle_t&\le T_{ij}^2,\\
 \langle X_a X_i Y_b Y_j\rangle_t+\langle X_a X_j Y_b Y_i\rangle_t
 &\le 2(T_{ai}T_{bj}+T_{aj}T_{bi}).
 \end{aligned}                                                       \tag{3}
$$
首式取两对重合标签。将第二式按三种分组相加除以二，得
$$
 0\le\langle X_i X_j X_k X_l\rangle_t
 \le 2(T_{ij}T_{kl}+T_{ik}T_{jl}+T_{il}T_{jk}).                      \tag{4}
$$

## 换色与旋转

在上面的正展开中，横向二次权产生的额外外腿全是横向颜色。考察 $\langle W_i X_i W_j X_j\rangle_t$，配对以后，两个 $W$ 标签只能互连。把这条开放链的颜色改成 $Y$ 不改变任何权，包括闭圈权。使用带编号的外端和边副本，输出中由指定的两个 $Y$ 标签识别该链，即使还存在其它 $Y$ 标签也如此。因此
$$
 0\le \langle W_i X_i W_j X_j\rangle_t
 \le\langle Y_i X_i Y_j X_j\rangle_t\le T_{ij}^2 .                   \tag{5}
$$
若标签重合，允许零长的配对。这里换色只用于上界，右边多出了两枚指定标签各自接到额外横向标签的项。

作整体无穷小旋转 $\partial W=X,\ \partial X=-W$。将其作用到 $W_i X_i e^{tA}$，原零场积分为零，故
$$
 T_{ii}-U_{ii}=2t\sum_j h_j\langle W_i X_i W_j X_j\rangle_t .
$$
又 $U_{ii}+(N-1)T_{ii}=1$。置
$$
 B_t=\sum_{ij}h_i h_j T_{ij}^2,\qquad B_0=B(h)>0 .
$$
于是
$$
 \boxed{\quad
 0\le P'(t)=\frac{2(N-1)}N t\sum_{ij} h_i h_j
            \langle W_i X_i W_j X_j\rangle_t\le 2t B_t .
 \quad}                                                              \tag{6}
$$

## 控制倾斜后的平方和

置 $L_{ij}=h_i T_{ij}h_j$，$F_t=\sum_{ij}L_{ij}X_iX_j$。由于 $L_{ij}\ge0$，(4) 给出
$$
 \langle F_t^2\rangle_t\le
 2\big[(\operatorname{tr} LT)^2+2\operatorname{tr}(LTLT)\big]\le 6B_t^2 .
$$
事实上 $\operatorname{tr}LT=B_t$，若 $D=\operatorname{diag}(h)$，第二迹是
$\operatorname{tr}((D^{1/2}TD^{1/2})^4)\le B_t^2$。直接对 $B_t$ 中的两个 $T$ 求导，有
$$
 B_t'=2\operatorname{Cov}_t(F_t,A),\qquad
 |(\log B_t)'|\le 2\sqrt6\,\sqrt{P''(t)} .
$$
在有限图上横向对角严格正，故可取对数。由 $P'(0)=0$，Cauchy–Schwarz 及 (6)，
$$
 \left|\log\frac{B_t}{B_0}\right|
 \le 2\sqrt6\sqrt{tP'(t)}
 \le 4\sqrt3\, t\sqrt{B_t}.
$$
若首次达到 $B_t=2B_0$，必须有 $t\sqrt{B_0}\ge(\log2)/(4\sqrt6)$。因此对绝对常数 $c=(\log2)/(8\sqrt6)$，
$$
 0\le t\le c/\sqrt{B_0}
 \quad\Longrightarrow\quad B_t\le2B_0,\qquad P(t)\le2t^2 B_0 .        \tag{7}
$$
此处只作单侧倾斜。反向利用逐点单位长度，即 $-A=\sum_{\alpha\perp W} A_\alpha$，其中 $A_\alpha$ 是沿轴 $\alpha$ 同样定义的中心化量。用 Hölder 得
$\langle e^{-tA}\rangle\le \exp(2(N-1)^2t^2 B_0)$，适用于 $(N-1)t\le c/\sqrt{B_0}$。于是两尾均有指数矩，积分得 (1) 的平方分量界。由于
$X_i Y_i=((X_i+Y_i)/\sqrt2)^2/2-((X_i-Y_i)/\sqrt2)^2/2$，
荷二项有同样的界。对有符号 $h$ 按正负部分相减，每部分的平方和不超过 $B(h)$。

## 低分量及适用范围

对 $N=2,3$，也可直接用[两轴矩比较](../os/cluster.md)和[三、四分量的两色 Wick 上界](../os/vector/cluster.md#常数-1-的范围)。在 $\langle(\sum_i h_i X_iY_i)^{2m}\rangle$ 中先取 $|h|$，再逐项比较至两套独立协方差为 $G$ 的高斯向量。这两种分量数也允许重复位置。令 $\lambda_j$ 为 $\sqrt{|h|}\,G\sqrt{|h|}$ 的特征值，用对角矩阵表示权。高斯比较量的分布等于 $\sum_j\lambda_j \xi_j\eta_j$，$\xi,\eta$ 为独立标准高斯向量。因 $\sum_j\lambda_j^2=B(h)$，
$$
 \prod_j(1-t^2\lambda_j^2)^{-1/2}\le e^{t^2 B(h)}
 \qquad (t^2 B(h)\le1/2).
$$
由偶矩级数及 $Y\mapsto-Y$ 对称得到指数矩。旋转 $45$ 度给任意两轴平方差的界，再用单位长度消去迹，即得 (1)。对 $N=1$ 无迹二次场恒零。

最后所有固定有限窗结论都可随有限图局部弱收敛传到无限态。在三维最近邻格，可取 $N=2$ 的 $\beta_\chi$ 自由态或[一般分量的周期磁化率端点](../continuity/endpoint.md)处的偶周期极限。先固定权和矩阶取热力学极限，再令窗扩大。若 $h$ 是 $Q_R=[-R,R]^3\cap\mathbb Z^3$ 的指示，由平移不变性有
$$
 \left\|\sum_{i\in Q_R}q_i\right\|_p
 \le C_N p\sqrt{|Q_R|\sum_{x\in Q_{2R}}G_{0x}^2}.
$$
全部证明不需要临界性。方差的精确值是 $\sum h_i h_j K_{ij}$，而 (1) 使用的 $G_{ij}^2$ 可能更大。尤其在 XY 已有[按荷二和定标的高矩估计](isolation.md)，本页的用处在于统一处理任意有限分量、任意图和位置权。尚未将右端的普通二点平方和普遍替换为荷二二点和。
