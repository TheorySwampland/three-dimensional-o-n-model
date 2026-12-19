# 正转移核的精确中心可以异常

[半步采样](../ising-ii/prism/sampling.md)给出自由柱的充分条件 $q_L/L-2\log L\to-\infty$，其中 $2L$ 是所考察柱的端距。原先的[纯谱例子](../ising-ii/prism/toy.md)不具备插入后的逐核支配。本页给出有此支配的例子，半步还可以用非负矩阵实现。它没有球面模型横截面的局部乘积结构，因而没有否定普通自由立方体的固定中心极限。

## 结论

给定任意固定 $K>0$，对所有充分大的 $L$ 都有有限维正定实对称矩阵 $T$、端向量 $b$，满足以下条件。

* 所有矩阵元和向量分量均严格正，$T$ 有非负的 Gram 分解。其最大特征值 $\lambda$ 单纯，正单位首向量记为 $\Omega$。
* 写 $Z_n=b^{\mathsf T}T^n b$，$q_n=\log[Z_n/(\lambda^n\langle b,\Omega\rangle^2)]$。有
  $$
                        q_L/L\le2\log L-K .                              \tag{1}
  $$
* 有实反对称插入 $D$，逐项 $|D_{ij}|\le T_{ij}$，且
  $\|T^{-1/2}DT^{-1/2}\|\le1$。对相同端向量、端距 $2L$ 的真正正权路径律，两条中央边的期望满足
  $$
   \frac{b^{\mathsf T} T^{L-1}D T^L b}{Z_{2L}}
      =-\frac{b^{\mathsf T}T^L D T^{L-1}b}{Z_{2L}}\ge c_K>0 .             \tag{2}
  $$
  这里实际观测量是 $D_{ij}/T_{ij}$。其余步上可以使期望绝对值同时小于 $1/L$。

所以仅有逐核支配、非负半步、原柱反射正性和中间插入范数界，不能把 (1) 加强成足以保证指定中心平移的采样条件。

## 三对角模型

先允许零项。取 $m=L+1$，横层状态为 $1,\ldots,m$，两端固定在 $m$，即 $b=\delta_m$。取固定整数 $c\ge1$，
$$
 w_j=(j+c)^{-2}\exp((j+c)^{-1/2}),\quad
 W=\operatorname{diag}(w_j),\quad T=W^{1/2}H W^{1/2},\qquad
 H_{ij}=2\mathbf1_{i=j}+\mathbf1_{|i-j|=1}.
$$
$H$ 可由每行在 $i,i+1$ 两列取一的矩阵乘其转置得到，且这些行线性无关。写 $u_j=\sqrt{w_jw_{j+1}}$，$P=\prod_{j=1}^{m-1}u_j$。从 $m$ 出发恰走 $L$ 步再返回的 $2L$ 步路径中，能到达 $1$ 的只有逐级下降再逐级上升这一条，权恰为 $P^2$。以下证明
$$
                       Z_{2L}\le C_c P^2.                              \tag{3}
$$

记 $T_r$ 为 $T$ 在 $r,\ldots,m$ 的限制，$d_r(z)=\det(I-zT_r)$，$d_{m+1}=1$。按路径最小下标 $r$ 分类，其对 $Z_{2L}/P^2$ 的贡献为
$$
  B_r=\left(\prod_{j<r}u_j^{-2}\right)
       [z^{2r-2}]\,\frac1{d_{r+1}(z)d_r(z)} .                           \tag{4}
$$
事实上，第一次从 $m$ 到达 $r$ 的生成函数是 $z^{m-r}\prod_{j=r}^{m-1}u_j/d_{r+1}(z)$，限制在 $r,\ldots,m$ 从 $r$ 到 $m$ 则是相同分子除以 $d_r(z)$。后一个式子是三对角逆的端角余子式，前一个只需在到达 $r+1$ 后乘最后一步 $zu_r$，允许到达 $r+1$ 任意多次。$r=m$ 时第一段为空。两段相乘给 (4)，特别 $B_1=1$。

## 两个行列式的代价

