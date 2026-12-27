# 一处远标记与另一座格胞的时间

研究推导，待复核。固定[单表端点与正矩](core.md)及其中真实场 $h$，用[两种最近距离上界](nearest.md)。以下所有 $m_i=\langle X_i\rangle,\ U_i=\langle P_i^2\rangle,\ S_i=2X_iY_i$ 和
$$
     K(i,j)=\langle Y_iY_j\rangle,\quad
       P_j(i)=\langle S_jY_i\rangle,\quad
       L_{ij}=\langle S_iS_j\rangle
$$
均按**给定表后**、带所有实际半径计算，$P_j(i)$ 与自旋 $P_j$ 按是否带参数区分。普通横路记 $\mu_{uv,h}$，绝对时间 $T_i$ 以初始平方半径为总预算。开路、时间和场端的记号由[固定角图](../passage/local.md)与[一枚访问点](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一枚访问点)给出。所有估计可先对每张表截在足够大自由盒，再取极限；若要用于边长 $h^{-A}$ 的实际自由盒，则在各端离壁至少 $h^{-2}$ 时仍然成立，具体见末段。

令 $s$ 是 $m$ 的格距，$m\asymp a_s,\ U\asymp b_s$，固定 $\alpha>0$，称 $r=|i-j|_\infty\ge s^{1+\alpha}$ 为远距，仍限在预定多项式范围。对任意小的 $\zeta>0$ 取 $t\asymp s^{1-\zeta}$。将空间划分成边长 $t$ 的立方体 $I$。在距 $I$ 为 $2t$ 的同边长胞中取 $D$ 上的均匀概率 $z=z_I$，同一方向平移，故每个格点至多在一座辅助胞中。$z$ 是一只软窗，求和前也可取其中单点。以下 $i\in I\cap D'$、$j\in D'$。

## 一枚普通端

有
$$
 \boxed{\begin{aligned}
    K(i,z)&\ge s^{-o(1)}g_t,\qquad P_i(z)\le s^{o(1)}a_t b_t,\\
    P_j(i)+P_j(z)&\le s^{C\zeta+o(1)} m U\,g_r/g_s,\\
    B_i(j,j)&\le s^{o(1)} b_r^2,\qquad
       B_i(u,v)=\tfrac12\int T_i\,d\mu_{uv,h}.
 \end{aligned}}                                                       \tag{1}
