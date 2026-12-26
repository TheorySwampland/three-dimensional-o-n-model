# 二荷实场的热力学尺度与全部半周偶扰动

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。记 $Z_x=\cos2\theta_x$，$K(x)=E e^{2\mathrm i(\theta_x-\theta_0)}$，$Y_R=\sum_{Q_R}K$。$B_N=[0,N)^3\cap\mathbb Z^3$。设
$$
       P_2(s)=\lim_{N\to\infty}\frac1{N^3}
                    \log E\exp(s\sum_{x\in B_N}Z_x).
$$
此极限等于各向异性外场 $s\cos2\theta$ 的每点体增压，由有限范围分盒得到。以下用 $E$ 表原自由态期望。

## 两种格点推论

取[双层符号表](double.md)中的任意有限自由削弱图 $\nu$ 或全格自由态。每个 $F_x$ 模至多一，支在固定半径 $r$，内部共同反号不变。对任意支在 $B_N$ 的实表 $h$，
$$
  \boxed{\quad
      \left\|\sum_x h_x(F_x-E_\nu F_x)\right\|_{L^p(\nu)}
               \le (C_r p)^{C_r}\sqrt{Y_N}\,\|h\|_2
                                      \qquad(p\ge2).
         \quad}                                                     \tag{1}
$$
此式**无条件**，由[全阶矩支配 (1)](double.md)与[二荷矩 (2)](../../large-charge/hardycharge.md)直接得到。又对 $|h_x|\le s$，
$$
           \log E_\nu\exp\sum_x h_x(F_x-E_\nu F_x)
                              \le N^3 P_2(C_r s).                  \tag{2}
$$
确实由指数矩支配只须估计全格整盒的 $Z$。对非负场的余弦指数，任意分组的乘积期望至少为各组期望之积，由整荷余弦的 Ginibre 正关联及指数展开非负。将整盒平铺于更大盒并取极限即得 (2)。

**假设[标准柱曲率](../../os/vector/twist.md)一致有界。** 若 $s>0$ 很小，取
$$
           n=n(s)=\min\{m\ge1:s^2m^3 Y_m\ge1\}.
$$
则
$$
  \boxed{\quad
      P_2(s)\asymp n(s)^{-3}\asymp s^2 Y_{n(s)} .
         \quad}                                                     \tag{3}
$$
下界仍无条件。并有
$$
       0\le\log E_\nu\exp\sum_x h_x(F_x-E_\nu F_x)
             \le C_r s^2 N^3 Y_{\min(N,n(s))}
                  \qquad(|h_x|\le s).
                                                                    \tag{4}
$$
特别 (3) 的量级已是固定半径任意半周偶实场的最坏每点增压量级。若再有非零全格距磁极限，记 $D=D_2\in(2\Delta,3/2]$ 为[真二荷维数](../pole/exponent.md)，则
$$
                  P_2(s)=s^{3/(3-D)+o(1)},\qquad
            P_{2,\pm}'(s)=s^{D/(3-D)+o(1)} .
                                                                    \tag{5}
$$
下文还给正规变化及确定常数。

