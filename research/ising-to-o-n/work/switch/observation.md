# 荷二投影与弱观测

这里给出一个有限体积定理，将同一正窗磁化的四阶间隙归结为荷二场的一阶投影与弱观测估计。证明同时使用坐标单调性和全局 $O(2)$ 旋转。它绕开了路径相交代价，但两项尺度假设在三维临界点仍未得到。

## 陈述

在有限铁磁 XY 图取 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$z_i=e^{i\theta_i}$，各点参考测度为均匀概率、零外场。取非负权 $f$ 归一化到 $M=\sum_i f_i X_i$ 满足 $\mathbb E M^2=1$。定义

$$
r_i=X_i^2-\tfrac12,\qquad A(r)=\mathbb E[M^2\mid r],\qquad
D=3-\mathbb E M^4.
$$

取任意实向量 $w$，$\|w\|_2=1$。写 $Q=w\cdot r$，$\chi=\operatorname{Var}Q$。令 $B^0$ 为独立于自旋的标准向量布朗运动，观测过程为

$$
L_t=t r+B^0_t,\qquad t\ge0.
$$

**定理。** 对任意 $T>0$，

$$
D\ge \frac{3}{8T^2}
\left(\int_0^T \mathbb E\,\operatorname{Cov}(A,Q\mid L_t)\,dt\right)^4.\tag{1}
$$

若 $\chi>0$ 且有 $a,b>0$ 使得

$$
\operatorname{Cov}(A,Q)\ge a\sqrt\chi,\qquad
\operatorname{Var}\big(\mathbb E[Q\mid L_{b/\chi}]\big)
\le a^2\chi/8,\tag{2}
$$

则 $D\ge 3 a^4b^2/128$。这里第二个条件观察的是整幅有噪声的格点场，而不是只观察一个标量 $Q$。可把 $L_t$ 改成 $L_t=t r_I+B^0_t$，只观测一个包含 $w$ 支撑的坐标子集 $I$，结论不变。

旋转对称性给出

$$
\operatorname{Cov}(r_i,r_j)=\tfrac18 C(2i-2j),\qquad
\operatorname{Cov}(A,r_i)=\tfrac18\sum_{u,v} f_u f_v C(u+v-2i).\tag{3}
$$

因此 (2) 的第一条说，归一化荷二场在磁化平方上有正比例的投影。由[三角反例](triangle.md)，不能直接从一般图逐点乘积比较获得这一条。

## 振幅的偏序

给定 $r$ 后，$X,Y$ 两种符号分别服从相互独立的零场 Ising 系，边耦合分别为 $J_{ij}\sqrt{(1/2+r_i)(1/2+r_j)}$ 与 $J_{ij}\sqrt{(1/2-r_i)(1/2-r_j)}$。$r$ 的边缘是单点反正弦分布的乘积乘这两个 Ising 配分函数，再作归一化，关于 $r\mapsto-r$ 对称。

此边缘满足 FKG 格条件。事实上，在开区间内对第一种 Ising 的对数配分函数求两个不同坐标的混合导数，有两类项。边耦合的混合导数乘该边二点函数非负，两个边耦合导数的乘积乘两边变量的协方差也非负。这里用零场铁磁 Ising 的两条 Griffiths 不等式。第二个配分函数经所有坐标同时反号，符号结论不变。积分混合偏导得到对数超模性，乘单点因子不改变格条件。可先限于闭子区间、用有限网格上的 FKG 不等式再取极限。特别地，给边缘再乘任意各点独立的正密度因子，仍有正关联。

$A$ 是坐标递增函数，因为其展开是非负权重乘两个非负振幅和条件 Ising 二点函数的和，后者随耦合递增。置 $A^*(r)=-A(-r)$，也是递增的。令 $M'=\sum_i f_iY_i$，由条件独立与旋转对称，

