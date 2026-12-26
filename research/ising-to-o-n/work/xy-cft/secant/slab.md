# 周期柱上的全时间自由角边缘

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。沿用[四个格方形的切分](period.md)及其 $K_n,\lambda_n,A_n,\delta_n,\Pi_n$，特别
$$
                0\le\delta_n=\log\lambda_n-n^2\mathsf p\le\Pi_n/n .
$$
本页用同一空间棋盘，保留每只格方形上的**全时间经典角过程**，再回到一份周期纯向量的真实时间演化。区别于[量子版本](period.md)，这里不先要求未演化向量的非对角量子边缘相同。

## 结论

在 $(\mathbb Z/n)^2\times\mathbb Z$ 上存在一个时间平稳的经典过程 $\zeta$。对沿坐标切出的四只 $n/2$ 格方形 $Q_j$，有
$$
 \boxed{\begin{aligned}
       \zeta|_{Q_j\times\mathbb Z}
                         &=\mu|_{Q_j\times\mathbb Z},\\
     \lim_{M\to\infty}\frac1M
                  D(\zeta_{[1,M]}\Vert(\nu_n)_{[1,M]})
                         &\le\delta_n .
 \end{aligned}}                                                     \tag{1}
$$
$\mu$ 为全格自由 Gibbs 态，$\nu_n$ 为真实的无限时间周期柱 Gibbs 态。第一行按各自坐标识别，保留该柱内任意多时刻的全部角记录。$\zeta$ 可以取时间反射不变、对两个空间切分反射不变，及在全局 $O(2)$ 下不变。没有认定它是周期柱的 Gibbs 态。

写 $d\omega$ 为整个周期层的单点均匀概率乘积，用同一过程的一层密度给非负单位向量
$$
          \xi=\sqrt{d\zeta_0/d\omega}.
$$
则对所有 $m\ge1$，取真转移 $A_n$ 的未归一柱路径密度和相应概率
$$
  dL_m=\xi(x_0)\xi(x_m)
         \prod_{j=0}^{m-1} A_n(x_j,x_{j+1})
                          \prod_{j=0}^m d\omega(x_j),
               \qquad \widehat L_m=L_m/L_m(1).
$$
有
$$
 \boxed{\quad
     D(\zeta_{[0,m]}\Vert\widehat L_m)
            -\log\langle\xi,A_n^m\xi\rangle\le m\delta_n .
 \quad}                                                             \tag{2}
$$
两项分别非负。特别地，每一只 $Q_j\times[0,m]$ 上的真实自由边缘相对于 $\widehat L_m$ 的对应边缘有相对熵至多 $m\delta_n$、总变差至多 $\sqrt{m\delta_n/2}$。这是真实周期格的核与两端同一向量给出的柱。同一 $\xi$ 适用于一切 $m$，无须逐测试重选。

