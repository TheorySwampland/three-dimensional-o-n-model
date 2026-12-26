# 在真实正场下抵消取向差的标量响应

研究推导，待复核。三维最近邻，偶周期立方盒体积 $V$，$N\ge3$，逆温 $\beta$，场 $h X$，$h>0$。以 $p$ 记每点压强，$P=p(\beta,h)-p(\beta,0)$，$M=\partial_hP$。令
$$
  U_X=\sum_{\{i,j\}}X_iX_j,\quad R_X=\sum_i X_i^2,\qquad
  A_h=\langle X_0^2-Y_0^2\rangle_h,\qquad
  \lambda=\frac{3\beta\langle X_0 X_{e_1}-Y_0Y_{e_1}\rangle_h}{A_h}.
$$
$Y$ 是固定横轴。按[根点荷数比较 (6)](charge.md#实场中的同号荷)，$A_h>0,\ 3\beta\le\lambda\le 1+3\beta$。置
$$
           Q_X=\beta U_X-\lambda R_X.
$$
本页所有导数都冻结取值处的 $\lambda$。在当前的有场和无场两份真律下，$Q_X$ 与任一 $Q_Y$ 的期望各自相等，故
$$
        \frac{\langle Q_X\rangle_h-\langle Q_X\rangle_0}V
                              =\frac{\beta}{N}\partial_\beta P.     \tag{1}
$$
这里 $X$ 和 $Y$ 的公共径向补偿之和来自单点单位长度。

## 一份固定环境上的响应

按[只展开横向分量](../../../ising-to-o-n/work/phase-diagram/palette.md#一只展开横向分量)保留横向全部闭环，$v_i$ 为它们在 $i$ 的配对数。在 $h$ 场和零场取这份记录的真实概率，分别记为 $\nu_h,\nu_0$。给定 $v$ 后，$X$ 的先验逐点是 $D_i=N+2v_i$ 维球面的首坐标，作用为 $\beta U_X+h\sum_i X_i$。以 $\langle\cdot\rangle_{v,h}$ 记此标量图的期望，置
$$
        M_v(h)=V^{-1}\sum_i\langle X_i\rangle_{v,h},\quad
        J(v)=V^{-1}\langle Q_X\rangle_{v,0},\quad
        P_v(h)=\int_0^h M_v(u)\,du .
$$
此时
$$
          \frac{d\nu_h}{d\nu_0}(v)
               =\exp(V[P_v(h)-P]) .                                \tag{2}
$$
$J(v)$ 只用零场标量图，满足 $-\lambda\le J(v)\le0$，因为
$$
    -Q_X=(\lambda-3\beta)R_X
                   +\frac\beta2\sum_{\{i,j\}}(X_i-X_j)^2 ,
$$
而 $\langle U_X\rangle_{v,0}\ge0$。

记 $p_v(s,h)$ 为保持这份先验不变，指数改为
$$
          e^s\beta U_X + e^{s/2} h\sum_i X_i - s\lambda R_X
$$
的每点压强。定义
$$
    L_v(h)=\left.\partial_s[p_v(s,h)-p_v(s,0)]\right|_{s=0},
        \quad B_N=\frac{N(N+2)}{2(N-1)} .
$$
若 $\lambda\le B_N$，则逐环境有
$$
             \boxed{\qquad L_v(h)\ge
                  \left(1-\frac{\lambda}{B_N}\right)\frac{hM_v(h)}2 .
                   \qquad}                                         \tag{3}
$$
事实上，固定 $u\ge0$，对 $g=\langle\sqrt\beta X_j\rangle_{v,u}$ 只在标量图上把所有 $X_i$ 连同端点因子乘 $e^{s/2}$。将其导数记作 $\dot g$，则由[单点方差比较 (3)](../resample/debit.md#单点的改进)和标量 Griffiths，
$$
       \dot g\ge\sum_i\frac{D_i(D_i+2)}{2(D_i-1)}
              \operatorname{Cov}_{v,u}(\sqrt\beta X_j,X_i^2)
          \ge B_N\operatorname{Cov}_{v,u}(\sqrt\beta X_j,R_X).
$$
用到系数在 $D_i\ge3$ 不减。另一方面，仅端点伸缩即给 $\dot g\ge g/2$，其余边及场导数也非负。因此加入 $-s\lambda R_X$ 仍至少保留原导数的 $1-\lambda/B_N$ 倍。对端点平均、除以 $\sqrt\beta$，再在 $u\in[0,h]$ 积分即证 (3)。

## 真实温度和环境变化

从 (1) 及条件图直接有
$$
   \boxed{\quad
     \frac{\beta}{N}\partial_\beta P+\frac{hM}2
                  =\nu_h L_v(h)+(\nu_h-\nu_0)J .
      \quad}                                                        \tag{4}
$$
这里温度的实际变化已包括横向键，剩余差项不需要对横向总步数取协方差。特别当 $\lambda\le B_N$ 时，
$$
       \frac{\beta}{N}\partial_\beta P
                    \ge -\frac{\lambda}{2B_N}hM+(\nu_h-\nu_0)J .
                                                                    \tag{5}
$$
例如若 $m_*(b)=0$，由[球形上界 (1)](../erosion/spherical.md)及[格林值的有理数界](../erosion/normal.md#两个积分的有理数界)，在 $b$ 的周期极限最近邻点积 $g\le0.3406$。在同一温度先用[实际磁化比的零场核下界](../inequality/ratio.md#零场核的下界)，再送周期，得到
$$
          b\le\frac{N-g^2}{6(1-g)}
             \le\frac{N-0.3406^2}{6(1-0.3406)} .
$$
所以 $N=3$ 时 $b<0.730$，$N=4$ 时 $b<0.982$。在全部 $0<\beta\le b$，每个正场和每个偶周期，(3) 的括号对 $N=3$ 至少为 $0.14$，对 $N=4$ 至少为 $0.013$。在 $N=3$ 时用 $B_3=15/4$，$N=4$ 用 $B_4=4$。选 $b$ 为假设有序分支的右端即可覆盖相应候选温区，未预设发散集连通。

按 $hM\le2P$，(5) 中第一项的负部除 $P$ 后只付常数。具体地，取有序分支内点 $a$ 及该分支假设的有限右端 $b$，$N=3,4$。让 $L$ 表示周期边长，对 $J,\nu$ 恢复下标 $L$。则必要地
$$
   \liminf_{h\downarrow0}
      \int_a^b\limsup_{L\to\infty}
           \frac{[(\nu_{0,L}-\nu_{h,L})J_L]_+}{P_L(\beta,h)}
                         \,d\beta=\infty .                           \tag{6}
$$
确实先在 (5) 除以 $P_L$ 后对 $d\beta/\beta$ 积分，右侧须补的负部积分至少为
$N^{-1}\log[P_L(a,h)/P_L(b,h)]-\log(b/a)$。固定 $h>0$，$P_L$ 在该温区一致离零，由对角单点项和正配对即可，且 $J_L$ 一致有界。用反向 Fatou 和压强体极限，再用 $P(a,h)/h\to m_*(a)>0,\ P(b,h)/h\to0$ 得 (6)。

这里没有验证 $\nu_h,\nu_0$ 对 $J$ 的排序。尤其 $P_v(h)$ 随 $v$ 逐点不增并不意味着 (2) 能直接控制 (6)。还需要真正的环境差估计。
