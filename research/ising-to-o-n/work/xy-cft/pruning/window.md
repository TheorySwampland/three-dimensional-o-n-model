# 用一端完整的普通桥检验一荷硬端

**条件推导，待复核。** 取三维最近邻自由 XY 于 $\beta_\chi$，假设[非零磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。采用[场路的预删 (3)](field.md#一荷硬端的费用)的 $G,F_s,a_s,M_1(s)$，取[二荷单位](../wire/field.md#直接读正场中的一访) $\Gamma_s=s^3 b_s$。以下只检验零场普通桥，其中一端是完整内窗，外端允许任意弱。

## 检验

在 $Q_{4s}$ 内保留全部顶点、内部格边和单位振幅，外部允许任意删弱。$x\notin Q_{3s}$，$F_s$ 是 $Q_{3s}$ 上均匀概率，$f$ 是 $Q_{\lfloor s/10\rfloor}$ 上均匀概率。记
$$
 A=Q_{2s}\setminus Q_{\lfloor3s/2\rfloor},\qquad
 P_s(t)=\sup_{G,x}\frac{2}{G(x,f)}\int e^{-t T_A/\Gamma_s}\,d\mu_{xf,0}
                         \qquad(t\ge0).
$$
这里 $\mu$ 是单分量实际横路，$2\mu_{xf,0}(1)=G(x,f)$。只取 $G(x,f)>0$ 的图。存在固定的 $0<\eta<1$ 及 $C$，对一切充分大的 $s$ 有
$$
    \boxed{\quad
       M_1(s)\le C(1+t)+C P_s(t) M_1(\lfloor\eta s\rfloor).
       \quad}                                                       \tag{1}
$$
特别地，只要有固定 $t$ 使 $\limsup_s P_s(t)<1/C$ 即可闭合。在上述 W、H 下，
$$
   \boxed{\quad
       \lim_{t\to\infty}\limsup_{s\to\infty}P_s(t)=0
       \quad\Longleftrightarrow\quad
       \sup_s M_1(s)<\infty
       \quad\Longleftrightarrow\quad
       \sup_s\Lambda_L(s)<\infty
       \quad\Longleftrightarrow\quad \mathrm U .
       \quad}                                                       \tag{2}
$$
$L$ 为充分大的固定数，$\mathrm U$ 为[固定剂量正场环检验](../winding/replace.md#正场混合压强与任意多同号腿的硬端替换)。左端是**相对**无零原子，与用 $\mathbf1_{\{T_A\le u\Gamma_s\}}$ 代替指数、随后送 $u\downarrow0$ 等价。尚未在 W、H 下独立证明这些条件。

## 在外带预删

令有限非负纵场 $h$ 支在 $Q_s$，取 $\pi=\mu_{xh,h}$，$\pi(1)=m_h(x)$。先有
$$
                   \int T_A\,d\pi
                     \lesssim \Gamma_s\,G(x,F_s)/a_s .             \tag{3}
$$
确实用固定个边长 $l\asymp s$ 的格块 $Q$ 覆盖 $A$，取 $l/s$ 足够小，使[任意弱腿到实际全场 (7)](../wire/field.md#任意弱腿到实际全场)所需的完整邻域都在 $Q_{3s}\setminus Q_s$ 内，场路保护由 H 给出。对每块的均匀概率 $f_Q$ 有
$$
    \Gamma_l^{-1}\int T_Q\,d\pi
       \lesssim m_h(f_Q) K_h(x,f_Q)/a_l^2
       \lesssim G(x,F_s)/a_s.
$$
末步用[全正一臂](../crown.md#一片正场的反射代价)、逐路撤场及 $f_Q\lesssim F_s$。固定倍率下 $\Gamma_l\asymp\Gamma_s$。

取时间剂量 $v=t\mathbf1_A/\Gamma_s$，用 $1-e^{-z}\le z$ 及 (3)，得到
$$
          m_h(x)\le CtG(x,F_s)/a_s+\int e^{-v\cdot T}d\pi.         \tag{4}
$$
沿 $\partial Q_{\lfloor5s/4\rfloor}$ 以固定多座半径 $r=\lfloor\eta s\rfloor$ 的盒 $J$ 覆盖。$\eta>0$ 充分小，确保每个 $J$ 对 $h,v$ 的间隙都符合[预删后的一荷费用 (3)](field.md#一荷硬端的费用)，各盒的 $F_{r,J}$ 指同心三倍盒的均匀概率。每条目标路必碰其中某个 $J$，故
$$
       \int e^{-v\cdot T}d\pi
        \le C\frac{M_1(r)}{a_r}
               \sum_J\int e^{-v\cdot T}d\mu_{x F_{r,J},0}.         \tag{5}
$$
这里是在换成一枚普通端之后才撤去纵场。各个盒分别保留自己的完整邻域，未要求一次预删保护一整张分隔层。

## 向中心移动完整窗

写 $B(g)=\int e^{-v\cdot T}d\mu_{xg,0}$。对任一上述 $J$，
$$
                               B(F_{r,J})\lesssim B(f).             \tag{6}
$$
为证此式，在 $Q_{\lfloor 11s/8\rfloor}$ 中取边长 $d=\lfloor c s\rfloor$ 的小格块。$c$ 固定充分小，保证给任一小格块作所需的固定倍放大后仍不触 $A$。相邻两块 $P,Q$ 的并落在边长 $3d$ 的格块中。按[真空远删保护 (3)](../fractal/protect.md#先读一条普通桥)，保留这个并的足够大邻域完整。在每一份保留图上，按[完整窗的单点下界 (2)](../arm/point.md#固定起点只增加一个三点项)，有
$$
               G^{q'}(x,f_P)\le C G^{q'}(x,f_Q),
$$
$f_P,f_Q$ 指各块均匀概率。放开保护，再按远删公式得到 $B(f_P)\le C' B(f_Q)$。可再缩小 $c$，以有界多块覆盖每一个 $F_{r,J}$，从每块经有界步走到 $f$ 内一块。固定比例下各处概率的密度损失都有界，证得 (6)。这一证明允许每一步各自使用不同的局部保护事件。

代入 (5)，用 $B(f)\le P_s(t)G(x,f)/2$、$f\lesssim F_s$ 和 $a_r\gtrsim a_s$，再代入 (4) 及送 $h$ 至硬端，即为 (1)。

## 反向与缺口

若 (1) 中末项的系数在充分大 $s$ 时小于某个固定 $\theta<1$，有限多个有界半径的 $M_1$ 均有限，逐半径归纳即得一致上界。由[两条路换端](transfer.md)及[从命中常数到固定剂量 (3)](../screening/layer.md#固定剂量和反向)，这给出 (2) 向右的蕴含。

反之，有 $\mathrm U$ 时，[相对下尾 (4)](../screening/time.md#反向的相对时间估计)可用于本页 $A$。具体在该证明的逐层选择中直接取半径介于 $13s/8$ 至 $15s/8$ 的各层。仍有 $\gtrsim s/r'$ 层，全部所需扩大盒都在 $A$ 内，端点分居两侧。这给
$$
         \frac{2}{G(x,f)}\int e^{-T_A/\Gamma_{r'}}d\mu_{xf,0}
                        \le \exp(-c s/r')
$$
对充分大的 $r'$ 及 $s/r'$ 成立。固定大整数 $N$，令 $r'=\lfloor s/N\rfloor$，则 $\Gamma_s/\Gamma_{r'}$ 有只依赖 $N$ 的上界，故先选 $N$ 再选 $t$ 即得 (2) 左端。

[完整窗单端正锥 (2)](../arm/weakcone.md#结论)允许各档只选一个方向，但要求观测集一直延至端点附近。这里 $f$ 与 $A$ 留有固定正间隙，不能把该文的内半径误差送至零。[未动管内的一访下界 (1)](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)结合[时间上矩](../wire/pair.md#结论)可使 $P_s(t)$ 在大 $t$ 下离开一，尚不保证越过 (1) 的固定门槛。
