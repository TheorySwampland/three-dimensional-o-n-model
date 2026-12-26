# 一层真实正场的指定荷投影

**原格推导，待复核。** 使用[大荷投影](projection.md)的三维临界 XY 及 W，$R,T$ 是无界柱曲率纪录，$q\asymp T$、$E\le C_0 q/R$，$r=\lfloor R/\sqrt q\rfloor$。在同一层选任意概率 $f$ 和 $\eta>0$，令
$$
     Z_f=\sum_x f_x z_x,\qquad
     V=\exp(\eta\Re Z_f),\qquad
     F_q=\sum_{j\ge0}\frac{(\eta/2)^{q+2j}}{(q+j)!j!}
                         Z_f^{q+j}\overline{Z_f}^{\,j} .
$$
$F_q$ 是 $V$ 的整体角荷 $q$ 部分，允许所有反号项。仍记
$$
     V_R(E,F_q)=\|\Pi(E)F_q\psi_0\|_2/\|F_q\psi_0\|_2 .
$$
这里只用一次实场。系数由物理指数给定，$f$ 也可依赖 $R,q$。

## 剂量范围

取 $w=W_{\lfloor\lfloor R/2\rfloor/8\rfloor}$，$w\le\epsilon_0 a_s$、$s\le\lfloor R/2\rfloor/1000$。固定 $0<\alpha<D_2-2\Delta$，记
$$
                 B_q=w\min\{1,(r/s)^\alpha\}.
$$
则有
$$
  \boxed{\qquad
    \eta B_q\le C_1 q\quad\Longrightarrow\quad
      V_R(E,F_q)\le
                [C B_q\max\{a_r^{-1},\eta/q\}]^q .
        \qquad}                                                     \tag{1}
$$
常数也可依赖 $C_1$。若 $f$ 只用 $N$ 个点，$a_r$ 可以换成 $\max\{a_r,\sqrt{q/(N+q)}\}$。

在[齐次磁化单侧输入](projection.md#结论) $M(h_j)\lesssim a_j$ 于 $j=\lfloor R/T^{1/3}\rfloor$ 成立时，取 $s\asymp j$。于是
$$
     \eta\le C_2 q/a_r
          \quad\Longrightarrow\quad
        V_R(E,F_q)\le(C_\nu T^{-\nu})^q
              \qquad \big(0<\nu<(D_2-\Delta)/6\big).
$$
即使加大到 $\eta w\le q T^{\alpha/6-\epsilon}$，$0<\epsilon<\alpha/6$，上式仍有任意 $0<\nu<\epsilon$。这里不需要假设单层的自身增压很小，且分母只用该荷的真实范数。与[有限时段的正场](../../large-charge/pulse.md)相比，允许的场只在一层，范围只通过总剂量指定。

## 一张硬层下的分子

取时间 $R$ 层全正，$v$ 为其诱导的场。时间零放 $u=\eta f$。以 $\pi$ 为无限长柱一层的真空律，$D=\mathbb E_\pi V$。把两组场的相对角改为 $\varphi$，则
$$
    \frac{\langle F_q\rangle_v}{\langle V\rangle_v}
           =[e^{\mathrm i q\varphi}]\,
                  \mathbb E_{u+v}\cos(\varphi)^{\mathscr N}
           \le \Pr_{u+v}(\mathscr N\ge q) .
$$
这里 $\mathscr N$ 为单份实色配对的两组间路数。等式先在无限柱中用时间 $R$ 层上的有限场 $v$ 计算，末了取全正极限。全正极限的内侧也可以直接用相邻层诱导场计算角比。给定路数后的系数是相应个数的公平符号之和取值 $q$ 的概率。利用[一侧撤场 (1)–(3)](terminal.md#一侧撤场)，右侧至多为
$$
                     \frac{\eta^q}{q!} C_v(f^q)
                           \le (C\eta B_q/q)^q .
$$
由[两组场的压强上界](../../large-charge/casimir.md#加三组场)，
$$
         \langle V\rangle_v/D\le e^{2\log(2)\,T(u,v)}.
$$
若 $\eta B_q\le C_1 q$，则 $T(u,v)\lesssim q$，这是[一次矩 (4)](terminal.md#只在一张薄层施加软场)，也可直接在该文 (2) 取 $k=q$。故
$$
                     \langle F_q\rangle_v\le D (C\eta B_q/q)^q .       \tag{2}
$$
$F_q$ 为非负系数的 Fourier 级数，绝对收敛。虽含反号腿，[给定一张硬层](projection.md#只读一张硬层)的模上界对此仍成立。由条件期望和 (2)，
$$
                 \|\Pi(E)F_q\psi_0\|_2
                         \le e^{RE} D (C\eta B_q/q)^q .
$$

## 同层分母

置 $A_r=a_r$ 或在稀疏情形用 (1) 后的较大者。下面证明
$$
             \boxed{\quad
        \|F_q\psi_0\|_2\ge D [c\min(1,\eta A_r/q)]^q .
                 \quad}                                             \tag{3}
$$
在真空律同一层上放两份场 $u$，相对角为 $\varphi$。混合矩及其曲率为
$$
    B(\varphi)=\mathbb E_\pi e^{2\eta\cos(\varphi/2)\Re Z_f},
     \qquad t=-\partial_\varphi^2\log B(0)
          =\tfrac12\eta\sum_i f_i m_i(2u) .
$$
$m_i(2u)$ 指只在这一层放 $2u$ 后的纵向磁化。旋转不变性给 $[e^{\mathrm i q\varphi}] B=\|F_q\psi_0\|_2^2$。零荷系数至少为 $D^2$。

若 $t\ge q$，由[固定比例荷区的鞍点比较](../../large-charge/terminal.md#鞍点余项在原点的二阶消失)，第 $q$ 系数至少为第零系数的 $e^{-Cq}$ 倍。具体地，令 $L(y)=\log[B(-\mathrm i y)/B(0)]$。由[两组角分解](../../lee/phase/angle.md)，对每个参数 $p\le1/2$，
$$
      \partial_y\log(1-p+p\cosh y)
             =\frac{p\sinh y}{1-p+p\cosh y}\ge 2p\tanh(y/2).
$$
故 $L'(2)\ge 2t\tanh(1)>t$。在 $[0,2]$ 取 $L'(y)=q$ 的鞍点，第 $q$ 系数与第零系数之比至少为 $c\exp[L(y)-qy]\ge c e^{-2q}$，因两处的鞍点余项均有固定上下界。这里 $t\ge q\to\infty$。有限柱上允许场支撑相交，令时间长度趋无穷得到上述同层公式。

若 $t<q$，由对数配分凸性，$\log D\le\eta\sum_i f_i m_i(2u)=2t<2q$。保留 $F_q$ 的 $j=0$ 项，因真空 Fourier 矩非负，各项在二次型中的交叉项均非负。由[整层范数下界](norm.md)及稀疏版本，
$$
    \|F_q\psi_0\|_2
       \ge (\eta/2)^q\|Z_f^q\psi_0\|_2/q!
       \ge (c\eta A_r/q)^q .
$$
两种情况合并得到 (3)，与分子界合用即得 (1)。

本页仍未控制让所有 $u_i$ 趋于无穷的固定硬端。在总剂量远过 $q/B_q$ 时，即使 $\Pi(E)$ 包含许多低能荷态，(1) 也不给这些态与正场向量之间的反向比较。
