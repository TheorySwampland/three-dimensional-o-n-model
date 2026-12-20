# 固定旋转平面的整数流四阶累积量

取有限图，每条边任取一个方向。写单位球面自旋为
$$
     s_i=(z_i,u_i),\qquad z_i=\sqrt{r_i}\,e^{\mathrm i\theta_i}
             \in\mathbb C,\quad u_i\in\mathbb R^{N-2}.
$$
固定两维平面，在有向边 $e=ij$ 上给角差加 $b_e$，作用为
$$
       J_e\sqrt{r_i r_j}\cos(\theta_i-\theta_j+b_e)
                                     +L_e u_i\cdot u_j,
                       \qquad J_e,L_e\ge0 .
$$
各点独立均匀先验，无外场。允许再乘任意非负有界单点振幅权，假定总质量非零。$N=2$ 时取 $r_i=1$。记配分为 $Z(b)$。在 $b=0$ 逐边展开角权的 Fourier 级数，得到守恒整数流 $j$ 的概率，满足
$$
                F(b)=\frac{Z(b)}{Z(0)}=\mathbb E e^{\mathrm i b\cdot j}.
$$
确实，条件于 $r$ 后每条边的频率 $k$ 权重为修正 Bessel 函数 $I_{|k|}(J_e\sqrt{r_i r_j})$，角度积分限制每点入出之和相同。在振幅上用零扭转时的边缘分布混合。所有指数矩有限，流关于整体反号对称。

## 结论

对 $2\le N\le4$ 取任意有限图。对 $N>4$，只假设余下 $N-2$ 分量在 $L$ 所用图上任意非负耦合下有两键正关联。允许保持余图支撑不变时为零的边权。

1. $M=\mathbb E jj^{\mathsf T}$ 随每个 $J_e$ 在半正定序下不减，随每个 $L_e$ 不增。
2. 对任意实对称的边矩阵 $B$，有
$$
          \boxed{\quad
          \operatorname{Var}(j^{\mathsf T}B j)
                                  \ \ge\ 2\operatorname{tr}(B M B M).
          \quad}                                                       \tag{1}
$$
即四阶累积张量作为对称二次型空间上的矩阵半正定。特别对任意两个实边向量 $v,w$，
$$
  \operatorname{Cov}((v\cdot j)^2,(w\cdot j)^2)
                                       \ge 2(v^{\mathsf T}M w)^2 .     \tag{2}
$$
这里 $v,w$ 允许任意变号，不限于单边或一个割。(2) 可由 (1) 取
$B=(vw^{\mathsf T}+wv^{\mathsf T})/2$ 得到，因为四阶累积张量全对称。
3. 余弦函数 $\cos(v\cdot j)$ 的均值随每个 $J_e$ 不增、随每个 $L_e$ 不减。双曲余弦的方向相反。任意两只余弦非负相关，任意两只双曲余弦也非负相关，余弦与双曲余弦非正相关。还总有
$$
            F(v)\ge e^{-v^{\mathsf T}M v/2},
       \qquad F(\mathrm i v)\ge e^{v^{\mathsf T}M v/2} .               \tag{3}
$$
(3) 无须余图的正关联，对任意 $N\ge2$ 都成立。

当 $J=L$ 给出各向同性原图时，第一条中两个导数方向相反，因而不直接给出随原耦合的单调性。本页把[热核判据](metric.md)中沿某个固定平面的扭转推广到任意多圈的共同扰动。两个不同旋转平面的比较另需处理。

## 条件于振幅的两份流

先取普通 XY 图，记边强为 $K_e\ge0$。用 $j,j'$ 表示独立同律的两份整数流。则存在一组边重数 $m$，使
$$
                 j+j',\quad j-j'
$$
给定 $m$ 后条件独立且同律，条件律也关于反号对称。这是双角变换在流上的读法。事实上用两个独立角场 $\phi,\psi$，以 $\phi+\psi,\phi-\psi$ 作原来的两份角场。此映射是满的环面群同态，故将 Haar 概率送到 Haar 概率。给两份分别扭转 $a+b,a-b$，得
$$
 Z(a+b)Z(a-b)=\sum_m\prod_e\frac{(2K_e)^{m_e}}{m_e!}\ H_m(a)H_m(b),
 \qquad H_m(a)=\int\prod_{e=ij}
               \cos^{m_e}(\phi_i-\phi_j+a_e)\,d\phi .
                                                                    \tag{4}
$$
每份 $H_m$ 的 Fourier 系数非负，故零角值为零时可略去该项。按零角项归一化取 $m$，每份条件特征函数便是 $H_m(a)/H_m(0)$。此类展开可逐项取固定阶导数，原级数的阶乘分母足以控制固定阶导数带来的多项式因子。

