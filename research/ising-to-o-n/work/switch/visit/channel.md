# 分块观测的最大相关估计

本页直接以被观测的振幅为变量，不要求它们有 Markov 性，也不需要把完整的分隔面自旋纳入状态。与[分隔面递推](region.md)相同的关键在于保留线性传播的精确系数。这里给出的判据只涉及无噪声先验的协方差矩阵、分离块的联合密度及最大相关。三维临界格点中的尺度一致估计仍未证明。

## 一个分块引理

设 $X=(X_1,\ldots,X_d)$ 的联合律 $\mu$ 对各边缘的乘积 $\pi=\bigotimes_i\mu_i$ 有密度 $G$，且

$$
0<c\le G\le C<\infty.\tag{1}
$$

各 $X_i$ 可为整个子块的记录。给定 $X$，观测 $Y_i$ 逐块独立生成，各自只用 $X_i$。记子通道的最大相关平方为

$$
\eta_i=\sup_{\operatorname{Var}a(X_i)>0}
\frac{\operatorname{Var}(\mathbb E[a(X_i)\mid Y_i])}{\operatorname{Var}a(X_i)},\qquad e=\max_i\eta_i.
$$

若变量恒定则取零。对任意中心化实函数 $h\in L^2(\mu)$，写 $h_i=\mathbb E_\mu[h\mid X_i]$。有

$$
\boxed{
\operatorname{Var}_\mu(\mathbb E_\mu[h\mid Y])
\le\sum_i\operatorname{Var}(\mathbb E[h_i\mid Y_i])
 + C_1 e^2\operatorname{Var}_\mu h,
}\tag{2}
$$

其中 $C_1$ 只依赖 $c,C$，不依赖子块大小。这里甚至可取 $C_1$ 与 $d$ 无关，如下面证明所示。

**证明。** 将同样的观测通道施加到独立参考律 $\pi$。以下 $\mathbb E_*$ 和范数默认按独立参考律，包括其观测。令

$$
N=\mathbb E_*[Gh\mid Y],\quad W=\mathbb E_*[G\mid Y],\quad
F_i=\mathbb E[h_i\mid Y_i],\quad F=\sum_i F_i.
$$

真实观测律相对参考观测律的密度是 $W$，后验均值是 $N/W$。把乘积空间按坐标子集正交分解。具体说，每个坐标分成常数空间和零均值空间，再对所有坐标取这些空间的张量积。子集 $S$ 上的项只在 $S$ 内取零均值空间。乘积通道的条件平均保留此分解，在每个非空 $S$ 上算子范数至多 $e^{|S|/2}$。这先对简单张量及其有限和成立，再由稠密性延拓。

$Gh$ 的常数项为零，单坐标项为 $h_i$，$G$ 的单坐标项为零。因此 $F$ 恰为 $N$ 的单坐标投影，$W-1$ 从双坐标项开始。写 $H=\|h\|_{L^2(\mu)}$，有

$$
\|N-F\|_2\le\sqrt C e H,\quad
\sum_i\|F_i\|_2^2\le C e H^2,\quad
\|W-1\|_2\le\sqrt C e.
$$

此外，固定 $Y_i$ 后将 $G$ 先对 $X_i$ 的后验积分，所得其余坐标上的函数仍在 $[c,C]$ 中，且其在其余坐标上的平均为一。对其余通道再用一次张量积界得

$$
\mathbb E_*[(W-1)^2\mid Y_i]\le C e.
$$

记 $U=\sum_{i\ne j}F_i F_j$。独立中心化给出 $\|U\|_2^2\le 2(\sum_i\|F_i\|_2^2)^2$。因为 $\mathbb E_*[W-1\mid Y_i]=0$，

$$
|\mathbb E_*[(W-1)F^2]|=|\mathbb E_*[(W-1)U]|\le C' e^2 H^2.
$$

再把 $F^2=\sum_i F_i^2+U$ 用于下一式。对角部分用上述条件估计，非对角部分用 $\|(W-1)^2\|_2\le (C+1)\|W-1\|_2$，得到

$$
\mathbb E_*[(W-1)^2 F^2]\le C''e^2 H^2.
$$

