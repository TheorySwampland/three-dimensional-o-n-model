# 四分量平面场协方差归约为三分量易面模型

## 原问题与充分条件

取任意有限铁磁 $O(4)$ 图，边权 $J_{ij}\ge0$。每点写成 $s_i=(u_i,z_i)$，其中 $u_i=(X_i,Y_i)$，$z_i=(Z_i,U_i)$。所有外场 $H_i$ 在第一平面。考虑
$$
\left|\operatorname{Cov}(d\cdot u_a,e\cdot u_b)\right|
\le\langle Z_a Z_b\rangle,\qquad |d|=|e|=1.\tag{1}
$$
这里允许 $a=b$。令 $d$ 取 $Y$ 方向并对 $e$ 取上确界，即得[四分量力矩问题](../torque.md)中式 (5)。

**归约。** 若下面的三分量断言成立，则 (1) 对任意第一平面内实外场成立。三分量自旋记为 $(T_i,V_i,W_i)\in S^2$，先验为独立球面概率。对任意有限图，考虑权重
$$
\exp\left[\sum_{i<j}\big(A_{ij}(V_i V_j+W_i W_j)+B_{ij}T_i T_j\big)
+\sum_i b_i T_i\right]
\prod_i \ell_i(T_i)\mathbf1_{I_i}(T_i).
\tag{2}
$$
其中 $A_{ij}\ge |B_{ij}|$，$b_i$ 为实数，$I_i\subseteq[-1,1]$ 是正长度区间，$\ell_i$ 是在 $I_i$ 上非负、非恒零的仿射函数。所需断言为
$$
|\operatorname{Cov}(T_a,T_b)|\le\langle V_a V_b\rangle.
\tag{3}
$$
实际只需 $B_{ij}=A_{ij} q_i\cdot q_j$，其中 $q_i$ 是某些平面单位向量。特别要注意，$I_i$ 不保证是整个 $[-1,1]$，仿射函数在区间外也不一定非负。(3) 已在[易面 Lorentzian 收缩](../lorentz.md#三分量易面定理)中证明。

## 逐点定位

假设有 (1) 的严格反例。换 $e$ 的符号后可取不带绝对值的左侧严格大于右侧。记 $D=d\cdot u_a$、$E=e\cdot u_b$。反例的判据为
$$
\mathbb E[DE-Z_aZ_b]-(\mathbb E D)(\mathbb E E)>0.\tag{4}
$$
在每个点，四分量球面概率分解为 $u_i$ 在闭单位盘的均匀概率和
$$
z_i=\sqrt{1-|u_i|^2}\,\omega_i,\qquad \omega_i\in S^1
$$
的独立均匀方向。

给定已处理的点的线段和其余点的盘，设当前归一化权重下 $m=\mathbb E D$。对下一个点 $i$，积分掉除了 $u_i$ 以外的一切，包括 $\omega_i$，得到以未归一化权重乘
$$
(D-m)E-Z_a Z_b\;\pm(D-m)
$$
的两个函数。两者在盘上的积分均严格为正，且在闭盘上连续。使用 [Kannan、Lovász、Simonovits，Lemma 2.1，第 543 页](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=3)。该引理的前提是 $\mathbb R^n$ 上两个下半连续、Lebesgue 可积的函数各自积分严格为正，结论给出一条线段和同一个非负仿射权的 $n-1$ 次幂，使两个加权积分仍严格为正。此处 $n=2$。将边界值统一取为严格小于所有盘内值及零的常数，在盘外置零即可得到下半连续版本。这样只改变二维零测集，且找到线段后恢复边界真值只会增大积分。

引理给出一条线段及沿它的非负仿射权，使两函数的线积分仍为正。限制线段到单位盘，得到新的点先验。其他点的先验与相互作用保持不变。以新律记期望为 $\mathbb E'$，有
$$
\mathbb E'[(D-m)E-Z_a Z_b]>|\mathbb E'D-m|.
$$
因 $|E|\le1$，故换成新均值后仍有
$$
\mathbb E'[(D-\mathbb E'D)E-Z_a Z_b]>0.
$$
若引理给出单点，可在盘内以小的非退化线段和常数权逼近，严格性仍保持。于是可在全部点逐次执行。每步均按当时的新律重新选择 $m$，不需同时保持两个观测的平均值。

## 弦上的三分量图

最后在每条直线上取离原点最近的点 $p_i$，单位方向 $q_i$，使 $p_i\perp q_i$，并设 $R_i=\sqrt{1-|p_i|^2}>0$。实际线段写成
$$
u_i=p_i+R_i T_i q_i,\qquad
z_i=R_i\sqrt{1-T_i^2}\,\omega_i,\qquad T_i\in I_i\subseteq[-1,1].
$$
因球面 $S^2$ 的首坐标为均匀区间律，线段先验乘独立圆周方向，恰是 (2) 的单点先验及区间仿射权。写 $(V_i,W_i)=\sqrt{1-T_i^2}\,\omega_i$，则
$$
\begin{aligned}
A_{ij}&=J_{ij}R_i R_j,\\
B_{ij}&=J_{ij}R_i R_j(q_i\cdot q_j),\\
b_i&=R_i q_i\cdot\left(H_i+\sum_{j\ne i}J_{ij}p_j\right).
\end{aligned}
$$
被约去的项不依赖自旋。两观测的协方差成为
$$
R_a R_b(d\cdot q_a)(e\cdot q_b)\operatorname{Cov}(T_a,T_b),
$$
而横向二点成为 $R_aR_b\langle V_aV_b\rangle$。后者非负，因为给定全部 $T$ 后其余方向为零场铁磁 XY。故 (4) 意味着 (3) 的严格反例。这完成归约。

与[单点球面定位](projection.md)的差别是，这里不要求一个点的有效密度对数凹。代价是在每个点得到了一条可能被裁短的弦，故三分量结论必须容许相应的单点权重。

## 任意多个活动坐标

更一般地设 $N\ge4$，所有外场以及 $a,b$ 处的两个观测方向落在同一个 $N-2$ 维空间内，$Z$ 是任意一个单位正交方向。即使实际张成的空间维数更低，也可补足到 $N-2$ 维。投影 $u_i$ 仍在单位球上具有常数密度，因为正交补的维数恰好为二。故相同论证将 (1) 归约到 (3)，只须在 (2) 中将各点的仿射因子改为
$$
\ell_i(T_i)^{N-3}\mathbf1_{I_i}(T_i).
$$
这是定位引理在 $n=N-2$ 维空间给出的幂次。该权重对数凹，允许在支撑外为零。若一开始还在各活动球内有非负连续对数凹的单点权重，则限制到弦后把相应的一维权重也乘入即可。

同样可把原边指数换成 $u_i^{\mathsf T}L_{ij}u_j+J_{ij}z_i\cdot z_j$，其中 $L_{ji}=L_{ij}^{\mathsf T}$、$\|L_{ij}\|_{2\to2}\le J_{ij}$。此时
$$
B_{ij}=R_iR_j q_i^{\mathsf T}L_{ij}q_j,\qquad
b_i=R_i q_i\cdot\left(H_i+\sum_{j\ne i} L_{ij} p_j\right),
$$
仍有 $|B_{ij}|\le A_{ij}$。这一推广只使用三分量易面模型的单轴协方差比较，没有使用一般 $O(N)$ 的 Lee–Yang 定理。