$$
\mathbb E[A(r)A(-r)]=\mathbb E[M^2(M')^2]=\tfrac13\mathbb E M^4.
$$

因此 $D/3=\operatorname{Cov}(A,A^*)\ge0$，并有 $\operatorname{Var}A\le\mathbb E M^4-1\le 2$。式 (3) 只需在 $r_i=(z_i^2+\bar z_i^2)/4$ 中保留总电荷为零的项。

## 单调的观测表示

令 $\mu$ 为 $r$ 的分布，$\mathcal F_t$ 为截至 $t$ 的观测信息。$r$ 的后验分布只依赖 $L_t$，并且在 $L_t=l$ 时等于

$$
\mu_{t,l}(dr)=
\frac{\exp\{l\cdot r_I-t\|r_I\|^2/2\}\,\mu(dr)}
{\int \exp\{l\cdot u_I-t\|u_I\|^2/2\}\,\mu(du)}.
$$

这是常漂移高斯增量似然的直接相乘。也可用布朗桥与端点独立得到相同结论。它对所有 $t,l$ 满足上节的 FKG 条件。置 $m_i(t,l)=\mu_{t,l}(r_i)$，$i\in I$，$F(t,l)=\mu_{t,l}(A)$。这些函数关于 $l$ 递增，因为每个偏导都是两个递增函数的后验协方差。它们关于 $l$ 全局 Lipschitz，常数可依赖有限图。$m$ 关于 $l$ 为奇函数。

定义创新过程

$$
B_t=L_t-\int_0^t m(s,L_s)\,ds .
$$

它是 $\mathcal F_t$ 下的标准布朗运动。确实，对 $s<t$，$\mathbb E[L_t-L_s\mid\mathcal F_s]=(t-s)m(s,L_s)$，而 $m(u,L_u)$ 是鞅，所以 $B$ 是连续鞅。减去有限变差项不影响二次协变差，故由 Lévy 表征得结论。反过来，给定连续驱动 $B$，积分方程

$$
L_t=B_t+\int_0^t m(s,L_s)\,ds
$$

有唯一解。逐次代入并用 $m$ 的单调性可知 $B\le \widetilde B$ 在整个时间段逐坐标成立时，$L\le\widetilde L$。驱动取反使解取反。

由此 $U(B)=F(T,L_T)$ 是布朗路径的递增函数，$\mathbb E[A^*\mid\mathcal F_T]=-U(-B)$。后验正关联给出

$$
D/3\ge\operatorname{Cov}(U(B),-U(-B)).\tag{4}
$$

## 高斯插值

取独立标准布朗运动 $B'$。令 $B^{(s)}=sB+\sqrt{1-s^2}B'$，$s\in[0,1]$。函数

$$
\Phi(s)=\operatorname{Cov}(U(B),-U(-B^{(s)}))
$$

递增。证明时先取有限网格的分段线性插值。$U$ 关于归一化增量递增，$-U(-\cdot)$ 也如此。在有限维，相关系数求导加高斯分部积分，导数就是两函数对应坐标偏导乘积的期望之和，故非负。可用高斯平滑处理非光滑函数。网格趋细时，路径一致收敛，解关于驱动一致连续，函数有界，故可取极限。

记 $c_k$ 为 $U$ 在第 $k$ 阶齐次 Hermite 空间的投影平方范数。有限维归一化 Hermite 多项式的生成函数给出

$$
\Phi(s)=\sum_{k\ge1}(-1)^{k+1}s^k c_k,\qquad
\sum_{k\ge1}c_k=\operatorname{Var}U\le 2.
$$

也可全程用有限网格，因为后文只需保留标准化终点 $w\cdot B_T/\sqrt T$ 这一个一次坐标。记 $d=\mathbb E[U(B)\,w\cdot B_T/\sqrt T]$，则 $d^2\le c_1$。于是 $\Phi(1)\ge\Phi(s)\ge s d^2-2s^2$。取 $s=d^2/4\le1$，得到 $\Phi(1)\ge d^4/8$。这一部分与[高斯半群插值的定量相关不等式](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2021.69)有相同的思想，此处只用初等的一次投影截断。

最后 $B_T$ 是观测可测的，故

$$
\begin{aligned}
\sqrt T\,d
&=\mathbb E[A\,w\cdot B_T]\\
&=T\mathbb E[AQ]-\int_0^T\mathbb E\big[\mathbb E[A\mid\mathcal F_t]\mathbb E[Q\mid\mathcal F_t]\big]dt\\
&=\int_0^T\mathbb E\,\operatorname{Cov}(A,Q\mid L_t)\,dt.
\end{aligned}
$$

与 (4) 合并即得 (1)。若 (2) 成立，取 $T=b/\chi$，利用条件均值方差随时间不减和 $\operatorname{Var}A\le2$，可知整个时间段上平均后验协方差至少 $a\sqrt\chi/2$。代入得到所述常数。

## 尚需的估计

记 $K_t=\operatorname{Cov}(r_I,r_I\mid L_t)$。由后验公式求导和 Itô 公式，$\mathbb E[Q\mid\mathcal F_t]$ 的随机微分为 $(K_t w)\cdot dB_t$，因此 (2) 的第二条可由

$$
\mathbb E\|K_t w\|_2^2\le C\chi^2,\qquad 0\le t\le b/\chi
$$

与 $b$ 充分小推出。后验 FKG 只给出 $K_t$ 逐项非负，不能将 $\mathbb E K_t\preceq K_0$ 直接平方来证明此界。该弱观测估计、(2) 第一条的统一投影下界，以及在所有临界尺度上保留两条估计，仍是独立的缺口。

## 静态替代条件

还可完全避开对随机后验的分析。设 $L_Q$ 是使下式对任意光滑 $g$ 成立的最小常数

$$
|\operatorname{Cov}(Q,g(r_I))|^2\le L_Q\,\mathbb E \|\nabla g(r_I)\|_2^2.
$$

则

$$
\operatorname{Var}\big(\mathbb E[Q\mid L_t]\big)\le t L_Q.\tag{5}
$$

确实，对任意有界 $u$，令 $Z$ 为标准高斯向量，$g(v)=\mathbb E_Z u(\sqrt t v+Z)$。高斯分部积分与一次投影的 Bessel 不等式给出

$$
\|\nabla g(v)\|^2
=t\|\mathbb E_Z[Z u(\sqrt t v+Z)]\|^2
\le t\operatorname{Var}_Z u(\sqrt t v+Z).
$$

代入变分定义，得到 $|\operatorname{Cov}(Q,u(L_t/\sqrt t))|^2\le t L_Q \operatorname{Var}u(L_t/\sqrt t)$。取条件期望本身作 $u$ 即证 (5)。若 $L_Q\le C\chi^2$，可取 $b=a^2/(8C)$。这只需一个指定方向的负 Sobolev 范数界。给出向量场 $V$ 使 $\mathbb E[Q g(r_I)]=\mathbb E[V\cdot\nabla g(r_I)]$ 且 $\mathbb E\|V\|^2\le C\chi^2$ 也已足够。

将上面的 $L_Q$ 换成 $L_A$，对 $\operatorname{Cov}(A,g(r_I))$ 作相同定义，结论亦适用。此时若 $L_A\le C\chi$，可直接用 $\operatorname{Var}(\mathbb E[A\mid L_t])\le tL_A$ 和 $\operatorname{Var}(\mathbb E[Q\mid L_t])\le\chi$ 控制已观测部分，取 $b=a^2/(4C)$ 仍得到相同形式的间隙。这里未断言这些静态条件在临界点成立。

当 $w\ge0$ 时，上面两项静态条件都只需对坐标递增的 $g$ 验证。因为实际代入的 $u$ 是 $Q$ 或 $A$ 的后验均值，两者由后验 FKG 随观测递增，高斯平滑也保留此性质。

一个基准成本来自全局角旋转。写 $P=\sum_{i\in I}w_i\sin(2\theta_i)/4$，则 $(\sum_j\partial_{\theta_j})P=Q$。全局旋转不变性给出

$$
\mathbb E[Q g(r_I)]
=\mathbb E\left[P\sum_{i\in I}\sin(2\theta_i)\,\partial_i g(r_I)\right].
$$

故可取 $L_Q\le |I|\,\mathbb E P^2=|I|\chi/4$。若 $\chi/|I|\to0$，这个粗界与所需的 $\chi^2$ 之间还差一个随尺度变化的因子，单独使用不能给出一致间隙。

把该向量场再条件于 $r$ 会保留两个符号系之间的抵消。具体地，令 $A_{ij}(r)=\mathbb E[X_iX_j\mid r]$，则

$$
V_i(r)=\mathbb E[P\sin(2\theta_i)\mid r]
=\sum_{j\in I} w_j A_{ij}(r) A_{ij}(-r).
$$

这是一个完全静态的候选。$w\ge0$ 时各项非负，且 $\mathbb E V_i=\operatorname{Cov}(r_i,Q)$。所需二阶矩界因此只需同时证明

$$
\sum_i(\mathbb E V_i)^2\lesssim\chi^2,\qquad
\sum_i\mathbb E[V_i^2]\lesssim\sum_i(\mathbb E V_i)^2.
$$

第一项只涉及荷二两点函数；第二项涉及条件 Ising 关联乘积的涨落。由这两个条件推出 (1) 的应用不需要控制全体带符号外场的响应。
