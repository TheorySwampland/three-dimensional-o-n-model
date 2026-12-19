# 幅度逐点揭示给出的定量反相关

在任意有限图、零外场、非负边耦合和圆周 Haar 先验下，记 $s_i=(X_i,Y_i)$，$r_i=X_i^2$，$M=\sum_i f_iX_i$，其中 $f_i\ge0$。设

$$
F(r)=\mathbb E[M^2\mid r],\quad Rr=1-r,
\quad v=\mathbb E[M^2],\quad
\sigma^2=\operatorname{Var}F,\quad D=-\kappa_4(M).
$$

以下给出一条有限图下界。它把四阶亏损化为揭示变量的一阶响应。临界尺度所需的两项额外估计列在最后。

## 有限图量化

任选格点次序，$S_i$ 表示 $i$ 之前的所有点。记

$$
a_i=\mathbb E\operatorname{Cov}(F,r_i\mid r_{S_i}),\qquad J=\sum_i a_i^2.
$$

则每个 $a_i\ge0$，并有

$$
\boxed{\qquad 4\sigma^2D\ge3J^2,\qquad
0\le J\le\sigma^2\le 2v^2.\qquad} \tag{1}
$$

还可用对数代价替换平方代价。当 $J>0$ 时，对每个正整数 $n$，

$$
D\ge3\left(\frac{J}{4n^2}-2^{-n}\sigma^2\right).
\tag{2}
$$

例如可取 $n=\lceil8\log_2(8\sigma^2/J)\rceil$，得到 $D\ge 3J/(8n^2)$。结论也适用于只揭示一个子集，其余 $a_i$ 略去。上式的 $J$ 是量化指标，与边耦合记号分开。

