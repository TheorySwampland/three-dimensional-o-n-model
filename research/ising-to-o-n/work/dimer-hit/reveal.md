# 逐点揭示与互补幅度下的局部响应

[幅度逐点揭示](../embedding/association/reveal.md)从部分揭示的线性投影得到四阶下界。这里给出另一种下界。每个点只需在其余坐标**全部已知**时计算局部响应，代价为同时考虑两个互补环境。该式不需要展开独立噪声，也不损失对数。

## 一般不等式

令 $r=(r_i)$ 在有限乘积空间上有严格正的 MTP$_2$ 密度，即密度相对于乘积参考测度满足 FKG 格条件。各坐标取有限全序集或紧实区间。为避免版本问题，连续情形取正连续的密度和有界连续函数，允许参考测度为反正弦分布。令 $F,G$ 逐坐标递增。选定每个坐标的非平凡上区间 $U_i$，定义
$$
p_i=\mathbb P(r_i\in U_i\mid r_{-i}),\qquad
a_i(F)=\mathbb E[F\mid r_{-i},r_i\in U_i]-\mathbb E[F\mid r_{-i},r_i\notin U_i] .
$$
则
$$
\boxed{\quad
\operatorname{Cov}(F,G)\ge
\sum_i \left(\mathbb E \sqrt{p_i(1-p_i)a_i(F)a_i(G)}\right)^2 .
\quad}                                                           \tag{1}
$$
右边还可保留每一步已揭示信息后的条件期望平方，再取全期望。

**证明。** 按任意固定次序揭示坐标，在第 $i$ 步记过去为 $A$。两条条件期望鞅的差分正交求和。给定过去，$\mathbb E[F\mid A,r_i]$ 与 $\mathbb E[G\mid A,r_i]$ 都随 $r_i$ 递增，由条件 FKG 与密度比单调即得。故本步条件协方差至少为只保留事件 $r_i\in U_i$ 的协方差
$$
p(1-p)\,b(F)b(G),\qquad
p=\mathbb E[p_i\mid A],\quad
b(F)=\mathbb E[F\mid A,r_i\in U_i]-\mathbb E[F\mid A,r_i\notin U_i].
$$
设 $F_-,F_+$ 是定义 $a_i(F)$ 中的两个条件期望，按低、高区间分别记。两者关于 $r_{-i}$ 均递增，因为将一个坐标限制在区间后仍保留格条件。给定 $A$，剩余坐标在高事件下随机支配在低事件下的分布，因此
$$
b(F)\ge\mathbb E[a_i(F)\mid A,r_i\in U_i]
=\mathbb E[p_i a_i(F)\mid A]/p .
$$
同理 $b(G)\ge\mathbb E[(1-p_i)a_i(G)\mid A]/(1-p)$，这里保留低事件而非高事件。两式相乘再用条件 Cauchy–Schwarz，得到
$$
p(1-p)b(F)b(G)\ge
\left(\mathbb E[\sqrt{p_i(1-p_i)a_i(F)a_i(G)}\mid A]\right)^2 .
$$
最后取期望、用 Jensen 并求和。对一般非负递增函数可将各自的常数平移后单调截断，在二阶可积条件下取极限。

## XY 的应用

