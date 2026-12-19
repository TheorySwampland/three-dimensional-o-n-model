# 能量协方差、定向电流和荷二读数

本文给出任意有限零场 XY 铁磁图上的有界电荷换位与能量比较。点积归一化为 $E_{ab}=s_a\cdot s_b=\cos(\theta_a-\theta_b)$，$G_{ab}=\langle E_{ab}\rangle$。令 $C(P)=Z(P)/Z(0)$ 为整数电荷的归一化积分，$K_{ac}=C(2a-2c)$。全部端点保留标签，以下第一式不限制端点的相对位置。

## 精确比较

取 $P=ab|cd,Q=ac|bd,R=ad|bc$。沿用[双副本定向数](../switch/identity.md)的正线性泛函、$n_P,n_Q,n_R$ 及配对权 $W_P,W_Q,W_R$。则

$$
\boxed{\displaystyle
0\le\operatorname{Cov}(E_{ab},E_{cd})
=\tfrac12[(n_Q-n_R)^2]
=\tfrac12 C(a+b-c-d)-4D_{ab|cd}
\le\tfrac12 C(a+b-c-d),}
\tag{1}
$$

其中 $D_{ab|cd}=\langle X_aX_b\rangle\langle Y_cY_d\rangle-\langle X_aX_bY_cY_d\rangle$。确实，乘积化和差给
$\langle E_{ab}E_{cd}\rangle=\tfrac12[n_Q^2+n_R^2]$，而 $G_{ab}G_{cd}=[n_Q n_R]$。再用 $n_P=W_Q+W_R$，$n_Q-n_R=W_R-W_Q$ 和 $D_{ab|cd}=\tfrac12[W_QW_R]$ 即得。也可以从[幅度 FKG 比较](gram.md)直接读出上界。式 (1) 对任意非负外腿加权继续成立，包括对每一对使用非负二元权。

能量协方差还有有向流的解释。对双真空边重数 $m$，质量为 $[N_0^2]$ 中的对应项，$N_0$ 是平衡定向数。给定 $m$ 取一套均匀平衡定向 $\epsilon$，用事先指定的参考方向记每条带号边副本上的符号。记
$c_m(e_i,f_j)=\mathbb E[\epsilon_{e_i}\epsilon_{f_j}\mid m]$。若 $e,f$ 是实际边，则

$$
J_eJ_f\operatorname{Cov}(E_e,E_f)
=\tfrac12\mathbb E_m\sum_{i\le m_e,j\le m_f}^{\ne} c_m(e_i,f_j)^2.
\tag{2}
$$

上标删去同一个副本与自身的配对，$e=f$ 时保留所有不同的有序副本对。证明把两份独立角变量写成 $\alpha+\delta,\alpha-\delta$。用两份能量之差之积的一半表达协方差，得到 $2\langle\sin\nabla_e\alpha\sin\nabla_f\alpha\sin\nabla_e\delta\sin\nabla_f\delta\rangle$。双份作用按 $2J_g\cos\nabla_g\alpha\cos\nabla_g\delta$ 的次数 $n_g$ 展开。每层两个正弦贡献两条指定边，单层积分等于
$-2^{-|n|-2} N_0(m)c_m(e_i,f_j)$，其中 $m=n+\mathbf1_e+\mathbf1_f$。两层平方，乘原展开权并改写阶乘便得 (2)。

## 有界电荷的局部换位

固定 $Q\in\mathbb N$、$0<j_0\le J_*<\infty$。对总和为零且正电荷总量 $|q|_+\le Q$ 的任意 $q$，以及 $j_0\le J_{uv}\le J_*$ 的一条边，有只依赖 $Q,j_0,J_*$ 的有限数 $A$ 使

$$
C(q+u-v)\le A C(q).
\tag{3}
$$

图的顶点数、度数、其余耦合均不进入常数。

**删边估计。** 删去 $uv$ 这条边，在余图上记 $H_k=Z_{\rm del}(q+k(u-v))$。对整数 $k>Q$，

$$
(k-Q)H_k\le k^2 H_{k-2}.
\tag{4}
$$