写 $P=j+j'$，$Q=j-j'$，令 $R=\mathbb E[PP^{\mathsf T}\mid m]/2$。有 $\mathbb E R=M$，且
$$
      \mathbb E[R_{ab}R_{cd}]
       =\tfrac14\mathbb E[P_aP_b Q_cQ_d]
       =\tfrac12\big(
         \mathbb E j_a j_b j_c j_d+M_{ab}M_{cd}
                                 -M_{ac}M_{bd}-M_{ad}M_{bc}\big).
$$
因而四阶累积张量恰等于 $2\operatorname{Cov}(R_{ab},R_{cd})$，这就证明了 XY 时的 (1)。给定 $m$ 后两份流的独立性还能用在任意实参数上。例如
$$
 \operatorname{Cov}(\cos(v\cdot j),\cos(w\cdot j))=
         2\,\mathbb E\big[
           \mathbb E[\sin(v\cdot P/2)\sin(w\cdot P/2)\mid m]^2\big].
$$
将一个或两个向量换成纯虚向量，便得所述双曲余弦符号。

在 (4) 取 $a=b=v$ 或 $a=v,b=0$，由 Cauchy 得 $F(2v)\ge F(v)^4$。$v$ 为纯虚向量时 $H_m(v)$ 仍为实数，同理成立。对 $v/2^l$ 反复使用并令 $l\to\infty$，再用 $F$ 在零点的二阶展开得到 (3)。

## 耦合导数

