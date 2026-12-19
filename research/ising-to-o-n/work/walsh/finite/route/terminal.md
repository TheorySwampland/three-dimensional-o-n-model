# 放开一个公共端角的二次型误差

在任意有限铁磁 XY 图上保留三组终端 $A,B,C$，各组内部共用一个角，其余角均积分。可以有非负场，只需将其画成到相应终端的边。在三端对齐时，记端点净荷为 $Q_A,Q_B,Q_C$，令
$$
\alpha=-\operatorname{Cov}(Q_A,Q_B),\quad
\beta=-\operatorname{Cov}(Q_B,Q_C),\quad
\gamma=-\operatorname{Cov}(Q_A,Q_C),\quad
S=\operatorname{Var}Q_B=\alpha+\beta.
$$
三系数非负，见[端角相位](../../../embedding/phase.md)。保持 $A,C$ 为端点，将 $B$ 的公共角以 Haar 概率积分，所得两端曲率记为 $T$。这一步保留 $B$ 组内接线。等价地 $T=\operatorname{Var}(Q_A\mid Q_B=0)$，因为角积分恰提取零荷。

**定理。** 对绝对常数 $C_0$，有
$$
\boxed{\quad
0\le \gamma+\frac{\alpha\beta}S-T
\le C_0\frac{\min(\alpha,\beta)}{1+S}
\le 2C_0\frac{\alpha\beta}{S(1+S)}.
\quad} \tag{1}
$$
$S=0$ 时比值取零，此时 $Q_B$ 恒为零。特别地，在 $S$ 大时，把 $B$ 按普通电网络的串联规则消去，误差至多是串联项的 $O(S^{-1})$。小 $S$ 时可另用[整数修正](../release.md)。

第一项的符号来自[实相位 Rayleigh 比较](../../../lee/phase/rayleigh.md)。对 $A,C$ 两端角速度取 $1,0$，把自由的 $B$ 点用强度趋于无穷的边接到角速度为 $b$ 的新终端，曲率只能增加，故
$$
T\le \gamma+\alpha(1-b)^2+\beta b^2.
$$
对 $b$ 优化即得。锁定极限可先将新边归一化，平移 $B$ 角后其余被积函数的头两阶角导数一致有界。

## 三元行列式

