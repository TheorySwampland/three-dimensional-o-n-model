# Ising III 与球面自旋的固定一圈模板

## 源码结论

以下引用 [Ising III 的固定版本](https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor)。题面定义以[同版定义包](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/input/stress-v2.zip)内的 `StressEnergyTensor/Definition.lean` 及其六个子模块为准，文件见[校验清单](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/input/v2.sha256)。这里只核对相关源码和量词，不声称重新执行了独立内核验证。

[应力实现](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Comparator/Lattice.lean#L14)对给定 $\nu,z,\mu,R,\Delta$ 假定 `IsMagneticCFTLimit`。其四项合取包括全正格距的场极限、非高斯量子场及指定重构、标度协变与共形分离磁矩且磁二点系数为一、同一临界态变换任意确定性正归一化后的非零弱子列分类。最后一项还含归一化比的收敛、正倍数唯一、维数唯一和重构的全部 Wightman 函数按次数换算。结论的量词是

$$
\exists!\,(L_D,L_F),\quad L_D>0,\quad L_F>0,\quad
\exists\,T,C_T>0\ \text{满足给定实现条件},
$$

这里 $T$ 是插入，正性条件只加在 $C_T$。没有断言所有应力的唯一性。

[原总入口](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor.lean)把有理镜像的格点窗口极限和[全阶位移估计](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Ward/Response.lean#L28)送入[构造](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Construction/Main.lean#L25)。[最终组装](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Reduction.lean#L43)将同一 $T$ 的十四项性质合在一起，包括单应力与任意重叠磁窗的弱极限和 Ward 等式、含接触无迹、任意多个分离应力与磁点的核、联合反射正性、守恒、初级变换和二三点归一化。最近格点在并列时可独立选取，纯应力二点还允许位移有非零物理极限的任意移动点。Ward 右边逐腿替换为

$$
f\mapsto -\operatorname{div}(v f)+\frac\Delta3(\operatorname{div}v)f,
$$

左边用完整对称梯度，应力与矩阵用全收缩，两处非对角指标都计入。题面不含两应力重合的分布延拓。

## 固定模板

在任意 $O(N)$ 自由耗尽态，令

$$
P_i(x)=\tfrac12 s_x\cdot(s_{x+e_i}+s_{x-e_i}),\qquad \bar P=\tfrac13\sum_i P_i,
$$

$$
D_{ij}(x)=s_x\cdot s_{x+e_i+e_j}-s_{x+e_i}\cdot s_{x+e_j},\quad
F_{ij}(x)=\tfrac14\sum_{b,c=0}^1 D_{ij}(x-be_i-ce_j).
$$

取 $B_{ii}=-(P_i-\bar P)/L_D$，$B_{ij}=-F_{ij}/L_F$，$i\ne j$。逐样本对称无迹、内部正交不变。两类格点形状在各自的立方群分量内协变，特别是坐标反射使涉及恰一个该方向的面分量变号。轴置换使所有 $P_i$ 均值相同，故每个分量均值为零。有限盒中这些均值结论要求以该点为中心的相关空间对称，不能任意移到边缘。

应力格点点值的单位为 $a^{-3}B$。若其混合分离极限满足标准 $T\Phi\Phi$ 形状且 $\Delta>0$，则两单位必唯一。取应力在零，磁点在 $\pm(1,1,0)$，同一磁颜色。无迹投影在 $11,12$ 的值为 $1/6,1/2$，共同系数非零。在相同格距乘回各自单位的读数完全相同，取极限再消掉非零因子即可。这由 [Calibration.calibration_unique 对应引理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Calibration.lean#L91)直接迁移。若只知 $O(N)$ 向量场的协方差，使用同分量，或在两腿一起求点积再除 $N$。不能把不同颜色的两条腿当作非零校准读数。

## 平面自相关严格正

**格点命题。** 取 $\beta>0$ 和任意 $N\ge1$。对有限多个位于平面 $x_3=0$ 的自旋取实多项式 $F$，假定它对这些自旋的乘积均匀测度不几乎处处为零。平移不变的最近邻自由耗尽态若对坐标整格和半格反射均正，则

$$
A_n(F)=\langle F(0)F(ne_3)\rangle>0\qquad (n=0,1,2,\ldots).
$$

这里 $F(ne_3)$ 代表整个支撑的平移。给出不依赖体积的证明。令 $S$ 是其有限支撑，$\theta$ 为关于 $x_3=1/2$ 的反射。删去 $S$ 到 $\theta S$ 的对应边，得测度 $\nu$。它仍反射正，有限对称自由盒可由其余跨面边逐分量展开，取极限时删边是有限个有界正密度重加权。写 $s^{\mathbf m}$ 为 $S$ 上的坐标单项式，$c_{\mathbf m}=\prod_{x,j}\beta^{m_{xj}}/m_{xj}!$。展开删去的边并用反射 Cauchy–Schwarz，

$$
\begin{aligned}
A_1(F)&\ge e^{-\beta |S|}\sum_{\mathbf m} c_{\mathbf m}
 \left\langle F s^{\mathbf m}\,\theta(F s^{\mathbf m})\right\rangle_\nu\\
&\ge e^{-\beta |S|}\sum_{\mathbf m}c_{\mathbf m}
  \langle F s^{\mathbf m}\rangle_\nu^2
\ge e^{-\beta |S|}\frac{\langle F^2\rangle_\nu^2}
 {\sum_{\mathbf m} f_{\mathbf m}^2/c_{\mathbf m}}>0,
\end{aligned}
$$

其中 $F=\sum f_{\mathbf m}s^{\mathbf m}$ 为任一有限多项式表示。最后的分子由条件密度下界控制，至少为 $e^{-24\beta|S|}(\int F^2\,d\rho^S)^2$。反射正性还给 $A_n^2\le A_{n-1}A_{n+1}$，以坐标 $x_3=(n-1)/2$ 作镜并取平面零与负一上的两份 $F$ 即得。故 $A_n\ge A_0(A_1/A_0)^n$。这给固定距离的严格性，幂律下界并未随之成立。

特别地 $J=P_1-P_2$ 与 $F_{12}$ 都符合命题，对 $A_n=\langle J(0)J(ne_3)\rangle$ 有严格正性。长磁对差在任意固定长度也适用。此论证没有给不同形状的混合剪切配对定号。

## 两个无量纲读数

取

$$
q_n=\langle s_0^1s_{ne_1}^1\rangle,\qquad
M_n=\langle J(0)s_{ne_1}^1s_{-ne_1}^1\rangle,\qquad
\Delta_n=\frac{\log(q_n/q_{2n})}{2\log 2}.
$$

$q_n$ 与 $M_n$ 可同时改为内积求和，不改变下式。若同格距有 $z(1/n)^2 q_n\to1,\ z(1/n)^2 q_{2n}\to2^{-2\Delta}$，则 $\Delta_n\to\Delta$。这不要求 $n^{2\Delta}q_n$ 自身有非零有限极限。[Ising III 的轴向引理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Measurement/Axis.lean#L61)已从那个模型的磁见证证明了前提。

再假设同一一圈模板的极限在两处测试上有标准应力二点与三点函数。以 $A=\operatorname{diag}(1,-1,0)$ 作极化，$A:A=2$，沿 $e_3$ 的反演保留 $A$。在反足磁对 $\pm e_1$ 的三点上，方向投影与 $A$ 收缩为一，$J=-L_D A:B$。故

$$
\frac{n^6 A_n}{L_D^2}\to 2C_T,\qquad
\frac{n^3 M_n}{L_D q_{2n}}\to 3\Delta/\pi .
$$

消去单位即得

$$
\frac{9}{8\pi^2(\log 2)^2}
 \left(\log\frac{q_n}{q_{2n}}\right)^2
 \frac{q_{2n}^2 A_n}{M_n^2}\longrightarrow C_T .
$$

参见 [Measurement.Pair](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Measurement/Pair.lean)、[Measurement.Triple](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Measurement/Triple.lean) 与[原量词](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Comparator/Measurement.lean#L16)。一般 $O(N)$ 在此得到的是代数蕴涵，不能由 $A_n>0$ 推出 $M_n$ 非零。

## 双镜正项法的精确障碍

[Ising 双镜定义](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Basic.lean)在一条四点轨道上取

$$
(A,B,C,D)=\tfrac14(a+b+c+d,\ a-b+c-d,\ a+b-c-d,\ -a+b+c-d).
$$

[逐轨单项式定号](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Sign.lean#L87)及[单站翻转代价](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Full.lean#L44)是[轴向双边比较](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Axial.lean#L54)与[面元单向比较](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Route/Face.lean#L153)中的具体二值步骤。面元的短端是四个入射面元平均。双镜正锥在[三阶方向单纯性](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Cone/Main.lean)中也有应用。

若 $a,b,c,d$ 为先验下独立均匀球面向量，则 $A\cdot D=B\cdot C$ 仍逐点成立。然而 $N\ge2$ 时

$$
\mathbb E[A_1 B_1 A_2 B_2]=-\frac{2}{64 N^2(N+2)}<0 .
$$

更强的是，不能像[两副本一次折叠](vector.md)那样，给每个颜色独立选正交坐标系使所有单项式期望非负。对两种颜色 $A',B'$ 令 $M$ 为两正交系的相对矩阵。利用单自旋四阶矩 $\sum_{\rm pairs}\delta\delta/[N(N+2)]$ 及四阶累积量的可加性得

$$
\mathbb E[A'_i A'_l B'_j B'_k]
=\frac{\delta_{il}\delta_{jk}}{16N^2}
-\frac{2}{64N^2(N+2)}
\left(\delta_{il}\delta_{jk}+M_{ij}M_{lk}+M_{ik}M_{lj}\right).
$$

取 $i=l,j\ne k$，非负性迫使每个 $M_{ij}M_{ik}\le0$。对 $i$ 求和为零，所以每一项为零，$M$ 必为带符号的置换矩阵。取两行与各自行的非零列，非负性又要求这两行的非零符号相反。$N\ge3$ 时两色已矛盾，$N=2$ 时任意一对相对矩阵都应有两个非零符号之积为负。该符号积在带符号置换群上乘法，三对相对矩阵不能同时满足此条件。

这只反驳逐分量折叠单项式的逐项定号法。没有从负局部矩推出真正的配对比较不等式为假。要把[局域双自旋读数](pair.md)加强到指定一圈模板，仍需控制固定微观读数在外部磁场上的非退化投影、两个立方扇区的方向及随尺度的定标漂移。