**幅度比较。** 给定 $r$，两种分量的符号分别为独立的零场 Ising 模型，耦合各为 $J_{ij}\sqrt{r_i r_j}$ 和 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。幅度密度相对独立的反正弦分布等于这两个 Ising 配分函数的乘积再归一化。对任意一对不同坐标，两个对数配分函数的混合偏导非负。链式法则中，一阶项用 Ising 二点非负、二阶项用 Ising 两条键的协方差非负，补变量引入的两个负号相消。因此幅度密度满足 FKG 晶格条件，给定任意子集后的余分布也如此。$F$ 是非负权的条件 Ising 二点和，随各坐标增加。这里使用的 Ising 关联不等式及 XY 条件化背景见 [Benassi、Lees 与 Ueltschi](https://arxiv.org/abs/1611.06019)。

旋转不变性给出 $\mathbb E M^4=3\mathbb E[M^2(\sum f_iY_i)^2]=3\mathbb E[F(r)F(Rr)]$。故

$$
D/3=\operatorname{Cov}(F(r),-F(Rr))\ge0.
$$

Jensen 给出 $\sigma^2\le\mathbb EM^4-v^2\le2v^2$。

**单调分位。** 按给定顺序用独立 $U_i\sim\mathrm{Unif}[0,1]$ 和条件分位函数生成 $r=T(U)$。该映射逐坐标单调，并满足 $T(1-U)=1-T(U)$。事实上，固定过去后改变一个已知值，余下密度之比随未知坐标增加，由 FKG 比较可知下一个变量的条件分布随机递增。补反射由密度对称性给出，条件分布连续且严格递增，过去 $r$ 和过去 $U$ 生成相同的 $\sigma$ 代数。写 $A(U)=F(T(U))$，$B(U)=-A(1-U)$。

单变量递增函数 $g$ 和递增 $b\in[0,1]$ 满足

$$
0\le\operatorname{Cov}(g(U_i),b(U_i))\le2\operatorname{Cov}(g(U_i),U_i).
$$

先对 $g=\mathbf1_{U_i\ge s}$ 成立，因为右边为 $s(1-s)$，左边等于该量乘以阈值两侧的条件均值差。积分即得一般情况。给定过去，取 $b$ 为当步条件分位函数，$g$ 为把未来均匀变量积分后的 $A$，得到 $a_i\le2\operatorname{Cov}(A,U_i)$。

记 $g_i(u)=\mathbb E[A\mid U_i=u]$。由阈值积分，

$$
\operatorname{Cov}(g_i(U_i),-g_i(1-U_i))
\ge4\operatorname{Cov}(g_i(U_i),U_i)^2\ge a_i^2.
$$

这里两个阈值 $s,t$ 对应的左边核为 $\min(st,(1-s)(1-t))\ge s(1-s)t(1-t)$。

**独立噪声。** 让 $U^p$ 的每一坐标以概率 $p$ 保留原值，否则独立重抽。令 $k(p)=\operatorname{Cov}(A(U),B(U^p))$。揭示所有保留坐标后，$A,B$ 的条件均值单调。增加任意一个保留坐标，二者条件均值的协方差只会增大，由单变量条件协方差非负即得。因此 $k$ 随 $p$ 增加，$0\le k(p)\le k(1)=D/3$。

在独立坐标上按子集正交分解 $A$、$B$，即以各坐标的均值投影和其正交补展开恒等算子。于是 $k(p)=\sum_{j\ge1} b_jp^j$，其中 $b_1$ 是上式单变量协方差之和，故 $b_1\ge J$。正交性和 Cauchy–Schwarz 给出 $\sum_j|b_j|\le\sigma^2$。故 $k(1)\ge pJ-p^2\sigma^2$。当 $\sigma^2>0$ 取 $p=J/(2\sigma^2)$ 得 (1)，零方差显然。截取 $k$ 的前 $n$ 次，在 $[0,1/2]$ 其绝对值至多 $D/3+2^{-n}\sigma^2$。多项式的 Markov 不等式缩放至该区间后给出 $J\le4n^2(D/3+2^{-n}\sigma^2)$，即 (2)。令 $x=8\sigma^2/J\ge8$，建议的 $n$ 满足 $n\le9\log_2 x$ 及 $2^n\ge x^8\ge n^2x$。独立重采样的单调相关方法参见 [On the correlation of increasing families](https://www.sciencedirect.com/science/article/pii/S0097316516300462)。

## 批量随机揭示

取 $w_i\ge0$，$W=\sum_iw_i>0$，$H=\sum_iw_i(r_i-1/2)$，记 $B=\operatorname{Var}H$，$L=\operatorname{Cov}(F,H)$。按概率 $w_i/W$ 独立有放回抽 $k$ 次，$S_k$ 为抽到的点集，约定 $S_0=\varnothing$。设

$$
C_k=\mathbb E_{S_k}\operatorname{Var}\!\left(\mathbb E[H\mid r_{S_k}]\right).
$$

则对每个整数 $K\ge1$，总存在某个揭示次序使

$$
J\ge\frac{1}{W^2}\sum_{k=0}^{K-1}
(L-\sigma\sqrt{C_k})_+^2
\ge\frac K{W^2}(L-\sigma\sqrt{C_{K-1}})_+^2.
\tag{3}
$$

事实上，对已知 $S$，下一个抽中点的平均条件响应是

$$
\frac1W\mathbb E\operatorname{Cov}(F,H\mid r_S)
=\frac1W\left[L-\operatorname{Cov}(\mathbb E[F\mid r_S],\mathbb E[H\mid r_S])\right].
$$

重复抽中的点贡献零。先用 Cauchy–Schwarz，再对抽样取 Jensen，最后对每一步的平方取 Jensen，得到 (3)。取一次实现并删除重复，再补齐其他坐标即可。$C_k$ 的单调性由条件期望的正交投影给出。比值 $C_k/B$ 是稀疏重构中的平均平方相关指标，见 [Galicza 与 Pete](https://arxiv.org/abs/2406.09232)。这里只用定义，不假定其他模型中的重构定理可以迁移。

由 (1) 和 (3)，若沿某尺度族有绝对常数 $\lambda,\delta>0$ 满足

$$
L\ge\lambda v\sqrt{B},\qquad K\ge\delta W^2/B,\qquad
C_{K-1}\le\lambda^2 B/8,
$$

则 $J\ge\delta\lambda^2 v^2/4$，故 $D\ge3\delta^2\lambda^4 v^2/128$。这给出一个只涉及幅度重构和二次响应的充分条件。$W^2/B$ 的尺度有内在上限。抽样均值 $W K^{-1}\sum_{k=1}^K(r_{I_k}-1/2)$ 对 $H$ 条件无偏，无条件均方误差至多 $W^2/(4K)$，因此 $C_K\ge B-W^2/(4K)$，不能把稀疏重构条件推到任意大的倍数。

## 荷为二的损失

令 $z_i=X_i+iY_i$，$S=\sum f_i z_i$。旋转平均给出

$$
B=\frac18\sum_{ij}w_iw_j\langle z_i^2\bar z_j^2\rangle,
\qquad
L=\frac18\sum_i w_i\langle S^2\bar z_i^2\rangle.
$$

特别地，单点揭示时
$\mathbb E[F\mid r_i]=v+\langle S^2\bar z_i^2\rangle(r_i-1/2)$。
这是因为给定 $z_i$，$S\bar z_i$ 的分布与 $z_i$ 无关，且关于实轴对称。对该点先条件化，余幅度仍正关联，给出 $D\ge3\langle S^2\bar z_i^2\rangle^2/8$。

上面的 $L$ 不能直接用 $\sum_i w_i\langle M X_i\rangle^2$ 代换。以一条长度 $n$、边耦合全为 $s>0$ 的链为例，取 $f$ 在一端为 1，$w$ 在另一端为 1。独立角增量给出 $8L=(I_2(s)/I_0(s))^n$，而 $4\langle MX_i\rangle^2=(I_1(s)/I_0(s))^{2n}$。小而固定的正 $s$ 下，两者的比值指数趋零，因为 $I_2I_0/I_1^2\to1/2$ 当 $s\downarrow0$。这个例子排除一般图上的逐点无损替换，不说明三维临界的尺度级 $L/(v\sqrt B)$ 必然小。若假定在尺度 $R$ 上 $\langle S^2\bar z_i^2\rangle/v$ 量级是 $R^{-\Delta_2}$，而 $B/W^2$ 量级是 $R^{-2\Delta_2}$，荷为二的幂次在上述充分条件中会相消。两条尺度估计和稀疏重构上界目前均未证明。
