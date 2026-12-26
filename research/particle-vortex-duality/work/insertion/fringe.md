# 长波磁通的复零点与实阈值

**研究推导，待复核。** 对比 [XY 最近零点与内缘计数](edge.md)。在[原齐次 GG](../current/large.md#结论)中使用任意周期真空，亦允许[固定紧盒中总变差有界的中性荷](charged-pressure.md#结论)下的自身归一律。先在各层送体积，$N,L\to\infty$ 相对速度任意，或先在连续聚点上读。$t_N\to t\in\mathbb R$。固定实光滑紧支向量窗 $F$，$\operatorname{curl}F\ne0$，记
$$
 \begin{split}
   M_L(z)&=E\exp\{zJ_N(F(\cdot/L))\},\qquad
                  p(s)=\lim L^{-3}\log M_L(s),\quad s\in\mathbb R,\\
   \nu_L&=L^{-3}\sum_{M_L(z)=0}\delta_z,\qquad
          d(F)=\sup_{\gamma}\frac{|\oint_\gamma F|}{|\gamma|}.
 \end{split}
$$
按重数计零点。$\gamma$ 遍历非平凡闭折线，$d(F)>0$。由[闭路判据](square.md#全部闭曲线的检验)、[三向旋转](../current/large.md#恒源压强的旋转)和[大荷谱底](../current/width.md#结论)，
$$
       p(s)=0\quad\Longleftrightarrow\quad |s|\le s_*,
                  \qquad s_*=\frac1{d(F)}\lim_{b\to\infty}\frac{m_b}{b}.
$$
圆环 $F=u(r,z)e_\theta$ 有 $d(F)=\|u\|_\infty$。下文只用整函数和实轴的极限，尤其不要求在整个开带 $|\Re z|<s_*$ 预先证明无根。

## 正的阈值

若 $s_*>0$，则
$$
 \boxed{\begin{aligned}
    \nu_L(K)&\longrightarrow0
                    &&(K\Subset\{|\Re z|<s_*\}),\\
       0<\liminf_L\nu_L(D(s_*,r))
          &\le\limsup_L\nu_L(\overline D(s_*,r))
                          \le C p(s_*+2r)
                    &&(r>0).
 \end{aligned}}                                                     \tag{1}
$$
$D(x,r)$ 是复开圆盘。在 $-s_*$ 有相同结论。若 $p(s_*+r)\asymp r^\alpha$，则 (1) 上下界都与 $r^\alpha$ 同阶。特别每份零点测度的模糊聚点的支撑距原点恰为 $s_*$，最近位置恰为实轴上这两点。它给最近**单个**零点模长的上极限 $\le s_*$。尚不能只由 (1) 排除开带内有少于体积阶的零点。对[稳定有隙段的全阶展开](higgs-series.md#结论)另有一段严格无根的内区。

为证，设 $u_L=L^{-3}\log|M_L|$。由[整张实源界](charged-pressure.md#只在含荷大胞内舍弃测试)，$M_L$ 整，$u_L$ 在紧集上一致上有界。实轴上的值由有限凸函数收敛而局部一致，且 $u_L(z)\le u_L(\Re z)$。任一子列可抽取 $L^1_{\rm loc}$ 收敛到次调和函数 $u$ 的子列，$u_L(0)=0$ 排除趋于负无穷。等价地，可在逐个紧盘的较大圆盘内用 Jensen 控住零点质量，将 Green 势和调和函数分开取得紧性。对上半连续代表有
$$
           u(z)\le p(\Re z),\qquad u(s)=p(s)\quad (s\in\mathbb R),
                 \qquad \nu_L\ \longrightarrow\ \frac{\Delta u}{2\pi}
                                                                    \tag{2}
$$
在此子列上最后一式按模糊收敛。第一个界由几乎处处成立的界及圆盘平均，实轴反向由 $u_L(s)$ 不超过任一中心在 $s$ 的盘平均，先送 $L$ 再缩盘得出。

在开带内 $u\le0$ 且在实点达到零，故强极大值原理给 $u=0$。因此带内零点的体积密度消失。若某个跨过 $s_*$ 的圆盘上 $\Delta u=0$，则 $u$ 调和且在其左侧一小片为零，只能恒零，违反 $p(s_*+\delta)>0$。这对每份子列成立，给 (1) 的严格下界。上界在 $s_*$ 对 $M_L$ 用半径 $2r$ 的 Jensen 公式，中心对数除以体积趋零。

若有上述幂次估计而下界不是同阶，可取 $r_j\downarrow0$ 及相应 $L_j$ 使 $\nu_{L_j}(D(s_*,r_j))/r_j^\alpha\to0$，并令各次实压强在 $[s_*-2r_j,s_*+2r_j]$ 的误差为 $o(r_j^\alpha)$。这一步按**每个固定半径先取计数的下极限**选取。对 $u_{L_j}(s_*+r_j z)/r_j^\alpha$ 在单位盘重复 (2)，归一实压强为一致有界的凸函数族，子列在小盘内收敛，左半实轴为零，右侧严格正。零点质量趋零再次与调和性矛盾。

## 一般斜率跳跃的精确计数

对任一实点 $s$，令 $b=p'_+(s)-p'_-(s)$，则
$$
       \boxed{\quad
       \lim_{r\downarrow0}\limsup_L
            \left|\frac{\nu_L(D(s,r))}{r}-\frac b\pi\right|=0 .
       \quad}                                                       \tag{3}
$$
闭盘同式。更精确地，以 $s$ 为中心按 $r$ 缩放位置、质量除以 $r$ 后，按上述次序在紧集上得到虚轴的 $b/(2\pi)$ 倍线长测度。此式在任一正阈值斜率跳跃时给出 (1) 的精确首项。对 XY 在[同一实压强极限](vortex.md#一枚固定圆环窗的精确长波压强)下亦成立。

确实如有违反，按先固定 $r$ 再送 $L$ 选对角列，使实轴上误差在任一放大紧区间为 $o(r)$。应用 (2) 于
$$
      r^{-1}(u_L(s+r z)-p(s))-p'_-(s)\Re z .
$$
所减为调和函数，极限在上面受 $b(\Re z)_+$ 控制，实轴取等。在左右半平面分别减去该处的线性上界，次调和函数在内点达到最大值，故处处取等。于是 $L^1_{\rm loc}$ 极限为 $b(\Re z)_+$，其 Laplace 算子给所说线长。圆周在这份测度下为零，得 (3)。

## 零阈值或零二次项

记 $W(t)$ 为[恒磁源二次项](../guard/equality.md#结论)。则
$$
 \lim_{s\to0}p(s)/s^2=\tfrac12 C_e W(t)\|P_TF\|_2^2,\qquad
 \lim_{s\to\infty}p(s)/s^2=\tfrac12 C_e\|P_TF\|_2^2,\qquad
           C_e=e^2/(4\pi^2).
$$
第一式在[梯度商](../current/large.md#结论)中用 $G(H)\ge C_e W|H|^2/2$，再以任意固定 $\phi$ 取 $F+\nabla\phi$ 逼近 $P_TF$；第二式见[大源读数](square.md#圆环的方向依赖)。对任意有限 $t$ 都有 $W(t)<1$，因为它等于右侧真空的零原子。若为一，则正频率谱乘子处处为一，违反[严格质量响应](../current/response.md#结论)以及更大质量的 Maxwell 上界。

* 因而总有一个有限 $R$ 满足 $\liminf_L\nu_L(D(0,R))>0$。否则可取逐渐增大的圆盘及计数密度趋零的对角列，(2) 的极限在全平面调和，上方有二次界，故是至多二次的调和多项式。最后一步在半径 $R$ 的圆上对 $C R^2-u$ 用正调和函数系数估计即可。实轴值 $p$ 的两个极限不同，矛盾。
* 若 $s_*=0$ 且 $W(t)=0$，则每个 $R>0$ 都有这一严格下界，因此最近零点模长确实趋零。否则 (2) 给一份原点邻域的调和极限。$M_L$ 在共轭点模相同，故 $u$ 关于实轴反射不变，实轴值为偶函数。因 $0<p(s)=o(s^2)$ 于小非零 $s$，首项必为 $c\Re(z^{2j})$，$c>0,\ j\ge2$。取 $\arg z=\pi/j$，该首项严格大于 $c(\Re z)^{2j}$，违反 (2)。这里没有断言 $s_*=0$ 一定给 $W=0$。
* 在后一情形若 $p(r)\asymp r^\alpha$，$\alpha>2$，则零点质量的上下极限均与 $r^\alpha$ 同阶。上界仍由 Jensen，下界把 (1) 的放大论证换到原点。放大后的任何极限实函数偶、与 $|s|^\alpha$ 可比，同样排除调和延拓。

这些量按每个固定圆盘先送长波。只知道体积归一计数时，不能从它反推无根带内的逐阶余项界。
