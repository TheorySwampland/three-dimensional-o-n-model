# 正场中的条件回归与平方泡图

本页给出一个有限图上的检测判据。它把所需的平方泡图下界化为两个条件响应量的一次大负偏差。判据只需一个有向的尾部控制，不要求双副本重叠满足 FKG，也不要求有符号二次型的方差均被 Gaussian 方差控制。临界立方格上的尾部控制仍待证明。

## 归一化

在有限零场自由边界铁磁 XY 图上取 $z_i=X_i+\mathrm iY_i$，点积二点矩阵 $G_{ij}=\mathbb E z_i\bar z_j$。取 $f,w\ge0$，$M=\sum_i f_i z_i$，$\mathbb E|M|^2=1$，并置

$$
u=Gf,\quad W=\operatorname{diag}(w),\quad
B=\operatorname{tr}(WGWG),\quad L=u^\mathsf T W u,
\quad D=2-\mathbb E|M|^4,\quad d=D/2.
$$

以下设 $L>0$，否则无需比较。由 $G^{1/2}f$ 的范数等于 1，记 $H=G^{1/2}W G^{1/2}$，有

$$
0<L^2\le u^\mathsf T W G W u\le \operatorname{tr}(H^2)=B.
\tag{1}
$$

用 $\mathbb E_t$ 表示密度正比于 $e^{2tX_f}$ 的倾斜律，$X_f=\Re M$，$Y_f=\Im M$。记 $m_i=\mathbb E_t X_i$。对 $r_i=X_i^2$ 作条件化，定义

$$
U_i(r)=\mathbb E_t[X_i\mid r],\qquad
V_i(r)=\mathbb E_t[Y_iY_f\mid r],\qquad
b_i(r)=U_i(r)-m_i .
$$

给定 $r$ 时，$X,Y$ 两组符号是独立的铁磁 Ising 系，第一组有非负场，第二组没有外场。因此 $U_i,V_i\ge0$。以下随机量只用这两个确定的条件函数：