最后用恒等式

$$
\mathbb E_*[N^2/W]
=2\mathbb E_*[FN]-\mathbb E_*[WF^2]+\mathbb E_*[(N-WF)^2/W].
$$

右边第一项为 $2\|F\|_2^2$，最后一项由 $W\ge c$ 和以上各界控制在 $O_{c,C}(e^2H^2)$，即得 (2)。

## 嵌套分块

将 $d^L$ 个实信号 $r_i$ 按完全 $d$ 叉树的叶子编号，$|r_i|\le1$。令 $I_v$ 为点 $v$ 下方的叶集，$h(v)$ 为其高度。各层只涉及原律的边缘。假设每个点的直接子块向量满足 (1)，常数一致。输入 $r_i$ 经独立标准高斯噪声 $Z_i$ 得 $Y_i=\sqrt t\,r_i+Z_i$。

取 $\lambda>1$、$1\le\tau<\lambda^2$。对任一高度 $H$ 的块 $I_a$ 假设

$$
\|\operatorname{Cov}(r_{I_a})\|_{\rm op}\le C_2\lambda^H.\tag{3}
$$

并假设对该块任意中心化 $h\in L^2(r_{I_a})$，在距 $a$ 向下 $j$ 层的所有子块上有

$$
\sum_{v:\,\mathrm{depth}_a(v)=j}
\|\mathbb E[h\mid r_{I_v}]\|_2^2\le C_3\tau^j \|h\|_2^2
\quad(0\le j\le H).\tag{4}
$$

**结论。** 从整块 $r_{I_a}$ 到 $Y_{I_a}$ 的最大相关平方满足

$$
\eta_a(t)\le C_4 t\lambda^H.\tag{5}
$$

特别地，对于 $Q=\sum_{i\in I_a}w_i r_i$，若 $\|w\|_2=1$ 且 $\chi=\operatorname{Var}Q\ge c_1\lambda^H$，则

$$
\operatorname{Var}(\mathbb E[Q\mid Y_{I_a}])\le (C_4/c_1)t\chi^2.
$$

**证明。** 平移各信号使其中心化，至多把绝对值界改成二。对单叶中心化函数 $u$，当 $0\le t\le1$ 时，

$$
\operatorname{Var}(\mathbb E[u\mid Y_i])
\le C_5 t\operatorname{Cov}(u,r_i)^2+C_5 t^2\|u\|_2^2.
$$

事实上，观测相对标准高斯的似然为 $\ell=\exp(\sqrt t\,r_i y-t r_i^2/2)$，平均似然至少为 $e^{-2t}$。对标准高斯变量展开 $\mathbb E[u\ell]$，一次 Hermite 系数是 $\sqrt t\operatorname{Cov}(u,r_i)$，高阶系数平方和至多 $\|u\|_2^2\sum_{k\ge2}(4t)^k/k!$。除以平均似然并积分即得。

对根块中的中心化 $h$，在每个子块用 $h_v=\mathbb E[h\mid r_{I_v}]$。条件期望沿嵌套块复合，故展开 (2) 至叶子，线性传播不会累积额外乘数。叶一次项之和受 (3) 控制，因为

$$
\sum_i \operatorname{Cov}(h,r_i)^2\le
\|\operatorname{Cov}(r_{I_a})\|_{\rm op}\|h\|_2^2.
$$

叶其余项由 (4) 给 $C t^2\tau^H\|h\|_2^2$。在 $t\lambda^H\le c_0$ 时，归纳假设子块满足 $\eta_v\le A t\lambda^{h(v)}$。则所有内部点的误差之和由 (4) 上控，取单位方差 $h$ 的上确界后得到

$$
\begin{aligned}
\eta_a(t)&\le C_6 t\lambda^H+C_7t^2\tau^H
+C_8 A^2 t^2\sum_{j=0}^{H-1}\tau^j\lambda^{2(H-j-1)}\\
&\le C_6 t\lambda^H+C_9(1+A^2)t^2\lambda^{2H}.
\end{aligned}
$$

这里使用 $\tau<\lambda^2$。先固定充分大的 $A$，再固定充分小的 $c_0$，得到小信号范围内的归纳结论。其余情形只用 $\eta_a\le1$ 即可。

