# 单泡二点势的最优根号对数

本页加强[拼接引理的二点势插值](bloclift.md#二点势的插值)，估计不要求拼接结构或四点假设。

## 定理

对任意有限自由零场铁磁 XY 图，记 $G_{ij}=\langle s_i\cdot s_j\rangle$。取 $a,h\ge0$，$H=\operatorname{diag}h$，
$$
 b=\left(\sum_{i,j} h_i h_jG_{ij}^2\right)^{1/2},
 \qquad l=Ga,\qquad Q=\left(\sum h_i l_i^2\right)^{1/2}.
$$
对任意顶点 $p$，令 $t_i=G_{ip}$、$y=l_p$，则
$$
 \boxed{\quad
 (GHl)_p=\sum_i h_i t_i l_i
 \le C b\,y \sqrt{1+\log_+\!\left(\frac{Q}{\sqrt b\,y}\right)} .
 \quad} \tag{1}
$$
这里 $\log_+x=\max(0,\log x)$，右侧在 $y=0$ 或 $b=0$ 取零，$Q=0$ 时结论平凡。尤其对每个 $k>1$，
$$
 (GHl)_p\le C_k b^{1-1/(2k)} y^{1-1/k}Q^{1/k}.
 \tag{2}
$$
后式在 $Q\le\sqrt b\,y$ 时直接用 Cauchy–Schwarz 和 $\sum h_i t_i^2\le b$，后者由 $G_{ij}\ge t_i t_j$ 平方求和即得。所有常数均与顶点数、度数、边权无关。

**局部二矩。** 先令 $b=1$，一般情况替换 $h$ 为 $h/b$。取任意点集 $I$，写
$$
 q_I=\sum_{i\in I}h_i t_i l_i,\qquad b_I^2=\sum_{i,j\in I}h_i h_j G_{ij}^2.
$$
有
$$
 q_I^2\le C y\sum_{i,j\in I} h_i h_j t_i G_{ij}l_j .
 \tag{3}
$$
事实上对 [XY 双副本开迹](../ising-i/trace.md) 从 $p$ 到 $x$ 的测度按 $a_x$ 混合，总质量 $y$。被访问点在 $I$ 中的 $h$ 加权和的一阶矩为 $q_I$，双访给二阶矩上界为右边双和的四倍。Cauchy–Schwarz 即给 (3)，$C=4$。

也可只用[二点势的极大值估计](../embedding/transfer.md#二点势的极大值估计)。取 $T=G\operatorname{diag}(h1_I)$。对任一非负势 $v=Gc$、$c\ge0$，在 $Tv\le\lambda v$ 的点保留源 $h1_I v$，其他位置置零。保留部分形成的势在其源支撑上至多为 $\lambda v$，故在全图至多为 $A\lambda v$，其中 $A$ 是极大值估计的常数。其余源逐项至多为 $\lambda^{-1}h1_I Tv$。于是
$$
 Tv\le A\lambda v+\lambda^{-1}T^2v,\qquad \lambda>0 .
$$
取 $v=l$ 后在 $p$ 处优化 $\lambda$ 即得 (3)，$C=4A$。因此同样的推导适用于满足该极大值估计和单点乘性下界的非负对称核。

**比值分组。** 若 $y=0$，则由 (3) 结论成立。若 $Q\le y$，用上面的 Cauchy–Schwarz 即可。其余情形只需计 $t_i l_i>0$ 的点。两端 $t_i/l_i\ge 1/y$ 与 $t_i/l_i\le y/Q^2$ 的贡献分别至多为 $y\sum h_i t_i^2$ 与 $y Q^{-2}\sum h_i l_i^2$，合计至多为 $2y$。中间按 $t_i/l_i$ 分为 $O(1+\log(Q/y))$ 个二进组。每组 $I$ 有 $t_i l_j\le\sqrt{2t_i l_i t_j l_j}$，因此由 (3) 与 Cauchy–Schwarz，
$$
 q_I^2\le C\sqrt2\,y b_I q_I .
$$
由 $\sum_I b_I^2\le1$，再一次 Cauchy–Schwarz 即给 (1)。

这项对数损失在任意有限图上无法统一去掉。取零场自由 XY 链 $0,\ldots,n$，单边点积相关固定为 $s\in(0,1)$，$p=0$，$a={\bf e}_n$，$h_i=1$。由条件均值逐边传递，$G_{ij}=s^{|i-j|}$。此时 $y=s^n$，$Q\asymp_s 1$，$b\asymp_s\sqrt{n+1}$，而左侧为 $(n+1)y$，恰与 (1) 右侧同阶。

## 不同端点与真实双层扰动

两个外部源都可涂抹。设 $a,c\ge0$，$Q_a=\|\sqrt H Ga\|_2$，$Q_c=\|\sqrt H Gc\|_2$，$y=c^{\mathsf T}Ga$，则
$$
 c^{\mathsf T}G H Ga\le C b y
 \sqrt{1+\log_+\!\left(\frac{Q_aQ_c}{b y}\right)} . \tag{4}
$$
事实上对开迹的两个端点分别按 $a,c$ 混合，(3) 对 $t=Gc,l=Ga$ 仍成立。比值 $t_i/l_i$ 超过 $Q_c^2/(b y)$ 或低于 $b y/Q_a^2$ 的部分各贡献至多 $b y$，剩余至多 $O(1+\log_+(Q_aQ_c/(b y)))$ 组，证明同上。

在两份独立图之间加边强 $u h_i$ 的同址竖边，$u\ge0$。令 $P_u$ 为同层与跨层两个点积二点矩阵之和，$P_0=G$。写
$$
 \lambda=\tfrac12\|\sqrt H G\sqrt H\|_{\rm op},\quad
 d=1-\lambda u,\quad L=\log(1/d),\quad
 R=\log_+\!\left(\frac{Q_aQ_c}{by}\right).
$$
在 $0<\lambda u<1$ 且 $y>0$ 时有
$$
 \boxed{\quad
 0\le\log\frac{c^{\mathsf T}P_u a}{y}
 \le C\frac b\lambda L\sqrt{1+R+2L} .
 \quad} \tag{5}
$$
$Q_a Q_c=0$ 时比值等于一。若 $u\lambda\le1/2$，则 (5) 的上界可简化为 $C u b\sqrt{1+R}$。特别当 $u b$ 有界且 $u\lambda$ 一致离开一时，在 $Q_aQ_c\ge by$ 时极小非对角响应的放大倍数至多是 $Q_aQ_c/(by)$ 的任意小正幂乘相应常数。

证明先在真实双层图对源 $(a,a)/\sqrt2,(c,c)/\sqrt2$ 及权 $(h,h)$ 使用 (3)，点集取 $I$ 的双层复制。所有双线性式恰约化为将 $G$ 换成 $P_u$ 的单层写法。于是由同样的比值分组，(4) 对 $P_u$ 成立，使用 $b_u=\|\sqrt H P_u\sqrt H\|_{\rm HS}$ 和对应的 $Q_a(u),Q_c(u),y(u)$。

由 Ginibre 单调性与[分量四点比较](../os/cluster.md)有逐项界
$$
 0\le P'_u\le P_u H P_u/2.
$$
具体地，在全图对一条边 $ij$ 求点积核 $G^*_{xy}$ 对边强的导数，上界为 $(G^*_{xi}G^*_{jy}+G^*_{xj}G^*_{iy})/2$。其两项作用在层对称子空间上即给上式。[矩阵微分比较](../dimer-hit/edge.md#先加有界的余项)给
$$
 P_u\le G+\tfrac u2G\sqrt H(I-\tfrac u2\sqrt H G\sqrt H)^{-1}\sqrt H G
$$
逐项成立。以右端的谱分解估计，得到
$$
 b\le b_u\le b/d,\qquad Q_a(u)\le Q_a/d,\qquad Q_c(u)\le Q_c/d.
$$
故由 (4) 有 $(\log y(u))'\le C b d^{-1}\sqrt{1+R+2L}$。积分即得 (5)。若 $y=0$ 则由原图连通分量分解，所有 $y(u)=0$。固定有限支撑源和权时，双层扰动的密度有界连续且分母严格正，故有限图证明亦可传至自由态极限。

## 固定强度放大的最优性

仍用第一节的链，固定 $\theta>0$，取 $u=\theta/b$。此时 $\lambda$ 一致有界，$R\asymp_s n$。事实上有
$$
 \log\frac{(P_u)_{0n}}{s^n}\asymp_{s,\theta}\sqrt n\qquad(n\to\infty). \tag{6}
$$
只需证明下界。记 $D_i=s_i\cdot s'_i$，$Z_u=\mathbb E\exp(u\sum_i D_i)$，期望取两条独立原链。逐竖边作字符展开，所有项与外电荷一起积分后均非负。将起点放第一层，任选一个子集 $A\subset\{0,\ldots,n\}$，从左向右依次经过 $A$ 中各点时换层。终点层由 $|A|$ 的奇偶性确定。所选每条竖边只取一次与路径相应的有向字符，贡献 $u/2$，其余竖边取常数项一。纵向每个步长恰有一层承载单位电荷。因两自由链各自的角增量独立，对该项积分恰得 $(u/2)^{|A|}s^n$。故
$$
 Z_u(P_u)_{0n}\ge (1+u/2)^{n+1}s^n.
$$
另一方面以两链的自然滤过作条件，有 $\mathbb E[D_i\mid\mathcal F_{i-1}]=s^2D_{i-1}$，$\mathbb E D_0=0$。令 $D_{-1}=0$。将 $\sum D_i$ 写为鞅差 $D_i-s^2D_{i-1}$ 乘确定系数 $\sum_{j=0}^{n-i}s^{2j}$ 的和，逐次用条件 Hoeffding 界得到 $\log Z_u\le C_s(n+1)u^2$。两式相减给出 (6)。因此即使竖耦合离高斯极点很远，(5) 的根号对数仍可能用尽。