先仍考虑 XY。取两份角场的强度 $K,K'$，在
$Z_K(a+b)Z_{K'}(a-b)$ 上施行
$\partial_{K_e}-\partial_{K'_e}$，再令 $K'=K$。经双角变换，新增因子是
$$
           -2\sin(\phi_i-\phi_j+a_e)\sin(\psi_i-\psi_j+b_e).
$$
取 $a=b=v/2$，按 (4) 再展开，所得恰为
$$
 Z_K(0)^2\,\partial_{K_e}F(v)=
       -2\sum_m\prod_l\frac{(2K_l)^{m_l}}{m_l!}
       \left(\int\sin(\phi_i-\phi_j+v_e/2)
               \prod_{l=hk}\cos^{m_l}(\phi_h-\phi_k+v_l/2)\,d\phi
       \right)^2 .                                                    \tag{5}
$$
实 $v$ 时右边非正，纯虚 $v$ 时每个括号是纯虚数，由反角换元可知，故右边非负。再在 $v=0$ 取二阶项即得 $\partial_{K_e}M\succeq0$。更精确地，$Z_K(0)^2\partial_{K_e}M$ 作为各 $K_l$ 的整幂级数，每一系数矩阵都半正定。

## 恢复振幅

现在设 $N\ge3$。在 $b=0$ 的边缘律下，$r$ 的密度相对于各点 Beta 先验乘单点权的乘积，为正常数乘
$$
       Z_{\rm XY}\big((J_{ij}\sqrt{r_i r_j})_{ij}\big)\,
       Z_{N-2}\big((L_{ij}\sqrt{(1-r_i)(1-r_j)})_{ij}\big).
$$
按假设与[半径的格条件](../continuity/permanent.md#从键到半径再到矩)，这个密度满足 FKG 格条件。两个分量数是一或二时，可以用 Ising 的 Griffiths 不等式及 XY 的双角变换。给定 $r$ 的特征函数和流协方差记为 $F_r,M_r$。在 (3) 中按 $r$ 作平均再用 Jensen，得到所有 $N$ 的 (3)，这一步没有用到格条件。

由 (5)，$F_r(v)$ 随每个 $r_i$ 不增，$F_r(\mathrm i v)$ 不减。故余弦和双曲余弦的协方差符号由条件版本及振幅 FKG 保持。又 $r$ 的边缘未归一密度的 $J_e$ 对数导数为
$\sqrt{r_i r_j}\langle\cos(\theta_i-\theta_j)\rangle_r$，随所有振幅不减。$L_e$ 对数导数在余块上同样计算，随所有振幅不增。这里分别用了两块内的两键正关联和平均点积非负。因此对特征函数的耦合导数，除条件项外的协方差仍有正确符号。取二阶项即得第一条。

为在全部实对称 $B$ 上保留 (1)，需再处理一个交叉项。由条件均值为零，
$$
 \begin{aligned}
 &\operatorname{Var}(j^{\mathsf T}B j)
                                  -2\operatorname{tr}(B M B M)\\
 &\quad=\mathbb E\big[\operatorname{Var}(j^{\mathsf T}B j\mid r)
                         -2\operatorname{tr}(B M_r B M_r)\big]
            +\operatorname{Var}(\operatorname{tr}(B M_r))\\
 &\qquad\qquad+2\mathbb E\operatorname{tr}
                       \big(B(M_r-M)B(M_r-M)\big).
 \end{aligned}                                                        \tag{6}
$$
末项的被积函数对不定的 $B$ 不一定非负。按任意顺序逐一揭示 $r_i$，把 $M_r-M$ 写成 Doob 鞅差的和。不同步的交叉项期望为零。每一步给定过去后，记
$$
     A(s)=\mathbb E[M_r\mid\text{过去},\,r_i=s] .
$$
则 $A(s)$ 按半正定序不减。事实上 $M_r$ 对全部 $r$ 单调，而格条件保证给定过去后，未揭示坐标的条件律关于 $s$ 随机不减。这可直接用两个 $s$ 的条件密度比递增和条件 FKG 验证。若 $s,t$ 给定过去后独立同律，则此步对末项的贡献为
$$
       \mathbb E\operatorname{tr}\big(
                      B(A(s)-A(t))B(A(s)-A(t))\big)\ge0 .
$$
因为两个矩阵之差总为正半定或负半定，迹就是取相应绝对值的平方根后对 $B$ 作合同所得实对称矩阵的平方迹。由 (6) 及条件版本，得到 (1)。

## 与球面热核的关系

在边上将相位对均值零、方差 $s$ 的实高斯作平均，等于只在指定平面上施行时间 $s$、生成元为旋转微分平方的一半的半群。也可在全部边上按同一标量高斯的实倍数作相关相位扰动。取两个独立扰动 $v,w$，方差分别为 $s,t$ 时，平均配分与原配分之比为
$$
                H(s,t)=\mathbb E
                    e^{-(s(v\cdot j)^2+t(w\cdot j)^2)/2}.
$$
于是
$$
              \partial_s\partial_t\log H(0,0)
                  \ge \tfrac12 (v^{\mathsf T}M w)^2 .                \tag{7}
$$
这正是 (2) 的读法。

以上全部不等式允许预先将流的概率乘 $e^{-j^{\mathsf T}D j/2}$ 再归一化，其中 $D$ 是任意固定实半正定矩阵。事实上在 (4) 内，这个额外乘子对两份流正好化成
$e^{-P^{\mathsf T}D P/4}e^{-Q^{\mathsf T}D Q/4}$。对 $a,b$ 独立施行相同的高斯卷积，就能同时保持 (4) 的条件独立同律及 (5) 的平方结构。

还须在这个卷积后重新检查振幅的格条件。记卷积后的零扭转 XY 配分为 $Z_D(K)$。一阶导数非负，由每份 Fourier 系数关于 $K$ 的非负幂展开即得。对两个边指标 $e,f$，对两份独立的配分作两次差分导数再取相同强度，有
$$
 \begin{aligned}
  2Z_D^2\,\partial_{K_e}\partial_{K_f}\log Z_D
  &=\left.(\partial_{K_e}-\partial_{K'_e})
     (\partial_{K_f}-\partial_{K'_f})Z_D(K) Z_D(K')\right|_{K'=K}.
 \end{aligned}
$$
在 (4) 中每份配分用独立的协方差 $D$ 的相位位移。它们的半和、半差是独立的两份协方差 $D/2$ 的相位 $a,b$。两个差分合起来给因子
$4\sin(\phi_e+a_e)\sin(\phi_f+a_f)\sin(\psi_e+b_e)\sin(\psi_f+b_f)$，这里角场的边指标表示角差。按重数展开后，先对 $\phi,a$ 及 $\psi,b$ 分别积分，每项又是实平方。这也包括 $e=f$。故作用到 $K_{ij}=J_{ij}\sqrt{r_i r_j}$ 的格条件论证照用。由此 (7) 成立于所有 $s,t\ge0$，右边的 $M$ 改用扰动后的流协方差。

## 完整旋转和的缺项

回到各向同性、无振幅乘子的 $J=L$。在两条不同的实际边 $e,f$ 分别施行某个平面的独立旋转热流。在时间都为零处，记对数配分混合二阶导为 $A$（同平面）、$B$（两平面共一根坐标轴）、$C$（两平面各由不同坐标轴张成，互相正交）。这里使用坐标平面，若维数不足，略去相应项。旋转不变性保证它们只依赖这种类型。完整球面 Laplace 算子是全部坐标平面旋转微分平方之和，于是完整两个边热流的对数混合导数为
$$
             \binom N2
             \left(A+2(N-2)B+\binom{N-2}2 C\right).                  \tag{8}
$$
(7) 给 $A\ge M_{ef}^2/2$。在 $N=4$，另有 $C\le0$，因为给定两组振幅后两平面的流独立，两份流的相应平方条件均值对振幅的方向相反，故由 FKG 得到。这也说明完整 (8) 不能按同平面项简单累加。

对 $N=3$，(8) 中待比较的是 $A+2B$。即使只考虑给原图增加两条强度趋零的测量边，也没有由 (7) 证明这项非负。事实上设两条新边的强度为 $\epsilon$，一个平面的两分量点积记为 $C_e^P$，则对应两平面 $P,Q$ 的对数混合导数为
$$
        \frac{\epsilon^2}4\operatorname{Cov}(C_e^P,C_f^Q)
                                                        +O(\epsilon^3).
$$
因为角差的一次余弦在旋转微分平方下变成其负值。将此式按两平面求和即正比于完整两键的协方差，另加更高阶误差。