给 $q$ 加上 $k$ 个 $u$ 的正端头及 $k$ 个 $v$ 的负端头，各端头均带独立标签，重合的端头也先不约掉。所有有向流的每个顶点把出入半边（含端头）均匀配对，余下有 $k+|q|_+$ 条开迹。至少 $k-Q$ 条开迹连接指定两组端头，标记其中一条，把它的端头及整条迹反向，保持无向配对不变。反向后每点平衡，指定配对的分母依赖于全度数，保持不变。边副本按无向边逐条编号，无向重数的阶乘亦不变。新电荷为 $q+(k-2)(u-v)$。保留被反转的两个端头标签即可识别原来标记的迹并复原，故右侧最多有 $k^2$ 组标签。电荷配分函数与外端头的补入抵消无关，因为每个平衡定向的配对权之和恒为 $1$。这证明 (4)。对 $H_{-k}$ 同理交换 $u,v$。

**边上的指数尾。** 设 $s=J_{uv}$。先固定边上的净流量，则

$$
Z(q)=\sum_{k\in\mathbb Z}I_{|k|}(s)H_k,\qquad
I_k(s)=\sum_{m\ge0}\frac{(s/2)^{2m+k}}{m!(m+k)!}\quad(k\ge0).
$$

由级数逐项比较，$I_k(s)/I_{k-2}(s)\le J_*^2/(4k(k-1))$ 对 $k\ge2$ 成立。与 (4) 合并，令 $p_k=I_{|k|}(s)H_k$，得

$$
p_{\pm k}\le\frac{J_*^2 k}{4(k-1)(k-Q)}p_{\pm(k-2)},\qquad k>\max\{Q,1\}.
$$

当 $k$ 大于固定阈值，系数至多 $1/2$。故 $\sum_k |k|p_k\le C(Q,J_*) Z(q)$。若 $Z(q)=0$，全部 $p_k$ 均为零，(3) 也成立。否则，对边权级数用
$I'_k(s)=k I_k(s)/s+I_{k+1}(s)$ 及 $I_{k+1}(s)\le s I_k(s)/(2(k+1))$，可得

$$
\partial_s Z(q)\le (C(Q,J_*)/j_0+J_*/2) Z(q).
$$

另一方面，$2\partial_s Z(q)=Z(q+u-v)+Z(q-u+v)$ 且两项非负。于是 (3) 得证。用 $Q+1$ 替换 $Q$ 可得反向比较。

## 对邻边的结论

若 $ab,cd$ 都是耦合介于 $j_0$ 和 $J_*$ 的边，先把 $2a-2c$ 换成 $a+b-2c$，再换成 $a+b-c-d$。两步正电荷总量都至多二，故

$$
0\le\operatorname{Cov}(E_{ab},E_{cd})
\le \tfrac12 A(2,j_0,J_*)^2 K_{ac}.
\tag{5}
$$

同样适用于长度有统一上界的点对，常数随路径长度增长。这些估计在固定有限端点的局部弱极限中照常成立。由定向拆点，$K_{ac}\le G_{ac}^2$。式 (5) 在荷二通道衰减更快时有改进；本文没有证明三维临界荷二通道的严格幂次改进。尤其不能把 (5) 的常数当作对任意增长距离一致的常数。

## 关于能量的进一步目标

在固定正方差归一化的网格场中，若平方泡图可积且没有近对角质量损失，能量的微观接触与平滑接触值得区分。微观对角 $|s_x|^2$ 恒定，而非零 Gaussian 场的平滑模方在适当条件下具有非零极限方差。一个充分的控制为

$$
\operatorname{Var}\!\left(\sum_{ij} A_{ij}s_i\cdot s_j\right)\le C\operatorname{Tr}(AGAG).
\tag{6}
$$

这里只需测试对角核与双边平滑核之差，并且常数对平滑尺度一致。式 (1) 与 (5) 逐系数成立，不能直接给出 (6) 所需的有符号消去。对最近邻能量求和时，(6) 还会要求控制比一般点态平方泡图更强的比热涨落，因而不把它当作已知结论。
