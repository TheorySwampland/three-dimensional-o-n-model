# 法向正型作为局部 Markov 形式

**条件定理，研究推导待复核。** 取[图的二阶向量](square.md)的三维自由 XY、$\beta_\chi$、W、U、H、(P)。$X$ 为整面芽，$\mathcal H=L^2(X)$，$P_s=e^{-sH}$ 为整面热半群。$\mathscr S$ 是[正时间余量磁词的稠密域](normal.md)，$\mathscr E=\operatorname{Dom}H^{1/2}$。固定实非负 $h\in C_c^\infty(\mathbb R^2)$。以 $\mathcal O$ 表零面中支在 $\{h=0\}$ 的相对内部的所有紧片芽所生成的事件域。对于 $t>0$，
$$
          D_t=\{z<-t h(x)\},\qquad
          T_t u=E[E[u\mid\mathcal M(D_t)]\mid X],
                              \qquad u\in\mathcal H .
$$
这里 $T_t$ 暂不要求具有半群性质。

## 实际条件投影

$T_t$ 为保持常数的对称 Markov 收缩，并且
$$
 \boxed{\qquad
    0\le1-T_t\le 1-P_{2t\|h\|_\infty},
       \quad [T_t,M_B]=0\quad(B\in L^\infty(\mathcal O)),
       \quad \lim_{t\downarrow0}\frac{1-T_t}{2t} f
                                  =Q_h f\quad(f\in\mathscr S).
        \qquad}                                                      \tag{1}
$$
不等式为算子序，极限在二阶范数中。中面上另有
$$
             E[Q_h f\mid\mathcal O]=0,\qquad
             E[f Q_h f\mid\mathcal O]\ge0
                                        \quad(f\in\mathscr S\text{ 实}).
                                                                    \tag{2}
$$
沿用 $Q_h$ 的记号，在 $\operatorname{span}\{Bf:B\in L^\infty(\mathcal O), f\in\mathscr S\}$ 上置 $Q_h(B f)=B Q_h f$。这是良定义的正对称算子，其 Friedrichs 闭形式为 Dirichlet 形式，非负自伴算子的所有谱投影均与 $\mathcal O$ 中的有界乘子交换。该形式的域含 $\mathscr E$，在其上
$$
             \overline Q_h(u,v)
                   =\int h(x)e_{u,v}(x)\,d^2x,\qquad
             0\le\overline Q_h(u,u)\le
                             \|h\|_\infty\|H^{1/2}u\|_2^2 .          \tag{3}
