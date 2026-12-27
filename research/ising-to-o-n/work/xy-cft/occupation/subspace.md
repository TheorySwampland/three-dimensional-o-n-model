# 慢簇只须与可达层交于一条线

**实变量引理，研究推导待复核。** 取固定实欧氏空间 $E$、子空间 $A$、完全对称三点张量 $B$。在[两端余项的方程 (1)](measure.md#归一和结论)中再加入一次逐时刻限制，不要求两个端点小于总长度。完整假定为
$$
 \begin{gathered}
    p=H+\min(t,T-t),\qquad H\to\infty,\qquad w=|v|,\qquad
    R=(\|S\|^4+w^2+p^{-4})^{1/4},\qquad \epsilon+\sup R\to0,\\
    |v'+Sv|\le C(w^2+p^{-8}),\qquad
    \|S'+B(v)\|+\operatorname{dist}(v,A)\le\epsilon w+C p^{-8}.
 \end{gathered}                                                       \tag{1}
$$
仍取对称矩阵 $S$。用 $d\omega=p^{-2}dt$，$d\ell=(w+p^{-2})dt$。本页的 $B_A$ 指三槽一起限制于 $A$，不把 $B(A)$ 映到的整张矩阵同其 $A$ 块混用。

## 定比弧段

设 $0<c<C'$ 固定。取一列子段 $I$ 和 $h\to0$ 使
$$
     c h\le R\le C'h,\qquad \ell(I)/h\to l\in(0,\infty),
          \qquad \omega(I)=o(h),\quad\int_I w^2\,dt=o(h^3).
                                                                    \tag{2}
$$
按[定比区间的缩放](../mobility/ray.md#证明)取 $\tau=h(t-\inf I)$，$W=v/h^2$，$D=S/h$，$s=\ell([\inf I,t])/h$，$X=\int_0^\tau W\,d\tau$。可将 $s$ 区间线性调到 $[0,l]$，倍率趋于一。缩放后的区间长度记作 $T'$，用点表示对 $\tau$ 求导。在任一闭子区间 $[a,b]$ 上有
$$
 \begin{gathered}
     |\dot W+D W|\le C h |W|^2+C f,\qquad
     \|\dot D+B(W)\|+\operatorname{dist}(W,A)
                                      \le\epsilon |W|+C f,\\
         f=(h^{-5/8}+\min(\tau-a,b-\tau))^{-8}.
 \end{gathered}                                                       \tag{3}
$$
这里 $a,b$ 是 $\tau$ 时刻，第二行用[余项的次数 (6)](restrict.md#在一段相对于根的大小固定的弧上)。在任一固定正长的 $s$ 子段，$\int|W|\,d\tau$ 趋向子段长度，而 $\int |W|^2\,d\tau\to0$。由 (3) 的共同导数上盖及 $T'$ 有正下界，有 $\sup |W|\to0$。同理 $\int_I d\omega/h\to0$ 给 $\sup_I 1/(hp)\to0$，也可直接用后者的总变差。

沿子列 $X,D$ 在 $s$ 下一致收敛到 Lipschitz 函数 $X_*,D_*$。由 (3) 和完全对称性得
$$
 \begin{aligned}
       X_*&\in A,\quad |X_*'|\le1,\quad
                 c\le\|D_*\|\le C',\\
     D_*(s)&=D_*(s_0)-B(z),\qquad
     D_*(s_0)z=\tfrac12 B(z)z,\qquad z=X_*(s)-X_*(s_0).
 \end{aligned}                                                       \tag{4}
$$
确实从 $s_0$ 起把第二式代入 $\dot W$ 的积分，用 $\int|W|\,d\tau=O(1)$ 处理一致误差，另一端和起点的 $W$ 趋零。式中 $X_*'$ 对 $s$ 取导。

## 在一个极限时刻取核

固定 $s_0$，记 $U=\ker D_*(s_0)$，$A_0=U\cap A$。因 (4)，$U$ 为真子空间。在任意足够小的 $s$ 邻域中取固定正长子段，并取 $D$ 的光滑零簇正交标架 $Q:U\to E$，在 $D_*(s_0)$ 处等于包含。记
$$
                 u=Q^{\mathsf T}W,\qquad M=Q^{\mathsf T}D Q .
$$
以子段的 $\tau$ 端点为 $a,b$，置
$$
     p_1=H_1+\min(\tau-a,b-\tau),\qquad
                 H_1=\min\{h^{-5/8},(\sup |W|)^{-1/8}\}.
$$
当 $U=0$ 时 (3) 的[快方向估计](../mobility/axis.md#结论)直接给矛盾。其余情形取 $\sup\|D-D_*(s_0)\|\le\eta$，有
$$
 \begin{aligned}
       |W-Qu|&\le C_0(|u|^2+p_1^{-8}),\\
       |\dot u+Mu|&\le C_0(|u|^2+p_1^{-8}),\\
       \|\dot M+B_U(u)\|+\operatorname{dist}(u,A_0)
                    &\le C_0(\eta+\epsilon+\sup|W|)|u|+C_0 p_1^{-8}.
 \end{aligned}                                                       \tag{5}
$$
常数可依赖 $D_*(s_0),A$，对充分小的 $\eta$ 可固定。前两式和矩阵导数恰是[只带走慢簇 (10)–(11)](restrict.md#只带走慢簇)，分别保留标架偏离包含的 $O(\eta)$ 和三次式的限制误差。距离界另用在固定 $U$ 上 $\operatorname{dist}(u,A_0)\le C_0\operatorname{dist}(u,A)$，这是有限维投影在 $U\ominus A_0$ 上的最小奇异值估计。$|Q u-u|\le C_0\eta |u|$，故由 (3) 第一行和 (5) 首式即得。

## 交维数至多一

$A_0=0$ 不可能，因为 (5) 会给 $\int |W|\,d\tau=o(1)$。若 $A_0$ 是单位向量 $e$ 所在的直线，则 $s_0$ 的一个相对邻域内，对所有 $s_1<s_2$ 有
$$
         (1-C_1\eta)(s_2-s_1)
          \le|\langle X_*(s_2)-X_*(s_1),e\rangle|.                 \tag{6}
$$
确实 $\eta$ 可先固定得充分小。在任一这样的固定子段上，(5) 的末式给到直线的逐时刻距离上盖。使用[近直线的变号估计](sign.md#两端估计)于 $u,M$，因为 $\|\dot M\|\le C_0'(|u|+p_1^{-8})$。除去子段两端共 $O(H_1^{-6})$ 的积分量后，$\langle u,e\rangle$ 同号。用 (5) 和 $Q$ 的偏移界积分得 (6)。在端点处只取单侧邻域。可因 $\eta$ 趋小而收缩邻域，故 $X_*$ 在此类时刻若可微，导数必为 $\pm e$。特别在 (6) 的邻域内该投影严格单调。

## 不能有一段原地折回

再假定 $\dim A=2$，$B_A$ 的矩阵映射单射。假设在维数严格小于 $\dim E$ 的所有环境空间中，对任意满足这些条件的固定子空间及张量，方程 (1) 都有两端长度估计
$$
                  \int_0^T |v|\,dt\le C_2(R(0)+R(T)) .             \tag{7}
$$
常数及小量门槛可依赖固定数据。则 $X_*$ 在任何正长区间上都不为常数。

反设有一段恒定，$D_*$ 亦恒定。在其内部取一固定正长闭段。由 (6) 和零交情形得 $A\subset U$，故 (5) 里 $A_0=A$，而 $(B_U)_A=B_A$。这时 $\eta\to0$，$\sup\|M\|\to0$，$H_1\to\infty$。式 (7) 可以在 $U$ 上使用，右侧趋零，矛盾。当环境本身只有二维，$U$ 已是真子空间，不使用归纳假定。这里没有对随时间转动的子空间使用统一的归纳常数。
