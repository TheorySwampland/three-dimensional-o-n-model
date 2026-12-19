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
