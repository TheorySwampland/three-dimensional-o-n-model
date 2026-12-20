# 任意外自旋下的多分量极限

取三维零场最近邻单位球面铁磁。这里同时让分量数及观察点到边界的距离趋于无穷，两者间没有增长关系。以下为研究推导，待独立复核。

## 结论

设 $L$ 为正格点 Laplace 算子，$G_0=\int \lambda(k)^{-1}\,dk$，其中 $\lambda(k)=6-2\sum_{\ell=1}^3\cos k_\ell$，对偶环面用概率 Haar 测度。固定 $0<b\le G_0$，定义
$$
 K_b(x,y)=\int\frac{e^{\mathrm i k\cdot(x-y)}}{b\lambda(k)+a_b}\,dk,\qquad
 a_b\ge0,\qquad K_b(0,0)=1 .
 \tag{1}
$$
$a_b$ 由单调性唯一确定，恰在 $b=G_0$ 时等于零。另取 $K_0=I$。

给定有限窗 $A\subset\mathbb Z^3$。取 $N\ge |A|$ 后，将 Gram 矩阵为 $K_b|_A$ 的 $|A|$ 个单位向量在 $\mathbb R^N$ 中共同作一次 Haar 正交变换，所得律记作 $\omega_{N,b,A}$。窗上距离取最大弦长 $d_A$。写 $\mathcal P(N,\beta,R)$ 为在 $Q_R=[-R,R]^3$ 内满足原模型单点条件核的全部概率律。可包括任意确定或随机外自旋、任意更大域内的任意边界、全格任意 Gibbs 态。对更大的普通自由盒，只需 $Q_R$ 及一层外邻都在盒中。

**定理。** 若 $N\to\infty$，$\beta/N\to b\in[0,G_0]$，$R\to\infty$，则对所有固定 $1\le p<\infty$，
$$
 \boxed{\qquad
  \sup_{\mu\in\mathcal P(N,\beta,R)}
       W_p\big(\mu_A,\omega_{N,b,A}\big)\ \longrightarrow\ 0 .
 \qquad}                                                         \tag{2}
$$
特别可取 $\beta=\beta_{\rm ord}(N)$ 或 $\beta_*(N)$，此时 $b=G_0$。事实上[周期端点的不可和性](../continuity/endpoint.md)与[固定单点的窗口 (1)](../phase-diagram/window.md)给 $\beta_*\ge N G(2/\beta_*)$，其中 $G(t)=\int(\lambda+t)^{-1}$。又 $N/6\le\beta_*\le\beta_{\rm ord}\le NG_0$，故两者除以 $N$ 都趋向 $G_0$。不需要两端点相等。

更精确地，对每个 $\epsilon>0$ 存在 $c>0,C<\infty$、固定半径 $R_0$ 及 $b$ 的某邻域，当 $R\ge R_0$、$\beta/N$ 在该邻域且 $N$ 充分大时，上述每份 $\mu_A$ 都能与 $\omega_{N,b,A}$ 耦合成
$$
             \Pr(d_A>\epsilon)\le C e^{-cN}.
 \tag{3}
$$
因而也控制随 $N$ 变化的等度连续观测。对单位自旋的联合点积，偏离 (1) 任一固定正量的概率一致指数小。这里尚未控制固定 $N$、$R\to\infty$ 的边界直径，也不将 (2) 换成全自旋窗总变差。仅比较 Gram 矩阵时参考律本身就是点质量。

## 一　一个固定对角的比较

有限集 $D$ 上，给定各点 $t_i>0$ 及非负对称边耦合 $J_{ij}$，$J_{ii}=0$。有唯一正定阵 $K$ 使得
$$
          K_{ii}=t_i,\qquad (K^{-1})_{ij}=-J_{ij}\quad (i\ne j).
$$
这是在固定对角下极大化 $\tfrac12\log\det K+\sum_{i<j} J_{ij}K_{ij}$，边界上目标趋向负无穷，严格凹性给唯一性。$K$ 各项非负。**每个 $K_{ij}$ 随任意一个 $t_k$ 或任一边权增加均不减。**

