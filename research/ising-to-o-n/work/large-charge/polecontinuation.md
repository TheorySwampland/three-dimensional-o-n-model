# 任意分量的局部重叠压强在首个奇点以前的延拓

在有限零场铁磁单位球面图上取固定有限 $N\ge2$，允许图为不连通图，也允许在固定有限观测窗内取这种图的局部极限。令
$$
 Y_i=\sum_x P_{ix}s_x,\quad P_{ix}\ge0,\qquad
 K_{ij}=\mathbb E Y_i^1Y_j^1,\qquad
 W=\sum_i Y_i\cdot Y_i',\qquad Z(t)=\mathbb E e^{tW},\qquad F(t)=\log Z(t).
$$
撇号表示独立副本。可取 $P$ 为对角阵，此时 $W$ 只耦合相应格点。只假设
$$
 \|K\|_{\rm F}\le L .                                                   \tag{1}
$$
此条件等价于重叠方差 $\mathbb E W^2=N\operatorname{tr}K^2$ 有统一上界。

**结论。** 任取满足 (1) 的序列。若 $W_j\Rightarrow W_\infty$，记
$$
 r=\sup\{t\ge0:\mathbb E e^{tW_\infty}<\infty\}.
$$
则 $r>0$，且
$$
 \boxed{\quad Z_j(z)\longrightarrow \mathbb E e^{z W_\infty}
 \quad\text{在 }|\operatorname{Re}z|<r\text{ 的紧集上一致成立。}\quad}   \tag{2}
$$
各阶导数也有此收敛。若 $r<\infty$，则极限的指数矩在 $r$ 处必为无穷，且
$$
 \mathbb E e^{t W_\infty}\ge c(r-t)^{-\kappa}\qquad (r/2\le t<r),     \tag{3}
$$
其中 $c,\kappa>0$ 只依赖 $N,L,r$。特别地，任意 $t\ge r$ 都有 $Z_j(t)\to\infty$。

这是对[小参数指数矩](overlapradius.md)的延伸。一般的对称随机变量即使在零点附近有一致指数矩，弱收敛也不能排除极少量的大值在极限的有限域内部使指数矩发散。

## 用相对熵控制同层二点的平方迹

