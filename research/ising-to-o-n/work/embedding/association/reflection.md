# 单分量反射、FK 回路与零绕数

在有限横截面 $B$ 与时间环 $C_n$ 的直积上考虑无外场铁磁 XY，时间长度 $n\ge4$。横截面可开边界或周期，耦合在时间平移下不变。取时间接缝 $S$，对 $S$ 上各键把一端反射为 $\rho(X,Y)=(-X,Y)$，记所得配分函数与原配分函数之比为 $R$。记 $W$ 为原系统在该方向的守恒整数净流。

**结论。** 有
$$
0<R
=\mathbb P_{\rm FK}(\text{每条开放回路与 }S\text{ 相交偶数次})
=\mathbb P_{\rm loop}(\text{每个配对圈的绕数为偶数})
\le\mathbb P(W=0).
\tag{1}
$$
两种概率对应不同的抽样空间。此处的 loop 只用一份物理系统，[双盖恒等式](../../continuity/winding.md)的偶绕事件则用两份。

## FK 表示

先抽 $r_i=X_i^2$ 的原幅度律。条件在 $r$ 上，两组符号是独立的零场 Ising 模型，见[条件符号分解](../gram.md)。只有第一组耦合在接缝变号，记其正强度为 $L_{ij}=J_{ij}\sqrt{r_i r_j}$，$\epsilon_e=-1$ 于接缝、其他处为 $+1$。逐边用
$$
e^{L_e\epsilon_e\sigma_i\sigma_j}
=e^{-L_e}\big[1+(e^{2L_e}-1)\mathbf1_{\sigma_i=\epsilon_e\sigma_j}\big].
$$
固定开放边集 $A$，若存在负号积为 $-1$ 的开放闭路，则符号无解。否则每个连通分量恰有两种赋值，计数与无反射相同。因此给定幅度时的配分比就是权
$$
2^{k(A)}\prod_{e\in A}(e^{2L_e}-1)
$$
归一化后，所有开放回路均偶次经过接缝的概率，$k(A)$ 含孤立点。再对原幅度取平均即为式 (1) 的第一种表示。该事件对开放边递减。给定幅度的 FK 律有 FKG 且随幅度随机递增，所以联合律正关联。事实上，递增函数的条件协方差非负，条件均值随幅度增加，再用幅度 FKG 即可。

## 单份配对圈