为证，$E(\sum_{B_m}Z_x)^2\asymp m^3Y_m$ 由 $E Z_x Z_y=K(x-y)/2$ 及[固定倍率比较](../../large-charge/hardycharge.md#选点)得到。这也给 $s^2 n^3Y_n\asymp1$。$Z$ 整体变号的对称性给盒增压下界 $\log(1+c s^2 n^3 Y_n)$，再用 (2) 证明中的平铺，给出 (3) 下界。

在柱曲率假设下，[任意权平方指数界](../smoothing/weight.md#结论)用于 $Z_x/\sqrt{Y_m}$，给所有支在 $B_m$ 的实表 $a$ 以
$$
               \log E e^{\sum a_x Z_x}
                                \le C Y_m\sum_x a_x^2 .             \tag{6}
$$
所需二阶紧性只用 $K$ 的盒内行和。把大盒按边长 $n$ 分成小盒，末端补零。按[多盒删边](../smoothing/sum.md#两个比较)分成固定 $J$ 色，同色盒可分别切出大一些的自由盒，付每盒固定倍数。每只切下的自由盒对非负 $Z$ 场的指数期望按 Ginibre 不大于全格。异色间用 Hölder，单盒只须在 $J s$ 用 (6)，给 $C s^2 n^3 Y_n\le C'$。除以大盒体积取极限即给 (3) 上界。同样计算把场换为 $C_r s$ 时仍可用同一 $n(s)$，常数可依赖 $r$。再用 (2) 及 $N\le n$ 时直接用 (6) 得 (4)。由[二荷正规变化与边界情形](../integrated.md)，$Y_m=m^{3-2D+o(1)}$。代入并用凸函数的割线界
$$
                P_2(s)/s\le P_{2,-}'(s)
                           \le P_{2,+}'(s)\le P_2(2s)/s
$$
得 (5)。

在 (3) 的下界取[二荷和的无条件增长](../drift/root.md)，注意 $n\gtrsim s^{-1/3}$ 由 $Y_n\le C n^3$。所以即使没有柱曲率假设，仍有
$$
                  P_2(s)\ge s^2\exp(c\sqrt{\log(1/s)})
$$
对充分小的 $s>0$ 成立。

## 两种同向外场的共同尺度

以下同时假设柱曲率界及[非零全格距磁极限](../normalization.md)。以 $P(h,s)$ 表每点增加 $h\cos\theta+s\cos2\theta$ 的热力学增压，$h,s\ge0$。按[两份真场的极限](../integrated.md)取
$$
   g_n=E e^{\mathrm i(\theta_{ne_1}-\theta_0)},\quad
   b_n=\sqrt{K(ne_1)},\quad
   u_n=\begin{cases} b_n,&D<3/2,\\
                         \sqrt{Y_n/n^3},&D=3/2 .
          \end{cases}
$$
记 $M,U$ 为该文普通磁场与二荷极限的实部，$B_l^{\rm c}=[0,l)^3$，在两者上用该盒的指示测试。定义
$$
        p_l(H,S)=l^{-3}\log E
                   \exp\{H M(B_l^{\rm c})+S U(B_l^{\rm c})\}.
$$
则在闭正象限有
$$
  \boxed{\begin{aligned}
    \lim_{n\to\infty} n^3 P\left(\frac H{n^3\sqrt{g_n}},
                                      \frac S{n^3 u_n}\right)
          &=\mathfrak p(H,S)
           =\sup_{l>0} p_l(H,S)=\lim_{l\to\infty}p_l(H,S),\\
     \mathfrak p(c^{3-\Delta}H,c^{3-D}S)
          &=c^3\mathfrak p(H,S)\quad(c>0).
  \end{aligned}}                                                     \tag{7}
$$
所有极限在固定参数紧集上一致。由于 (3)，$0<\mathfrak p(0,1)<\infty$。在 $D=3/2$ 时还有
$$
                   \mathfrak p(H,S)=\mathfrak p(H,0)+S^2/4 .       \tag{8}
$$
未由此判定是否能出现端点。

固定 $l$，在格盒 $B_{\lfloor nl\rfloor}$ 上放 (7) 左边所用的两种场，记其全格指数期望为 $Z_{n,l}(H,S)$。由普通磁窗 Wick、二荷 (6) 与 $n^3u_n^2\asymp Y_n$，其固定参数倍数在每一固定 $l$ 上一致可积。指示窗可由光滑窗按二阶逼近，薄层代价由各自的盒内行和控制。故
$$
         \lim_{n\to\infty}(nl)^{-3} n^3\log Z_{n,l}(H,S)
                                              =p_l(H,S).
$$
在原格平铺这些测试盒，由 Ginibre 得 (7) 左边下极限至少为每个 $p_l(H,S)$。同样将固定 $l$ 的盒子铺在更大固定物理盒中，余下部分的非负场可删，送格距极限后再送外盒趋大，得 $\sup_l p_l=\lim_{l\to\infty}p_l$。上界的有限性可按 (3) 的分色取边长 $n$ 的子盒，加上普通磁窗仍只付每盒常数。在微观边长不超过 $n$ 的整盒上，(6) 和普通磁矩也给相应的每体积界。

给出反向的比较。固定 $0<\delta<1/4$，在巨大格盒内以步长 $q=\lceil nl/(1-\delta)\rceil$ 只保留每周期的一只 $B_{\lfloor nl\rfloor}$，保留密度 $\omega_n=(\lfloor nl\rfloor/q)^3$。在所有周期平移中均匀平均并把场除以 $\omega_n$，恰恢复原场。用指数凸性可将原增压上盖为这种稀疏铺法的增压上界。各平移在最外层不完整的盒可补足，因各处增加同向非负余弦场只会提升指数期望。

每只保留盒有宽度 $\asymp_\delta nl$ 的留白，故可同时切到独立自由盒，代价至多每盒 $e^{C_\delta}$，再按增边换成全格。先送巨大盒边长趋于无穷，再送 $n\to\infty$，得到
$$
    \limsup_n n^3 P\left(\frac H{n^3\sqrt{g_n}},
                                      \frac S{n^3 u_n}\right)
        \le (1-\delta)^3 p_l\left(\frac H{(1-\delta)^3},
                                 \frac S{(1-\delta)^3}\right)
                                      +C_\delta l^{-3}.
$$
两边所用的函数在正象限参数紧集上等度连续。确实它们分别递增且凸，在稍大正象限盒上有统一上下界，故沿坐标正方向的割线斜率有统一上界。于是先令 $l\to\infty$，再令 $\delta\downarrow0$，得到首行的点态结论及紧集一致性。第二行由两份极限场各自的伸缩维数并将 $l$ 改为 $cl$ 得到，也可直接用两种格单位的正规变化。端点时 $U$ 是与 $M$ 独立、强度 $1/2$ 的实白噪声，给 (8)。

特别地，若选任意 $n\to\infty$ 与 $s\downarrow0$ 使 $s n^3 u_n\to1$，则
$$
            P_2(s)\sim\mathfrak p(0,1)n^{-3},\qquad
     \frac{sP_{2,\pm}'(s)}{P_2(s)}
                                 \longrightarrow\frac{3}{3-D}.
$$
这样的整数 $n$ 对每个趋零的 $s$ 列均可选，因为 $n^3u_n$ 趋于无穷且相邻比趋于一。在 (7) 改取 $S$ 为任意正常数给 $P_2$ 的正规变化，导数结论由两侧固定倍率割线再令倍率趋一得到。
