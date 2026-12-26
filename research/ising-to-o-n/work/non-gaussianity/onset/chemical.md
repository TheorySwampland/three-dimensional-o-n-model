# 用同尺度的化学势控制实磁窗零点的尾部

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限 $\pi$。[平移不变态分类](../../continuity/sphere.md)给 $m_*=0$。本文的 $g(\mu)$ 专指固定内平面、一个格轴方向的化学势体增压。仍以 $X_R$ 记普通磁二点盒和，点积或实轴的常数差吸收到比较常数中。以下把[同尺度增压比](../../../../phase-diagram/work/response/ratio.md)的单次实场检验换成整张零点表的估计。第一部分不用 W。

## 结论

给定非负实窗 $f_R$，支在边长至多 $C_0 R$ 的盒内，满足
$$
       M_R=\sum_i f_R(i)s_i^1,\qquad
       \pi M_R^2=1,\qquad
       \max_i f_R(i)\le C_0/\sqrt{R^3X_R} .
$$
包括固定非零非负光滑体窗和常数盒窗的方差归一版本。用[实窗虚根](../continuation/response/ising.md#固定空间分块的双层窗口)的倒数平方权 $p_j=p_{R,j}$，
$$
  \pi e^{t M_R}=\prod_{j\ge1}(1+p_j t^2/2),\qquad
       p_1\ge p_2\ge\cdots,\qquad \sum p_j=1,\quad
       \sum p_j^2=d_R=1-\pi M_R^4/3.
$$
每个固定窗内 $M_R$ 有界，配分是指数型整函数，[锥无零性](../../continuity/cone-source.md)由局部一致收敛保留，所以相反根合并后没有额外的高斯因子。

存在常数 $C,C_1>0$，对任意整数 $1\le l\le R$ 和任意实数 $k\ge1$ 有
$$
     \boxed{\qquad
        \sum_{j>k} p_j
            \ \le\ \sum_{p_j\le 1/k}p_j
            \ \le\ C\left[\frac{X_l}{X_R}
                         +\frac{R^3g(C_1/l)}{k}\right] .
           \qquad}                                                   \tag{1}
$$
因此若在一列半径上
$$
           X_l/X_R\le C_2(l/R)^\gamma,\qquad
                           1\le l\le R,\quad\gamma>0 ,
$$
则有固定 $C_3,c>0$ 使
$$
  \boxed{\qquad
       d_R R^3 g(C_3/R)\ge c,\qquad R d_R\longrightarrow\infty .
         \qquad}                                                     \tag{2}
$$
特别是[宽二荷纪录](../twoplane/regular.md#结论) $3/2<\rho<3$ 给 $\gamma=3-\rho$，取固定纪录常数即可。若在所用纪录的某条无穷子列上有 $R^3g(C_3/R)$ 有界，即得[自身方差归一的四阶严格亏损](../continuation/decay/one.md)。还不知道该量是否有这样的子列。

## 增压费用与任意阶截断

令 $P(h)$ 是齐次实场的体增压，$\Sigma(h)$ 为互补表面压强。由[条带估计 (1)](../../../../phase-diagram/work/response/stripe.md#结论)及盒内归一前的磁二阶矩上界，
$$
        P(h)\le C h^2 X_l+\frac{C}{l}\Sigma(h/2) .
$$
事实上盒配分只留每对实窗虚根的二次上界，边长 $l$ 的盒的磁方差至多 $C l^3X_l$。用[表面压强对偶上界 (1)](../../../../phase-diagram/work/rootwave/upper.md#有限盒和体极限)于 $\mu=C_1/l$，取固定 $C_1$ 足够大。因为 $P(h/2)\le P(h)$，吸收一半得到
$$
              P(h)\le C'\big[h^2 X_l+g(C_1/l)\big]
                                \qquad(h\ge0).                       \tag{3}
$$
对于单窗，由零场非负矩将系数放大到包含它的整盒常数场，再用[实窗棋盘](../../../../phase-diagram/work/neutrality/divide.md#盒内变更强度)，所以
$$
       \log\pi e^{tM_R}
          \le C R^3 P(C|t|/\sqrt{R^3X_R})
          \le C'\left[t^2\frac{X_l}{X_R}+R^3 g(C_1/l)\right].        \tag{4}
$$
反过来，取 $t^2=2k$，每项 $p_j\le1/k$ 都贡献至少 $kp_j/2$。又 $p_j\le1/j$，这就给出 (1)。

选择 $l=\lfloor\epsilon R\rfloor$，先固定足够小的 $\epsilon$ 使 (1) 第一项至多 $1/4$，再取 $C_3=2C_1/\epsilon$，用 $g$ 在正半轴递增。令 $a=R^3 g(C_3/R)$。用 $k=1$ 时全质量是一，故 $a\gtrsim1$。取 $k=\lceil4Ca\rceil$，有 $\sum_{j\le k}p_j\ge1/2$。Cauchy 给 $d_R\ge1/(4k)$。由[零磁化时的刚度](../../uniform-phase-diagram/ordering/stiffness.md#结论)，$g(\mu)=o(\mu^2)$，故 $a=o(R)$，得 (2)。

同一证明给出 $k_R=o(R)$ 使 $\sum_{j>k_R}p_j\to0$。只须对 $l/R$ 取一列缓慢趋零的数，使 $R^3g(C_1/l)=o(R)$，再选 $1+R^3g(C_1/l)\ll k_R\ll R$，这里 $\ll$ 表比值趋零。若有 $\zeta\ge2$ 使 $g(\mu)\le C\mu^\zeta$，则
$$
          \sum_{j>k}p_j\le C'
                  (R^{3-\zeta}/k)^{\gamma/(\gamma+\zeta)}
                         \qquad (1\le k\le R^3).
$$
在右端的底小于一时取 $l$ 为 $R(R^{3-\zeta}/k)^{1/(\gamma+\zeta)}$ 向上取整。由 (2) 已知 $\zeta\le3$，这里未证明 $\zeta>2$。

## 极点剖面中的四次指数

现在沿同一纪录列假设 $d_R\to0$，并令
$$
       \frac{p_{R,j}}{\sqrt{d_R}}\longrightarrow a_j,\qquad
       D_*=\limsup_R d_R R^3 g(C_3/R).
$$
若 $D_*<\infty$，则有
$$
    \boxed{\qquad
             1-\sum_{j\ge1}a_j^2\ \ge\ c'/D_* >0 .
            \qquad}                                                  \tag{5}
$$
确实对任意固定 $m$，前 $m$ 个 $p_j$ 合计至多 $\sqrt{m d_R}=o(1)$。上段 $k=\lceil4Ca\rceil$ 至多是 $C'' a$，$m<j\le k$ 中的质量仍至少 $1/2-o(1)$。其平方和除以 $d_R$ 至少为 $(1/4-o(1))/(C'' a d_R)$。先送 $R$ 再送 $m$ 即得。

例如可积二荷纪录的[主磁窗](../continuation/weight/apply.md#主窗的收敛)中，协方差主特征值与 $X_R$ 可比，正单位主向量各点至多为 $C R^{-3/2}$，故上述窗条件成立。于是在[双层压强](../harmonic/terminal.md)的共同子列上，若另有 $D_*<\infty$，主模剖面满足
$$
         {\cal L}(u)\le \exp(-c'|u|^4/(8D_*)).
$$
这直接用[磁根乘积中的剖面式](../continuation/response/ising.md#固定空间分块的双层窗口)，因各个单根的补偿因子均至多一。若反而有 $\sum a_j^2=1$，则 $d_R R^3g(C_3/R)$ 必趋于无穷，否则再取一条有界子列即冲突。此处分支不排除 $d_R\to0$。
