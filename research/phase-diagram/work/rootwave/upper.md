# 表面荷源的对偶能量上界

研究推导，待复核。沿用[互补表面压强](surface.md) $D_L(h),\Sigma_\beta(h)$。三维最近邻单位球面，固定有限 $N\ge2$，任意 $\beta>0$。令 $P_L(h)$ 为同一偶立方盒的每点齐次实场增压，$g_L(\mu)$ 为每点零场单平面化学势增压，$P,g$ 为各自体极限。写 $e=g^*$，$e_L=g_L^*$，取实轴上的 Legendre 变换。

## 有限盒和体极限

任意 $h,\mu>0$ 均有
$$
 \boxed{\begin{aligned}
       \frac{\mu D_L(h)}{L^2}
                 &\le 32P_L(h)+9g_L(\mu),\\
           \mu \Sigma_\beta(h)
                 &\le 32P(h)+9g(\mu).
 \end{aligned}}                                                       \tag{1}
$$
等价地，
$$
 \boxed{\qquad e_L\!\left(\frac{D_L(h)}{9L^2}\right)
          \le \frac{32}9 P_L(h),\qquad
              e\!\left(\frac{\Sigma_\beta(h)}9\right)
          \le\frac{32}9 P(h).
       \qquad}                                                       \tag{2}
$$
特别地对任一 $h>0$，令 $\mu_h>0$ 为 $g(\mu_h)=P(h)$ 的唯一解，则
$$
          \Sigma_\beta(h)\le 41\, P(h)/\mu_h .
                                                                    \tag{3}
$$
唯一性只用 $g$ 偶凸、超线性，且在取正值后严格增加，允许在原点有零区间。右侧除常数外与 $e^{-1}(P(h))$ 可比，因
$$
   P(h)/\mu_h\le
       \inf_{\mu>0}\frac{P(h)+g(\mu)}\mu
                 =e^{-1}(P(h))\le2P(h)/\mu_h.
$$
下界在 $\mu\le\mu_h$ 用 $P$ 项，另一侧用 $g(\mu)/\mu$ 不减。

## 保留逐层偏移的范围

取实的逐层表 $\alpha_n$，$v_n=\alpha_{n+1}-\alpha_n$，$H_n=h e^{-\sigma_n\alpha_n}$，其中 $\sigma_n=\pm1$ 为两半盒符号。[逐层虚角和 Schatten 比较](shore.md#任意逐层源的上界)在小参数展开之前给
$$
    D_L(h)/L^2\le
       \tfrac12\sum_n[\mathcal P_L(v_n,H_n)
                       +\mathcal P_L(v_n,H_{n+1})].
$$
联合增压是同一周期上实际 $L$ 次幂迹的比。有限盒已有
$\mathcal P_L(v,H)\le\frac12 g_L(2v)+\frac12 P_L(2H)$。事实上对
$T_v=T_0 e^{v Q}$，$Q$ 为整数荷，齐次增压由 $T_0^{1/2}e^{vQ/2}e^{H X_{\rm 层}/2}$ 的 Schatten $2L$ 范数给出。与[算子范数的三线证明](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)相同，$Q$ 和 $X_{\rm 层}$ 在两个边界的虚部只产生左右酉因子。先截断左端整数荷，再由 Schatten 收敛送截断无穷即可。

对 $0\le H\le h$，$P_L(2H)\le4(H/h)P_L(h)$，由 $P_L$ 凸和 Lee–Yang 乘积。对 $0\le u\le\mu$，有
$$
              g_L(u)\le\tfrac98(u/\mu)^2g_L(\mu).
$$
确实[整数流的倍增比较](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)给 $g_L(2u)\ge4g_L(u)$，条件角图上先用原式，再用 Jensen 取实际振幅表的平均。故各二进点的系数可用一，点间用凸性和 $3s-2\le9s^2/8$，$1\le s\le2$。

取 $a=\mu/4$，令 $z_n$ 为到最近接缝中面的距离，按半整数读，取
$$
               \alpha_n=2\sigma_n\log(1+a z_n).
$$
则 $|v_n|\le2a$，分别有
$$
             \sum_n H_n/h\le4/a,\qquad
             \sum_n v_n^2\le16 a .
$$
前式将四条半直线的中点和用凸函数 $(1+a z)^{-2}$ 的积分上界控制。后式将同一公式在连续时间圆上取值，再用每个单位间隔上导数平方的积分控制差分平方。它在两条缝的中面连续，包含跨缝的两条差分。故
$$
 \frac{D_L(h)}{L^2}
       \le 2 P_L(h)\sum_n H_n/h
             +\frac94\frac{g_L(\mu)}{\mu^2}\sum_n v_n^2
       \le\frac{32 P_L(h)+9g_L(\mu)}{\mu}.
$$
送 $L$ 趋无穷即得 (1) 余下部分。

## 两个温区

沿 $\beta_j\to\beta$、$h_j\downarrow0$，若 $m_*(\beta)=0$，则
$$
           \Sigma_{\beta_j}(h_j)
                          =o\!\left(\sqrt{P_{\beta_j}(h_j)}\right).
                                                                    \tag{4}
$$
对任意固定 $B>0$，取 $\mu=B\sqrt P$，由[刚度的联合零极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)有 $g(\mu)=o(P)$，在 (1) 中先取上极限再送 $B$ 趋无穷。反过来，在有序点有
$$
    \frac{\Sigma_\beta(h)}{\sqrt{P(h)}}\longrightarrow
                               8\sqrt{2\rho}.
$$
因为 $P(h)\sim m h$，用[真实表面项 (1)](shore.md#结论)即可。两式把 $\Sigma/\sqrt P$ 的极限统一为 $8\sqrt{2\rho}$。

例如若 $P(h)=O(h^{1+\alpha})$，$g(\mu)=O(\mu^q)$，$q\ge2$，则 (1) 给
$$
                 \Sigma(h)\lesssim h^{(1+\alpha)(1-1/q)} .
$$
若在某个小场另有 $\Sigma(h)\ge c P(h)^{2/3}$，则 (1) 取 $\mu=64P(h)/\Sigma(h)$ 得 $g(\mu)\ge c'\mu^3$，这里 $c'$ 只依赖 $c$。仅在给定尺度得到次式时，还不能推断整个温度区间或所有尺度皆有该三次下界。
