# 物理恒磁源在零点的二次项和三种极限

**研究推导，待复核。** 固定原齐次 GG 的 $e,d,\kappa$ 和共同质量中心，$c_e=e/(2\pi)$。采用[物理恒源压强](../convex/constant.md#结论)的 $G_N,G$，及磁密度代价 $A_N,A$。用 $U_{N,t\pm}$ 表[定层的动能单位零动量留数](../current/zone.md#结论)，$w_{t\pm}$ 表[连续磁通的零质量原子](../current/coulomb.md#结论)。三种次序都先逐层送体积。

## 结论

有一个随质量不减且右连续的 $W(t)\in[0,1]$，使
$$
 \begin{aligned}
      G(t,H)&=\tfrac12 c_e^2 W(t)|H|^2+o_t(|H|^2),\\
      z_H&=c_e^2 W(t)H+o_t(|H|)\qquad(z_H\in\partial_H G(t,H)),\\
      c_e^2 W(t)&=\inf_{H\ne0}2G(t,H)/|H|^2 .
 \end{aligned}                                                       \tag{1}
$$
首两式在 $H\to0$ 时成立。对每一条固定射线单独取下确界也是同一个数。对所有 $t_N\to t$，
$$
        \boxed{\qquad
      0\le\limsup_N U_{N,t_N+}
             \le w_{t+}\le W(t)\le1 .
        \qquad}                                                      \tag{2}
$$
具体说，先在格上送波长所得的量受先去格距的长波二点控制。后者又受先去格距的恒源二次项控制。此处 $W(t)$ 专指**连续恒源的二次项**，与定层的全频下界 $W_{N,t\pm}$ 不同。

## 平行四边形

固定 $t$ 略去。由[物理恒源的二阶差分 (5)](../convex/constant.md#导数与平台)，
$$
 G(H+K)+G(H-K)-2G(H)\ge2G(K).
$$
按[整数增幅 (3)](moderate.md#整数增幅)，$Q(H)=\lim_{r\downarrow0}2G(rH)/r^2$ 存在并等于在所有 $r>0$ 上的下确界。确实固定任意较大振幅即给上极限界，反向用下确界。各 $2G(r\,\cdot)/r^2$ 非负、凸，有共同二次上界。因此紧集内共同 Lipschitz，收敛局部一致。$Q$ 二次齐次，满足同一个差分不等式。把 $H,K$ 换成 $(H+K)/2,(H-K)/2$，便有反向不等式。因此 $Q$ 是二次型。由独立坐标反号和置换对称，$Q(H)=c_e^2 W(t)|H|^2$。这证明第一式和第三式。作为连续函数的下确界，$W$ 上半连续，再用质量序得右连续。

又 $G(H)-Q(H)/2$ 中点凸且连续，故凸。在此非负余项上用步长 $|H|$ 的凸差商即得次梯度式。由 (1)，$c_e^2 W$ 是 $G$ 在全空间上的最佳强凸常数。若 $W>0$，则 $\nabla A$ 存在且全局 Lipschitz，最佳常数 $(c_e^2 W)^{-1}$。上界由强凸性的对偶给出，最佳性和 $W=0$ 的情形用[密度代价的同一试值](origin.md#证明)，
$$
       \lim_{B\to0,\ B\ne0}\frac{2A(t,B)}{|B|^2}
                               = (c_e^2 W(t))^{-1}                   \tag{3}
$$
包括右端为 $+\infty$ 的约定。

## 任意趋零的长波实源

对实光滑紧支窗 $F$，$F_L=F(\cdot/L)$。取 $s=s_{N,L}\ne0$，$s\to0$，在各层任一无偏周期聚点上有
$$
 \limsup_{N,L\to\infty}
       \frac{\log E_{N,t_N}\exp\{s J_N(F_L)\}}{s^2 L^3}
                  \le \tfrac12 c_e^2 W(t)\|\Pi_T F\|_2^2 .
                                                                    \tag{4}
$$
也可先取连续真空。取固定 $r>0$，对每个有限读数用[整数增幅 (3)](moderate.md#整数增幅)。再用[长波固定振幅上界 (1)](../insertion/variable.md)，上极限至多为
$$
             r^{-2}\inf_{\phi\in C_c^\infty}
                                 \int G(t,r(F+\nabla\phi)).
$$
固定 $\phi$ 送 $r\downarrow0$，取梯度闭包即得 (4)。在连续右侧真空上，由[实源方差下界](../gauge/duplicate.md#扇区与源)和[长波二点](../current/boost.md#结论)，相同商的下极限至少 $\tfrac12 c_e^2 w_{t+}\|\Pi_T F\|_2^2$。所有连续周期聚点则至少有 $w_{t-}$ 的界。选非零横向窗就有 (2) 中新的比较 $w_{t+}\le W(t)$。其余由[定层与连续的留数界](../current/floor.md#结论)及 Maxwell 上界。

## 零源与去格距交换的判据

对任意 $t_N\to t$ 和 $H_N\to0$，$H_N\ne0$，有
$$
 \liminf_N U_{N,t_N+}
    \le\liminf_N\frac{2G_N(t_N,H_N)}{c_e^2|H_N|^2}
    \le\limsup_N\frac{2G_N(t_N,H_N)}{c_e^2|H_N|^2}
    \le W(t).                                                       \tag{5}
$$
左侧用[每层的强凸下界](../current/modulus.md#结论)，右侧先抽取方向极限，按[整数增幅 (3)](moderate.md#整数增幅)把任意小的源放大到固定长度。用[恒源局部一致收敛](../convex/constant.md#结论)再送该长度至零。对指定的质量列，所有 $H_N\to0$ 都收敛到 $W(t)$ 当且仅当 $U_{N,t_N+}\to W(t)$。必要性按[逐层精确二次项](origin.md#结论)选足够小的逐层振幅，充分性由 (5)。特别 $W(t)=0$ 时，三个次序以及 (4) 和 (5) 的任意联合速度都给零。

写 $h_*(t)$ 为[连续轴向恒源平台半宽](../current/width.md#结论)，$m_b$ 为总荷 $b$ 的连续点词谱底。令 $t_{\rm M}=\inf\{t:h_*(t)=0\}$，$t_{\rm quad}=\inf\{t:W(t)>0\}$。则
$$
       t_{\rm H}^{\rm lo}\le t_{\rm M}
                    \le t_{\rm quad}\le t_{\rm C}<\infty .          \tag{6}
$$
左端由[原格物理平台 (6)](../insertion/terminal.md#物理平台)及 $t_{N,\mathrm H}\to t_{\rm H}^{\rm lo}$，对每个严格较小的固定质量传递。其余由 (1)–(2) 及[大质量正响应](../current/coulomb.md#结论)。特别只要某一连续真空有正零质量原子，就有 $\lim_{b\to\infty} m_b/b=0$。若 $t_{\rm M}<t_{\rm quad}$，开区间中 $A(t,B)=o(|B|)$ 但 (3) 发散。若 $t_{\rm quad}<t_{\rm C}$，开区间中每层二次系数趋零而连续恒源的最佳强凸常数严格正。尚未排除任一开区间，也未得到一般 $W(t)>0$ 时 (2) 中各量相等。