若以 $1/R$ 为物理格距，$n/R\to\infty$ 且 $R\Pi_n/n\to0$，则整张 $Q_j$ 和时间长度 $O(R)$ 的联合角律均有消失的总变差。$\xi$ 在原格能量 $-\log A_n>\epsilon/R$ 上的谱质量对每个 $\epsilon>0$ 趋零。这里只要在 (2) 取 $m=\lceil R\rceil$，用 $1-e^{-m\epsilon/R}\ge1-e^{-\epsilon}$ 即可。不需要先存在某个全格距磁场。若只知道[固定周期图的幂界](../modular/mean.md#共同的尺度代价)，仍可在二进 $n$ 上取 $R=o(n^{1-\gamma})$。

## 先保留整根时间柱

记 $\mathcal M$ 为周期层的双向时间平稳律全体，以局部弱收敛为拓扑。这是紧凸集。对 $\sigma\in\mathcal M$ 写
$$
    d_j(\sigma)=D(\sigma_{[1,j]}\Vert\omega^{\otimes j}),\qquad
    d(\sigma)=\sup_{j\ge1}d_j(\sigma)/j,\qquad
    \mathcal F(\sigma)=\mathbb E_\sigma\log K_n(x_0,x_1)-d(\sigma).
$$
相对熵的链式公式给 $d_j$ 的超可加性，故 $d_j/j\to d$，允许无穷。$\mathcal F$ 上半连续且凹，因为原格转移核连续、严格正，$d$ 下半连续且凸。

给一只空间格方形上的实连续柱函数 $W$，可读任意有限时间长度。令 $W^\square$ 为它在 $n\times n$ 的四个空间反射副本之和。要证明
$$
       4\mathbb E_\mu W
          \le\sup_{\sigma\in\mathcal M}
                [\mathcal F(\sigma)+\mathbb E_\sigma W^\square]
                      -n^2\mathsf p .                               \tag{3}
$$
取横截面 $N\times N$、时间长度 $T$ 的周期图，$N$ 为 $n$ 的大整数倍，$d_0=2N/n$。用 $Z_{N,T}(W)$ 表示按原来权重再乘
$\exp\{\sum_{t=0}^{T-1}W\circ\tau_t\}$ 的配分，$\tau_t$ 为时间平移。先只占用一根空间格方形柱。由 Jensen 及[空间棋盘 (7)、(8)](../../ising-iii/tile.md#高次幂迹与横向棋盘)，
$$
 \begin{aligned}
 4\,\mathbb E_{N,T}W
    &\le \frac4T\log\frac{Z_{N,T}(W)}{Z_{N,T}(0)}\\
    &\le \frac1T\log Z_{n,T}(W^\square)
                              -\frac4{T d_0^2}\log Z_{N,T}(0).
 \end{aligned}
$$
整个时间柱作为一次实插入，两空间方向先反射铺满，再以 Schatten 范数单调性各缩到两格。各次 $W$ 所读的时间窗即使交叠，也都在同一根柱上。横截面每个方向都只切过空间键，没有沿时间切开 $W$。让 $N=T$ 沿 $n$ 的倍数趋于无穷，左端按[周期穷竭的局部极限](../action/sector.md#整个三维块的比较)收敛，右端最后一项变为 $-n^2\mathsf p$。

对首项，取小横截面的加权周期概率 $\sigma_T$，视为周期延长的双向过程。它时间平稳。对 $T>1$ 有
$$
   \frac1T\log Z_{n,T}(W^\square)
       =\mathbb E_{\sigma_T}(\log K_n+W^\square)-d_T(\sigma_T)/T .
$$
对每个固定 $j$，$d_T(\sigma_T)\ge\lfloor T/j\rfloor d_j(\sigma_T)$。取实现首项上极限的弱收敛子列，极限为 $\sigma$。由下半连续性再对 $j$ 取上确界，首项上极限至多为 $\mathcal F(\sigma)+\mathbb E_\sigma W^\square$，即得 (3)。

## 一次选择全部记录

把 $\mathcal M$ 中的律按两个空间切分反射平均，得到闭凸子集 $\mathcal M_0$。平均只会提高 $\mathcal F$，且不改变 $W^\square$ 的期望。取 $\sigma\in\mathcal M_0$ 的第一根柱边缘 $\sigma_1^\square$，考虑所有
$$
             (\sigma_1^\square,z),\qquad z\le\mathcal F(\sigma).
$$
这是概率律的弱拓扑乘实轴下的闭凸集，由紧性及上半连续性即可。若不存在所需的第一边缘及 $z=n^2\mathsf p$，则可用连续函数和实标量严格分离。标量只能非负。为正时归一为一，与 (3) 矛盾，连续函数可由局部连续柱函数一致逼近。若为零，因 $\mathcal F$ 有统一上界，加入充分小的正标量仍得矛盾。由此有 $\zeta\in\mathcal M_0$ 具备第一行 (1) 和 $\mathcal F(\zeta)\ge n^2\mathsf p$。按时间反射和整体内对称再平均仍保留两项性质。

设 $\Omega_n$ 是 $A_n$ 的严格正单位顶向量。真实柱 $\nu_n$ 的时间 Markov 核为
$$
           P(x,dy)=A_n(x,y)\frac{\Omega_n(y)}{\Omega_n(x)}\,d\omega(y).
$$
固定 $n$ 时所有核严格正且连续，$\Omega_n$ 有正的下界。其平稳层律为 $\Omega_n^2d\omega$，由对称性可逆。$\mathcal F(\zeta)>-\infty$ 保证每个有限时间段相对 $\omega$ 的熵有限。由上式直接展开真实柱的密度，望远镜消去中间的 $\Omega_n$，相对熵率为 $\log\lambda_n-\mathcal F(\zeta)\le\delta_n$，这证明 (1)。

## 两个方向的初始条件

取 $L_m^+$ 为从 $\zeta_0$ 出发走 $m$ 次 $P$ 的路径律，$L_m^-$ 为反向同样的律。则
$$
          D(\zeta_{[0,m]}\Vert L_m^\pm)
           =d_{m+1}(\zeta)-d_1(\zeta)
                  -m\,\mathbb E_\zeta\log A_n(x_0,x_1)
           \le m\delta_n .
$$
平稳性消去起终层的 $\log\Omega_n$，反向由 $A_n$ 对称给出同一式子。这里 $d_{j+1}-d_j$ 随 $j$ 不减，由给定更多过去时对下一层的相对熵只增得到，因此每个增量都至多为 $d$。两式取平均，两个参考密度的几何平均恰为 $L_m$ 的密度。用 $L_m(1)=\langle\xi,A_n^m\xi\rangle$ 归一，得到 (2)。

本页的全时间精确边缘是经典过程的陈述。未证明 $\xi$ 本身在整只格方形上的量子密度恰为真自由边缘。[纯量子版](period.md)给另一份周期向量，其单层量子边缘精确，尚不能只凭同样的能量上界就交换两份向量。
