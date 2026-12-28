# 按活动放大后的真实低速弧

**原格推导，待复核。** C147 在 [C146 (1)](length.md#结论) 的一列上，取共同基点 $Q$ 的实对称三次空间 $S$、$B=4\pi\mathcal C$。$D=D_*(t)$ 为实际对称矩阵，$V=V(t)$，$v=|V|$。本页 $P_{\rm m}$、$P_{\rm x}$、$P_{\rm bot}$ 为相应磁、非磁及非磁正底投影。所有图表沿同一实际段使用。

## 有界谱和读数

中心 $i$ 处记
$$
      A_i=D_*(t_i)/a,\qquad a=|e_i|,\qquad
                y_0=\lim e_i/a .
$$
在子列上，$A_i$ 有界本征值的谱投影 $P_i$ 和 $P_i A_i$ 分别收敛到 $P_0,D_0$，其它本征值的模均趋于无穷。记 $S_0=P_0 S$，下标 $0$ 也可指张量限于此空间。有
$$
 \boxed{\quad
      [P_0,P_{\rm m}]=0,\qquad
      P_{\rm m}D_0 P_{\rm x}
                 =-P_0 P_{\rm m}B(y_0)P_{\rm x}P_0 .
        \quad}                                                     \tag{1}
$$

在所选实段采用严格递增的变量
$$
      z=\frac1a\int_{t_i}^t(v(\tau)+s(\tau)^{-8})\,d\tau ,
$$
$s(t)$ 为 C146 步距的线性版本。固定足够小的 $c>0$，$[-2c,2c]$ 包含在两端内部，以下一切极限在 $|z|\le c$ 一致。取子列，有一份 $1$-Lipschitz 曲线 $X:[-c,c]\to S_0\cap(S_{\rm m}\oplus S_{\rm bot})$，$X(0)=0$。记
$$
            y(z)=y_0+P_{\rm x}X(z),\qquad
              A(z)=D_0-P_0 B(X(z))P_0 .
$$
若 $t=t(z)$，$t_j$ 为最近报告时刻，则
$$
 \boxed{\begin{aligned}
     X_i(z):=\frac1a\int_{t_i}^{t} V(\tau)\,d\tau&\longrightarrow X(z),\\
       e_j/a&\longrightarrow y(z),\qquad
       (x_j^\sharp-x_i^\sharp)/a\longrightarrow \mathcal J P_{\rm m}X(z),\\
       D_*(t)/a-A_i&\longrightarrow -B(X(z)),\\
       \tfrac12\le |y(z)|\le2,\qquad
           y(z)&\in S_0\cap S_{\rm bot},\qquad
                            \langle e_O,y(z)\rangle\ge0 .
 \end{aligned}}                                                     \tag{2}
$$
这里 $e_O$ 为每条三次正底轨道的正单位和。$X$ 可以是常曲线。仍有以下全段等式及切向条件
$$
 \boxed{\begin{aligned}
     D_0 X(z)&=\tfrac12 P_0 B(X(z))X(z),\\
     A(z)y(z)&=-\tfrac12 P_0(1+P_{\rm m})B(y(z))y(z),\\
     A(z)X'(z)&=0,\qquad
      P_{\ker A(z)} B_0(X'(z))P_{\ker A(z)}=0
                               \qquad\text{几乎处处}.
 \end{aligned}}                                                     \tag{3}
$$
$\ker A(z)$ 在 $S_0$ 内取。并且实际方向 $u(t)=V(t)/v(t)$、$\Lambda(t)=|D_*(t)u(t)|^2$，在 $v=0$ 处均置零，有
$$
     \boxed{\quad
       \int_{|z|\le c} v(t)\Lambda(t)\,dt
        +\sum_{j:\, |z(t_j)|\le c} v_j\Lambda_j=o(a^3).
      \quad}                                                       \tag{4}
$$

## 谱投影与平均平方

用 [Ga16 的两向比较](../gas/matrix.md#从有限倍率读回矩阵)，在中心取其磁图和两点 Gram 正交标架 $U_i\to1$。由 [C136 的幅度条件](joint.md#按实际幅度归一) 可用同一 $y_0$，且 $D_*-M_3=O(w_i)=o(a)$。于是 $U_i^{-1}A_i U_i$ 的两交叉块趋于 $-B(y_0)$ 的对应块。令 $M_i=U_i P_{\rm m}U_i^{-1}$，则
$$
             [A_i,M_i]\longrightarrow [-B(y_0),P_{\rm m}].
$$
在 $A_i$ 的正交本征基中，由有界谱和无界谱的特征值差趋于无穷，$P_i$ 与 $M_i$ 的交换子趋零，故 $P_0$ 与 $P_{\rm m}$ 对易。再以 $P_i$ 两侧夹上式取极限，得到 (1)。未把原始两交叉块直接除以 $a$。

给 (4) 的离散式取一份非负光滑截断 $\psi_j$，在实段中间为一，在距各端 $1/a$ 步内平滑降为零，支撑离两端至少两个报告步，$|\Delta\Delta_-\psi|\le C a^2$。沿用 [C143 (1)](bend.md#两份估计)，分部两次得
$$
      \sum_j \psi_j v_j\Lambda_j
         \le C\sum_j (\Delta\Delta_-\psi)_j v_j+
                      C\sum_j w_j^2 + \sum_j\mathrm{tail}_j
         \le C a\sup_j w_j+o(a^3)=o(a^3) .
$$
截断二阶差支撑只含 $O(1/a)$ 步，端部两小段的 $z$ 长度为 $o(1)$。所有端尾由 $a\min s_j\to\infty$ 及 [C146 (2)](length.md#以弧长截取内外两段) 的求和控制。在一个报告步中，$w_j$ 若小于稍大的指数尾，用粗界即可。否则 $v(t)\asymp w_j$，按 [C143 (4)](bend.md#速度模的二阶差) 有 $\Lambda(t)\le C(\Lambda_j+w_j^2)$。这给出实时间式。上述证明允许先把 $c$ 换成任何小于 $2c$ 的固定数。

## 极限曲线的方程

$X_i$ 在 $z$ 变量下为 $1$-Lipschitz，故可取一致极限。按[激发方向消失](../extended/excitation.md#结论)，$X$ 的非磁部分在 $S_{\rm bot}$。$s^{-8}$ 在整个区间积分后为 $o(a)$。用 [C141 (2)](smooth.md#结论) 及 [Ca7](../calibration/common.md#固定坐标) 的增量式，$\sum w_j=O(a)$，故 (2) 中两份坐标式成立。由 [C141 (1)](smooth.md#结论) 的插值误差在每个位置为 $o(a)$，可在两端换回原始的 $e$。正号用 [C139 (2)](epoch.md#正向行给沿途的共同标尺) 及[正向读数的负部](../extended/ray.md#两个实际坐标)。矩阵式来自[实际方程](../extended/codazzi.md#结论)，在 $Q$ 处的首项为 $-B(V)$，误差积分为 $o(a)$。

由 (4) 及 Cauchy，
$$
        \int_{|z|\le c}\|D_* V\|\,dt=o(a^2),\qquad
         \int_{|z|\le c}|A_i V|\,dt=O(a).
$$
第二式用 $D_*(t)/a-A_i=O(1)$。故
$$
     \frac1a\int_{|z|\le c}|(1-P_i)V|\,dt=o(1),
$$
从而 $X\in S_0$。又由 [C140 (1)](static.md#完整矩阵作用在真实列上) 的实际列 $Z_j=J_j e_j$，有 $Z_j/a\to y(z)$，$D_*(t_j)Z_j/a^2$ 在整个弧上一致有界。确实在这份弧的每个最坏位置均有 C139 的固定倍倒数时间窗口，只须在整段两端预留前述 $z$ 余量。故 $y(z)\in S_0$。将 $D_*(t_j)Z_j/a^2$ 先投到 $P_i$ 再取极限，得到 (3) 第二式。这里按本中心的 $a$ 归一，各处局部振幅与它可比。

最后把 $P_i D_* V$ 从 $t_i$ 积分到 $t(z)$ 并除以 $a^2$，极限为零。以 (2) 的矩阵式代入给
$$
               0=D_0 X(z)-\int_0^z P_0 B(X)\,dX.
$$
有界变差与一致收敛允许此极限，亦可在 $X_i$ 上直接用 $2B(X_i)dX_i=d(B(X_i)X_i)$，因为张量完全对称。得 (3) 首式。对它微分即得第三行第一式。在 $A(z)$ 可微且是自身秩水平的密度点处，用 [O2 的同秩限制](../occupation/restrict.md#取定一个核) 有 $P_{\ker A} A'(z)P_{\ker A}=0$，给出末式。
