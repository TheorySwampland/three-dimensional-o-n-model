# 两动点在所有有界柱上共用一份完整物理割线

**研究推导，待复核。** 取[整格有号求和](integrated.md)的两端 $p,q$。三维临界自由 XY 的伸缩不动磁聚点 $P$ 任意，允许非磁三次正底及激发。$1<\rho<\infty,\ a\ge4$ 固定，$d\downarrow0,\ \delta=d^{\min(1,\rho/2)}$，$L=\log(e/d)$。在所需充分大的固定倍 $L$ 的共同窗口有 $d_{\rho,a}(j)\le d$，同一实际规则，双方一致趋于 $P$，$m_I/L\to\infty$。以下只在 $q$ 一端使用精确低行。取[检测柱](../analytic/twostep.md) $\mathbf F=(F_1,\ldots,F_r)$，$r$ 是对称磁三次重数，
$$
       \Delta x_j=(p_j-q_j)\mathbf F,\qquad
         \Delta x=\Delta x_0,\quad
         \Delta u=\Delta x_1-\Delta x_0,\qquad Jz=D_z\mathbf F .
$$
$r=0$ 时约定所有磁向量为零。

## 不使用单端距离的公式

存在 $c_0,c>0$，对 $|j|\le c_0 L$ 及任意半宽 $n$ 的报告柱 $f$，
$$
 \boxed{\begin{aligned}
    (p_j-q_j)f&=\mathcal D^{(q)}_j(u_j) f
                           + O((1+n)^C \delta^{1+c}\|f\|_\infty),\\
     u_{j+1}&=\mathfrak T_{3;j+1:j} u_j,\qquad
              |u_j|\le\delta^{1-o(1)},\\
    |\mathcal D^{(q)}_j(v) f|&\le C(1+n)^3\|f\|_\infty |v|,\qquad
          \mathcal D^{(q)}_j(v)f\longrightarrow D_{P_{\rm m}v}f
                       \quad(f\text{ 固定}).
 \end{aligned}}                                                     \tag{1}
$$
$u_j$ 是一条真实全三次行，$v$ 为任一完整物理对称三次态。$\mathfrak T$ 是[同一组真实列](moving.md#结论)的换算，并未投到磁层。$\mathcal D^{(q)}_j$ 用[一格状态及有号求和](payload.md#柱上的配对)，其私人初端和 $u_j$ 取同一个较细时刻，故只依赖 $q$ 侧和窗口选择。最后一行的收敛对所列 $j$ 共同。$\rho\ge2$ 时 $\delta=d$，余项在**每一份给定半宽的总变差**比原互距有严格的正幂余量。没有使用 $\Delta_*$。

证明用[一份较细的三次行 (4)](inflow.md#源在同一段内按真实一阶计费)，固定共同起点 $-K$，各层的 $u_j$ 都由该点准确传递。取 $c_0$ 小使各终点与起点的步数均在 $K/2$ 与 $3K/2$ 之间。则[一格比较 (3)](payload.md#比较任意内端)的严格不等式及指数衰减仍有效，只须先相应缩小 $z$ 及 $y$，故有 (1) 前两行。最后一行由[一格求和界 (6)](payload.md#柱上的配对)及[基点的两种极限](pole.md)给出，取最坏时刻列即有共同性。若用 $\rho>2$，则 $u_j$ 亦可在第一行换成各层自身的 $a_j$，误差仍为超一次，由[一步新增项的二阶](inflow.md#源在同一段内按真实一阶计费)。

在任意给定的 $n$ 处记 $\mathbf D_j=\mathcal D^{(q)}_j(\,\cdot\,)\mathbf F$，$J_j=\mathbf D_j|_{S_{\rm m}}$，则 $J_j\to J$，在邻域内有共同有界的逆。因而
$$
 \begin{aligned}
   (p_j-q_j)f
      &=\mathcal D^{(q)}_j(J_j^{-1}\Delta x_j) f\\
      &\quad+\mathcal D^{(q)}_j
           \big((1-J_j^{-1}\mathbf D_j)P_{\rm x} u_j\big)f
                +O((1+n)^C\delta^{1+c}\|f\|_\infty).
 \end{aligned}                                                       \tag{2}
$$
第二行中第一个项在全部检测柱上严格为零。这给出了除去可测磁柱后的有限维问题。它的输入可以用完整非磁三次向量，输出只看报告柱。其行本身对每个固定柱为 $o_f(1)$，但乘数 $|u_j|/\delta$ 尚可能按次于任意负幂的速度增长。

## 可选的单端上盖

给定 $0<\epsilon<1/4$，若在 $q$ 侧使用[较高的实际表](mask.md)，记 $\Delta=\|(1-\Pi)\mathbf Z_s\|_{\eta_a}$，$s=\log S_0$。对任意固定 $\eta>0$ 有
$$
 \begin{aligned}
      |(p_0-q_0)f| &\le C_{\epsilon,\eta}(1+n)^C\|f\|_\infty
                               (|\Delta x|+\mathcal E),\\
       |\Delta u|&\le o(1)|\Delta x|+C_{\epsilon,\eta}\mathcal E,\\
       (p_j-q_j)f&=D_{J^{-1}\Delta x}f+
                 o_{j,f}(1)|\Delta x|+O_{\epsilon,\eta,j,f}(\mathcal E)
                                      \quad(j,f\text{ 固定}),\\
       \mathcal E&=\delta^{1+c'}+\delta^{1-\eta}\Delta^{1-\epsilon}.
 \end{aligned}                                                       \tag{3}
$$
$c'>0$ 可先于 $\eta$ 选定。因为当 $\Delta\le\delta$ 时可在[非磁费用 (1)](mask.md)取 $z=2\delta$；在另一种情形取 $z=2\Delta$。代入 (2)，$u_0$ 的次幂损失可任意小。对有界 $j$，还需实际换基在中性表保块，所以
$$
               |P_{\rm m}u_j-P_{\rm m}u_0|
                      \le o(1)|P_{\rm m}u_0|+C_j\Delta |u_0| .
$$
精度取到含固定偏移的表，按[短段换基](mask.md#短段真实一阶)即可。对 $j=0,1$ 先用 (2) 再相减，得到 (3) 中间各式。可缩小 $c'$ 吸收 $\delta^{2-\epsilon-o(1)}$。

特别取 $\rho=2$，若任一端的 $\Delta\le d^\beta$，$\beta>0$ 任意固定，则本端可作 $q$，(3) 中 $\mathcal E$ 可换成 $d^{1+c_\beta}$，$c_\beta>0$。这一使用覆盖[两端非中性距离的近二次误差](twin.md#结论)没有超一次收益的 $0<\beta\le1/2$ 区间。若 $\Delta$ 比互距的任意正幂都大，仍有不含它的 (1)–(2)，尚未将 (2) 的非磁项全部去掉。