## 如何检验投影界

对同层两块 $U,V$，记 $\rho(U,V)$ 为它们之间的最大相关，取 $\rho(U,U)=1$。若每个 $U$ 满足

$$
\sum_V\rho(U,V)\le C_3\tau^j,
$$

则 (4) 成立。的确，取各块零均值函数 $g_U$，有

$$
\Big\|\sum_U g_U\Big\|_2^2\le
\sum_{U,V}\rho(U,V)\|g_U\|_2\|g_V\|_2
\le C_3\tau^j\sum_U\|g_U\|_2^2.
$$

取伴随算子便得 (4)。这里要的是最大相关而非其平方，也只需同层两块的边缘。

对 XY 振幅，任意两个有限区域 $U,V$ 的联合振幅密度对边缘乘积的上下界可由[轴向扭转的交比](../../ising-ii/annulus/split.md)控制。使用[此处的交比推导](ising.md)，记 $D(U,V)=2\log(Z_{uu}/Z_{uv})$，其中两区域各自的自旋方向只可取规定直线上的正负号，两条直线分别同向或垂直。交比不等式对换一对记录可得反向，积分掉相应的两份拷贝，故该联合密度介于 $e^{-D}$ 和 $e^D$。减去常数一并用 Cauchy–Schwarz 可得

$$
\rho(U,V)\le\min(1,e^{D(U,V)}-1).
$$

如果每个点处每个直接子块与其余兄弟块之并之间的 $D$ 一致有界，则依次加入子块并乘密度比，得到 (1)，常数允许依赖固定的 $d$。

举例说，若分离盒边长比为 $b$，同层两个子块向上 $k$ 层首次合并，且 $D(U,V)\lesssim b^{-\eta k}$，则对 $j$ 层子块的最大相关行和至多 $1+C\sum_{k=1}^j d^k b^{-\eta k}$。只要 $d b^{-\eta}<\lambda^2$ 就可选 (4) 中的 $\tau$。在假设的荷二幂律 $K(r)\asymp r^{-2\Delta_2}$ 下，正则分离盒给出 $\lambda=d b^{-2\Delta_2}$ 时，条件变为 $\eta>4\Delta_2-\log_b d$。这只是参数换算。三维临界模型上尺度一致的扭转估计、协方差增长以及[磁化平方的投影](../observation.md)仍需另证。

## 一致的一阶展开

上述证明还给出观测后验的线性主项。具体地，对任意高度为 $H$ 的块和任意中心化 $h\in L^2(r_{I_a})$，

$$
\left|\operatorname{Var}(\mathbb E[h\mid Y_{I_a}])
-t\sum_{i\in I_a}\operatorname{Cov}(h,r_i)^2\right|
\le C t^2\lambda^{2H}\|h\|_2^2.\tag{6}
$$

事实上，一个分块步骤的平方完成恒等式同时给出 (2) 的双侧误差界。单叶的 Hermite 上界中 $e^{2t}=1+O(t)$，而用观测本身作线性预测给出下界 $t\operatorname{Cov}(u,r_i)^2/(1+t\operatorname{Var}r_i)$。所以叶的主项系数也是一，误差至多 $C t^2\|u\|_2^2$。应用 (5) 控制每个子通道的最大相关平方，再按 (4) 汇总绝对误差，就得到 (6)。当 $t\lambda^H$ 不小时也可直接用方差上界及 (3)。

若 $P_t h=\mathbb E[\mathbb E[h\mid Y_{I_a}]\mid r_{I_a}]$，则 (6) 等价于中心化空间上的算子范数估计

$$
\left\|P_t-t\sum_i (r_i-\mathbb E r_i)\otimes(r_i-\mathbb E r_i)\right\|_{\rm op}
\le C t^2\lambda^{2H}.
$$

特别地，最大相关平方本身是 $t\|\operatorname{Cov}(r_{I_a})\|_{\rm op}+O(t^2\lambda^{2H})$。若用[纪录半径的上包络](sparse.md)，以上估计中的 $\lambda^H$ 可同样换成 $\Lambda_H$。
