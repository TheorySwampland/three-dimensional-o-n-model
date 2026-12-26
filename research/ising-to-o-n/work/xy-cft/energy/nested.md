# 嵌套的不同方向与本侧能量控制

**研究推导，待复核。** 三维最近邻真自由 XY，$\beta_\chi$。本页使用物理单位
$$
             \mathsf H=RH,\qquad \mathsf P=R P_{\rm lat},\qquad
             P_N=\mathbf1_{\mathsf H\le N},
$$
$H$ 为原格能量，$P_{\rm lat}$ 为两轴主支动量。令 $p=\mathcal P_R\ge1$ 为[带权压强余项](moving.md#能量单位)，有 $p=O(R^{1-\delta_0})$。取任意固定有限组速度 $v_i$，其中 $|v_i|<1$，方向取整数向量的方向或零。取固定的有界开坐标矩形
$$
               U_i\Subset W_i,\qquad W_i\Subset U_{i+1}.
$$
记 $G_i=\mathsf H+v_i\cdot\mathsf P$。给定 $\gamma>1$。以下所有正数 $\lambda,\zeta,\nu$ 均可依赖固定数据，$\nu<1$ 可充分接近一。

## 结论

存在正算子 $T_i,S_i$ 及真实正算子 $\widetilde T_i,\widetilde S_i$，后两者分别支在 $W_i,U_i^c$，所有全空间范数至多 $C R$，并有共同的 $b>0$，使
$$
 \begin{aligned}
   &\|(\widetilde T_i-T_i)P_{\lambda R}\|
            +\|(\widetilde S_i-S_i)P_{\lambda R}\|
            +\|(T_i+S_i-G_i-bp)P_{\lambda R}\|
                         \le C e^{-cR^\zeta},\\
   &\|E_k T_i E_l\|+\|E_k S_i E_l\|
      \le C(p+\max(k,l))e^{-c|k-l|^\nu},\qquad
                    E_k=\mathbf1_{[k,k+1)}(\mathsf H).
 \end{aligned}                                                      \tag{1}
$$
这里 $T_i,S_i$ 是用来估计的算子，不要求严格格点支撑。

取实光滑窗 $\chi$，在 $[0,1]$ 为一，支在 $(-1,2)$。对 $p\le N\le\lambda R/10$，置
$$
        \chi_N=\chi(\mathsf H/N),\quad T_i^N=\chi_N T_i\chi_N,
           \quad S_i^N=\chi_N S_i\chi_N,\quad
                 d_N=(1+\log(N/p))^\gamma .
$$
则每 $i<j$ 有
$$
 \boxed{\begin{aligned}
     \pm i[T_i^N,T_j^N]&\le C d_N (T_i^N+T_j^N+pI),\\
     \pm i[S_i^N,S_j^N]&\le C d_N (S_i^N+S_j^N+pI).
 \end{aligned}}                                                     \tag{2}
$$
因此可以对内外两组分别使用[齐次函数演算](quantize.md)，各付 $O(p+d_N)$ 的误差和任意小常数乘本组总和。这里 (2) 右端不需要另一侧的能量。

## 先选一份方向

先在每对之间余量充分的两中间矩形使用[固定原始带的空间二分](../modular/spatial.md#结论)，零速度用[正序二分](../modular/order.md#结论)。任意非零 $v_i=\rho m/|m|$，$m\in\mathbb Z^2$，只须把前项的 $L$ 改为
$$
                   L=(|m|/\rho)H+m\cdot P_{\rm lat}.
$$
由[完整低能谱锥](../modular/vector.md)，固定原格小带内 $c H\le L\le\pi/8$。第 $n$ 个整数样本平移 $n m$ 格，时间 $n|m|/\rho$ 个格步。小实段常数按 $m,\rho$ 缩小即可；上半面由 $L\ge c H$ 使用一次热化，奇整数留数及两向量分离不变。将两份除以 $|m|/\rho$，各加一固定倍的 $p$，使和为 $G_i+bp$ 加伸缩指数小误差，$b$ 可按所有方向的最大需要统一取。两份在同一固定原格小带上介于 $p$ 及 $C(\mathsf H+p)$ 之间。

按[正带平滑及正谱截取](../modular/clip.md)作一次短物理时间平滑。说得更具体些，取 $Q=P_{hR}$，$h$ 足够小，先压缩到 $Q$，用非负紧支光滑概率密度 $g$ 对 $\operatorname{Ad} e^{iu\mathsf H}$ 平均，在 $1-Q$ 上补 $pI$。所得比较算子保留能量上下界，且有 (1) 第二行。由引文有本侧严格支撑、范数 $O(R)$ 的真正正算子，在较小固定原始带输入上逼近该作用至伸缩指数小。

接着对比较算子以同类密度沿两根空间轴分别作连续平移平均，得到 $T_i,S_i$。空间算子 $e^{iu\mathsf P_j}$ 与 $\mathsf H$ 强交换，故能量和分块界保留。对真正算子只用 $u\in R^{-1}\mathbb Z$ 按相同权作和并归一，得 $\widetilde T_i,\widetilde S_i$。空间平均的支撑取得足够窄，仍保留各对间的严格余量。

连续与整步平均在 $Q$ 带上的差为 $O(e^{-cR^\nu})$。确实，取 $h$ 足够小，使 $Q$ 上 $\|\mathsf P_j Q\|\le R/10$。对能量带内算子 $D$，将
$$
                g(u)e^{iu\mathsf P_j}D e^{-iu\mathsf P_j}
$$
的 Fourier 积分在 $2\pi k R,\ k\ne0$ 处分部 $l$ 次，每项总和至多
$$
               C\|D\|\left(\frac{C l^{1/\nu}+R/5}
                                                {2\pi |k|R}\right)^l .
$$
这是由 $g$ 的 Gevrey 界和带内交换子界直接求二项式和。取 $l\asymp c R^\nu$，$c$ 充分小，求和用 Poisson 公式即得，归一因子也以同样精度趋一。比较算子在 $1-Q$ 上为常数，故只限小带输入即可应用。和的平移部分 $G_i$ 不变。完成 (1)。

## 平移导数的本侧界

上述各密度可取为 $(-a,a)$ 上与
$\exp(-(1-u^2/a^2)^{-q})$ 成比例的函数，外面取零。$q$ 为充分大的整数，$1+1/q<\gamma$，可取 $\nu=q/(q+1)$。确实在每点以到端点距离的小固定倍数为半径，在复盘上实指数仍保持相应负幂上界，再用 Cauchy 估计并优化距离，得阶 $1+1/q$ 的 Gevrey 界。对任意 $L\ge1$ 还有
$$
                 |g'(u)|\le C(1+\log L)^\gamma g(u)
                              + C L^{-1}\mathbf1_{|u|\le a}.       \tag{3}
$$
按 $(1-u^2/a^2)^{-q}$ 是否超过 $2(1+\log L)$ 分开即可。

令 $D_i$ 为 $T_i$ 或 $S_i$。对 $p\le N\le\lambda R$，在 $P_N$ 带上，$\mathsf G$ 为 $\mathsf H$ 或任一动量分量时，
$$
                  \pm i[\mathsf G,D_i]\le C d_N(D_i+pI).           \tag{4}
$$
这是对相应连续平均求导，将导数给密度。以 $L=N/p$ 用 (3)，第一项用未平均算子在 $Q$ 上的正性，余项用它在 $P_N$ 上的 $C(N+p)$ 界。时间、两空间作用彼此强交换，故可在其余平均之前或之后计算。

当 $i<j$ 时，$\widetilde T_i$ 与 $\widetilde S_j$ 支撑不交，故严格交换。在 $P_{\lambda R}$ 两端之间，利用 (1) 的输入误差，每个乘数朝一端作用，得到
$$
       [T_i,T_j]=[T_i,G_j]+O(e^{-cR^\zeta}),\qquad
       [S_i,S_j]=[G_i,S_j]+O(e^{-cR^\zeta}) .                       \tag{5}
$$
因此在 $P_N$ 两端，(4) 已经给出未加 $\chi_N$ 时的本侧交换子界。

## 频带端点

这里只写 $D=T_i$ 的情形。设 $p\le N\le\lambda R/10$，$\eta\in P_{2N}$，简记
$$
                 h_D(\eta)^2=\langle\eta,(D+p)\eta\rangle .
$$
对实 $u$ 置 $\eta_u=e^{iu\mathsf H/N}\eta$。对 $|u|\le N/d_N$，由 (4) 的一阶微分不等式得
$$
             h_D(\eta_u)\le C h_D(\eta).
$$
在该段上，(4) 对 $4N$ 带的型界及 $P_{4N}(D+p)P_{4N}=O(N)$ 还给
$$
           \|[\mathsf H,D]\eta_u\|
                               \le C d_N\sqrt N\,h_D(\eta).
$$
这里已将高于 $4N$ 的输出计入，因 (1) 的能量块尾给它至多 $C e^{-cN^\nu}\|\eta\|$。以同样的块行列估计，不限 $u$ 时 $h_D(\eta_u)\le C\sqrt N\|\eta\|$ 且 $\|D\eta_u\|\le C N\|\eta\|$。

将 $\chi_N$ 作 Fourier 展开，在短段上用 Duhamel 公式，在其余段用上述粗界。因 $N/d_N\gtrsim_\gamma \sqrt N$，窗尾付任意幂即足，故
$$
       h_D(\chi_N\eta)\le C h_D(\eta),\qquad
         \|[\chi_N,D]\eta\|\le C d_N N^{-1/2} h_D(\eta).             \tag{6}
$$
此外 $\|\chi_N D\eta\|\le C\sqrt N h_D(\eta)$，由正性及左端的带内界即得。

在任意向量 $\psi$ 上计算 (2)，取 $\eta=\chi_N\psi$。所测交换子是
$\langle \chi_N T_i\eta,\chi_N T_j\eta\rangle$
减去其共轭。用 (6) 把两个 $\chi_N$ 移到 $\eta$ 的一侧，误差至多 $C d_N h_{T_i}(\eta)h_{T_j}(\eta)$。所余为未加截止的交换子在 $\chi_N\eta$ 上的值，用 (5)、(4)、(6) 控制，得到 (2) 第一式。以 $S$ 替换 $T$ 用 (5) 另一式，得到第二式。
