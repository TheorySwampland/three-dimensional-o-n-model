# 高斯候选下典型有符号测试的正四阶累积量

[有符号导数](velocity.md)中的 $p_2(\xi,\xi)$ 可以只用零场二点和荷二读数作二阶高斯逼近。这里的随机性来自外部测试，四阶累积量始终对单份自旋计算。一个推论是，若正窗趋向高斯且没有小尺度平方质量损失，则在去掉有界个方向后，几乎所有相应的随机测试都须有大的**正**四阶累积量。该结论与[高通方差](../dimer-hit/highpass.md)中的平均式相关，但保留了随机方向上的分布和高次误差。

## 四次多项式

在点积二点函数 $G$ 的记号下，对任意实 $v$ 置
$$
p_2(v,v)=J(vv;vv)=(v^\mathsf T Gv)^2-\tfrac12\mathbb E\left|\sum_i v_i z_i\right|^4
=-\tfrac43\kappa_4(X_v).
$$
令 $W=\operatorname{diag}w\succeq0$，$B=\operatorname{tr}(WGWG)$，记
$$
A=W^{1/2}G W^{1/2},\qquad
S=\sum_i w_i J(ii;\cdot,\cdot),\qquad
C=W^{1/2} S W^{1/2}+A^2 .
$$
由[同址矩阵序](background.md#同时对所有端点的矩阵不等式)及荷二两点上界，
$$
C\succeq\tfrac32 A^2,\qquad
m:=\operatorname{tr} C=2B-\tfrac12\mathbb E|Q|^2\in[3B/2,2B],
\quad Q=\sum_i w_i z_i^2.
$$
取标准实高斯 $\eta$，$\xi=W^{1/2}\eta$。定义对称化前的张量
$$
\mathcal J_{ijkl}=\sqrt{w_iw_jw_kw_l}\,J(ij;kl),\qquad e=\|\mathcal J\|_{\rm F}.
$$
则
$$
\boxed{\quad
p_2(\xi,\xi)=m+2(\eta^\mathsf T C\eta-m)+\mathcal R,\qquad
\|\mathcal R\|_{L^2(\eta)}\le\sqrt{24}\,e .
\quad}\tag{1}
$$
事实上从 $\eta_i\eta_j\eta_k\eta_l$ 展开 Wick 多项式，六个一次收缩中两个同侧收缩各给 $W^{1/2}SW^{1/2}$，四个异侧收缩各给 $A^2/2$，因为 $J(ia;ib)=G_{ia}G_{ib}/2$。三个完整配对给常数 $m$。余下的四次齐次 Hermite 投影的平方范数为对称化张量平方范数的 $4!$ 倍，得到 (1)。

## 去掉有限个方向

令 $P$ 为任一秩至多 $k$ 的正交投影，$D_0=I-P$，令 $\zeta=W^{1/2}D_0\eta$。则
$$
\left\|p_2(\zeta,\zeta)-
\left[2\eta^\mathsf T D_0 C D_0\eta-m\right]\right\|_{L^2}
\le C_0(1+k)e
\tag{2}
$$
其中 $C_0$ 为绝对常数。证明是把 (1) 的 Wick 四次多项式在 $D_0\eta$ 上取值。相对其原标准高斯减项，新的协方差改变了 $-P$。在 $D_0\eta$ 的 Wick 展开中，四次项的范数仍至多 $\sqrt{24} e$，六个一次收缩各至多 $\sqrt{2k}e$，三个二次收缩各至多 $ke$。这是对收缩后的剩余指标先投影到 $D_0$ 的像空间，再用 $\|P\|_{\rm F}\le\sqrt k$ 得到。

特别地，记 $b_P=\operatorname{tr}(D_0 A^2)$。由 $C\succeq3A^2/2$，
$$
-m\le m-2\operatorname{tr}(P C)\le -B+3 b_P .
$$
所以 $b_P$ 很小时，(2) 的方括号平均严格为负。若还希望控制波动，可扩大 $P$ 的像使它包含 $C$ 的前 $j$ 个本征方向。此时 $\|D_0 C D_0\|_{\rm op}\le 2B/(j+1)$，因而
$$
\boxed{\quad
\left\|p_2(\zeta,\zeta)-[m-2\operatorname{tr}(PC)]\right\|_{L^2}
\le C_0(1+k)e+\frac{4\sqrt2 B}{\sqrt{j+1}}.
\quad}\tag{3}
$$
$d(f)$ 小本身不保证 $\operatorname{tr}(D_0 C)$ 小，不能把方括号一概改成 $-m$。若另有 $\mathbb E|Q|^2=o(B)$，则有
$$
\|C-2A^2\|_{\rm F}^2\le B\,\mathbb E|Q|^2/2.
$$
事实上两倍差的条目为 $-\sqrt{w_iw_j}\,\mathbb E[z_i z_j\bar Q]$。从矩阵 $T$ 到随机量 $\sum T_{ij}\sqrt{w_iw_j}z_i z_j$ 的算子，从 Frobenius 范数到二次均值范数的平方至多为 $2\|A\|_{\rm op}^2\le2B$，因为复四点 Wick 上界可将各 $T_{ij}$ 先换成绝对值，再用张量积算子估计。取伴随作用于 $Q$ 即得。因此在先定足够大秩后取极限的顺序下，若 $b_P/B$ 也充分小，(2) 给出接近 $-m$ 的值。

## 临界方窗

说明 (3) 的应用。取某列立方体窗 $\Lambda$，点数 $n$，令 $g=n^{-2}\sum_{i,j\in\Lambda}G_{ij}$，$f_i=1/(n\sqrt g)$、$w_i=1/(ng)$ 于窗内，窗外均取零。写 $D=2-\mathbb E|z_f|^4$。假设 $D\to0$，且在均匀有序点对下 $(G_{ij}/g)^2$ 一致可积。则 $1\le B\le C$，且 $e\to0$。事实上 $J(ij;kl)/g^2$ 在四点等权平均下均值为 $D/2$，并且
$$
0\le J(ij;kl)/g^2\le(G_{ik}/g)(G_{jl}/g).
$$
右边平方由两个独立的均匀点对组成，仍一致可积。故左边的均方趋零，正是 $e^2\to0$。

若同时小块常数投影 $P_0$ 在固定精度下具有有界秩且 $b_{P_0}$ 能任意小，则任给 $\epsilon>0$，可以先选固定秩的上界，随后在每个充分大的窗上选择该秩以下的投影 $P\succeq P_0$，使
$$
\Pr_\eta\{\kappa_4(X_\zeta)\ge 3B/8\}\ge1-\epsilon .
\tag{4}
$$
只需取 $b_{P_0}\le B/12$，再把 $C$ 的前 $j$ 个本征方向并入像空间，按 (3) 取 $j$ 足够大并用 Chebyshev。小块投影条件可由[平方尾部与逐坐标单调性](../dimer-hit/highpass.md#临界自由态上的充分输入)得到，此时 $B$ 仅差固定的点积与单分量单位换算。结论是有符号测试的**未再按自身方差归一**的四阶量，其方差可能随格点数增长。这里尚未在三维临界态排除 (4)。
