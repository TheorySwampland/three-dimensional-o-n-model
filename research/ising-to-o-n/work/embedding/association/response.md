# 非负轴场下的三点半正定核

取有限铁磁球面图，$N\ge4$，外场为 $h_i e_X$，$h_i\ge0$ 可以非齐次。取内部三个正交方向 $X,Y,Z$，并令
$$
 m_i=\langle X_i\rangle,\qquad G_{ij}=\langle Y_iY_j\rangle,
 \qquad H_{ij}=\operatorname{Cov}(X_i,X_j),\qquad D=G-H .
$$
对任意实向量 $b$，写 $Y_b=\sum_j b_jY_j$，其余记号同例。下列结论中的 $b$ 可以有任意符号。

**定理。** 对每个点 $i$，
$$
 Q_i(b):=-\operatorname{Cov}(Y_iY_b,X_b)
          =-\partial_b G_{ib}\ge0,\qquad
 2m_i Q_i(b)\ge (D_{ib})^2.                                      \tag{1}
$$
这里 $\partial_b$ 是对轴场作方向 $b$ 的导数，求导时 $b$ 本身不动。并且
$$
 b^{\mathsf T}Db=\sum_i h_i Q_i(b)\ge
 \sum_{i:m_i>0}\frac{h_i}{2m_i}D_{ib}^2.
                                                                    \tag{2}
$$
特别地，纵向协方差在整个矩阵序下满足 $H\preceq G$。逐对用 $|H_{ij}|\le G_{ij}$ 本身不能得出这一结论。

## 按外场求和的横向列

加上 $tY_b$，以角标 $t$ 标记这个新模型。只在本节的计算中令 $m_i(t)=\langle X_i\rangle_t$，$K_{ij}(t)=\langle Z_iZ_j\rangle_t$。在 $XZ$ 平面作整体旋转，得到
$$
 \sum_j h_j K_{ij}(t)=m_i(t).
$$
在 $XY$ 平面用 $X'=-Y,Y'=X$ 旋转，对 $X_i,Y_i$ 分别分部积分，减去均值项，得到
$$
 \begin{pmatrix}
 \operatorname{Cov}_t(X_i,Y_h)\\
 \operatorname{Cov}_t(Y_i,Y_h)
 \end{pmatrix}
 =
 \begin{pmatrix}
 -\langle Y_i\rangle_t+t\operatorname{Cov}_t(X_i,X_b)\\
 m_i(t)+t\operatorname{Cov}_t(Y_i,X_b)
 \end{pmatrix}.                                                    \tag{3}
$$
[余维二的协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)可用于全部实平面场。对左侧每个 $j$ 的列向量用此支配，再由三角不等式和 $h_j\ge0$，其和的欧氏长度至多 $m_i(t)$。右侧两分量分别为
$$
 -tD_{ib}+O(t^3),\qquad m_i(t)-t^2 Q_i(b)+O(t^4).
$$
所以第二分量本身不超过 $m_i(t)$ 给出 $Q_i(b)\ge0$，两分量平方和不超过 $m_i(t)^2$ 给出 (1)。这也包括 $m_i=0$。

回到 $t=0$，同一旋转对 $Y_bX_b$ 和 $Y_b$ 的分部积分给
$$
 \langle Y_hY_bX_b\rangle=\langle X_b^2-Y_b^2\rangle,\qquad
 \langle Y_hY_b\rangle=\langle X_b\rangle .
$$
以 $h_i$ 求和即得 (2)。

## 保留另一列和逐点误差

令 $r_i=H_{ih}$，$u_i=\partial_h G_{ib}$，导数指外场沿自身方向变化。对整块 $\operatorname{Cov}_t((X_i,Y_i),(X_h,Y_h))$ 作相同比较，得算子范数至多 $m_i(t)$。第一列为 $(r_i+O(t^2),t u_i+O(t^3))^{\mathsf T}$。将此块作用于 $(t a,1)^{\mathsf T}$，取二阶系数，得任意 $a\in\mathbb R$ 下
$$
 2m_iQ_i(b)\ge D_{ib}^2+
   2a(m_i u_i-r_i D_{ib})-a^2(m_i^2-r_i^2).                           \tag{4}
$$
特别 $m_i>|r_i|$ 时可把 (1) 的右侧增加
$(m_i u_i-r_i D_{ib})^2/(m_i^2-r_i^2)$。在 $b=h$ 时，$D_{ih}=m_i-r_i$，$u_i=r_i-m_i$，$Q_i(h)=m_i-r_i$，优化后的 (4) 正好取等。

还可先保留每一列。令
$$
 R_{ij}(b)=G_{ib}G_{jb}
   -\tfrac12\langle (Y_iY_j-Z_iZ_j)Y_b^2\rangle,
 \qquad B_{ij}(b)=\operatorname{Cov}(X_i,Y_jY_b).
$$
$K_{ij}(t)-\operatorname{Cov}_t(Y_i,Y_j)=t^2 R_{ij}(b)+O(t^4)$，而
$\operatorname{Cov}_t(X_i,Y_j)=t B_{ij}(b)+O(t^3)$。于是
$$
 R_{ij}(b)\ge0,\quad 2G_{ij}R_{ij}(b)\ge B_{ij}(b)^2,\qquad
 Q_i(b)=\sum_j h_j R_{ij}(b),\quad -D_{ib}=\sum_j h_j B_{ij}(b).
                                                                    \tag{5}
$$
最后两式来自 (3)。特别地，若 $m_i>0$ 且 $p_j=h_jG_{ij}/m_i$，则 (1) 的误差至少为
$$
 2m_i Q_i(b)-D_{ib}^2\ge
 m_i^2\operatorname{Var}_{p}\left(\frac{B_{ij}(b)}{G_{ij}}\right),
$$
只在 $p_j>0$ 的点取比值。

## 非齐次场的变化

在有限图上令 $h,k\ge0$，$b=k-h$，$h(s)=h+sb$，用上标注明场。对 (1) 积分，得到每个 $i$ 的向量单调性和定量式
$$
 (G^{h}_{i\bullet}-G^{k}_{i\bullet})\cdot (k-h)
 \ge \int_0^1\frac{(D_{ib}^{h(s)})^2}{2m_i^{h(s)}}\,ds
 \ge\tfrac12 \big(m_i^k-m_i^h-\textstyle\int_0^1G_{ib}^{h(s)}\,ds\big)^2 .
                                                                    \tag{6}
$$
零分母处取零，最后一步用 $m_i\le1$、$D_{ib}=0$ 于 $m_i=0$、$\partial_b m_i=H_{ib}$ 和 Cauchy–Schwarz。特别 $b$ 只支在 $j$ 时，$G_{ij}$ 随 $h_j$ 不增。

在三维最近邻的平移遍历正磁化零场态，取 $X$ 为磁化轴。由[球面分类](../../continuity/sphere.md)和[同向场逼近](../../continuity/face.md)，可以取非负同向外场有限周期图的局部极限。在局部极限中，(1)、$H\preceq G$ 及 (5) 的前两项对固定有限支撑 $b$ 保留。(6) 的两个场可以取这个态上的任意两份非负有限支撑轴场倾斜，逐点取极限并用 Fatou 引理即可。有限图上的 $h$ 加权整图和式不能直接把 $h$ 逐点换成零。

这些结论给出有序态纵向长波振幅不超过横向振幅，也限制纵向与两横向的三点响应。此处没有证明纵向振幅为零。
