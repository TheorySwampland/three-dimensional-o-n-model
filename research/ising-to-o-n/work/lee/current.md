# 相位曲率增量的流协方差

沿用[正场压强](pressure.md)的双副本多荷流。对有定向约定的内部边 $e$，写 $S_e=\sin(\theta_x-\theta_y)$、$C_e=\cos(\theta_x-\theta_y)$。源角固定于零，内部边加小相位 $A$。记

$$
\mathcal K_h(e,f)=\beta\mathbf1_{e=f}\langle C_e\rangle_h
  -\beta^2\langle S_e S_f\rangle_h.
$$

这是 $-\log Z_h(A)$ 在零偏移处的 Hessian。本页在有限自由盒上给出[相位 Rayleigh 单调性](phase/rayleigh.md)的一个概率解释，并得到排除中间相的一条充分条件。临界点上的空间衰减输入尚缺。

## 有限图 Gram 恒等式

令 $D=\mathcal K_h-\mathcal K_0$。则

$$
D_{ef}=\mathbb E[j_e j_f],
\qquad
\mathbb E[j_e q_i]=\beta h\langle S_e Y_i\rangle_h. \tag{1}
$$

第一式还允许各条边有自己的耦合，此时定义中两个 $\beta$ 改成各自的 $J_e,J_f$。由 $(j,q)\mapsto(-j,-q)$ 的对称性，两式均为协方差。流的条件均值是对定向随机性的平均，不能把右端换成同一份定向的两个实际净流。

**证明。** 在 $A_q(n)$ 的积分中，标记一条 $e$ 的副本，以 $\mathrm i\sin(\nabla_e u)$ 取代相应余弦（参考方向相反时整体反号），得 $A_q(n)j_e/n_e$。固定 $e\ne f$，在两份共轭积分中分别标记 $e,f$，降阶并对 $n,q$ 求和即得

$$
\mathbb E j_e j_f
=4\beta^2\langle\sin(\nabla_e u)\cos(\nabla_e v)
          \cos(\nabla_f u)\sin(\nabla_f v)\rangle.
$$

将右端改写为 $\theta=u-v$、$\theta'=u+v$ 的函数，二者分别为带场和零场的独立自旋。乘积中仅同副本的项有贡献，等于 $\beta^2(\langle S_e S_f\rangle_0-\langle S_e S_f\rangle_h)$。当 $e=f$ 时，先标记两个不同副本，得到的右端不变，左端为 $\mathbb E[(1-1/n_e)j_e^2]$（零重数项取零）。剩余部分由[正场压强的式 (1)](pressure.md#成对展开)补齐。再利用 $\operatorname{div}j=q$ 对第一式作散度，或对 $\theta_i$ 在 $S_e$ 上积分分部，就得到第二式。

因此[带电容量](phase/flow.md)中把齐次场的子集 $S$ 当作一组标签时，所用的确定性角流恰为 $\mathbb E[j_e q(S)]$。若用向量 $\nabla\mathbf1_S$ 表示有向割，则

$$
(\nabla\mathbf1_S)^{\mathsf T}D(\nabla\mathbf1_S)
=\mathbb E q(S)^2
=h^2\sum_{i\in S,j\notin S}T_h(i,j).
\tag{2}
$$

## 中间相要求的横截面关联

仍设 $[a,b]\subset(\beta_\chi,\beta_m)$。固定 $h$，先让自由盒趋于全空间。$D_{ef}$ 的极限来自有限点余弦傅里叶矩的单调性，正弦乘积可写成两个余弦之差。$D_{ee}$ 与最近邻能量增量之间有如下比较，对任意 $p>0$ 及充分小 $h$，

$$
0\le D_{ee}\le C_p\log(1/h)\,\beta\Delta g(\beta,h)+C_p h^p. \tag{3}
$$

证明先在有限盒中按 $n_e\le L$ 与 $n_e>L$ 分开。前者使用 $j_e^2\le L\,j_e^2/n_e$。后者用 $|j_e|\le n_e$ 及

$$
\mathbb E e^{s n_e}=
\frac{Z_h(J_e e^s)Z_0(J_e e^s)}{Z_h(J_e)Z_0(J_e)}
\le \exp(2\beta(e^s-1)) ,
$$

其中只变化这一条键。取固定 $s>0$ 及 $L=C'_p\log(1/h)$ 即得。此处没有把加权重数的均值直接视为常数。

取 $M=M_\beta(h)$、$R=\lfloor c\sqrt{M/h}\rfloor$，$c>0$ 为充分小的固定常数。令 $S$ 为边长 $R$ 的立方体。由三维红外上界、$T_h\le C$ 及 (2) 的有限盒差式取极限，

$$
(\nabla\mathbf1_S)^{\mathsf T}D(\nabla\mathbf1_S)
=hM|S|-h^2\sum_{i,j\in S}T_h(i,j)
\ge \tfrac12 h M R^3.
$$

取立方体六个有向面之一，记对应边指示向量为 $B$。六个面的二次型值由平移和立方对称相等。$D$ 半正定和 Cauchy–Schwarz 因而给

$$
B^{\mathsf T}DB\ge h M R^3/72. \tag{4}
$$

这已移去面对面或邻面之间可能出现的抵消。定义同一平面上平行边的带符号平均

$$
A_R=\frac1{R^2}\sum_{e,f\in B} D_{ef}.
$$

则 $A_R\gtrsim h M R$。另一方面由[压强预算](pressure.md#压强预算)与 (3)，有

$$
\int_a^b\frac{D_{ee}}{hM}\,d\log\beta\le C\log^2(1/h),
$$

其中 $p=2$ 已足够。给定任意趋零的小场序列，Fatou 表明几乎每个 $\beta\in[a,b]$ 都有一条可依赖 $\beta$ 的子列使

$$
\frac{A_R}{D_{ee}}\ \ge\
c(\beta)\frac{R}{\log^2 R}. \tag{5}
$$

这里用 $M^3\ge c_1 h$、$M\le1$，从而 $R\gtrsim h^{-1/3}$ 且 $\log R\asymp\log(1/h)$。$D_{ee}>0$ 由 (4) 与半正定性也可知。

若在候选温区一组正测度的温度上，对每个温度有 $\epsilon>0$，当 $h\downarrow0$ 时总有 $A_R\le C R^{1-\epsilon}D_{ee}$，则 (5) 排除这个区间。比如对同面边若能证

$$
|D_{ef}|\le C D_{ee}(1+\operatorname{dist}(e,f))^{-1-\epsilon}
$$

则满足此条件，常数及 $\epsilon$ 允许依赖温度。这里需要的是相位曲率**增量**相对于其对角项的衰减。单分别估计两个场下的裸电流两点函数，一般会损失趋零的能量差因子。