为说明最后一句，令 $V=K^{\circ2}$ 为逐项平方，$x_{ij}$ 为向量 $(K_{ik}K_{kj})_k$。由[逐项平方引理](../dimer-hit/cubic/saddle.md#逐项平方保逆-m-矩阵)，$V^{-1}$ 仍是正定 $M$ 矩阵。$x_{ij}$ 是 $V$ 两列的逐点几何平均，故 $m_{ij}=V^{-1}x_{ij}\ge0$，用每行的非对角部分作 Cauchy 即得。对精度对角求微分，协方差对角的导数矩阵是 $-V$，因而可逆。于是
$$
     \partial_{t_k} K_{ij}=m_{ij}(k),\quad
     \partial_{J_{kl}} K_{ij}=K_{ik}K_{jl}+K_{il}K_{jk}
                              -2m_{ij}^{\mathsf T}x_{kl}\quad(k<l).
$$
末项用 $m_{ij}$ 作非负权作 Cauchy，上界
$m_{ij}^{\mathsf T}x_{kl}\le\sqrt{K_{ik}K_{jk}K_{il}K_{jl}}$，见[对角约束与几何平均](../dimer-hit/cubic/cross.md#对角约束与几何平均)。这就证明单调性。

固定 $b>0$，令 $K_D^t$ 对应 $D$ 内最近邻耦合 $b$ 及常对角 $t$。扩大 $D$ 时，可先加入孤立点再增边。故 $K_D^t$ 沿耗尽递增，有与耗尽无关的平移不变极限 $K^t$，各项在 $[0,t]$ 内。由逆阵乘积的对角式，内部点的精度对角为
$$
                \frac{1+b\sum_{j\sim i} (K_D^t)_{ij}}{t}.
$$
它收敛到常数 $\tau^t$，满足 $\tau^t\ge6b$，因为极限精度对任意有限支撑向量半正定，可取大盒指示测试。全格有
$$
      (b L+\tau^t-6b)K^t=I .
$$
若 $\tau^t>6b$，则唯一有界解为有质量格林核，可用最近邻级数直接求和。若 $\tau^t=6b$，由非负解反复迭代得到 $K^t\ge (b L)^{-1}$ 逐项成立，右端按格林核理解。因此
$$
          0<t<G_0/b\ \Longrightarrow\ \tau^t>6b,\qquad
          0<b\le G_0\ \Longrightarrow\ K^1=K_b .
 \tag{4}
$$
后一条在等号情形用两核的差非负、调和、对角为零，逐点扩展零值即可。

## 二　无平移假设的无限矩阵唯一性

以下是关键步骤。设 $0\le b\le G_0$，$g$ 是 $\mathbb Z^3$ 上任意实对称半正定核，$g_{ii}=1$。允许有负项。令 $A_{\rm nn}$ 为最近邻邻接矩阵，
$$
  M=\operatorname{diag}(\tau_i)-bA_{\rm nn},\qquad
  \tau_i=1+b\sum_{j\sim i}g_{ij}.
$$
则
$$
     \boxed{\qquad M g=I\quad\Longrightarrow\quad
                        g=K_b,\qquad \tau_i=6b+a_b\quad(b>0).\qquad} \tag{5}
$$
此外，若 $0\preceq H\preceq g$ 且 $MH=0$，则 $H=0$。

供证明使用的乘积只有逐项有限和。$b=0$ 直接。以下设 $b>0$。$MgM=M$ 表明 $M$ 半正定，且在任一非零有限支撑向量上严格正，因二次型为零将给 $Mu=0$，再用 $gM=I$。于是每个有限主子阵 $M_D$ 可逆。其逆各项非负，按逐步限制在 $D$ 内的最近邻走步展开，随 $D$ 扩大逐项不减。这里可在左右都除以精度对角的平方根后作几何级数，非负邻接部分的谱半径严格小于一。

若 $0\preceq H\preceq g,\ MH=0$，则
$$
                 (g-H)|_D\succeq M_D^{-1}.
$$
事实上，以 $g-H$ 为 Gram 核，令相应向量为 $u_i$，$v_i=\sum_j M_{ij}u_j$。则 $\langle u_i,v_j\rangle=\delta_{ij}$，$\langle v_i,v_j\rangle=M_{ij}$。投影至 $v_i,\ i\in D$ 的张成空间即得。先取 $H=0$，可知
$$
  K=\lim_{D\uparrow\mathbb Z^3} M_D^{-1},\qquad
  MK=I,\qquad 0\preceq K\preceq g,\qquad
  (1+6b)^{-1}\le t_i:=K_{ii}\le1 .
$$
对角下界用单点逆。令 $U=g-K$，这是半正定核且 $MU=0$。

设 $t=\inf_i t_i<1$。对任意有限 $D$，$K|_D$ 的精度非对角元至多 $-b(A_{\rm nn})_{ij}$。确实，先从更大有限域作 Schur 补，消去域外点只会减去逐项非负阵，再取极限，因 $K|_D\succeq M_D^{-1}$ 可逆。由第一节的两个单调性，
$$
                       K|_D\ge K_D^t\quad\text{逐项},\qquad K\ge K^t .
$$
取 $i$ 沿一列使 $t_i\downarrow t$，从 $MK=I$ 的对角项得
$$
       \tau_i t_i=1+b\sum_{j\sim i}K_{ij}\ge t\tau^t .
$$
但 $U$ 的 Gram 向量 $w_i$ 满足 $\|w_i\|^2=1-t_i$，故
$$
        \tau_i\sqrt{1-t_i}=\left\|b\sum_{j\sim i}w_j\right\|
                                 \le 6b\sqrt{1-t}.
$$
取极限给 $\tau^t\le6b$，与 (4) 矛盾。故 $t_i=1$ 处处成立，$U$ 的对角全零，$g=K$。上述比较再给 $\tau_i\ge\tau^1$。从有限域逆阵的逐项单调性或走步展开，$K\le K^1$，另一向已证。对一般 $H$，取遍有限域得 $g-H\succeq K=g$，即 $H=0$。

## 三　单点更新给出的近似方程

在某个固定的 $Q_r$ 外给定任意自旋，记紧邻外层的自旋所张成的空间为 $E$，$P$ 为其正交投影。于是 $\dim E\le|\partial_{\rm out}Q_r|$。在 $Q_r$ 内读
$$
     g_{ij}=s_i\cdot s_j,\qquad H_{ij}=P s_i\cdot P s_j,\qquad
     \tau_i=1+\frac{\beta}{N}\sum_{k\sim i}g_{ik}.
$$
只对全部邻点仍在 $Q_r$ 的 $i$ 写下式，$j$ 遍历 $Q_r$。用 $b_N=\beta/N$ 构造 $M$ 的这些行。对固定 $r$、任意固定 $\delta>0$ 和有界 $b_N\ge0$，一致于边界有
$$
  \Pr\left\{\max_{i,j}\left(
                |(Mg)_{ij}-\delta_{ij}|+|(MH)_{ij}|
                      \right)>\delta\right\}
              \le C_{r,\delta}e^{-c_{r,\delta}N}.
 \tag{6}
$$

确实，给定其它全部自旋，写 $b_N\sum_{k\sim i}s_k=u e$，$e$ 是单位向量，$0\le u\le6 b_N$，$u=0$ 时任选一轴。$X=e\cdot s_i$ 的条件密度正比于
$$
        e^{Nu X}(1-X^2)^{(N-3)/2},\qquad -1<X<1 .
$$
令 $m\in[0,1)$ 解 $u(1-m^2)=m$。在 $u$ 的固定紧区间上，$|X-m|$ 超过任一固定正量的概率一致指数小。可直接用除以 $N$ 的对数密度，$N\ge6$ 时二阶导数至多 $-1/2$，最大点与 $m$ 一致相差 $O(1/N)$ 且离端点有固定距离，在最大点的 $N^{-1/2}$ 邻域积分给分母下界。给定 $X$ 的垂直方向独立均匀，投到任意固定维数的给定空间后，长度超过固定正数的概率也指数小，由零场同一坐标估计并对有限正交基取并集即可。

把这个估计用于 $E$ 和所有 $s_j,\ j\ne i$。因 $\tau_i=1+u X$，$(1+um)m=u$，故
$$
       v=\tau_i s_i-b_N\sum_{k\sim i}s_k
$$
在 $E$ 上的投影及与各 $s_j,\ j\ne i$ 的内积都满足上述小量估计，而 $v\cdot s_i=1$ 恰好成立。这也控制 $v\cdot P s_i$。对 $i$ 求并就得 (6)。此处用的是样本 Gram 矩阵，没有假定不同格点的点积集中在某个预先给定的值。

## 四　固定内窗与耦合

给定固定 $A$ 和精度 $\eta>0$，可以先选一个充分大的**固定** $r$，再取小的容差 $\delta>0$，使得 $|b_N-b|\le\delta$ 时，只要 (6) 中的最大值不超过 $\delta$，便有
$$
   \max_{i,j\in A}|g_{ij}-K_b(i,j)|+\max_{i\in A}H_{ii}\le\eta .
 \tag{7}
$$
否则可取 $r\to\infty,\ \delta\to0$ 的反例。$0\preceq H\preceq g$、$g_{ii}=1$，由对角抽取有全格逐项极限。近似式涉及有限和，极限满足 (5) 及 $MH=0$，与 (7) 失败矛盾。

仍先给定 $Q_r$ 的外部。在 $E^\perp$ 方向，盒律保持共同旋转不变。给定窗上投影 $P s_i$ 和 Gram 矩阵 $g|_A$，其余向量的 Gram 阵为 $D=(g-H)|_A$，有该 Gram 阵的构形组成一条紧正交轨道，条件律是唯一不变概率。故可用一个独立的 Haar 正交标架 $B$ 从 $\mathbb R^{|A|}$ 嵌入 $E^\perp$，把它们生成为 $B D^{1/2}$ 的各列。$N$ 已足够大。由 (7) 及矩阵平方根连续性，在 (6) 的好事件对应的窗约束下，真实窗可与 $B(K_b|_A)^{1/2}$ 任意接近，误差由 $\eta$ 控制。

最后从整个 $\mathbb R^N$ 内的 Haar 标架 $W$ 出发，取
$$
          B=(I-P)W\big(W^\mathsf T(I-P)W\big)^{-1/2}.
$$
逆根几乎处处有定义，左侧对称性给所需的标架律。每列的 $E$ 投影由固定秩球面估计控制，故 $\|B-W\|$ 超过任一固定正数的概率一致指数小。$W(K_b|_A)^{1/2}$ 即目标律。取 $\eta$ 充分小得到 (3)。

对更大域，只须固定该 $Q_r$ 的外部再混合。有限盒单点条件核确定整盒条件律，因为逐点扫描的核在固定有限图上有严格正的统一密度下界。上述耦合只用有限矩阵及独立随机标架，也可直接随外部可测选择。由距离有界即得 (2)。
