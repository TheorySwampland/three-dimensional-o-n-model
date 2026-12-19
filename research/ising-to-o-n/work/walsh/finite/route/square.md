# 每端只保留一个小方块的弱场

沿用[有限窗口](window.md)的亚临界极大长度 $n$、$x_n=n^2s_n$，层距 $l=\lfloor n/2\rfloor$。若临界曲率无界，可选 $x_n\to\infty$ 的极大长度序列，使 $d_l-d_n\ge c_*s_n$。取固定充分大整数 $K$，$L=Kn$。选关于时间中面 $t=l/2$ 镜像对称的自由盒，包含两方窗的 $L$ 邻域。令 $v=a_n^\sigma$，$0<\sigma<1/2$。由[有限窗口定理](window.md#有限窗口定理)和[弱场近似](../../../ising-ii/weak.md#只看趋零的场强)，在该序列上
$$
 F(v\mathbf1_A,v\mathbf1_{B_l})\ge c K^2 x_n .\tag{1}
$$
本页只使用两场的对数增压，不预设 GHS 不等式。

## 选取同一横向位置

将第一方窗均分成 $q=r^2$ 个矩形，两个方向都切成 $r$ 段，各段长度相差至多一。第二方窗取镜像分割。场分别为 $u_i,w_i$，$w_i$ 是 $u_i$ 的时间镜像。由[任意背景下的两点界](../../../ising-ii/weak.md#任意背景下的两点界)和横向核逐项单调性，
$$
 F\left(\sum u_i,\sum w_j\right)
 \le 2\log(2)\,T\left(\sum u_i,\sum w_j\right)
 \le 2\log(2)\sum_{i,j} T(u_i,w_j).
$$
故至少有一对 $i,j$，只在这两块上加场也有
$$
 T(u_i,w_j)\ge c K^2x_n/q^2 .\tag{2}
$$

在任意零场有限图、任意非负两源 $u,w$ 上，有
$$
 F(u,w)\ge\tfrac12\log(1+T(u,w))-C.\tag{3}
$$
事实上，把 $w$ 的方向在圆上平均，所得配分相对于两源对齐的比值记为 $p_0$。它等于把 $w$ 连到一个自由圆自旋后，所得配分除以对齐配分。给这些新边和 $u$ 场使用 Ginibre 比较，有 $p_0 e^{F(u,w)}\ge1$。另一方面[公共角释放界](../block.md#任意多个角度同时放开)给 $p_0\le C/\sqrt{1+T(u,w)}$，即得 (3)。

在时间镜面对称的自由盒上记 $G_i=\exp(u_i\cdot X)$，$X_x=\cos\theta_x$，以 $\vartheta$ 表示时间镜像。则
$$
 e^{F(u_i,w_j)}
 =\frac{\langle G_i\,\vartheta G_j\rangle}
 {\langle G_i\rangle\langle G_j\rangle}
 \le e^{[F(u_i,w_i)+F(u_j,w_j)]/2}.
$$
这是反射正性下的 Cauchy–Schwarz。穿点面时用给定中层的条件独立，穿边面时用跨层核的非负 Fourier 系数。由 (2)–(3)，
$$
 \boxed{\quad
 \max_i F(u_i,w_i)\ge\tfrac12\log(1+c K^2x_n/q^2)-C.
 \quad}\tag{4}
$$
把短边补到长边只会增加混合压强，因此也可取边长 $b=\lceil L/r\rceil$ 的正方形及其镜像。若 $r=\lceil K x_n^\delta\rceil$、$0<\delta<1/4$，则 $b\asymp n x_n^{-\delta}=o(n)$，且 (4) 至少是 $(1-4\delta)(\log x_n)/2-O_K(1)$。

这给出只施加两块弱场的有限图判据。临界曲率有界时 $X^*$ 一致有界，每个小方块的混合压强也有一致上界，由[环带比较](window.md#一个环带的代价)即可。反向只需排除 (4) 的发散。此时的增益是对数级，不能直接付出两个公共角的释放损失后仍声称无场增益。
