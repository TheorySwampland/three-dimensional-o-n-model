# 两道分离面的平均信息界

## 从平方根态到两项经典信息

下面的论证适用于有限图上的紧自旋，积分用各局部参考概率测度；离散情形也可用计数测度。所有有限维联合密度连续且严格正。考虑时间反射对称的自由盒，时间零层分成 $X=(U,V)$ 和中间记录 $M$。允许另有事先固定的平面自旋，以下 $p$ 都是同一固定条件下的归一化密度。取正时间的两个分离面，记录其自旋合成 $Z$。左标签 $L$ 包含靠近 $U$ 的分离面及中间平面的一部分，右标签 $R$ 同理。两个标签取互不相交的坐标。若标签还未覆盖整个 $(M,Z)$，补记其余坐标 $C$。

记 $\psi_m(x)=\sqrt{p(x\mid m)}$，局部量子态为 $\rho_{UV}=\int p(m)|\psi_m\rangle\langle\psi_m|\,dm$。假设

$$
h_{m,z}(x)=\frac{p(x,z\mid m)}{\sqrt{p(x\mid m)}}
=c_{m,z}\,a_{L(m,z)}(u)b_{R(m,z)}(v), \tag{1}
$$

其中 $a_l,b_r$ 为严格正的单位向量，$c_{m,z}>0$。当给定 $(m,z)$ 后将上半盒与**同一** $z$ 的镜像下半盒粘合，振幅平方正比于 $X$ 在这些数据下的条件密度。若两道面连同各自平面带将 $U,V$ 隔入互不相交的区域，最近邻 Gibbs 权重使两端条件独立，左端条件律只由 $l$ 决定，右端只由 $r$ 决定，故 (1) 成立。这与 Ising II 的 [Record/Amplitude](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Record/Amplitude.lean) 和 [Record/Factor](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Record/Factor.lean) 采用相同的几何分离。这里可直接对连续正密度取值。

**命题。** 记 $I_q$ 为量子互信息，$I$ 为经典互信息，$D_2(f\Vert g)=\log\int f^2/g$。则

$$
I_q(U:V)\ \le\ I(L:R)+
\mathbb E_{M,Z} D_2\big(p(X\mid M,Z)\Vert p(X\mid M)\big). \tag{2}
$$

两项都在原始平衡态上平均。对已测得并固定的额外平面记录 $K=k$ 逐个应用 (2) 后可以取平均，此时第一项为 $I(L:R\mid K)$，第二项中两项密度均加上 $K$ 的条件。这不要求所有 $k$ 具有同一个界。准备用于未钉扎圆盘时可直接取 $K=\varnothing$。

### 正核收缩

先固定 $m$，省略其下标。置 $v_z=a_l\otimes b_r$，$t_z=\langle v_z,\psi\rangle$，则

$$
\psi=\int c_z v_z\,dz,\qquad c_z t_z=p(z\mid m).
$$

令 $B:L^2(dz)\to L^2(dx)$ 的核为 $\sqrt{c_z/t_z}\,v_z(x)$。有 $W=BB^*$，$W\psi=\psi$，且 $W$ 有非负核。由

$$
\langle f,W f\rangle\le\tfrac12\iint W(x,y)\psi(x)\psi(y)
\left(\frac{|f(x)|^2}{\psi(x)^2}+\frac{|f(y)|^2}{\psi(y)^2}\right)dxdy=\|f\|_2^2
$$

知 $0\le W\le1$。同时 $B^*\psi(z)=\sqrt{p(z\mid m)}$。对任意正的连续权 $q_m(z)$，令

$$
\sigma_m=\int q_m(z)|v_z\rangle\langle v_z|\,dz
=B\,\operatorname{diag}(q_m(z)t_z/c_z) B^*.
$$