取 $r_i=X_i^2$，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$Rr=1-r$。有限零场自由铁磁 XY 图，$f\ge0$，$M=\sum f_i X_i$，令
$$
F(r)=\mathbb E[M^2\mid r],\qquad G(r)=-F(Rr).
$$
由[条件符号的 Ising 分解](../switch/observation.md#振幅的偏序)，$r$ 满足所需格条件，$F,G$ 递增。旋转与两种符号的条件独立给出
$$
\operatorname{Cov}(F,G)=-\kappa_4(M)/3.
$$
取 $U_i=(1/2,1]$，$p_i(Rr_{-i})=1-p_i(r_{-i})$，$a_i(G)(r_{-i})=a_i(F)(Rr_{-i})$。若 $\sum_{j}J_{ij}\le D$，则 $p_i$、$1-p_i$ 均至少为 $e^{-2D}/2$。事实上只固定其它幅度，把角度 $i$ 的相互作用去掉后该点仍为 Haar 先验，恢复作用的权介于 $e^{-D}$ 和 $e^D$。于是
$$
-\kappa_4(M)\ge \frac{3e^{-4D}}4
\sum_i\left(\mathbb E\sqrt{a_i(F)(r_{-i})\,a_i(F)(Rr_{-i})}\right)^2 .
\tag{2}
$$
可进一步显式化。记 $b_i(r_{-i})=F(3/4,r_{-i})-F(1/4,r_{-i})$，指定的数值均放在第 $i$ 个坐标。条件于低、高事件独立各抽一次相应 $r_i$，两者分别落在 $[0,1/4]$、$[3/4,1]$ 的概率均有仅依赖 $D$ 的正下界。由单调性 $a_i(F)\ge c_D b_i$。对 $s=r_i$ 有
$$
\frac{\partial F}{\partial s}=
\frac{f_i}{s}\langle M X_i\rangle_r+
\sum_j\frac{J_{ij}}{2s}
\operatorname{Cov}_r(M^2,X_iX_j).                                   \tag{3}
$$
右端使用第一分量的条件 Ising 模型，$X_i=\sqrt{s}\,\sigma_i$。分别微分 $M^2$ 与条件权重即得；各项非负由 Griffiths。因而对任一邻点选择 $j(i)$，记
$$
D_i(r_{-i})=\int_{1/4}^{3/4}\operatorname{Cov}_{s,r_{-i}}(M^2,X_i X_{j(i)})\,ds .
$$
若所选各边 $J_{i j(i)}\ge c>0$，则 (2) 给出
$$
-\kappa_4(M)\ge c'(D,c)
\sum_i \left(\mathbb E\sqrt{D_i(r_{-i})D_i(Rr_{-i})}\right)^2.           \tag{4}
$$
若磁化方差归一且四阶亏损趋零，这个平方和必须趋零。这里没有假设两份条件 Ising 的能量响应可由无条件热响应下界，亦没有将混合的平方根平均替换成任一侧平均。

## Ising 的应用

对两个独立的同一零场铁磁 Ising 副本 $\sigma,\tau$，设 $r_i=\sigma_i\tau_i$，$S_i^\pm=(\sigma_i\pm\tau_i)/\sqrt2$。给定 $r$，在 $r_i=+1$ 的点上 $S_i^+$ 是 $\sqrt2$ 乘零场 Ising 符号，耦合为 $2J$，其它点为零；$S_i^-$ 在补集上独立且同式。故 $r$ 的密度正比于两个诱导子图 Ising 配分函数之积，满足格条件。具体将第一份的点权推广到 $t_i\in[0,1]$，边权为 $2J_{ij} t_i t_j$，对数配分函数的混合二阶导数逐项非负。第二份同时以 $1-t_i$ 替换后仍然如此，最后取 $t_i=\mathbf1_{r_i=+1}$。

取 $X=\sum f_i\sigma_i$，$F(r)=\mathbb E[(\sum f_i S_i^+)^2\mid r]$，$G=-F(-r)$。两者递增，直接展开有
$$
\operatorname{Cov}(F,G)=-\kappa_4(X)/2 .
$$
以 $U_i=\{+1\}$ 应用 (1) 即得到 (2) 的 Ising 版本，因子取 $2\inf_i p_i(1-p_i)$。在 $\sup_i\sum_j J_{ij}\le D$ 时，该因子有正下界，由两副本的局部能量界即可。

具体地，固定 $r_{-i}$，记 $L$ 为其中的正点，$H=2\sum_{j\in L}J_{ij}\sigma_j$，$B=\sum_{j\in L} f_j\sigma_j$，$\langle\cdot\rangle_L$ 用 $L$ 上的 $2J$ 模型。加回第 $i$ 点并先对其符号求和得
$$
\tfrac12 a_i(F)=f_i^2+
\frac{2 f_i\langle B\sinh H\rangle_L+
\operatorname{Cov}_L(B^2,\cosh H)}{\langle\cosh H\rangle_L}.
$$
即使 $f_i=0$，条件能量项仍可非零。它通常不能由 $\langle B\sinh H\rangle_L^2$ 从下控制，例如 $B$ 只包含一个非零权时 $B^2$ 恒定。要把本页的局部下界用在三维临界，仍须控制互补环境中两项响应的同时出现。