取 $t\ge0$，在两层上按 $e^{tW}/Z(t)$ 加权，记作 $\mathbb E_t$，并写
$$
 m_t=F'(t),\qquad A_{ij}=\mathbb E_t Y_i^1 Y_j^1,\qquad
 B_{ij}=\mathbb E_t Y_i^1 {Y'_j}^1 .
$$
$W$ 的分布对称，故 $m_t,F(t)\ge0$。倾斜仅增加非负的跨层耦合，整图仍为零场铁磁图。块协方差的半正定性及两层交换对称给 $A\pm B\succeq0$，故 $\|B\|_{\rm F}^2\le\|A\|_{\rm F}^2$，只须取 $\operatorname{tr}((A+B)(A-B))\ge0$。由[四腿压强微分](overlapradius.md#四腿足够的压强微分)式 (3)，
$$
 0\le m'_t\le 2m_t^2+2N^2\left(\|A\|_{\rm F}^2+\|B\|_{\rm F}^2\right).        \tag{4}
$$
这里用的二次型矩阵是两块非对角元为 $P^{\mathsf T}P/2$ 的对称矩阵。

关键是选择一个依赖当前 $t$ 的单层测试，将倾斜后的平方迹与原来的二点相连。把 $A$ 冻结，取
$$
 Q_A=\sum_{ij}A_{ij}Y_i\cdot Y_j,qquad a=\operatorname{tr}(AK).
$$
在倾斜下 $\mathbb E_t Q_A=N\|A\|_{\rm F}^2$。在原律下 $\mathbb E Q_A=Na$，而 $P^{\mathsf T}A P$ 逐项非负且半正定。因此
$$
 \sqrt{\operatorname{tr}(A K A K)}\le a
$$
由 $K^{1/2} A K^{1/2}\succeq0$ 得到。若 $a=0$，则 $Q_A\ge0$ 在原律下几乎处处为零，在倾斜下亦如此。若 $a>0$，由[小参数二次型估计](overlapradius.md#四腿足够的压强微分)式 (4)，取 $u=c_N/a$ 即有 $\log\mathbb E e^{uQ_A}\le C_N$。

倾斜相对于原两层独立律的相对熵为 $t m_t-F(t)$。用熵不等式可得
$$
 u N\|A\|_{\rm F}^2\le C_N+t m_t-F(t),\qquad
 \boxed{\quad \|A\|_{\rm F}\le C_N L\,(1+t m_t-F(t)).\quad}           \tag{5}
$$
第二步用 $a\le L\|A\|_{\rm F}$。当 $a=0$ 时第二式也成立。代入 (4)，任意固定 $T<\infty$ 上有
$$
 0\le F''(t)\le C(1+F'(t))^2\qquad(0\le t\le T),                    \tag{6}
$$
$C\ge1$ 只依赖 $N,L,T$。推导先在有限图上做，固定窗时这些指数与乘积有界，故可取局部极限。

## 从一个点的值继续向右

置 $b(t)=1+F'(t)$。由 (6)，对 $0\le s\le t\le T$，
$$
 b(s)\ge\frac{b(t)}{1+C(t-s)b(t)},\qquad
 F(t)+t\ge C^{-1}\log(1+Ct b(t)).                                    \tag{7}
$$
因而给定 $0<a_0\le t\le T-1$ 和 $F(t)\le M$，就有只依赖 $N,L,T,a_0,M$ 的 $U\ge1$ 使 $b(t)\le U$。向右再用 (6)，在长度 $\delta=(2CU)^{-1}$ 内 $b\le2U$，故
$$
 F(t+\delta)\le M+1 .                                                  \tag{8}
$$
由 $b(0)=1$，(6) 也直接给出零点附近的一致指数矩。

沿题设序列，令 $r_0=\sup\{t\ge0:\sup_j Z_j(t)<\infty\}$，则 $0<r_0\le r$。对任意 $t<r_0$、$t\ge0$，取稍大的 $t'<r_0$，由对称性 $\mathbb E e^{t'|W_j|}\le 2Z_j(t')$。因此在 $|\operatorname{Re}z|<r_0$ 内有 (2) 及各阶导数的局部一致收敛，可先截断到 $|W_j|\le M$ 的连续截断再放开。

若 $r_0$ 有限，取 $T=r_0+1$。在 $0\le t<r_0$ 记 $b_\infty(t)=1+(\log Z_\infty)'(t)$。若 $b_\infty(t)$ 一致有界，则 $\log Z_\infty(t)$ 也一致有界。对 $t\in[r_0/2,r_0)$，(8) 可用同一个 $\delta>0$，因为每个这样的固定 $t$ 对充分大的 $j$ 都有 $F_j(t)\le\sup_{s<r_0,\,s\ge0}\log Z_\infty(s)+1$。先取 $t$ 使 $t+\delta>r_0$，再略去有限前缀，得到矛盾。故 $b_\infty(t)\uparrow\infty$。将 (7) 的第一式先取序列极限，再令 $t\uparrow r_0$，得到
$$
 b_\infty(s)\ge 1/[C(r_0-s)] .
$$
积分即有 (3)，其中 $r$ 暂换成 $r_0$。由对称性用 $\cosh$ 单调收敛，得到 $Z_\infty(r_0)=\infty$，故 $r=r_0$。再由弱收敛和截断得 $Z_j(t)\to\infty$ 对 $t\ge r$ 成立。

## 高斯场候选的局部双层谱

设 $\|K_j\|_{\rm op}=1$，特征值 $1=\ell_{j1}\ge\ell_{j2}\ge\cdots$ 补零后在 $\ell^2$ 中趋于 $(\ell_a)$。若沿此列每个固定数目的首谱模式读数趋于对应协方差的联合高斯，则对任意固定 $0\le q<1$，
$$
 \boxed{\quad
 \frac{Z_j(q)}{\det(I-q^2 K_j^2)^{-N/2}}\longrightarrow1,\qquad
 Z_j(1)\longrightarrow\infty .\quad}                                 \tag{9}
$$
确实，在 $W_j$ 中删掉前 $m$ 个模式以外的项，误差的二阶矩为 $N\sum_{a>m}\ell_{ja}^2$。因此 $W_j$ 弱收敛到 $\sum_a\ell_a U_a\cdot U'_a$，其中所有 $U_a,U'_a$ 独立，均为 $N$ 维标准高斯。其指数矩在 $|q|<1$ 等于 $\prod_a(1-q^2\ell_a^2)^{-N/2}$，由有限和的高斯积分及稍大参数的统一界得到。在 $q=1$ 首项已经发散。用 (2) 及特征值平方尾紧即证 (9)。

特别地，在三维[任意分量的周期端点](../continuity/endpoint.md)或 XY 的 $\beta_\chi$ 自由态，先取热力学极限，再取边长 $R$ 的立方观测窗。将各点自旋除以窗内单分量协方差算子范数的平方根，得到这里的 $Y$。若沿一列方差定标磁场趋于高斯，且该列满足[平方泡图的带内紧性](../dimer-hit/highpass.md)式 (6)，则 (9) 对纯局部的重叠成立。下面说明如何验证谱模式条件。

由[离轴谱比较](../infrared/sharpness/extension.md#去掉绝对可和性条件)与[任意分量端点](../continuity/endpoint.md#方差单位和场)，谱密度至多 $C X_{\max(1,\lceil1/|p|_\infty\rceil)}$。窗内算子范数与 $X_R$ 可比。对固定 $h\ge2$，按 $|p|_\infty\le h/R$ 截断，低频核乘 $R^3$ 后在缩放坐标上一致有界且一致 Lipschitz，由 $X_s\le C(s/R)^2 X_R$ 对 $s\ge R$ 成立及低频积分得到。
高频余项 $H_h$ 的 Frobenius 范数由全格的 Parseval 估计，
$$
 \|H_h\|_{\rm F}^2\le
 \frac{C R^3}{X_R^2}\int_{|p|_\infty> h/R}\widehat g(p)^2\,dp
 \le \frac{C R^3}{X_R^2}
       \sum_{k\ge0:\, 2^k\le C R/h} 2^{-3k} X_{2^k}^2 .                \tag{10}
$$
确实每个窗内行的平方和由全格对应行控制，再按频率半径约 $2^{-k}$ 分壳，大于一的频率并入 $k=0$ 壳。令 $A_0=Q_1$，$A_i=Q_{2^i}\setminus Q_{2^{i-1}}$ 对 $i\ge1$，$a_i=(\sum_{A_i}g^2)^{1/2}$。则
$$
 2^{-3k/2} X_{2^k}\le C\sum_{i=0}^k 2^{-3(k-i)/2}a_i .
$$
由可和卷积的二范数界，(10) 至多
$$
 C\frac{R^3}{X_R^2}\sum_{|x|_\infty\le C R/h}g(x)^2 .
$$
先送 $R\to\infty$ 再令 $h\to\infty$，由带内紧性得到余项趋零。这个步骤没有用任意分量的实空间逐坐标单调性。

于是视作单位立方体上分片常值核的算子在 Hilbert–Schmidt 范数下预紧。这里采用等距嵌入，把窗内向量各坐标乘以 $R^{3/2}$ 再放到对应边长 $R^{-1}$ 的小格上。沿任一子列再取核收敛子列，特征值逐个收敛且平方和收敛。对应非零极限特征值的单位特征向量也在 $L^2$ 中预紧，由特征方程及极限算子紧性可见。再取子列，先用固定光滑函数逼近极限特征向量，后由二点算子范数统一界去掉逼近误差。由于场已按方差单位趋于高斯，改成此处单位只差有界且一致离零的标量，可同时抽取其极限。因此得到所需的联合高斯收敛。趋零的特征值对应的读数直接趋零。式 (9) 对每条这样的子列成立，故对原列成立。

此结论给出任意有限 $N$ 的高斯候选在极点以内应满足的精确系数。仍缺临界格点上排除这种高斯候选的估计。式 (8) 说明若能直接得到极点处一致有界，便还会自动得到稍大参数的一致上界。
