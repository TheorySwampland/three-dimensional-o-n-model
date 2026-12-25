# 只取约三维体积除以磁化率盒和个格点

**研究推导，待复核。** 本文在[传播估计](propagation.md)的同一临界态、偶周期逼近及单位下，固定有限 $N\ge3$。处理的稀疏程度使单点对角仍占常数阶方差。抽样给磁读数加一份高斯噪声，四阶截断量保持不变。可以先看整张振幅表选择读数，再独立抽样。后者对[按振幅选择的割](transfer.md#在球面模型中按振幅分割)也适用。

## 条件角图内的抽样

取 $A=A_R=(X_R/R^3)^{1/2}$，$X_i=\sqrt2 s_i^1$，$a_i=|z_i|^2$。用 [周期端点的盒和界](../../../continuity/endpoint.md#方差单位和场)，$X_R\to\infty$，$A\to0$。每个 $R$ 取充分大的偶周期体积。固定 $C,t>0$，在 $Q_{CR}$ 上独立取 Bernoulli 变量 $\xi_i$，参数为
$$
             \pi=t/X_R,\qquad m=R^3/X_R=A^{-2}.
$$
只考虑 $\pi<1$ 的大半径。入选点数除以 $\pi |Q_{CR}|$ 依概率趋一，故点数为 $\asymp_{C,t}m$，无重复。允许实窗 $u$ 依赖全图振幅，支在该盒且
$$
         |u_i|\le C'/(R^3 A),\qquad
         \widetilde u_i=\xi_i u_i/\pi,\qquad
         B_a(u)=(\pi^{-1}-1)\sum_i u_i^2 a_i .
$$
选 $u$ 时不看 $\xi$。$\langle\cdot\rangle_a$ 只对角图积分，保持表和抽样不变，$B_a(u)$ 一致有界。对任意固定实多项式 $P$，令 $Z$ 为独立标准高斯，记 $\mathbb E_Z$ 只对其平均。则
$$
 \boxed{\quad
 \mathbb E_{a,\xi}
 \left|\langle P(X_{\widetilde u})\rangle_a
       -\big\langle\mathbb E_Z P(X_u+\sqrt{B_a(u)}Z)\big\rangle_a
 \right|^2\lesssim_P A .
 \quad}                                                            \tag{1}
$$
常数统一于所允许的读数选择。这个量词不允许在抽出点后重新选择 $u$。对任意固定有限组窗，同时取同一个 $\xi$，结论按极化成立，附加噪声协方差为 $B_a$ 的双线性型。特别在两个不交子窗之间没有附加协方差。

记 $V_a,D_a$ 如[传播估计 (1)](propagation.md)，则
$$
 \begin{aligned}
 \|V_a(\widetilde u)-V_a(u)-B_a(u)\|_{L^2(a,\xi)}
      &\lesssim A^{1/2},\\
 \mathbb E_{a,\xi}|D_a(\widetilde u)-D_a(u)|
      &\lesssim A^{1/2}.
 \end{aligned}                                                     \tag{2}
$$
因此即使某个子窗原来的条件方差趋零，也不能仅根据稀疏读数的方差有正底判定原窗有同样性质，须扣去显式对角项。

## 共用点集的两次角度抽样

给定 $a$，独立抽两份条件角图，读数记为 $X_i^{(r)}$，$r=1,2$。令
$$
    Y_r=\sum_i u_i X_i^{(r)},\qquad
    E_r=\sum_i (\xi_i/\pi-1)u_i X_i^{(r)},\qquad
    w_i=(\pi^{-1}-1)u_i^2\le C''R^{-3}.
$$
固定这两份自旋，$\xi$ 下噪声 $E$ 居中，协方差为
$$
       C_{rs}=\sum_i w_i X_i^{(r)}X_i^{(s)}.
$$
每个独立求和项的模至多 $C''A$，方差和一致有界。每个固定 $k\ge3$ 阶混合累积量绝对值至多 $C_k A^{k-2}$，由独立性逐点相加即可。具体地，逐点把每个矩分块中的两因子用二阶矩控制，其余用模上界，多于一个分块时将多余方差也用模上界的平方吸收。单因子块为零。

有
$$
              \|C_{rs}-\mathbf1_{\{r=s\}}B_a(u)\|_2\lesssim A       \tag{3}
$$
（两份角度和振幅一起平均）。确实写 $g_a(i,j)=\langle X_i X_j\rangle_a$，它在 $[0,1]$。不同副本时条件二阶矩为 $\sum_{i,j} w_iw_j g_a(i,j)^2$。同一副本时 $X_i^2-a_i=\Re z_i^2$，由条件图的共同旋转和[同号抽对](../../reconnect/pin.md#钉点后的同号源)，
$$
 0\le\langle(X_i^2-a_i)(X_j^2-a_j)\rangle_a
       =\tfrac12\langle z_i^2\bar z_j^2\rangle_a
       \le g_a(i,j)^2.
$$
故两者均由
$C R^{-6}\sum_{i,j\in Q_{CR}}G(i,j)\lesssim A^2$
控制。此处可随振幅选 $w_i$，只把它用确定性上界换掉。

$Y_r$ 的任意固定阶绝对矩一致有界。对偶数阶先以条件角图的实色矩非负，把窗逐项换成 $C'/(R^3 A)$，再用物理[单窗偶矩](../../amplitude/tilt.md#一根外腿的高阶相对估计)和盒和上界。展开
$\mathbb E_\xi P(Y_1+E_1)P(Y_2+E_2)$，三阶以上噪声累积量一共只付 $O_{P}(A)$ 的平均绝对误差。余项把 $C_{rs}$ 换成 (3) 中的对角阵，用一次望远镜、矩阵元有界、Cauchy 及 $Y_r$ 的矩，代价也是 $O_{P}(A)$。现在两份噪声可换成相互独立、方差 $B_a(u)$ 的高斯。给定 $a$ 再平均两份角度，即得 (1) 展开后的首项与末项之差为 $O_{P}(A)$。只在第一份角图用 $\xi$、第二份从头使用独立高斯，完全相同的估计给出交叉项与末项的比较。这证明了 (1)，其中误差常数只依赖固定多项式与窗界等固定参数。

取 $P(x)=x^2,x^4$。四阶的高斯修正为 $6B_a V_a+3B_a^2$，与方差平方中的修正乘三恰好相消。用二阶估计和 Cauchy 即得 (2)。

## 物理亏损和振幅方差同时保持

让 $u$ 为确定性窗。物理图上的 $\widetilde u$ 各量始终先固定点集计算，再对点集平均。令
$$
      b(u)=\frac2N(\pi^{-1}-1)\sum_i u_i^2 .
$$
则
$$
 \boxed{\begin{aligned}
   \|G(\widetilde u,\widetilde u)-G(u,u)-b(u)\|_{L^2(\xi)}
          &\lesssim A^{1/2},\\
   \mathbb E_\xi |D(\widetilde u)-D(u)|
   +\mathbb E_\xi\left|\operatorname{Var}_a V_a(\widetilde u)
                            -\operatorname{Var}_a V_a(u)\right|
          &\lesssim A^{1/2}.
 \end{aligned}}                                                     \tag{4}
$$
确实由[单点旋转](propagation.md#快增长时的同一批半径)及物理同号抽对，
$$
   \|B_a(u)-b(u)\|_2^2
      \lesssim R^{-6}\sum_{i,j\in Q_{CR}}
                       \langle z_i^2\bar z_j^2\rangle
      \lesssim R^{-6}\sum_{i,j\in Q_{CR}}G(i,j)^2
      \lesssim A^2 .
$$
对 (2) 的第一行取振幅均值，或先对振幅中心化，再用平方差的 Cauchy 界，即得 (4) 第一行和方差结论。对 (2) 第二行取振幅均值并用[传播文的分解](propagation.md) $\mathbb E_a D_a=D+\operatorname{Var}_a V_a$ 即得物理结论。各体积上误差常数可统一，传给无限态的物理矩可直接固定 $R$ 后取极限，只有有限多份点集。条件图结论保留在有限周期逼近上，不假定无限体积的条件角图唯一。

例如 $u_i=f(i/R)/(R^3 A)$，$f$ 为固定非零非负光滑紧支函数。则 $G(u,u)\asymp1$，且
$$
        b(u)\longrightarrow\frac{2}{Nt}\int f(x)^2\,dx .
$$
从而在点集概率下，
$$
       d_R(\widetilde u)
         =d_R(u)\left(\frac{G(u,u)}{G(u,u)+b(u)}\right)^2+o(1),
                   \qquad d_R(v)=D(v)/G(v,v)^2.                    \tag{5}
$$
抽空情形定义为零。对 (4) 的误差及点数同时用 Markov 与二项浓缩，可为每个 $R$ 预选一份确定性点集，使 (5) 及 (4) 各差值趋零，条件量在指定的充分大对角体积上计算。于是由[单窗 Wick 判据](../decay/one.md#一个预先固定的体窗即可)，只需这些点的非零四阶亏损上极限。沿[快增长子列](propagation.md#快增长时的同一批半径)，若 W 成立，在同一份稀疏窗上仍有 $\operatorname{Var}_a V_a(\widetilde u)\gtrsim1$。对这一结论可先固定振幅平均所用体积，再按有限多份点集的二四阶物理矩逼近同时检验无限态版本。

在总权至少 $c/A$、方差有上界的非负窗中，这个点数的阶是必要的。若支撑有 $k$ 点，则
$$
              G(u,u)\ge(2/N)\sum_i u_i^2
                        \ge \frac{2}{Nk}\left(\sum_i u_i\right)^2 .
$$
这里没有断言其它定标的观测也需要同样多的点。

## 对一个振幅分割的意义

若 $L,H$ 是先由 $a$ 选取的不交两部分，给两份子窗使用同一批 $\xi$。由 (1) 的二阶极化，$G_a(\widetilde u_L,\widetilde u_H)$ 与 $G_a(u_L,u_H)$ 在 $L^2(a,\xi)$ 下相差 $O(A^{1/2})$，其中 $G_a$ 是 $V_a$ 的双线性型。(2) 保持两边的条件亏损，并在扣除各自 $B_a$ 后保持条件方差。因此[分割定理 (6)](transfer.md#在球面模型中按振幅分割)及其 (8) 的一组给定见证能传到上述点数的样本中，概率下界可减小，趋零门槛可放宽到另一趋零序列。对固定数目的分割同时有效。若只见到抽样后的点集才寻找割，(1) 的证明不能给出其余格点上的延拓。

本页没有证明物理亏损为正。特别是保留原图四阶截断量与保留振幅涨落是同时发生的，减少点数本身没有解决两者的抵消。
