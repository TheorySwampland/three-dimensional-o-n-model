# 保留同号配偶后，换端路在外环的一访

**原格推导，待复核。** 三维最近邻铁磁 XY 在零场自由态的磁化率端点 $\beta_\chi$。取[非零全格距磁极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)。[同场选阶 (8)](../marked/aperture.md#取阶及其实际配对)的误差可以保留一条从小窗到弱端的路和其余所有从小窗到场的路。下面用弱端的原图二点安排一组外环场，在同一场中对此误差的**实际时间积分**取得严格幂降。最后一步尚需控制短时间部分。

取 $Q_s=[-s,s]^3\cap\mathbb Z^3$，有限原格子图在 $Q_{16s}$ 内完整，其余边和振幅可任意削弱。$G$ 是本图零场点积二点，$F$ 为 $Q_{10s}$ 上均匀概率，$x$ 为 $Q_{12s}$ 外任意一点，$X=G(x,F)>0$。$x$ 也可为非负权。取非负纵场 $h$ 支在 $Q_s$，强度任意。写
$$
       g_s=a_s^2=G_\infty(0,se_1),\qquad
       b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle_\infty,\qquad
       \Gamma_s=s^3 b_s,\quad q=2\Delta,\quad \alpha=D_2-q .
$$
下标 $\infty$ 指无场全格，$1<q<D_2<3/2$。取[小接线](../smoothing/pin.md)的指数 $\gamma>1/2$，必要时减小到 $2\gamma<\min(q,3-q)$。令 $V=Q_{8s}\setminus Q_{7s}$。$U$ 是支在 $Q_{6s}\setminus Q_{3s}$ 的任意概率，所有重复标签独立按 $U$ 平均。纵场 $u$ 下的复荷矩为 $C_u$，实色横路 $\mu_{ab,u}$ 的总质量是横核 $K_u(a,b)$，约定同[带场路 (4)–(7)](../wire/field.md)。读完一条路的余振幅用 $p$ 表，场标签和读数也乘实际振幅。

## 外环场与结论

取 $N_0\le N\le s$，$l=\lfloor s/N\rfloor$，$N_0$ 是充分大的固定数。在 $l\mathbb Z^3$ 上取所有与 $V$ 相交的半径 $l$ 盒 $B$，记 $f_B$ 为 $10B$ 上均匀概率。定义
$$
       v=\frac1{N^3 a_s X}\sum_B G(x,f_B) f_B,\qquad u=h+v.
                                                                    \tag{1}
$$
这张场表不依赖 $U$ 或阶数。写 $F_j=C_u(jU)$，$F_0=1$。对 $k\ge1$ 定义
$$
       d\mathcal B_k(\pi)
          = C^p_u((k-1)U)\,d\mu_{xU,u}(\pi),\qquad
       Z_V=T_V(\pi)/\Gamma_s .
$$
$T_V$ 是 $\pi$ 在 $V$ 的绝对时间，未计其余 $k-1$ 条路。对每个固定 $k$ 和 $\epsilon>0$，
$$
 \boxed{\quad
    \int Z_V\,d\mathcal B_k
     \le C_{k,\epsilon}
           \left[N^{\alpha+\epsilon}\frac X{a_s}F_k
                    +N^{-2\gamma}a_s G(x,U) F_{k-2}\right].
       \quad}                                                       \tag{2}
$$
$k=1$ 时略去末项。配偶的原始损失精确满足
$$
  0\le m_u(x) F_k-C_u(x+kU)\le k\mathcal B_k(1).
                                                                    \tag{3}
$$
确实按[同场取阶](../marked/aperture.md#取阶及其实际配对)先给 $x$ 到全场的实路，左差是 $F_k$ 下降量的积分。又 $2m_u(x)F_k\le C_u(x-kU)+C_u(x+kU)$。第一项中 $x$ 接场者恰给第二项，$x$ 直配某一枚 $U$ 时权二，故 $C_u(x-kU)-C_u(x+kU)=2k\mathcal B_k(1)$。若此处先把 $C^p_u((k-1)U)$ 放大回 $F_{k-1}$，就得不到 (2) 首项的 $F_k$。

## 场的大小

选 $2<p_0<3/q$ 使 $\sigma=3(1-1/p_0)>\max(q,2\gamma)$。有
$$
 \begin{aligned}
   &\operatorname{Av}_{Q_{10s}} G(x,i)^{p_0}\le C X^{p_0},
        \qquad
       s^{-3}\sum_i(s^3a_s v_i)^{p_0}\le C,\\
   &a_s v(Q_t(w))\le C(t/s)^\sigma\quad(1\le t\le s),
       \qquad K_u(x,v)\le C X/a_s .
 \end{aligned}                                                     \tag{4}
$$
第一式用[单弱端水平集界 (4)](../marked/aperture.md#由弱端选择窗)。把大盒用固定多个边长 $c s$ 的格块覆盖，取 $c$ 充分小使所需邻域与 $x$ 分离并完整。每块的均值至多 $C X$，例如可只在 $Q_{10s}$ 内用此类块，若还要固定倍放大则在刚超出 $Q_{10s}$ 处用[相叠格块的单点下界](../wire/hard.md#两个入口间的实际二点)把均值传回。第二式用 Jensen 及 $10B$ 有界重数。第三式用 Hölder。末式用 $2K_u\le G$ 和前两式的 Cauchy。特别 $a_s\sum v_i\le C$。每个 $v_i\le C N^{3/p_0}/(s^3a_s)$，由 $f_B$ 的局部平均及第一式得到。因 $3/p_0<3-\Delta$，故 $v_i\lesssim 1/(l^3 a_l)$。$h$ 与这些小盒相距固定倍 $s$，故 [W9 的保护率](../wire/field.md#曲率假设的范围)在所有 $10B$ 上有统一正下界，包括在已删弱外围的余图中。下文所有固定放大倍数均在 $N_0$ 以前选定。

## 先读其余路

将 $\mathcal B_k$ 中其余 $k-1$ 枚 $U$ 各自实际接到 $u$，所得正积分可[交换抽路次序](../tilt/mixed.md#经过许多完整小盒的一条真实场路)。先读这 $k-1$ 条路，测度记为 $\nu$，余振幅为 $p$。固定 $B$，暂限于这批路全避 $L'B$，其中 $L'$ 足以对 $10B$ 用 [W9 的一访及双窗 (5)](../wire/field.md#直接读正场中的一访)。此时
$$
 \frac1{\Gamma_l}\int T_{10B}\,d\mu^p_{xU,u}
       \lesssim g_l^{-1} W_{p,u}(x f_B\mid U f_B)
       \le Cg_l^{-1} G(x,f_B) K_{p,u}(U,f_B).
$$
最后一步先给 $U\to f_B$，第二条横路在任意余图均可撤场并恢复零场图上界。于是放开 $\nu$ 的回避限制后，可在 $B$ 上按 (1) 求和，且
$$
       \int K_{p,u}(U,v)\,d\nu
          \le \int K_{p,u}(U,u)\,d\nu=F_k.
$$
此处保留的是同一场的真实配偶，$v\le u$ 只用于指定末端。故这部分归一时间总量至多
$$
      C\frac{N^3\Gamma_l a_s X}{\Gamma_s g_l}F_k
         \le C_\epsilon N^{\alpha+\epsilon}\frac X{a_s}F_k .
$$
用到了 $N^3 l^3\asymp s^3$ 和 $b_l/g_l$ 的正规变化。$k=1$ 时到此已完成证明。

## 先读到弱端的路

对至少一条附加路碰 $L'B$ 的部分，先给整条 $\pi$。在它的任意余图中，从 $U$ 到 $u$ 的单条实路碰 $L'B$ 的质量至多
$$
                              C a_s N^{-2\gamma}.                   \tag{5}
$$
末端为 $h$ 时先撤去 $v$，按[共同自由点及两侧小接线](../marked/aperture.md#保留完整小盒)即可，因 $U,h$ 均距 $B$ 至少固定倍 $s$。

末端为 $v$ 时可逐路撤去全部场。令 $w\in\operatorname{supp}U$，末端为 $z$。当 $z$ 离盒心至多 $C_0l$ 时，直接用 $G_\infty(w,z)\lesssim g_s$ 和 (4)，合计至多 $C a_s N^{-\sigma}$。对其余点按到盒心距离 $t\asymp |z-\xi_B|_\infty$ 分二进档，$C_0$ 固定充分大。由[触及硬盒](../winding/replace.md#实际触及)及[同汇点次乘性](../../switch/visit/bridge.md#软二矩)，两侧分别用半径固定倍 $s,t$ 的接线和各自普通一臂，上界为
$$
             C a_s a_t (l/s)^\gamma(l/t)^\gamma.
$$
这里最大档为 $O(s)$。按 (4) 的 $v$ 质量求和，因 $\sigma>\Delta+\gamma$，即得 (5)。整个比较在撤场后的零场读数上补边，未把削弱图的原路径权逐路放大到完整图。

在 $\pi$ 后指定一条碰 $L'B$ 的附加路先读，其余各路合计至多 $F_{k-2}$。由 (5)，给定 $\pi$ 后的附加路质量至多 $C_k a_s N^{-2\gamma}F_{k-2}$。乘回 $T_{10B}(\pi)$ 并对 $B$ 求和，使用有界重数及
$$
     \int T_{Q_{9s}}\,d\mu_{xU,u}
        \le \int T_{Q_{9s}}\,d\mu_{xU,0}
        \lesssim \Gamma_s G(x,U).
$$
末步把 $Q_{9s}$ 用有限多个足够小的固定比例格块覆盖，逐块用[双弱端的一访上界 (1)](../wire/pair.md#结论)。两端允许在格块内，故对 $U$ 毋须密度界。得到 (2) 末项。

## 选阶时的幅度

若 $F_j>0$ 且 $F_{k-i}\le (Y/a_s)^i F_k$ 对 $i=1,2$ 中不超过 $k$ 者成立，$Y\ge1$，则由 (2) 有
$$
       \frac{a_s}{F_k}\int Z_V\,d\mathcal B_k
          \le C_{k,\epsilon}
                \left[N^{\alpha+\epsilon}X
                      +Y^2 N^{-2\gamma}G(x,U)\right].
$$
先指定 $Y$，取 $N$ 与 $Y^{2/(2\gamma+\alpha)}$ 同阶，再按 (1) 造场、选择 $k$。若 $N\le s$，则对任意
$$
                  \frac{2\alpha}{2\gamma+\alpha}<\rho<1
$$
有
$$
 \boxed{\qquad
       \frac{a_s}{F_k}\int Z_V\,d\mathcal B_k
                   \le C_{k,\rho}Y^\rho [X+G(x,U)] .
       \qquad}                                                     \tag{6}
$$
门槛严格低于 $2/3$。$G(x,U)$ 可能大于 $X$，必须保留。没有 $Z_V$ 时，直接用 $F_{k-1}$ 只给 $Y G(x,U)$，尚不能把 (6) 的幂用于全部 $\mathcal B_k(1)$。
