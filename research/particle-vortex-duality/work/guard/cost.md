# 将正场屏蔽的柱曲率代价保持在多项式内

**研究推导，待复核。** 三维临界最近邻自由 XY，使用[任意磁盒和的记号](chord.md)。本页不假设标准柱曲率一致有界。对 $u\ge1$ 置
$$
         B(u)=1+\max_{1\le r\le \lceil u\rceil}\mathcal T_r .
$$
对固定充分大的几何常数 $C_0$，取 $s$ 充分大，$h=H_s$，设
$$
       B_s=B(C_0s),\qquad
       r=\left\lfloor\frac{c_0s}{B_s}\right\rfloor,\qquad
       b_s=\frac{H_s}{H_r\sqrt{L_r} B_s\log(2+s)} ,
$$
其中 $c_0>0$ 是充分小的几何常数，要求 $r$ 至少是充分大的常数。对任意 $R\ge C_0s$，令 $\delta_R$ 为[条件穿越比较](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#正交端的同号比)所用的第二色两硬端同号异号配分差除以和。即在完整自由 $Q_{8R}$，端点集 $Q_R,\partial Q_{8R}$，第一轴场 $w=h\mathbf1_{Q_{6R}\setminus Q_{2R}}$。则
$$
 \boxed{\quad
        \delta_R\le\frac{C B(C_0 R)s}{R b_s}.
      \quad}                                                       \tag{1}
$$
因此只要 $R b_s/s\ge C_1B(C_0R)$，取 $C_1$ 充分大，就有 $m_T(H_s)\ge c/R$。也得到能用于给定外侧绝对值及第二色开闭的单块穿越界。这里的结论针对完整内盒和全格，未对自由侧壁使用无柱界的容量估计。

## 一份曲率费用的局部响应

在一个贯穿上的中间点，取 $D$ 为以该点为心、半径 $\lfloor s/16\rfloor$ 的盒，读数和末边补开留在外一圈的盒里。令 $f=H_s\mathbf1_{Q_r}$，坐标相对中间点。所需局部比较图先将 $D$ 外沿钉正，在 $D$ 加第一轴场 $w$。在中心 $Q_r$ 上有
$$
       m_i\le C\sqrt{B_s} a_s+C H_s X_s
            \le C'\sqrt{B_s}\,(r/s)^{1/2} a_r
            \le \eta a_r .
$$
首步用[标准柱的全体积一臂界](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，只需距外沿的一小部分作半径。次步用[滑动红外界](../../../ising-to-o-n/work/infrared/scale.md)，最后取 $c_0$ 充分小使 $\eta$ 合用。

故[在完整图中放线](chord.md#在完整图上先放两色)的 (3)–(5) 全部成立，(5) 下界保留为 $cH_s/(H_r\sqrt{L_r})$。确实只须使外沿磁化对 $a_r$ 充分小。把线按 $1/(a_r\sqrt{L_r})$ 计权时，对已有场的相对角代价至多 $\eta$，所以无需为这一次转角支付增长的柱界。

在小盒挖去已知路径后，将路径钉正，诱导场 $u$ 与 $f$ 作[截断接触估计](dose.md#接触簇的体积先截断)。其中[二窗接触 (1)](port.md#二窗估计)右侧多一倍数 $C B_s$。该证明只在给定已用完整分量后，估计剩余 $u$ 到固定比例外沿的角响应时用一次柱界。由[曲率分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)，所有所需柱半径至多为 $C_0s$。因此该处二阶单簇对数上界为 $C B_s\log(2+s)$ 乘一阶量。截断证明内同簇三次体窗矩只用 $G_\infty(f,f)\le C H_s^2r^3 X_r\le C$，异簇部分仍以一阶量的平方为上界。于是[每段接触的条件截断均值](chord.md#从局部接触到指数)至少为 $c b_s$。若 (5) 的主要贡献来自路点本身，用 $c\min(1,H_s/(H_r\sqrt{L_r}))$ 即够。

## 只数正交图中的奇偶

两组端先放有限第二轴正场 $u_0,v_0$。用[正交图](../../../ising-to-o-n/work/xy-cft/smoothing/orthogonal.md)的记号，$N$ 为直接由一端配到另一端的路径数，$S$ 为连到第二轴固定号的簇上全部 $w$ 质量。只用
$$
               E_\perp S\le C B(C_0R),\qquad E_\perp N\le C B(C_0R) .    \tag{2}
$$
第一式是同页的 (2)，因 $w$ 与端点有固定比例间隙。第二式先看把全部场对齐后的表。此时 $N$ 的各阶下降阶乘矩至多为 $T_0^k$，其中 $T_0=K_{u_0+v_0}(u_0,v_0)\le C B(C_0R)$。事实上按次序标出 $k$ 条不同的路，每抽掉一条，下一条的总强度为带余振幅的两标签横色核，先撤去 $w$，再用两端相位单调性恢复振幅，每次至多付 $T_0$。所以 $E_{\rm aligned}e^N\le e^{(e-1)T_0}$。正交配对相当于在同向配对中条件化在没有 $u_0+v_0$ 到 $w$ 的直接配偶，归一可能增大 $4^{C B(C_0R)}$，见[测度比较](../../../ising-to-o-n/work/xy-cft/smoothing/orthogonal.md#测度比较)。故
$$
            E_\perp N\le\log E_\perp e^N
                         \le C B(C_0R)+(e-1)T_0 .
$$
这次只用该比值的对数。仍可在正交图中标出一条路径，并给定它与余振幅，使用仅保留 $w$ 的余图及末边补开。上述条件估计逐段作用于至少 $cR/s$ 个互离大盒，得到
$$
      E_\perp[N\mathbf1_{\{S<t\}}]\le e^{-t}E_\perp N,
                        \qquad t=c'Rb_s/s
$$
其中 $c'>0$ 充分小。该步直接对标路的强度积分，具体同[沿路累积](dose.md#沿路累积)。故
$$
        \Pr_\perp(N\text{ 为奇})
             \le E_\perp[N\mathbf1_{\{S<t\}}]+\Pr_\perp(S\ge t)
             \le C B(C_0R)(e^{-t}+1/t) .
$$
异号配分与同号配分的比为 $E_\perp(-1)^N$，因而 $\delta_R$ 至多为上述概率的两倍。送硬端得到 (1)，再用[单块到指数](../../../ising-to-o-n/work/xy-cft/smoothing/mass.md#从有限盒到指数)。关键是保持在正交图中直至取得小穿越概率，只在指数矩取对数时使用同向两端横色核，从而避开 $4^{CB(C_0R)}$ 的费用。

## 两个应用

由 $X_s/X_r\le C(s/r)^2$，有
$$
                  b_s^{-1}\le C B_s^{7/2}
                                   \sqrt{L_r}\log(2+s).
$$
故若 $B(s)=s^{o(1)}$ 且 $X_s=s^{p+o(1)}$ 对某一 $p>1$ 成立，则 $r=s^{1-o(1)}$、$L_r=s^{o(1)}$。对每个 $\epsilon>0$，取 $R=\lceil s^{1+\epsilon}\rceil$ 即可使 (1) 趋零。反向用[无柱界的正场质量上界](../mass/perpendicular.md) $m_T(h)^3\le ChM(h)$，由[有限尺度状态方程](../../../ising-to-o-n/work/lee/equation.md#两个方向的比较) $H_sM(H_s)\le C\sqrt{B_s}s^{-3}$。因此
$$
  \boxed{\qquad
      \mathcal T_s=s^{o(1)},\quad X_s=s^{p+o(1)}
                \quad\Longrightarrow\quad
           \lim_{h\downarrow0}\frac{\log m_T(h)}{\log h}
                        =\frac2{3+p}.
       \qquad}                                                      \tag{3}
$$
临界时 $p>1$ 由[严格三半增长](../../../ising-to-o-n/work/xy-cft/axis/strict.md)自动满足。只假设 $\mathcal T_s=s^{o(1)}$ 而无 $p$ 时，按同一下界和 $L_r\le Cr/\sqrt{X_r}$，仍得
$$
             s\,m_T(H_s)\ge s^{-1/8+\delta/4-o(1)},
$$
其中 $\delta>0$ 是该文的严格增益。

若 $B(s)\le C\log^\gamma(2+s)$，$\gamma\ge0$，且 $X_v/X_u\ge c(v/u)^{1+\sigma}$ 对 $v\ge u\ge1$ 成立，$\sigma>0$，则 $L_r\le C'$。在 (1) 取 $R$ 为充分大常数乘
$$
                     s\log^{1+9\gamma/2}(2+s)
$$
的上整即可。这里 $\gamma=0$ 恢复[有界柱下的单对数](chord.md)。尚未证明自由临界柱的次幂条件。