$$
Z_t=b(r)^\mathsf T W V(r),\qquad Z_t^{\rm ind}=b(r)^\mathsf T W V(r'),
$$

其中 $r'$ 是同一倾斜律下的独立幅度样本。不要求任何高维联合密度互相绝对连续。

## 单次检测

**定理。** 取 $0<t\le \tfrac14 d^{-1/4}$。则

$$
\begin{aligned}
\mathbb P_t\{Z_t\le-t L/12\}&\ge L^2/(108 B),\\
\mathbb P_{t,t}\{Z_t^{\rm ind}\le-t L/12\}&\le 54B/(t^2L^2).
\end{aligned}\tag{2}
$$

随 $d\to0$，若 $L/\sqrt B$ 不趋于零，便能沿一子列取 $t\to\infty$ 使第一概率有正下界，第二概率至多为常数乘 $t^{-2}$。在最大允许场强上，第二个界为 $864\sqrt d\,B/L^2$。

**证明。** 单分量 $X_f$ 的方差是 $1/2$，标准化负四阶累积量除以 3 正好是 $d$。有限图上 $d>0$，因为[零点分解](../lee/response.md)给 $d=\sum_j p_j^2$ 及 $\sum_jp_j=1$。同一分解中的逐点响应界给出

$$
\frac{t u_i}{1+t^2\sqrt d}\le m_i(t)\le t u_i .
$$

先取 $t=d^{-1/4}$ 并用 $m_i\le1$，得 $u_i\le2d^{1/4}$。在定理范围内，遂有 $\tfrac{16}{17}t u_i\le m_i\le1/2$。

全局转角求导给 $2t\mathbb E_t V_i=m_i$。再对 $X_iY_j$ 求导，利用条件独立，得

$$
2t\mathbb E_t[U_i V_j]=\mathbb E_t[X_iX_j-Y_iY_j].
$$

记 $q_i=\mathbb E_t\cos(2\theta_i)$，则

$$
-\mathbb E_t Z_t=\frac{1}{2t}\sum_i w_i(m_i^2-q_i).
\tag{3}
$$

由[端点角差凸序](../ising-i/harmonic.md)，把外场接为共同幽灵点后有 $q_i\le m_i^2/(2-m_i^2)\le4m_i^2/7$，故 $-\mathbb E_t Z_t\ge tL/6$。

令 $C=\operatorname{Cov}_t(X,X)$，$T=\mathbb E_t YY^\mathsf T$。由[正向外场下的比较](../lee/response.md)，逐项 $0\le C\le T\le G/2$。还需对任意 $i,j$ 逐项有

$$
\mathbb E_t[Y_iY_jY_f^2]\le \tfrac14(G_{ij}+2u_i u_j).
\tag{4}
$$

事实上给定 $r$ 后任意偶数个 $Y$ 分量的乘积期望是非负振幅乘无场 Ising 关联，随 $r$ 递减。倾斜律的振幅密度具有 FKG 格条件，$U_k$ 随 $r$ 递增，故对第 $k$ 个平行场求导所得协方差非正。回到零场后用四点 Wick 上界即得 (4)，包括重复外腿。

因 $U,V\ge0$，有 $Z_t\ge-m^\mathsf T W V$。并由条件 Jensen、(4) 及 (1) 得

$$
\mathbb E_t (m^\mathsf T W V)^2
\le \tfrac14\left(m^\mathsf T W G W m+2(m^\mathsf T W u)^2\right)
\le \tfrac34 t^2 B .
$$

若 $E=\{Z_t\le-tL/12\}$，则 $tL/12\le \mathbb E_t[\mathbf1_E m^\mathsf T W V]$。Cauchy–Schwarz 给出第一式。

独立幅度情形下，$\mathbb E_t b b^\mathsf T\preceq C$，$\mathbb E_t VV^\mathsf T\preceq\mathbb E_t YY^\mathsf T Y_f^2$，均为矩阵序的条件 Jensen。取迹后两次用正半定矩阵的单调性，再用 $C\ge0$ 逐项和 (4)，得到

$$
\mathbb E_{t,t}(Z_t^{\rm ind})^2
\le\operatorname{tr}\left(WCW\,\mathbb E_t[YY^\mathsf T Y_f^2]\right)
\le\tfrac18(B+2u^\mathsf T W G W u)\le\tfrac38 B .
$$

Markov 不等式给出第二式。证毕。

## 足够的条件

对任意图序列，若在 $t=\tfrac14 d^{-1/4}$ 上

$$
\lim_{K\to\infty}\limsup\mathbb P_t\{Z_t<-K\sqrt B\}=0,
\tag{5}
$$

则 $D\to0$ 蕴含 $L/\sqrt B\to0$。更弱地，只需 $(-Z_t)_+/(t\sqrt B)\to0$ 依概率成立，场强可改成任一趋于无穷的允许值。这里的负尾已消去了独立情形下一阶的平均响应。若能对相应两种一维读数的分布证明一致的单向绝对连续性，即独立读数下概率趋零的实线事件在共同幅度读数下也趋零，亦足够。

还可给出不使用尾部事件的条件。令

$$
T(r)=\mathbb E_t[YY^\mathsf T\mid r].
$$

则 $V=T(r)f$ 且 $\mathbb E_t f^\mathsf T T(r)f\le1/2$。由 (3) 和两次 Cauchy–Schwarz 得

$$
(tL/6)^2\le\tfrac12\mathbb E_t\left[b(r)^\mathsf T W T(r) W b(r)\right].
\tag{6}
$$

把 $T(r)$ 换成 $T(r')$ 时，右半个期望中的二次型均值至多为 $\operatorname{tr}(WCWT)\le B/4$。所以只需对这个随机方向上的条件横向方差证明

$$
\mathbb E_t\left[b(r)^\mathsf T W T(r) W b(r)\right]
\le C(1+t^p)B,\qquad 0\le p<2,\tag{7}
$$

允许 $t$ 增长时有一定的损失。取最大场强得 $L^2/B\le C'(p) C\,d^{(2-p)/4}$。这个条件只比较幅度确定的条件均值波动与同一样本中横向协方差的耦合。没有要求对每个 $r$ 有 $T(r)\preceq C G$。

## 为什么保留条件回归

直接要求整个中心化平方的方差变小可能包含不必要的线性涨落。特别地，单位长约束给出

$$
\sum_i w_i\left(|z_i-m_i|^2-\mathbb E_t|z_i-m_i|^2\right)
=-2\sum_i w_i m_i(X_i-m_i).
$$

这里的 Hermitian 平方有显式的一次项。上面使用的是非 Hermitian 平方的虚部 $2(X_i-m_i)Y_i$。它的二次矩仍然未必小，但可以把条件 Ising 产生的噪声分离。具体地，取 $A(r)=\operatorname{Cov}_t(X,X\mid r)$，则

$$
\mathbb E_t\left(\sum_i w_i(X_i-m_i)Y_i\right)^2
=\mathbb E_t\operatorname{tr}(W A(r)W T(r))
 +\mathbb E_t b(r)^\mathsf T W T(r) W b(r).
\tag{8}
$$

第一项非负，粗估计为 $B/4+t^2 B/2$。确实 $A_{ij}(r)\le\mathbb E_t[X_i X_j\mid r]$，右侧随 $r$ 递增，而 $T_{ij}(r)$ 递减。由振幅 FKG，这一项至多 $\operatorname{tr}(W(C+mm^\mathsf T)WT)$，再用 (1) 即得。仅将给定 $r$ 时的条件 Ising 场降到零也不能直接去掉 $t^2$ 项，因为振幅分布仍是带场分布。式 (2)、(5) 和 (7) 已经从检测量中排除 (8) 的第一项。

这套比较表明，在候选高斯极限下，若 $L/\sqrt B$ 不消失，则共享振幅会使一个有符号随机方向上的横向方差比独立振幅时至少放大到 $t^2$ 量级。它没有证明这种放大不可能，也没有把整个共同幅度的联合律当作乘积律的有界密度扰动。