令 $b_k=4^{-k}\binom{2k}k$。在 $z=(4 w_r)^{-1}$ 处，$z\|T_r\|<1$，因为有限区间上 $\|H\|<4$。按闭路迹展开，路径上 $k$ 个 $w$ 的乘积至多为各自 $k$ 次方的均值。循环平移步序后，被取幂的点可以换到首点。无边界的 $H^k$ 对角元是 $\binom{2k}k$，故
$$
\begin{aligned}
 \log d_r(z)^{-1}
 &\le\sum_{k\ge1}\frac{b_k}{k}
                 \sum_{j\ge r}\left(\frac{w_j}{w_r}\right)^k\\
 &\le\sum_{k\ge1}\frac{b_k}{k}
             \left(1+\frac{r+c}{2k-1}\right)
   =\log4+(r+c)(2-\log4).
\end{aligned}                                                          \tag{5}
$$
第二步只用 $w_j/w_r\le[(r+c)/(j+c)]^2$ 及递减函数积分比较。最后一步由
$\sum_{k\ge1}b_k t^k/k=2\log(2/(1+\sqrt{1-t}))$ 得出。取 $t=1$ 给第一项，对 $t=x^{-2}$ 在 $1<x<\infty$ 积分，分部积分后得 $-\log4+2\int_1^\infty(x/\sqrt{x^2-1}-1)\,dx=2-\log4$。同一 $z$ 处 $d_{r+1}^{-1}\le d_r^{-1}$，因为少了一批闭路。

(4) 的幂级数系数非负。在此 $z$ 用整和估计，并用 $u_j^2\ge w_{j+1}^2$，得
$$
 \log B_r\le 2\sum_{j=2}^r\log\frac{w_r}{w_j}
         +2(r-1)\log4+2\log4+2(r+c)(2-\log4).
$$
由 Stirling 公式，
$$
 2\sum_{j=2}^r\log\frac{w_r}{w_j}
   =-4r-2\sqrt r+O_c(\log(2r)).
$$
其中平方根项来自
$2(r-1)(r+c)^{-1/2}-2\sum_{j=2}^r(j+c)^{-1/2}$。全部线性项正好抵消，故 $B_r$ 有与 $m$ 无关的可和上界，得 (3)。这一抵消是选取二次幂和附加指数因子的原因。

## 首态与插入

有 $2w_1\le\lambda\le4w_1$，$\Omega_1$ 有与 $L$ 无关的正下界。确实 $\lambda\le4\sum_i w_i\Omega_i^2$，故固定一段前缀上有一致正质量。用 $\lambda\Omega_i\ge u_i\Omega_{i+1}$ 往前逐点比较即可。反向比较给
$\Omega_m\ge P\Omega_1/\lambda^L$。长 $L$ 的回路不可能进入 $j<m-\lfloor L/2\rfloor$，故 $Z_L\le(4w_{m-\lfloor L/2\rfloor})^L$。因此
$$
 \frac{q_L}L\le \log(4w_{m-\lfloor L/2\rfloor})+\log\lambda
                -\frac2L\log P+O_c(1/L)
 \le 2\log L+\log(16\cdot4w_1)-4+o_c(1).
$$
最后用 $\log P=-2L\log L+2L+o_c(L)$。取 $c$ 充分大，使 (1) 留出严格余量。

置 $D_{21}=-D_{12}=u_1/4$，其余为零。$H$ 用交替符号共轭后是 Dirichlet 路径 Laplace 矩阵，$H^{-1}_{ii}=i(m+1-i)/(m+1)\le i$。所以
$$
 \|T^{-1/2} D T^{-1/2}\|
 \le (u_1/2)\sqrt{(T^{-1})_{11}(T^{-1})_{22}}\le1/\sqrt2 .
$$
由 (3)，在 (2) 左端读出的正是那条唯一到达 $1$ 的路径概率的四分之一。其余时刻摸不到该边，故插入期望为零。

最后对每个 $L$ 单独令 $T$ 增加 $\varepsilon\mathbf1\mathbf1^{\mathsf T}$，令 $b$ 增加 $\varepsilon\mathbf1$。Gram 分解只需添一列，正定性与逐核支配保留。由有限维连续性、单纯首值与上述严格余量，选充分小的 $\varepsilon>0$ 即保留 (1)、(2) 及其余所有步期望的要求。扰动幅度依赖 $L$，没有给任何横层的逐点条件密度一致下界。
