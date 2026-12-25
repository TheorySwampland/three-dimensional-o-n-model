# 真边界的信息在双层观测中的保留

三维最近邻自由 XY，$\beta=\beta_\chi$。下面对[响应积分](../pressure/response.md)的高精度端给一个**无标度律假设、且不截断能量**的估计。它使用近临界刚度的次线性界。控制在一段可用半径上平均，尚不能将单点精度降到有噪屏蔽 (S) 所需的尺度。以下为研究推导，待复核。

## 一条双层记录

令 $A$ 为 $Q_{\lfloor rL\rfloor}$ 内部自旋，$J_n=\{x:\|x\|_\infty=n\}$ 表示相应自旋表，$H_n$ 为从 $J_n$ 到 $J_{\lfloor vL\rfloor}$ 的全部自旋。固定
$$
               0<r<u<w<v,\qquad
     \mathcal N_L=[uL,wL]\cap\mathbb Z,\qquad n_0=\min\mathcal N_L.
$$
简记 $D_j=I(A:J_j)$，随 $j\ge n_0$ 不增。在 $H_n$ 里任选 $J_k,J_{k+1}$，给出这两层的[高斯切口](cut.md#精确消边) $Z_k$。可改为这两层的独立单点高斯，精度至少 $2\sqrt3\beta$，或给出任何能独立降级为 $Z_k$ 的 $H_n$ 记录 $U$。则
$$
      \boxed{\qquad I(A:H_n\mid U)\le D_n-D_{k+1}.\qquad}             \tag{1}
$$
事实上给定 $J_n$ 以后，$A$ 与 $H_n,U$ 条件独立。给定 $Z_k$ 以后，$A$ 与 $J_{k+1}$ 条件独立。因此
$$
 I(A:H_n\mid U)=D_n-I(A:U)\le D_n-I(A:Z_k)\le D_n-D_{k+1}.
$$
这里 $U$ 不要求在自身条件化后仍能分隔两端。若 $U$ 是整壳独立高斯、精度参数 $\lambda c_a$，$\lambda\ge2\sqrt3\beta$，则由[响应期望等式](../pressure/response.md#比值过程)得
$$
                \mathbb E V_{a,n}(\lambda c_a)\le2(D_n-D_{n+1}).       \tag{2}
$$
$V_{a,n}$ 指从 $\lambda c_a$ 一直积到无穷，取壳 $H_n$。单层真角 $J_{k+1}$ 本身也可作 (1) 的记录，直接用链式公式即可。

## 次线性熵

在此临界点
$$
                          D_{n_0}=o(L).                               \tag{3}
$$
为说明如何使用临界输入，取半径约 $(r+u)L/2$ 的中间立方体及它在大自由盒中的补集为两子图。两端分别取 $A,J_{n_0}$，两道界面各取本侧贴住割边的一层。[全对齐扭转 (2)](../../ising-ii/annulus/twist.md#有限图定理)把互信息控制在两子图上相应的正交扭转代价之和。[实相位二次界](../../walsh/finite/opposite.md)将每项控制在零角曲率的 $\pi^2/8$ 倍。

按[曲率分片](../../lee/series.md)，把每个子图中靠近中心的一端各分成有界多个半径 $m=\lfloor c L\rfloor$ 的小片，$c>0$ 依赖 $r,u$，使每片距另一端至少 $5m$。对各片按[相位单调性](../../lee/phase/rayleigh.md)补满半径 $m$ 的小立方体，将距小立方体中心大于 $4m$ 的部分锁为另一端，并补足缺边。按[标准柱比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)，每片代价至多为常数乘标准柱曲率 $\mathcal T_m$，与[分离记录估计](../../ising-ii/compact.md#格点和磁场芽)的几何相同。于是
$$
                   D_{n_0}\le C_{r,u}\mathcal T_m.
$$
相对熵的下半连续性允许取自由极限。[零磁化与零刚度 (2)](../../continuity/onset.md#定理)在 $\beta_\chi\le\beta_m$ 已给 $\mathcal T_m=o(m)$，故得 (3)。没有用 $\beta_\chi=\beta_m$ 或 $\sup_m\mathcal T_m<\infty$。

## 半径平均

令 $d\ge1$ 为整数，$d\le(v-w)L-2$。每个 $n\in\mathcal N_L$ 可各自确定性选择 $n\le k(n)<n+d$，并取满足 (1) 的相应记录 $U_n$。于是
$$
 \frac1{|\mathcal N_L|}\sum_{n\in\mathcal N_L} I(A:H_n\mid U_n)
 \le\frac{d D_{n_0}}{|\mathcal N_L|}
 \le C\frac{d\,\mathcal T_m}{L}.                                    \tag{4}
$$
只需将 $D_n-D_{n+d}$ 望远镜求和。特别地，存在 $d_L\to\infty$ 仍使 (4) 趋零。在半径比例趋一的集合上，双层的条件信息损失趋零，且可在向外 $d_L$ 个格步中任意放置。按条件 Pinsker，相同结论适用于给定 $H_n$ 和给定 $U_n$ 时预测 $A$ 的总变差均值。由 (2) 还有
$$
             \frac1{|\mathcal N_L|}\sum_{n\in\mathcal N_L}
                          \mathbb E V_{a,n}(2\sqrt3\beta c_a)\to0.
$$
若另有标准柱曲率一致有界，(4) 可取任意 $d=o(L)$。

例如在固定的整壳中每隔 $d_L$ 层布置一对双层读数。对于每个 $n$ 只用从 $n$ 开始向外的记录。这样读到的格点比例趋零，且平均保留上述真角预测。这个稀疏性来自层的选取，没给出[稀疏真角检验](../pressure/sparse.md)中体密度 $O(c_a^{-1})$ 的准均匀取样结论。