这里 $q_m$ 不必归一化。以 $Jf=(B^* f,(1-W)^{1/2} f)$ 作等距嵌入，将右侧乘法算子在第二分量上补零。对 $-\log(t+\epsilon)$ 用算子 Jensen，再令 $\epsilon\downarrow0$。因 $J\psi=(\sqrt{p(z\mid m)},0)$，得到

$$
-\langle\psi_m,\log\sigma_m\,\psi_m\rangle
\le\int p(z\mid m)\log\frac{c_z}{q_m(z)t_z}\,dz . \tag{3}
$$

也可由 $-\log$ 的逆算子积分公式和 $(J^*AJ)^{-1}\le J^*A^{-1}J$ 直接证明此处的 Jensen 步。后一个不等式由逆的二次型变分刻画立即得到。有限盒中右侧的乘法因子有正下界，但该界无需对体积一致。

### 选择乘积参考态

取

$$
q_m(z)=p(z\mid m)\frac{p_L(l)p_R(r)}{p_{L,R}(l,r)}.
$$

于是 $p(m)q_m(z)$ 是概率密度，边缘在 $(l,r)$ 上为 $p_Lp_R$，且

$$
\sigma=\int p(m)\sigma_m\,dm
=\left(\int p_L(l)|a_l\rangle\langle a_l|\,dl\right)\otimes
 \left(\int p_R(r)|b_r\rangle\langle b_r|\,dr\right).
$$

用相对熵的联合凸性与乘积参考态的分解，

$$
I_q(U:V)\le D(\rho_{UV}\Vert\sigma)
\le -\int p(m)\langle\psi_m,\log\sigma_m\,\psi_m\rangle\,dm.
$$

若需只用归一化态，可取 $s(m)=\operatorname{Tr}\sigma_m$ 后对两种记录分布 $p(m)$ 和 $p(m)s(m)$ 及各自的条件态用遗忘记录的数据处理，标量对数项相消。对连续记录可先用有限分割或采用可分 Hilbert 空间上相对熵的积分联合凸性。有限分割逼近时用每格同一代表点的 $\psi_m,\sigma_m$ 和格权，先归一化总参考态，利用迹范数收敛和相对熵下半连续性取极限，右侧以 (3) 的连续上界控制。现有

$$
\log\frac{c_z}{q_m(z)t_z}
=\log\frac{p_{L,R}(l,r)}{p_L(l)p_R(r)}-2\log t_z,
\qquad
t_z^{-2}=\int\frac{p(x\mid m,z)^2}{p(x\mid m)}\,dx,
$$

后式由 $c_z=\|h_{m,z}\|_2$ 和 $c_z t_z=p(z\mid m)$ 得出。代回即证 (2)。

## 反射解释与适用边界

记 $Z'$ 为镜像分离面。给定整个第零层，$Z,Z'$ 条件独立且同律。于是

$$
t_z^{-2}=\frac{p(z,z\mid m)}{p(z\mid m)^2},
\qquad
v_z(x)^2=p(x\mid m,Z=z,Z'=z).
$$

连续情形这里使用联合**密度**的对角值。还可将 (2) 的第二项精确写成

$$
I(X:Z\mid M)+\mathbb E_{M,Z}
D\big(p(X\mid M,Z)\Vert p(X\mid M,Z,Z'=Z)\big). \tag{4}
$$

这是因为 $p(x\mid m,z)=\psi_m(x)v_z(x)/t_z$。式 (4) 第二项一般有贡献，不能直接丢去。若条件化 $M$ 后的通道在少量输出上给出极大似然比，二阶散度和普通互信息可能相差很大。

Ising II 的 [Record/Product](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Record/Product.lean) 对两项使用逐点比值上界。式 (2) 将该要求放宽为平均信息估计，且不引入依赖截断维数的常数。要从这里得到圆盘外部信息 $O(1+R/w)$，仍须将右侧两项的平均和按此尺度控制。在等体积比的分离面上它们只有不依赖尺度的界时，如何将许多局部估计相加也须论证，特别是逐次加上额外记录的条件效应。
