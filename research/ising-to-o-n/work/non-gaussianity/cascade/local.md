# 趋零的确定剂量已能局部恢复磁平方场

**研究推导，待复核。** 三维最近邻零场铁磁 $O(N)$，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的全格态。假设 W，在 $1<\rho<3/2$ 的[可积纪录](../polar/moment.md)上有 $K_0=0$，例如[牛顿平台](../plateau/selector.md)。本页使用[确定轮廓的一次投影](../symmetric/projection.md#两个递增函数的一次投影)与[分割的方差公式](partition.md#在同一份联合律中逼近)。不需要逐面实验或大纵场。可以允许[重复报告](../discovery/parallel.md)用到的最大相关平方之和趋于零，这里直接从一份确定精度的报告恢复。

## 结论

用 $n=R^3,\ b=b_R,\ m=n b,\ Y=n b^2$。固定正交分解 $\mathbb R^N=A\oplus B$，$d=\dim A,\ e=\dim B$，取 $d=1,e=2$ 或 $d=e=2$。$p=d/N,\ p'=1-p$，$q_i=|P_A s_i|^2-p$。对开集 $U$ 给出其中的报告
$$
           O_i=\sqrt{\tau_R/Y}\ q_i+Z_i,\qquad i/R\in U ,             \tag{1}
$$
$Z_i$ 独立标准实高斯，与原图独立。记
$$
    Q_E(v)=\sum_{a\in E}\int v(x){:X_a(x)^2:}\,dx,\qquad
        F_A(v)=\frac{\alpha p'}2 Q_A(v),\quad
        F_B(v)=-\frac{\alpha p}2 Q_B(v).
$$
求和遍历块内的一组正交基。$X$ 是实色带 $\sqrt2$ 的高斯磁场。说一个场 $F$ **局部恢复**，指对任一开集 $U$、固定光滑实窗 $v$ 紧支在 $U$ 内，
$$
       \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
                 \mathbb E\operatorname{Var}
             (F_R^\epsilon(v)\mid O_i,\ i/R\in U)=0 .                \tag{2}
$$
$F_R^\epsilon$ 在原样本上按半径 $\epsilon$ 平滑普通磁腿，平方减真实均值，见[逐面分割](partition.md#结论)。故 (2) 保留了与原自旋场的联合律。

可取充分慢的 $\tau_R\downarrow0$，再沿共同子列，有以下结论。

* $N=4$ 时两块 $Q_A,Q_B$ **同时**局部恢复。
* $N=3$ 时有一个固定块局部恢复。选哪个块只依赖所取子列，和开集、窗及坐标方向无关。
* 对 $N=3,4$，若在 (1) 中同时报告无迹对称张量 $s_i s_i^{\mathsf T}-I_N/N$，噪声在此矩阵空间的正交基上独立标准，**所有**磁二次 Wick 场
  $$
                \int v(x){:X(x)^{\mathsf T} M X(x):}\,dx
  $$
  都局部恢复，这里 $M$ 可为任意实对称矩阵，特别包括标量。也可以只报告某一正交基上的无迹对角部分，就恢复该基下的全部单色 Wick 平方。

上面各项均可同时用于任意固定有限个窗。$N=3$ 时单个方向 (1) 尚未推出两块都能恢复。

## 一座固定盒中的确定分割

取非负光滑母窗 $u$，积分一，支在一座固定有界盒 $V$ 的内部。写
$$
             H_D(u)=\frac1m\sum_{i\in D}u(i/R)q_i,\qquad H=H_I ,
$$
$I$ 是 $V$ 内的格点。对 $F=F_{A,R}^\epsilon(u)$ 和 $L=F_{B,R}^\epsilon(u)$，给定振幅后角均值均递增，角度相互独立，见[零场磁表](../discovery/table.md#同一个选集)。这里可直接取连续位置的平滑积分。故
$$
    D=\operatorname{Cov}(F,L)\ge0,\qquad D\to0
$$
对每个固定 $\epsilon$ 由 W 成立。所有逐点报告后，$F,L$ 的条件协方差也非负。令
$$
       g_i^P(t)=\mathbb E\operatorname{Cov}(P,q_i\mid O(t)),
           \qquad P=F,L ,
$$
$O(t)$ 是在 $V$ 内按 (1) 以 $t$ 代替 $\tau_R$ 的报告，$g_i^P(t)\ge0$。由[一次投影 (2)](../symmetric/projection.md#两个递增函数的一次投影)的证明，
$$
    \frac{t}{Y}\sum_{i\in I}g_i^F(t)g_i^L(t)
                      \le C_{\epsilon,u}D(1+\log_+(1/D)).
$$
确实两个条件期望是创新高斯的递增函数，协方差不超过 $D$。各自的方差由固定窗的磁矩控制。两份一次投影内积以创新等距计算，$g_i^P$ 随精度不增，给出左端。这里可先归一各自的固定二阶上界。$D=0$ 按极限解释。因此以 $t=\tau_R$ 充分慢趋零，并取确定集合
$$
                 S=\{i:g_i^F(t)\ge g_i^L(t)\},
$$
有
$$
     \frac1m\sum_i u(i/R)\min(g_i^F,g_i^L)
       \le \left(\frac1n\sum_i u(i/R)^2\right)^{1/2}
                   \left(\frac1Y\sum_i g_i^F g_i^L\right)^{1/2}
                        \longrightarrow 0 .                          \tag{3}
$$
$N=4$ 时交换块并将全部报告反号，两个 $g_i$ 相等。此时下文的 $H_S$ 可直接取 $H/2$，补项也取 $H/2$。

由[分割的方差公式 (4)](partition.md#在同一份联合律中逼近)，
$$
 \begin{aligned}
   &\mathbb E\operatorname{Var}(F-H_S(u)\mid O)
        +\mathbb E\operatorname{Var}(L-H_{S^c}(u)\mid O)\\
   &\qquad\le \mathbb E|H(u)-F-L|^2
             +\frac2m\sum_i u(i/R)\min(g_i^F,g_i^L) .                \tag{4}
 \end{aligned}
$$
两份非负权之和为一时证明相同。右首项按[余核等式](../frequency/residual.md#等式)在双极限下为零。$S$ 依赖 $\epsilon,R$，但在看报告以前已确定。可在共同列上对可数多个母窗及平滑半径取 $\tau_R$ 充分慢。沿平滑半径趋零的一列证明 (2) 即够，因为 W 使各定窗逼近在这两个极限下为二阶 Cauchy 族。

## 平移消去未知的空间轮廓

取一列非负光滑母窗 $u_h$，积分一，支在 $[-h,h]^3$，$h\downarrow0$，各取报告盒 $[-2h,2h]^3$。对每个 $h$ 及平滑半径 $\epsilon$ 记
$$
                   r_{R,h,\epsilon}
                     =\frac1n\sum_{i\in S}u_h(i/R).
$$
半权时也按半权计算。它们的聚点在 $[0,1]$。依序抽取共同的 $R$ 子列、$\epsilon$ 子列和 $h$ 子列，使三重极限为 $r$，即先送 $R\to\infty$。$N=4$ 可取 $r=1/2$。

固定 $v$ 紧支在任一开集 $U$ 内，$h$ 充分小。将 (4) 第一项中的待测量平移全部格向量 $z$，以 $v(z/R)/n$ 加权相加。对每个平移可用 $U$ 中的报告，因所需的平移盒都含在里面。条件中心化是正交投影的余项，三角不等式在二阶范数下只多付 $n^{-1}\sum_z|v(z/R)|=O_v(1)$。在磁平方一侧，所得读数是将窗换成
$$
                  \frac1n\sum_z v(z/R)u_h(\,\cdot-z/R),
$$
对固定 $h,\epsilon$ 可一致换为 $v*u_h$。振幅一侧所得窗在 $i$ 处为
$$
         \frac1n\sum_{k\in S}v((i-k)/R)u_h(k/R)
                     =r_{R,h,\epsilon} v(i/R)+O_v(h).
$$
误差对固定 $h$ 及充分大 $R$ 一致成立，二阶费用也是 $O_v(h)$，由[张量矩界](../../large-charge/tensorhardy.md#结论)及可积纪录得到。因此 $F_A(v)-rH(v)$ 局部恢复。这里 $H(v)$ 可直接用格点 $H_I(v)$，窗外的系数为零。确实先用 (4) 送 $R$ 与 $\epsilon$，最后 $v*u_h\to v$，高斯二阶费用由 $G^2$ 的局部可积性趋零。此论证对每个固定 $v,U$ 适用，不需要另为它们选子列。

## 分开两块

由余核等式，刚才恢复的是
$$
                     (1-r)F_A(v)-rF_B(v).
$$
先取 $v\ge0$。两块定窗平滑读数 $F_A^\epsilon,F_B^\epsilon$ 的平均后验协方差在固定 $\epsilon$ 时介于零与原图协方差之间。下界来自条件角度和振幅 FKG，上界来自创新系数同号。即使 $U$ 无界也可用递增有限窗穷竭。由 W，原图协方差趋零。因此组合的平均后验方差与
$$
         (1-r)^2\mathbb E\operatorname{Var}(F_A^\epsilon(v)\mid O)
               +r^2\mathbb E\operatorname{Var}(F_B^\epsilon(v)\mid O)
$$
之差趋零。两项非负，若 $r<1$ 第一块就恢复，若 $r>0$ 第二块就恢复。带号窗拆成两个非负光滑窗之差。

旋转整个色空间并保持 $d,e$ 不变，原图各报告律及上述确定分割不变，故同一列上的块选择对所有色基通用。$N=3$ 若恢复的是第一块，在任一正交基的三个单色方向用 (1) 就能分别恢复三份单色平方。若恢复的是第二块，则恢复任意两份之和，仍可线性求出三份。$N=4$ 已能恢复任意两份之和。每个所需报告都是无迹对角表报告的线性投影，噪声标准差只差固定比例，可降低原先所取的趋零速度。多个投影的噪声不必独立。全张量表再允许任意转动，极化便得到全部实对称 $M$。