$$
先取 $\zeta$，再使所有次幂误差的指数远小于 $\zeta$。由 $2K(i,z)\ge G^0_{\rm 实}(i,z)-m_i m_z$，第一下界由[撤场下界](core.md#可用点)及 $g_t/g_s\gtrsim s^\zeta$ 给出，$G^0_{\rm 实}$ 指含实际半径的撤场点积。$P_i(z)$ 按带场的二荷和普通腿上盖，$B_i(j,j)$ 按两条指定直配逐路撤场后付出零场二荷词。为得中间一行，给 $j$ 作同样的 $t$ 距离辅助窗 $v$，以 $x=i$ 或 $z$，有
$$
 \tfrac12 P_j(x)= B_j(h,x)
       \le 2\frac{m_j}{K(j,v)} B_j(x,v)
           +2\frac{K(j,x)}{K(j,v)} B_j(h,v) .
$$
这是[一枚中间端的换位 (3)](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#通过一个中间端换位)。$B_j(x,v)$ 撤场以后用[两伙伴的角交换 (2)](nearest.md#两根伙伴距离不同时)，沿链**不在 $s$ 截断**，至 $r$ 的所有撤场双荷三点都有各自的分离上盖和普通下界。故至多 $s^{o(1)} b_t g_r$。$K(j,x)$ 至多为撤场的 $s^{o(1)}g_r$，$B_j(h,v)\lesssim s^{o(1)}a_t b_t$。这就给 (1)。$i$ 作普通端时只需 $i\in D$。

## 保留远标记的加权矩

取 $M$ 为充分大的固定整数。记 $N_I=|I|$，对任意 $v_i\ge0,\ \operatorname{Av}_I v_i^2\le1$，置
$$
                 T_v=N_I^{-1}\sum_{i\in I}v_i T_i .
$$
则
$$
       \boxed{\qquad \int T_j T_v^M\,d\mu_{zh,h}
                     \le s^{C_M\zeta+o(1)}m U^{M+1}.\qquad}        \tag{2}
$$
这里只用同一间距的条件磁词上盖，不需 $v$ 在端点集内。

沿用[格胞的最高占据](../enhancement/moat.md#全程的时间与稀疏元组)的分盒。对一个边长 $l\le t$ 子盒 $Q$ 及 $M$ 个互距至少 $l/L$ 的位置，只读 $v\mathbf1_Q$。所有标记包含 $j$，在一根到场的路上作交替切口，放开配偶后至多付
$$
              C_{M,L}s^{o(1)}a_l b_l^{M+1}.
$$
每一处为同号双腿，另有 $z$ 的一根普通腿，场端不另计。$l$ 至少为 $s$ 的某个任意小固定正幂时用[条件图 (2)](core.md#可用点)；更小的 $l$ 用一上估，另付可任意小的固定幂。标记的物理系数及同址重访按[有序切口](../../../ising-to-o-n/work/xy-cft/pulse/tilt.md#真路上的偶数枚切口)，初始半径幂与时间幂恰配。由 Cauchy，$\sum_{i\in Q} v_i/N_I\le C(l/t)^{3/2}$。因此对整档的 $(t/l)^3$ 个格胞求和，分离的贡献至多
$$
        C_{M,L}s^{o(1)} a_t b_t^{M+1}
                          (l/t)^{(3/2-p)M-3-2p} .
$$
未分离部分用下述确定性递推。若从 $v_i T_i$ 归一抽 $M$ 点，分离概率至少一半，则全矩只付二倍分离部分。否则有某个 $l/L$ 级子胞的质量至少为 $c_M$ 倍母胞质量，因近邻对期望数至少为 $1/2$，再以有限个相邻子胞覆盖近邻球。用 $c_M^{-M}$ 倍子胞矩的和支付，系数不读 $L$。取 $M$ 令上式指数为正，再取足够大的固定整数 $L$，容纳取整后得到可和级数。底层按 $T_i\le1$ 和 $\int T_j\,d\mu_{zh,h}\le C$ 即可，底层贡献同样由上式控制。由 $a_t,b_t$ 回到 $m,U$ 即得 (2)。

## 从单枚时间到行的均方

记
$$
            p_{jz}=P_j(z)/(mU),\qquad
        d_{ij}=\frac{\int T_iT_j\,d\mu_{zh,h}}{mU^2}.
$$
这里 $z=z_I$ 对整座 $I$ 固定。用 (2)、$\int T_j\,d\mu_{zh,h}=P_j(z)$ 及二阶对偶，
$$
          \operatorname{Av}_{i\in I} d_{ij}^2
               \le s^{C_M\zeta+o(1)}p_{jz}^{\,2-2/M}.             \tag{3}
$$
若某一对距离满足远距，整胞及 $z$ 只需将距离门槛缩小固定倍。由 (1)，$p_{jz}\le s^{-\alpha+C\zeta+o(1)}$，而且真实 Ward 给 $h\sum_z P_j(z)=2U_j$，这里求和的 $z$ 是单点。每只窗权至多 $C/N_I$，$U_j\le s^{o(1)} U$。因而对固定 $j\in D'$，
$$
   \boxed{\quad
      h m\!\!\sum_{i\in D':\ |i-j|\ge s^{1+\alpha}}
          \left[d_{ij}^2+
                  \left(\frac{P_j(i)}{mU}\right)^2\right]
                               \le C s^{-c(\alpha)} .
       \quad}                                                        \tag{4}
$$
只在给定多项式区域内求和。事实上 (3) 留 $p_{jz}$ 一次求和，$M>2$ 的余幂取最大值，再固定足够小 $\zeta$。第二项直接用 (1) 留一次求和。本步对距离没有按体积支付，用到的是**同一只** $z_I$ 及场端行和。

## 有限盒

有场读数的上盖可逐点用 Ginibre 补到大图。下界 $G_h(i,z)$ 可在全格读再按[带场截断](../passage/local.md)退回，误差可忽略。普通横向核的下界用 $2K=G_h-\langle P_i P_z\rangle_h$ 及同号上盖 $m_i m_z$。撤场路径的上盖则先在更大自由盒中对已撤场的角词用 Ginibre，取全格上盖时中间辅助位置可在原有限盒以外。故对盒内离壁至少 $h^{-2}$ 的读数仍有效。若以 $z$ 读取各点，使用宽两倍的余量即可。所有场端行和仍在本有限盒计算。
