# 有序态的全部横向自由场

固定三维最近邻球面铁磁，$\beta>0$。令 $e$ 为单位磁化方向，$m>0$。取任意有限整数 $N\ge2$，令 $\nu$ 为任一磁化为 $m e$ 的平移遍历零场 Gibbs 态。

在任意这样的**固定温度**，有沿全部尺度的收敛
$$
 R^{-5/2}\sum_x f(x/R)(s_x-m e)
 \ \Longrightarrow\ \Phi(f),\qquad
 \boxed{\quad
 \mathbb E\Phi(x)\Phi(y)^{\mathsf T}
    =\frac{a}{4\pi |x-y|}(I-ee^{\mathsf T}),\qquad m^2\le\beta a\le1 .
 \quad}                                                              \tag{1}
$$
极限为中心高斯场，收敛在强 Schwartz 对偶上成立并有全部混合矩收敛。因此每组正交归一的横向坐标上恰有 $N-1$ 个相互独立等振幅的无质量高斯自由场。纵向在这一单位下为零。[任意分量的低频流公式](stiffness.md#定理)进一步证明 $\rho a=m^2$，其中刚度 $\rho$ 取含磁化方向的单位旋转平面。

## 磁化方向与有限图

由[圆周分类](state.md)和[三分量分类](anneal.md)，前两种模型的全部平移遍历态已有最大磁化长度。[一般分量数的分类](sphere.md)给出 $N\ge4$ 时的同一结论。由[支撑面定理](face.md#极限和范围)取 $t=0$，对任一所列最大磁化态都能用同温度、同向均匀场 $h\downarrow0$ 的偶周期立方体逼近，取边长与场强的乘积趋于无穷即可。给定磁化方向的正最大磁化态本身平移遍历。上述操作并不要求原态一开始就用此方式定义。

由[遍历分量的红外定理](ergodic.md)，全尺度极限为允许退化的高斯自由场，协方差系数矩阵 $A$ 满足
$$
 m^2(I-ee^{\mathsf T})\preceq\beta A\preceq I.
$$
[轴向稳定子对称性](face.md)给 $A=a(I-ee^{\mathsf T})+a_L ee^{\mathsf T}$。对 $N=3,4$，上述逼近正满足[纵向零长波](../embedding/association/longitudinal.md)的假设，故 $a_L=0$。这里不需对 $\beta$ 作几乎处处的选取。二至四分量也有[统一的四次证明](small.md#二至四分量的纵向振幅)，只用稀疏二元记录、纵向内积和单键扰动。四分量下也可以直接由[两个条件圆周](../embedding/biplane.md)得到同一纵向结论。这条途径无须先有磁化长度分类。

对 $N\ge5$，用[斜轴稀疏二元观测](../longitudinal-zero/proof.md)得到 $a_L=0$。其中先用横向一维性消去一个带标号的横向多项式，再以记录本身作为有符号权比较两种条件方差。最后只需一、二、三次幂的转动恒等式。这一部分也适用于每个固定的有序温度。

## 圆周的单点论证

写 $X=\cos\theta$、$Y=\sin\theta$，取 $X$ 为磁化轴。下面去掉[温度积分法](long-wave.md)的可和性条件。记 $[F]$ 为[单点多项式的联合长波极限](../embedding/polynomial.md)中的 Gram 向量，$b_k=\nu(\cos k\theta)$。每个 $b_k$ 严格为正，由混合性把 $k$ 个单位正荷分开，再由[有限路径搬荷](order.md)移回同一点即可。

任意角 $\alpha$，令
$$
 q_\alpha=\cos(2\theta-2\alpha),\qquad
 r_\alpha=\tfrac12(1+q_\alpha).
$$
给定全部 $r_\alpha$ 后是两个方向的 Ising。将两条轴各自取向，使原场在两轴上的投影皆非负。由 Griffiths，两方向配分函数乘积满足[振幅格条件](../embedding/gram.md#条件符号)，这个论证允许同向非负投影场，作为到固定鬼点的耦合。乘任意有限组严格正单点权后仍有正关联，过局部极限亦然。故[带噪观测的秩一引理](../embedding/association/rank.md)适用。特别是
$[\cos(4\theta-4\alpha)]$ 与 $[q_\alpha]$ 共线，因为前者来自 $2q_\alpha^2-1$。

在两个向量上作用转动泛函 $[F]\mapsto\nu(\partial_\theta F)$，其良定义由[局部旋转 Ward 界](../embedding/association/harmonic.md#转动与投影)得到。对 $0<\alpha<\pi/2$，$2b_2\sin(2\alpha)>0$，所以
$$
 [\cos(4\theta-4\alpha)]
 =\frac{4b_4}{b_2}\cos(2\alpha)\,[q_\alpha] .
$$
取 $\alpha=\pi/4$ 得 $[\cos4\theta]=0$。再取 $\alpha=\pi/8$ 并在 $\theta\mapsto-\theta$ 下取偶部，得 $[\cos2\theta]=0$，亦即 $[X^2]=0$。

最后对投影 $P=ee^{\mathsf T}$ 使用[径向分部积分至块磁化的论证](../embedding/association/longitudinal.md#一次径向分部积分)。其输入为 $[r]=0$、$r=|Ps|^2$，两方向的条件正关联、沿路径的有限降耦比较及块最大相关界。此处两方向都是 Ising，单点振幅先验是 $\mathrm{Beta}(1/2,1/2)$，分部积分时乘 $r(1-r)$ 后两端仍为零。条件纵向路径乘积正好等于两端的 $X_u X_v$ 乘内部各 $r_i$，降耦比较在该文式 (6) 已包括 Ising。因此该文式 (7) 给每个固定 $u,v$ 的 $X_u X_v$ 与 $X$ 的零长波交叉项。取固定盒的纵向平均 $U_b$，用
$$
 U_b^2=m^2+2m(U_b-m)+(U_b-m)^2 .
$$
$R^{-5/2}$ 定标下，末项中心化后的大盒和之二阶范数至多 $C b^{-1/2}$，由[块估计](block.md)与 $\|(U_b-m)^2\|_2\le C/b$ 得出。令 $R\to\infty$ 再令 $b\to\infty$，$m>0$ 迫使 $[X]=0$，证得 (1)。
