# 无根圈的定和约束与协方差负部

**有限图推导，待复核。** 取有界度、边强有统一上界的铁磁 XY 图，给任意平方半径 $0<P_i\le1$，零半径点可先删去。下文在[两圈配分比](../zeroedge/pair.md)中先用条件定和约束，避免取真空配分混合导数的正部上界。只需二荷核，不再乘普通二点的平方和。此估计也适用于任一给定振幅后的平面图。

## 结论

用[两色删圈](../zeroedge/contrast.md#记号和结论)的 $Z,\rho,\mathcal L_P$。$Z(P)$ 为实际平方半径 $P$ 的 XY 方向配分；表有负坐标时取零。$L$ 为一枚无根圈的实际时间表，
$$
          d\mathcal L_P(L)=\frac{Z(P-L)}{Z(P)}d\rho(L).
$$
给非负速率 $v$，置 $\chi_v(L)=v\cdot L$。记
$$
      K^P_{ij}=\langle z_i^2\bar z_j^2\rangle_P,\qquad
      (H_P v)_i=\frac1{P_i^2}\sum_j K^P_{ij}v_j ,
$$
$z_i$ 含实际半径。特别 $H_P$ 对角为一，未要求 $H_P$ 对称。

给定全体圈的各点总时间为 $P$，每圈另独立公平地分为两色，令 $N_w$ 为仅在第二色上求和的读数，$w(L)=\chi_v(L)d(L)$，$d$ 为任意有界实函数。则
$$
       \boxed{\quad
       \operatorname{Var}N_w\le C
         \int \chi_v(L)\chi_{H_Pv}(L)d(L)^2\,d\mathcal L_P(L) .
              \quad}                                               \tag{1}
$$
取非负实磁窗，$V=V(P)$ 为它在当前图上的方差，$\delta(L)=V(P)-V(P-L)$。写
$$
  q(v)=\int\chi_v \delta^2\,d\mathcal L_P,\qquad
  e(v,u)=\int\chi_v\chi_u\delta\,d\mathcal L_P .
$$
则删圈过程上方差的二次跳变率满足
$$
    \boxed{\quad q(v)^2\le C V^3 e(v,H_Pv).\quad}                    \tag{2}
$$
若 $\tilde P\ge P$ 且 $\tilde P\le1$，则对任何 $v\ge0$ 还可用 $C H_{\tilde P}v$ 代替 $H_Pv$。因此在任意一次随机削弱的全程中，可对所有中间图都使用初图的 $H$。各式的常数只需度数和边强的上界。

## 整行的负部

定义对称的两圈核
$$
       C_P(L,M)=\frac{Z(P-L-M)Z(P)}{Z(P-L)Z(P-M)}-1 .
$$
在 $\mathcal L_P\otimes\mathcal L_P$ 几乎处处，分母严格正。写 $C_P^\pm$ 为正负部，二者都非负。定和约束给对每一点 $x$ 的逐行恒等式
$$
           \int M_x C_P(L,M)d\mathcal L_P(M)=-L_x .                 \tag{3}
$$
确实以 $1+C_P$ 加权，$M$ 的测度正好变为 $\mathcal L_{P-L}$，其 $M_x$ 积分是当前的 $x\to x$ 根闭迹质量 $P_x-L_x$。这里使用[无根圈的定根](../interior/loop.md#不指定根的正测度)。本页还使用
$$
              \int M_x M_i\,d\mathcal L_P(M)=\tfrac12 K^P_{xi}.
$$
对角也成立，对 $x\to x$ 的根闭迹取一次时间切口即可。

若 $L+M\le P$，对 $\log Z(P-sL-tM)$ 在单位方形积分混合导数。在任一平方半径表 $Q\le P$ 上，$\partial_{Q_i}\partial_{Q_j}\log Z(Q)\ge0$ 于 $i\ne j$。这是 XY 的边点积非负和角度 Ginibre，在两点不同处，边强本身的混合导数也非负。在 $i=j$ 时其绝对值有固定上界，先给定其它角度，只对 $i$ 作单点积分即可。该积分在 $Q_i$ 上有整函数展开，实区间上至少一，前两阶导数有统一上界，因单点方向场有界。零值可由连续性取到。因此
$$
       C_P^-(L,M)\le C\sum_i L_i M_i+
                           \sum_i \mathbf1_{\{M_i>P_i-L_i\}}.        \tag{4}
$$
当 $L+M\not\le P$ 时也成立，因为此时 $C_P^- =1$。

断言对所有 $x,i$，
$$
      \int M_x\mathbf1_{\{M_i>P_i-L_i\}}d\mathcal L_P(M)
                     \le C\frac{L_i}{P_i^2} K^P_{xi}.              \tag{5}
$$
等价地，在 $x\to x$ 的普通根闭迹上估计左边。记 $n_i$ 是该迹在 $i$ 的停留次数。无访问时没有贡献。固定步列和其它点时间，$n_i=k\ge1$ 时 $y=M_i/P_i$ 在 $(0,1)$ 的条件密度正比于 $y^{k-1}$ 乘余图配分。后一个因子在整个 $[0,1]$ 上上下可比，因只变动同一点的相接边。因此尾概率至多 $C k L_i/P_i$，而 $y$ 的均值至少 $c$。在[去掉首次和末次之间的复返](erase.md#一条桥)的证明中，$n_i\ge2$ 的一阶矩至多是 $n_i=1$ 的质量乘常数，未使用端点分离。故 $n_i$ 的一阶矩至多是 $M_i/P_i$ 的积分乘常数。用上式二访恒等式就得到 (5)。

以 $M_x$ 乘 (4) 后积分，用 (3)、(5) 和 $P_i\le1$ 得
$$
  \boxed{\quad
       \int\chi_v(M)|C_P(L,M)|d\mathcal L_P(M)
                       \le C\chi_{H_Pv}(L) .
         \quad}                                                     \tag{6}
$$
确实正部积分不大于负部积分。这里没有对 $C_P$ 逐点取绝对值后直接用上界，尤其无须对两个相隔很远的圈估计正的增强量。

## 两个方差

按[两圈公式 (2)](../zeroedge/pair.md#两圈)，
$$
 4\operatorname{Var}N_w
       =2\int w^2\,d\mathcal L_P+
             \iint w(L)w(M) C_P(L,M)\,
                               d\mathcal L_P(L)d\mathcal L_P(M).
$$
在双重积分用 $2|d(L)d(M)|\le d(L)^2+d(M)^2$，由对称性和 (6) 得 (1)，单重积分直接用 $H_Pv\ge v$。条件定和的圈律可由[两色分割](../zeroedge/contrast.md#证明两色差)按有限步列及零步圈的时间份额取得；也可先对连续有界 $d$ 使用上述二圈公式，按 (6) 及 $\sum_{\rm 全圈}\chi_v=v\cdot P$ 作有界逼近。

令 $d=\delta$，有 $0\le\delta\le V$，用的是零场角图对平方半径的单调性。第一色实际平方振幅为 $A$，$T(A)$ 是它所给的条件 Ising 磁窗方差。按[单色协方差](../zeroedge/variation.md#二次跳变是单色测试)有
$$
                 q(v)=-2\operatorname{Cov}(T(A),N_w).
$$
由条件 Jensen 和磁高斯矩上界 $\operatorname{Var}T(A)\le3 V^2$。在 (1) 用 $\delta^2\le V\delta$，再作 Cauchy，得 (2)。

最后，$i\ne j$ 时，$K^P_{ij}$ 的正有向边展开分子在 $i$ 处至少要两条边副本，每条各给一份 $\sqrt{P_i}$，另有显式 $P_i$。只将 $P_i$ 提至 $\tilde P_i$，配分比至多变动有界倍数。因此 $K^P_{ij}/P_i^2\le C K^{P'}_{ij}/\tilde P_i^2$，其中 $P'$ 只改了这个点。再将其它坐标提至 $\tilde P$，用 Ginibre 即得所称的同时支配。

例如取任一有限点集 $D$、$v=\mathbf1_D/m$，$m>0$。若在整张图上 $\sup_i\sum_j K^{\tilde P}_{ij}/\tilde P_i^2\le C_0$，则 (2) 右侧可用 $C C_0 V^3 e(v,\mathbf1/m)$。第二个位置仍可能要读到 $D$ 外。即使这个行和有界，闭合尺度比较也还须控制沿真实削弱过程的损失二矩。将这里的图取成高分量模型条件于一块振幅的角图时，$K^{\tilde P}$ 也是该角图的二荷核，不能直接换成无条件模型的二荷核。