用[多端齐次稳定逼近](../../../embedding/phase.md#应用到端点净荷)，把每条边替换为
$$
\left(1+\frac{J}{2m}\frac{z_i}{z_j}\right)^m
\left(1+\frac{J}{2m}\frac{z_j}{z_i}\right)^m,
\qquad z_i=e^{i\theta_i},\quad m>\max_e J_e .
$$
清分母、提取内部平衡次数后得到三元齐次实稳定多项式 $p$，归一为 $p(1,1,1)=1$。其指数向量 $(N_A,N_B,N_C)$ 是近似端点净荷加固定整数向量。近似净荷整体反号对称，故各个平移量就是对应期望。

由[Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，有
$$
p(z_A,z_B,z_C)=\det(z_A P_A+z_B P_B+z_C P_C),
\qquad P_A+P_B+P_C=I ,
$$
其中三个矩阵均实对称。它们半正定，因为 $p(\mathbf1+t e_i)>0$ 对 $t\ge0$ 成立，负特征值会导致正实根。下文先在此有限逼近中计算，$\alpha,\beta,\gamma,S,T$ 暂代表相应的净荷协方差和条件方差。

取 $P_B$ 的对角基，令 $P_B=\operatorname{diag}(1-d_i)$，$D=\operatorname{diag}(d_i)$。因 $0\le P_A\le D$，可写 $P_A=D^{1/2}R D^{1/2}$，$0\le R\le I$，在 $D$ 核上取零。令 $\eta_i$ 为独立参数 $d_i$ 的 Bernoulli 变量，$I_\eta=\{i:\eta_i=1\}$。将 $z_C=1$，按 $z_B P_B$ 的对角项展开行列式，得到
$$
p(z_A,z_B,1)
=\mathbb E\left[z_B^{\sum_i(1-\eta_i)}
\det\big(I+(z_A-1)R_{I_\eta,I_\eta}\big)\right].
$$
右边行列式是概率母函数，因为该主子矩阵的特征值在 $[0,1]$ 内。于是可取 $N_B=\sum(1-\eta_i)$，给定 $\eta$ 后 $N_A$ 的均值和方差分别为
$$
L(\eta)=\sum_i r_i\eta_i,\qquad
V(\eta)=\sum_i r_i\eta_i-\sum_{i,j}|R_{ij}|^2\eta_i\eta_j,
\qquad r_i=R_{ii}.
$$
写 $s_i=d_i(1-d_i)$，则
$$
S=\sum_i s_i,\qquad \alpha=\sum_i r_i s_i,\qquad
\operatorname{Var}L=\sum_i r_i^2s_i.\tag{2}
$$
条件 $Q_B=0$ 正是 $U:=\sum_i(\eta_i-d_i)=0$，记条件平均为 $\mathbb E_0$。

## 中心条件下的两个估计

设 $X_i=\eta_i-d_i$。有统一估计
$$
 |\mathbb E_0 X_i|\le C\frac{s_i}{1+S},\qquad
 \left|\mathbb E_0 X_i X_j+\frac{s_i s_j}S\right|
 \le C\frac{s_i s_j}{S(1+S)}\quad(i\ne j,\ S>0).\tag{3}
$$
证明只用 $U$ 是整数，关于零对称，且特征函数 $\Phi(t)$ 非负。这里 $U=-Q_B$，非负性由近似配分函数在实角上严格正得到。

令 $\phi_i(t)=\mathbb E e^{itX_i}$，$u_i(t)=\mathbb E X_i e^{itX_i}$。则
$$
 \Phi=\prod_i\phi_i,\qquad
 |\phi_i|^2=1-2s_i(1-\cos t),\qquad
 u_i=s_i e^{-itd_i}(e^{it}-1).
$$
在 $|t|\le1/2$，
$$
\log\Phi=-St^2/2+O(St^4),\qquad
 u_i/\phi_i=s_i\frac{e^{it}-1}{1+d_i(e^{it}-1)}.
$$
故 $\int_{-\pi}^{\pi}\Phi(t)\,dt\ge c/\sqrt{1+S}$，由中心区间积分和全区间非负性可知。在中心区间，$\operatorname{Re}(u_i/\phi_i)=O(s_it^2)$，而
$$
 \operatorname{Re}\frac{u_i u_j}{\phi_i\phi_j}
 =-s_i s_j t^2+O(s_i s_j t^4).
$$
后式用实部为偶函数和分母一致离零。区域 $1/2\le |t|\le\pi$ 上，去掉任意至多两个因子的 $\Phi$ 乘积模至多 $C e^{-c S}$，因 $|\phi_i|\le e^{-s_i(1-\cos t)}$。此处直接用未作除法的 $u_i$，故没有小分母。

当 $S\ge1$，以 $\Phi$ 为权的 $t^2$ 平均为 $1/S+O(S^{-2})$，$t^4$ 平均为 $O(S^{-2})$。第一式由中心区间
$$
|\Phi(t)-e^{-St^2/2}|\le C S t^4 e^{-cSt^2}
$$
与高斯积分得到。对 $U=0$ 作 Fourier 反演，求 $\mathbb E_0 X_i$ 时在乘积中以 $u_i$ 换掉 $\phi_i$，两点时换掉两项。上述估计给出 (3)。若 $0<S<1$，分母有常数下界，直接用 $|u_i|\le2s_i$ 即够。

## 二次型误差

由 (3)，对任意 $i,j$ 包括相等者有
$$
 |\mathbb E_0\eta_i\eta_j-\mathbb E\eta_i\eta_j|
 \le C\frac{s_i+s_j}{1+S}.
$$
这里用了 $s_i s_j/S\le C(s_i+s_j)/(1+S)$。因为 $\sum_j |R_{ij}|^2=(R^2)_{ii}\le r_i$，所以
$$
 |\mathbb E_0 V-\mathbb E V|\le C\alpha/(1+S).\tag{4}
$$
再由 (3)，条件协方差在 $i\ne j$ 时为 $-s_i s_j/S+O(s_i s_j/[S(1+S)])$，条件对角方差与 $s_i$ 相差至多 $Cs_i/(1+S)$，后者用 Bernoulli 方差仅依赖均值。加权求和得
$$
 \left|\operatorname{Var}_0 L-\operatorname{Var} L+\frac{\alpha^2}S\right|
 \le C\frac{\alpha}{1+S}.
$$
的确，非对角误差至多 $C\alpha^2/[S(1+S)]$，补全平方的对角项 $\sum r_i^2s_i^2/S$ 由 $s_i\le\min(S,1/4)$ 控制。

结合 (4) 与全方差公式，条件方差 $T$ 和 $\operatorname{Var}Q_A-\alpha^2/S=\gamma+\alpha\beta/S$ 相差至多 $C\alpha/(1+S)$。交换 $A,C$ 后同理得到 $C\beta/(1+S)$。若实际 $S>0$，近似中最终也有 $S>0$。近似边权及头两阶实角导数一致收敛，积分掉 $B$ 的分母也趋于严格正值，因此可取极限，完成 (1)。

本结论只放开一个公共角。若 $B$ 表示一个分隔层，首先已把层内各点接线，此处没有估计撤销这些层内接线的损失，因而还不能推出临界平板的中性剩余压强界。