$$
一般能量域的密度按[等距表示 (1)–(3)](density.md#三个矩)的两个向量内积定义，在空间变量中为一阶可积。

首先由 $D_t$ 夹在 $z<-t\|h\|_\infty$ 和 $z<0$ 之间，及整个水平面的 Markov 性给出算子序。每个 $\mathcal O$ 中的读数在 $D_t$ 中已可读，只须对每个紧片用向下小平移后取极限，故有交换。若 $f=E[F\mid X]$，则 $P_t^\Sigma F=E[f\mid\mathcal M(D_t)]$，其中 $P_t^\Sigma$ 是给定边界图芽的预测。相反，
$$
                 E[P_t^\Sigma(\vartheta F)\mid X]=f .
$$
确实 $\vartheta F$ 的磁腿在图下，$X$ 位于图上侧，可先用向上平移后的有限片读数，再用整面热预测的稠密性。更直接地，整个 $X$ 已在开正侧记录中，后者是图的开上侧的子域，故由[整图分隔](square.md#整图的分隔)得该式。于是[图两侧的差 (2)](square.md#结论)投到 $X$ 即得 (1) 的强极限。与 $B$ 及 $B f$ 配对，第一式由 $T_t B=B$，第二式对 $B\ge0$ 先插入 $\sqrt B$，得 (2)。对乘子线性包的良定义性直接来自同一强极限。

## 闭形式

记
$$
         \mathcal E_t(u,v)=\frac1{2t}\langle u,(1-T_t)v\rangle .
$$
由 (1)，在 $\mathscr E$ 上有 $\mathcal E_t(u,u)\le\|h\|_\infty\|H^{1/2}u\|_2^2$，且对 $B\in L^\infty(\mathcal O)$，
$$
                        \mathcal E_t(Bu,Bu)
                                   \le\|B\|_\infty^2\mathcal E_t(u,u).
                                                                    \tag{4}
$$
正对称算子的二次型可闭。用 $\mathscr S$ 在 $\mathscr E$ 图范数的[稠密性](density.md#一份共同的等距表示)，在
$$
             \mathscr C=
               \operatorname{span}\{B u:
                      B\in L^\infty(\mathcal O),\ u\in\mathscr E\}
$$
上每一项用 $B f$ 逼近，(4) 给统一形式误差。于是 $\mathscr C$ 属于闭形式域，且 $\mathcal E_t$ 在此空间上逐配对趋向 $\overline Q_h$。特别有 (3)。对 $\mathcal O$ 中的指标乘子，(4) 及互补两部分的正交延伸到整个闭形式域。由闭形式的预解式最小化，预解算子保持这两个子空间，故相应谱投影均与这些乘子交换，再由有界逼近放开。

在 $\mathscr C$ 中所有 $B$ 均可先用简单函数代替，按 (4) 一致逼近。故一个形式核心由
$$
                       u=\sum_{i=1}^m \mathbf1_{A_i}u_i
$$
组成，其中 $A_i$ 为 $\mathcal O$ 的有限划分，$u_i\in\mathscr E$。对实的一阶 Lipschitz 收缩 $\varphi$，$\varphi(0)=0$，由于 $P_s$ 为对称 Markov 半群，$\varphi(u_i)\in\mathscr E$。这可直接在两张相隔 $s$ 的真面上用差平方并取 $s\downarrow0$ 得到。故 $\varphi(u)$ 还在该核心中。每个 $\mathcal E_t$ 也按相同的差平方收缩，因为可给定 $D_t$ 后独立重抽两份中面。因此在核心上取极限给 $\overline Q_h(\varphi(u),\varphi(u))\le\overline Q_h(u,u)$。用核心逼近和闭形式的下半连续性推广到整个形式域。这证得 Dirichlet 性。常数属于核，关联半群保守。

## 其它速度和全矩

只要 $h$ 满足[线性增长的光滑符号界 (1)](linear.md#结论)且非负，强极限和交换、(2) 仍成立。此时需取 $\vartheta F$ 全在图下的充分小 $t$，而 $X$ 仍在图的开上侧内可读；不再要求整体的常数平面下界。若 $h$ 有界，则 (1)–(4) 及闭形式证明全部保持。若 $h$ 无界，未由此断言 $\mathscr E$ 中每一向量仍有有限 $Q_h$ 能量。

对这些符号和任意固定热词，另有 $Q_h f\in L^p(X)$ 对每个 $p<\infty$。说明如何避免把两个白板导数的高矩费用直接送到无限。先定 $p>2$，用[两份报告的导数比较](square.md#条件均值的导数在同一真场收敛)，无界符号用[共同坐标](linear.md#无界图面的两张白板)。对相邻倍增半径 $R,2R$，同一真场上的一次导数满足
$$
       \|d_{Y_R}-d_{Y_{2R}}\|_2\le C R^{-c},\qquad
       \|d_{Y_R}\|_{2p}+\|d_{Y_{2R}}\|_{2p}\le C_\epsilon R^\epsilon .
$$
$c>0$ 可在 $\epsilon$ 充分小时一致固定。具体在 (5) 的真域误差幂 $\gamma>0$ 后取 $a<\gamma/8$，用三阶导数费用 $R^\epsilon$ 作二阶系数比较，一阶均值中的零点误差由高矩插值给 $R^{-c'}$，取 $\epsilon\ll\min(a,c')$ 后两项均有一致负幂。所需 $2p$ 阶只改变选取的 $\eta,\nu$。在二阶和 $2p$ 阶间插值得 $p$ 阶负幂，沿倍增求和。不同参数下的二阶极限已由 (2) 的真图极限唯一确定，故这一结论适用于同一个 $Q_h f$。特别地在[远置 (3)](linear.md#结论)的情形，插值还给
$$
                   \|Q_h f\|_p\le C_{\epsilon,p,F}
                                   L^{-2/p+\epsilon},\qquad p\ge2.
$$
所述全矩只对至多线性增长的速度使用，二次速度的全局向量尚不在此范围。