将各键作用按边次数 $m_e$ 展开，副本带编号。各点奇数半边时积分为零，度数 $2k_i$ 时对所有完全配对求和，每种配对的顶点因子为 $1/(2^{k_i}k_i!)$。这由标准二维高斯拆成均匀方向和独立半径再用 Wick 公式得到。闭圈沿普通键收缩单位矩阵，沿接缝收缩 $\rho$，得到 $\operatorname{Tr}\rho^{w_\ell}$，其中 $w_\ell$ 为任一定向下圈的代数绕数。原系统下每圈因子二，反射后奇绕数给零、偶绕数给二。故第二种表示成立。该律的权为
$$
\frac{1}{Z}\prod_e\frac{J_e^{m_e}}{m_e!}
\prod_i\frac1{2^{k_i}k_i!}\ 2^{\#\text{圈}}.
$$

改用转角 $a$ 的旋转，圈因子变成 $2\cos(a w_\ell)$。于是
$$
\mathbb P(W=0)=
\mathbb E_{\rm loop}\,\mathbb P_{\eta}\!
\left(\sum_\ell\eta_\ell w_\ell=0\,\middle|\,(w_\ell)_\ell\right)
$$
其中 $\eta_\ell$ 独立等概取两种符号。所有绕数为偶与带符号和为零之间没有逐构形的蕴涵。

## 传递谱

用[横截面传递算子](../../lee/spectrum.md) $K$，反射和整体旋转作用在层角函数空间上。记旋转整体电荷 $q$ 的投影为 $P_q$，反射算子为 $U_\rho$。有 $U_\rho P_q=P_{-q}U_\rho$，$K$ 与这些对称性对易。故
$$
R=\frac{\operatorname{Tr}(K^n U_\rho)}{\operatorname{Tr}K^n}
=\frac{\operatorname{Tr}(K^n P_0 U_\rho)}{\operatorname{Tr}K^n}.
$$
零荷内的反射偶、奇投影记为 $P_{0,+},P_{0,-}$，则
$$
\boxed{\quad
\mathbb P(W=0)-R
= 2\,\frac{\operatorname{Tr}(K^n P_{0,-})}{\operatorname{Tr}K^n}\ge0.\quad}
$$
$K$ 的正性来自逐点卷积的非负 Bessel 系数，紧性与 $n\ge4$ 保证上述迹存在。严格正性 $R>0$ 也由原始反射后的实指数积分得到。式 (1) 给出了统一控制零绕数质量的充分条件，临界点下反射比值的一致下界仍需另证。

## 奇偶差的等价判据

记 $\Phi(a)=\mathbb E e^{\mathrm i aW}$。同一有限图上有

$$
 \boxed{\qquad
 \Phi(\pi/2)^4\le\Phi(\pi)\le R^2\le\mathbb P(W=0)^2 ,
 \qquad \Phi(\pi/2)\le R .
 \qquad}                                                        \tag{2}
$$

第一项来自[实角代价的平行四边形不等式](../../ising-ii/winding.md#从一个原子到所有实角)，取两角都为 $\pi/2$。最后一项直接由单份配对圈得到。若至少有一条奇绕圈，$\prod_\ell\cos(\pi w_\ell/2)=0$，否则乘积至多为一。

中间的 $\Phi(\pi)\le R^2$ 可直接看出两个符号投影的作用。给定 $r=X^2$，以 $A(r)$ 记第一组符号中无奇绕开放回路的条件概率。反射一轴给 $R=\mathbb E A(r)=\mathbb E A(1-r)$。旋转 $\pi$ 恰将两轴符号在接缝同时反转，故
$$
 \Phi(\pi)=\mathbb E[A(r) A(1-r)] .
$$
$A(r)$ 递减，$A(1-r)$ 递增。由幅度 FKG 即得上界。

所以在三维周期立方体上，以下任一项都等价于[零绕数质量判据](../../ising-ii/winding.md)，也等价于[全部固定指数矩](../cover.md)的一致界。

* 沿二进边长，一个固定投影的 FK 无奇绕开放回路概率一致远离零。
* 沿二进边长，一份物理配对图的所有圈都偶绕的概率一致远离零。
* 沿二进边长，仅总绕数的奇偶差 $\mathbb P(W\ \text{偶})-\mathbb P(W\ \text{奇})$ 一致远离零。

确实，零绕数质量的下界推出所有实角特征函数的一致正下界。反向用 (2) 即可。总绕数的奇偶检验只需模二信息；它和逐圈检验的等价性在这里指各自的一致概率下界。

## 与双盖热迹的定量比较

取同一个横截面和时间方向，写 $Z_n=\operatorname{Tr}(K^n)$，并记
$$
 A=\frac{Z_{2n}}{Z_n^2},\qquad
 H(n)=\log\operatorname{Tr}(K/\|K\|)^n .
$$
则对每个这样的有限图，直接有
$$
 \boxed{\qquad
 A\le R\le\sqrt A,\qquad
 \tfrac12 H(n)\le-\log R\le2H(n).
 \qquad}                                                        \tag{3}
$$

证明选用与原反射共轭的 $\theta\mapsto-\theta$。取两份系统，以 $\alpha+\delta,\alpha-\delta$ 为其角变量，展开公共边重数 $m$，见[同号双盖](../cover.md#同号纯虚双盖)。在无偏移两份原图的归一化下，给定公共重数，$\alpha,\delta$ 的实坐标配对相互独立且同分布。以 $f(m)$ 记其中任一套配对圈全为偶绕的条件概率。

若只交换两张图在接缝处的连接，$\alpha$ 不变，$\delta$ 受反射，故 $A=\mathbb E f(m)$。若两独立原图的接缝均作同一个角反射，则边对的余弦和成为
$$
 2\cos(\alpha_x+\alpha_y)\cos(\delta_x+\delta_y).
$$
因而两套角都受反射，$R^2=\mathbb E f(m)^2$。由 $0\le f\le1$ 得 $A^2\le R^2\le A$。最后 $-\log A=2H(n)-H(2n)$，而 $0\le H(2n)\le H(n)$。此处没有用三维假设或形状比较。

## 与 Ising 的比较

在[周期 Ising 双盖](../../continuity/ising.md#环面反周期与双盖)中，记单份反周期比为 $R_{\mathrm I}$，两倍周长的配分函数除以两份原图的配分函数为 $A_{\mathrm I}$。设边耦合非负，零外场。同样取一条时间接缝，则

$$
 R_{\mathrm I}\le A_{\mathrm I}\le(1+R_{\mathrm I}^2)/2 .
$$

证明取两份自旋 $\sigma,\tau$，令 $S=\{i:\sigma_i=\tau_i\}$。给定 $S$，两个分量 $(\sigma+\tau)/2,(\sigma-\tau)/2$ 在各自支撑上为独立的 Ising，耦合均取两倍。无偏移时 $S$ 的权重正比于 $Z_{2J}(S) Z_{2J}(S^c)$，其中配分函数取诱导子图。该权满足 FKG 格条件。确实，把 $S$ 的指示向量延拓成 $a\in[0,1]^V$，分别用 $2J_{ij}a_i a_j$ 与 $2J_{ij}(1-a_i)(1-a_j)$ 为两图耦合。两个对数配分函数的混合偏导均非负，见[条件符号分解](../gram.md#条件符号)。限制回指示向量即得格条件，参考测度归一使孤立点无额外因子。

以 $B(S)$ 记双倍耦合诱导图上的反周期比。它是无奇绕 FK 开圈的概率，所以随 $S$ 递减，$B(S^c)$ 则递增。若在接缝处交换副本，只有差分量受反号，故 $A_{\mathrm I}=\mathbb E B(S^c)=\mathbb E B(S)$。若两副本各自反周期，则两分量都受反号。由 FKG，
$$
 R_{\mathrm I}^2=\mathbb E[B(S)B(S^c)]\le A_{\mathrm I}^2 .
$$
反向用 $(1-B(S))(1-B(S^c))\ge0$ 得第二个不等式。这里上面的端点顺序与 XY 的 (3) 有别。两份 Ising 的两个符号占据互补支撑；两份 XY 的和角、差角配对则在给定公共边重数后独立同分布。

对一般有限图，令 $S$ 是任意接缝边集，$Z_0$ 为原配分函数，$Z_\pi$ 为将 $S$ 上各键一端的整个自旋取负后的配分函数，$Z_{\rm cov}$ 为在 $S$ 交换两张所得双盖的配分函数。则零场铁磁 Ising 和 XY 都满足
$$
 Z_0 Z_\pi\le Z_{\rm cov}\le Z_0^2 .
$$
Ising 用 $R_{\mathrm I}\le A_{\mathrm I}$，XY 用 $\Phi(\pi)\le R^2\le A$。这些步骤中只用到与 $S$ 相交的奇偶性。时间周期图才需要额外的层转移来解释热迹与绕数。
