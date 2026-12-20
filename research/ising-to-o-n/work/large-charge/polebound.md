# 任意分量的多尺度双层重叠在高斯极点的判据

在三维零场最近邻单位球面模型中取固定有限 $N\ge2$。采用[周期磁化率端点的纯态](../continuity/endpoint.md)，XY 也可采用 $\beta_\chi$ 的自由态。先取该文指定的热力学极限，再增大观测窗，窗外无钉扎。以下使用独立同律的两份场。目标是保留从整窗到单点的所有空间模式，给出高斯极点处的双向判据。与[秩一判据](../dimer-hit/rank.md)相比，这里要控制随尺度增多的非主模式。与[局部重叠判据](../dimer-hit/vector.md)相比，这里允许任意有限分量，代价是对竖边做空间平均。

## 核与结论

写 $g(x)=\langle s_0\cdot s_x\rangle$，$X_r=\sum_{|x|_\infty\le r}g(x)$。取二进半径 $R=2^J\to\infty$ 满足
$$
 X_r/X_R\le A r/R\qquad(1\le r\le R).                                \tag{1}
$$
端点的 $X_R\ge cR$ 保证有这样的无穷列，见[纪录选择](../continuity/endpoint.md#方差单位和场)。令 $D_R=\{1,\ldots,R\}^3$，$n=R^3$。把每边等分成 $2^l$ 段，记 $P_l$ 为对应立方块内取平均的正交投影，$0\le l\le J$。故 $P_0=ee^{\mathsf T}$，$e=n^{-1/2}\mathbf1$，$P_J=I$。固定 $\rho>1/2$，取
$$
 a_l=2^{-l/2}(1+l)^{-\rho},\qquad D=\sum_{l=0}^J a_l P_l,
 \qquad K_{xy}=\frac{g(x-y)}{N X_R},\qquad
 \lambda=\|D^{1/2} K D^{1/2}\|_{\rm op}.
$$
令 $Y_x=s_x/\sqrt{X_R}$，$Y'$ 是独立副本。定义
$$
 W=\lambda^{-1}\sum_{xy}D_{xy}Y_x\cdot Y'_y,\qquad Z_R(q)=\mathbb E e^{qW}.
$$
每层 $l$ 的未加权贡献是各块磁化向量与另一副本对应块磁化向量的内积除以块点数，再对块求和。矩阵 $D$ 满秩。原单点重叠对应的 $I$ 在此处权为 $a_J$。

记 $F_R$ 为整窗第一分量自旋和除以标准差，$d_R=1-\mathbb E F_R^4/3$。沿满足 (1) 的任意一列，
$$
 \boxed{\quad
 \liminf_R d_R>0
 \quad\Longleftrightarrow\quad \limsup_R Z_R(1)<\infty
 \quad\Longleftrightarrow\quad
 \exists\epsilon>0,\ \limsup_R Z_R(1+\epsilon)<\infty .
 \quad}                                                              \tag{2}
$$
对每个固定 $|q|<1$ 总有 $\sup_R Z_R(q)<\infty$。极点位置用单分量协方差标定。若把 $Y$ 换为同协方差高斯场，则 $Z_R(q)=\det(I-q^2 S^2)^{-N/2}$，其中 $S=D^{1/2} K D^{1/2}/\lambda$，恰在 $q=1$ 首次发散。所有统一常数可依赖 $N,A,\rho$ 与端点二点界常数，极点内的界还可依赖 $q$，略过极点时还可依赖亏损下界。

## 二点谱与尾部

先证依次排列的特征值满足
$$
 \lambda_j(K)\le C j^{-1/3},\qquad c\le e^{\mathsf T} K e\le \|K\|_{\rm op}\le C.   \tag{3}
$$
后两侧来自非负行和、位移交叠及 $X_R\le C X_{R/2}$。由[离轴谱的比较](../infrared/sharpness/extension.md#去掉绝对可和性条件)及其[任意分量应用](../continuity/endpoint.md#方差单位和场)，$g$ 的谱密度至多为 $C X_{\max(1,\lceil1/|p|_\infty\rceil)}$。这里使用该文的轴向频率包络及 $F(1/r)\asymp X_r$。因此 $K$ 在全格的卷积乘子几乎处处满足
$$
 0\le \frac{\widehat g(p)}{N X_R}\le C
 \begin{cases}
 (R|p|_\infty)^{-2},&0<|p|_\infty\le R^{-1},\\
 (R|p|_\infty)^{-1},& |p|_\infty> R^{-1}.
 \end{cases}
$$
第一行用滑动上界 $X_s/s^2\le C X_R/R^2$，$s\ge R$，第二行用 (1)。给定 $1\le h\le R$，按 $|p|_\infty\le h/R$ 和其补集分成两个非负乘子，再限制到窗内得 $K=L_h+H_h$。由积分及算子范数界，
$$
 L_h,H_h\succeq0,\qquad |L_h(i,j)|\le C h^2/n,\qquad
 \|H_h\|_{\rm op}\le C/h .                                            \tag{4}
$$
于是 $\lambda_j(K)\le C h^2/j+C/h$，取 $h=j^{1/3}$ 即得 (3)。

取 $D_{>m}=\sum_{l>m}a_l P_l$。由较小投影的秩及 (3)，
$$
 \operatorname{tr}(K P_l K P_k)=\|P_l K P_k\|_{\rm F}^2
 \le\sum_{j\le 2^{3\min(l,k)}} \lambda_j(K)^2
 \le C 2^{\min(l,k)}.
$$
故
$$
 \begin{aligned}
 \operatorname{tr}(K D_{>m} K D_{>m})
 &\le C\sum_{l,k>m} 2^{-|l-k|/2}(1+l)^{-\rho}(1+k)^{-\rho}\\
 &\le C'\sum_{l>m}(1+l)^{-2\rho}\longrightarrow0 .                   \tag{5}
 \end{aligned}
$$
第二步用两因子乘积不超过平方和的一半。此处保留尺度之差的几何衰减，若对每层分开取平方根再相加，会要求 $\rho>1$。式 (5) 不要求 $\operatorname{tr}K^2$ 一致有界。

因为 $D_{>m}$ 逐项非负，[任意核的双副本指数矩](overlapradius.md#独立系统之间的任意核)直接给出，对每个固定 $t<\infty$，
$$
 \lim_{m\to\infty}\sup_R \log\mathbb E e^{t W_{>m}}=0,\qquad
 W_{>m}=\lambda^{-1}\sum_{xy}(D_{>m})_{xy}Y_x\cdot Y'_y .              \tag{6}
$$
这里 $\lambda\asymp1$，由 $D^{1/2}e=(\sum a_l)^{1/2}e$ 与 (3) 得到。这个估计在每个固定窗通过有限图极限传递。它是对指数矩的控制，单靠 (5) 的二阶矩收敛不能应付稀有的大重叠。

## 主方向和谱隙

写 $B=D^{1/2}$，$V=BY/\sqrt\lambda$，则 $V$ 的单分量协方差为 $S$ 且 $W=\sum_i V_i\cdot V'_i$。令 $b_l=(\sum_{k=l}^J a_k)^{1/2}$，$b_{J+1}=0$。嵌套投影的谱分解给
$$
 B=\sum_{l=0}^J(b_l-b_{l+1})P_l .
$$
所以 $B$ 逐项非负，行和一致有界，且 $B\ge c ee^{\mathsf T}$ 逐项成立。由 (3)，$S\ge c_0 ee^{\mathsf T}$ 也逐项成立。由 (4) 还得
$$
 S=S_l(h)+S_h(h),\qquad S_l(h)=B L_h B/\lambda,\qquad
 |S_l(h)_{ij}|\le C h^2/n,\qquad \|S_h(h)\|_{\rm op}\le C/h.           \tag{7}
$$
若单位向量 $u\ge0$ 满足 $u^{\mathsf T}S u\ge1/2$，取充分大的固定 $h$ 即得 $e^{\mathsf T}u\ge c_1$。下文可去掉使 $R<h$ 的有限前缀。取 $S$ 的单位正首向量 $v$，从而 $v\ge c e$。再取逐项非负矩阵 $S-c_0 ee^{\mathsf T}$ 的非负单位首向量 $u$。若其首值大于等于 $1/2$，则该值至多为 $1-c_0 c_1^2$。由秩一交错，
$$
 \lambda_2(S)\le1-\gamma\qquad(\gamma>0).                             \tag{8}
$$

令 $M=\sum_i v_i V_i=\sum_i f_i Y_i$，$f=Bv/\sqrt\lambda$，记 $d_*=1-\mathbb E(M^1)^4/3$。有
$$
 d_*\ge c d_R,\qquad d_R\to0\ \Longrightarrow\ d_*\to0 .            \tag{9}
$$
第一式用 $f\ge c e$、(3) 与[四阶亏损的逐坐标比较](../dimer-hit/rigidity.md#有限图上的双重支配)。第二式无需首向量逐点上界。将 $v=Sv$ 代入 $f$，按 (7) 分解，低频部分逐点绝对值至多 $C h^2 e_i$，高频部分二范数至多 $C/h$。故 $f^{(h)}=\min(f,C h^2 e)$ 满足 $\|f-f^{(h)}\|_2\le C/h$。由[线性源次高斯界](../continuity/endpoint.md#方差单位和场)及 (3)，任意实 $u$ 有 $\|\sum_i u_iY_i^1\|_4\le C\|u\|_2$。记
$$
 d_Y(u)=(u^{\mathsf T} K u)^2-\tfrac13\mathbb E\big(\sum_i u_iY_i^1\big)^4 .
$$
该函数在有界二范数球上统一 Lipschitz。逐坐标比较给 $d_*\le C/h+C h^8 d_R$。先送 $R\to\infty$，再送 $h\to\infty$，即得 (9)。

## 严格线性源与低秩积分

若 $d_*\ge d_0>0$，则有 $\eta>0,C<\infty$ 使任意向量源 $z_i\in\mathbb R^N$ 满足
$$
 \mathbb E e^{\sum_i z_i\cdot V_i}
 \le C\exp\left(\tfrac12(1-\eta)\sum_i |z_i|^2\right).               \tag{10}
$$
没有亏损假设时可取 $C=1,\eta=0$。为证严格情形，先将 $z$ 作用到 $Y$，按球面正配对展开把每一对外腿的内积换成模长之积，再用 $B\ge0$ 把源逐项放大。因此左侧至多是 $\mathbb E e^{\sum_i |z_i| V_i^1}$。设 $a\ge0$ 为单位向量，$U=\sum_i a_i V_i^1$，$\sigma^2=a^{\mathsf T} S a$。在 $a$ 离 $v$ 至少一个固定小距离时，(8) 使 $\sigma^2\le1-c$，用非负单向源的次高斯界即可。距离充分小时，$\sigma^2\ge1/2$，且 $1-\mathbb E U^4/(3\sigma^4)\ge d_0/2$，由上述 Lipschitz 界。因 $Ba\ge0$，[任意分量实场亏损](../dimer-hit/rank.md#实场尺度)式 (2) 用于 $U/\sigma$，给出 $|s|\ge2$ 时 $\log\mathbb E e^{s U}\le(1-c')s^2/2$。小参数用固定前因子吸收。这就得到 (10)。

令 $W_{\le m}=W-W_{>m}$。在 $V$ 上其耦合矩阵是 $T=B^{-1}(D-D_{>m})B^{-1}$，有 $0\preceq T\preceq I$、$\operatorname{rank}T\le2^{3m}$。每个空间矩阵在向量读数上默认张量乘 $I_N$。先条件于 $V$ 使用 (10)，再用标准高斯向量线性化 $|TV|^2$ 并再用 (10)，得到
$$
 \mathbb E e^{t W_{\le m}}
 \le C^2 \det(I-t^2(1-\eta)^2T^2)^{-N/2}
 \le C^2 (1-t^2(1-\eta)^2)^{-N 2^{3m}/2}
$$
只要 $|t|(1-\eta)<1$。对 $|q|(1-\eta)<1$，固定 $p>1$ 使 $p|q|(1-\eta)<1$，取足够大的固定 $m$ 对 $t=pq/(p-1)$ 使用 (6)。Hölder 给出 $Z_R(q)$ 的统一上界。结合 (9)，这证明 (2) 中第一条推出第三条及无条件的极点以内估计。

反向，按指数幂级数，每阶 $\mathbb E W^k$ 为 $V$ 的 $k$ 阶矩张量的平方范数。把每个空间因子正交投影到 $v$ 只会降低各阶系数，故
$$
 Z_R(1)\ge \mathbb E e^{M\cdot M'} .
$$
若有子列 $d_R\to0$，由 (9) 也有 $d_*\to0$。在单位立方体内部取一个非零非负光滑紧支测试 $\varphi\le1$。其方差单位下的亏损由逐坐标比较及[方差下界](../continuity/endpoint.md#方差单位和场)趋零。故任一进一步收敛的场极限都由[四点刚性](../dimer-hit/rigidity.md)成为高斯。还需处理依赖 $R$ 的主方向。

为使 $M$ 也有高斯极限，在 (7) 中将 $f=B S v/\sqrt\lambda$ 的低频部分写成 $B^2 L_h Bv/\lambda^{3/2}$。固定 $h$，由频率支撑及 (4) 的积分证明，函数 $\sqrt n (L_h Bv)_i$ 视为 $i/R$ 上的读数，一致有界且有统一 Lipschitz 常数 $C h^3$。矩阵 $B^2=D$ 是块平均的可和叠加。先截到固定有限层，余项在上确界范数中一致趋零。每个固定层的块平均都能在物理单位立方体的 $L^2$ 中用有限组光滑紧支测试任意逼近，这由块个数固定、系数有界及 Riemann 和收敛得到。再由 $\|K\|_{\rm op}\le C$ 与 (7) 的高频误差，$M$ 可在均方中一致逼近为这些测试的有界系数线性组合。沿任一收敛子列进一步令各有限近似系数收敛，先取场极限，再令逼近误差趋零。因此 $M$ 趋于 $N$ 维标准高斯。独立副本联合收敛，截断指数后放开截断即得 $\mathbb E e^{M\cdot M'}\to\infty$。第三条推出第二条由偶次系数非负，定理得证。

这里没有证明 (2) 中任何一条在临界点必成立。即使 (2) 的均匀有界性成立，也还需处理从多尺度平均核回到纯局部竖边的差异。对于原始非高斯目标，证明 (2) 的任一条已经足够，因为光滑包络的亏损控制整窗亏损，且纪录子列的重构非零。
