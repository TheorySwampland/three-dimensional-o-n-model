# 普通桥响应停时的二阶估计

**研究推导，待复核。** 任意有限连通零场铁磁 XY 图，单位圆自旋 $z_i$。把[单点停时](../../non-gaussianity/competition/stop.md)的标记推广到任意非负磁窗，用同一停时的**后半路**控制标记尾部。所付代价是一对同号磁窗的真四点，既可取真二荷，也可取有间距的分裂点对。无需假定格点指数。

## 剩余响应与后半路

取非零非负权 $f,g$，$Z_f=\sum f_x z_x$。各点幅度为 $p_i\in[0,1]$ 时将边改为 $p_i J_{ij}p_j$，一并把 $Z_f$ 改成 $\sum f_i p_i z_i$。记该图的读数
$$
 F_{ab}(p)=\mathbb E_p Z_a\bar Z_b,\qquad
 U_{ab;gg}(p)=\mathbb E_p Z_a Z_b\bar Z_g^2 ,
$$
无 $p$ 时各点均有单位幅度。点指标即单点权。记
$$
 V=F_{ff},\qquad W=F_{gg},\qquad m=F_{fg},\qquad
 s=U_{ff;gg}/m^2\in[0,2].
$$
取 $0<\theta<1$。沿实际普通桥逐点消耗时间，$p_i^2$ 是当时未用的份额，初值为一，末幅度为 $r_i$。$\tau$ 为 $F_{fg}(p)$ 首次降至 $\theta m$ 的时刻，未达则记 $\infty$。记 $R_{ab}$ 为由 $a$ 至 $b$ 的普通桥测度，总质量 $F_{ab}$。在 $R_{ff}$ 上，置
$$
  X=m\frac{F_{yg}(p)}{F_{yf}(p)}
       \quad\text{于 }\tau<\infty,\quad
   y=\gamma(\tau),\quad p=p(\tau),
$$
其余置零。则
$$
 \boxed{\quad
 m^2(1-s/(2\theta))\le R_{ff}[X]\le m^2,\qquad
 R_{ff}\left[\frac{X^2}{W+\theta X}\right]\le \frac{s m^2}{\theta^2}.
 \quad}                                                            \tag{1}
$$
当 $g$ 是一个点的单位权时，第二项的分母可换为一，得到
$$
                     R_{ff}[X^2]\le \theta^{-2}U_{ff;gg}.            \tag{2}
$$

对任一非负停时读数 $A$，按[在当前停留内部换端 (3)](../../non-gaussianity/competition/stop.md#连续时间与改换终点)，
$$
           R_{ff}[X A]=m R_{fg}[\mathbf1_{\tau<\infty} A] .        \tag{3}
$$
确实，停止规则只读过去，$F_{fg}(p)$ 连续不增。每次停留内部到达预定阈值所需的时间已由此前步列确定，恰在转步或终止瞬间达阈值的质量为零。求和所有可能后缀，有限测度之比就是 $F_{yg}(p)/F_{yf}(p)$。由[删迹的二腿公式](../../embedding/association/jensen.md#一次削弱的代价)，
$$
 R_{fg}[F_{fg}(r)]=\tfrac12 U_{ff;gg},\qquad
 R_{fg}[F_{fg}(r)\mid\mathcal F_\tau]
      =\frac{U_{yf;gg}(p)}{2 F_{yg}(p)}\quad(\tau<\infty).           \tag{4}
$$
条件期望按 $R_{fg}/m$。后一式先给定已读部分，当前停留的未用段作为后缀第一段。将以后各次用时除以所在顶点此刻的 $p_i^2$，就是幅度 $p$ 的图上从 $y$ 到 $g$ 的普通桥，按其总质量归一。在后缀上再加一条 $f$ 到 $g$ 的路。两个带标签的负端按同一权 $g$ 求和，指定 $y$ 的搭档恰取一半，得到 (4)。第一式配合未停时 $F_{fg}(r)>\theta m$，由 (3) 得 (1) 中的一阶界。

在任一当前图上，用[两副本乘积下界](../../infrared/charged.md#证明)的
$C(A+B)C(A-B)\ge C(A)^2 C(B)^2$。取 $A=y-u,B=v-w$，再将 $u,v,w$ 按 $g,f,g$ 求和及 Cauchy，得
$$
 \begin{aligned}
    F_{yg}(p)^2 F_{fg}(p)^2
       &\le U_{yf;gg}(p)\,\mathbb E_p[Z_y\bar Z_f|Z_g|^2] \\
       &\le U_{yf;gg}(p)
              \left[F_{yf}(p)W+F_{yg}(p) F_{fg}(p)\right].
 \end{aligned}                                                      \tag{5}
$$
第一行的点幅度在乘积的平方根两边相同。第二行用复 Wick 上界和 $F_{gg}(p)\le W$。若 $g$ 为单点，则第一行的第二因子恰为 $p_g^2 F_{yf}(p)\le F_{yf}(p)$，这里 $p_g$ 表该点幅度。

在 $\tau$ 代入 (5)，再用 (4)，有
$$
       R_{fg}[F_{fg}(r)\mid\mathcal F_\tau]
        \ge \frac{\theta^2 m}2\frac{X}{W+\theta X}
                                  \qquad(\tau<\infty).
$$
对单点可去掉分母。沿 $R_{fg}$ 积分，用 (3) 换回原端，得 (1)、(2)。同一证明允许把 (1) 左边第二项和 (2) 左边乘任一非负 $\mathcal F_\tau$ 可测 $A$，右侧的 $U_{ff;gg}$ 换成 $2R_{fg}[\mathbf1_{\tau<\infty}A F_{fg}(r)]$。

## 大响应损失和一枚异窗腿

写
$$
 D=V m-\tfrac12\mathbb E[Z_f^2\bar Z_f\bar Z_g].
$$
指定从 $f$ 到 $f$ 的第一路并按两枚同权正标签求和，故 $D=R_{ff}[m-F_{fg}(r)]$。由 (1) 和 Cauchy，
$$
 \boxed{\quad
 \frac{D}{(1-\theta)m}
      \ge R_{ff}(\tau<\infty)
      \ge \frac{m^2}{W}
            \left[\frac{(\theta-s/2)_+^2}{s}-\theta\right]_+ .
       \quad}                                                       \tag{6}
$$
当 $g$ 为单点时可在方括号中删去 $-\theta$。例如若 $s\le1/8$，取 $\theta=3/4$ 得 $D\gtrsim m^3/(W s)$。取 $g$ 为单点时，同汇点次乘性给 $s\le1$，此时同样有
$$
        D\gtrsim \frac{F_{fg}^5}{U_{ff;gg}} .
$$
这里是一个到该点的三腿亏损下界，损失愈小的二荷方向要求愈大的三腿亏损。

## 三维母尺度

取三维最近邻临界自由 XY 的 $\beta_\chi$，写 $R=2^j$ 和[母尺度的单位](power.md) $u_R=X_R/R^3$、$b_R^2=\mathbb E z_0^2\bar z_{Re_1}^2$。取 $f$ 为 $Q_R$ 的均匀窗，归一至 $V=1$。对 $x\in Q_{R/2}$ 一致有 $m_x=F_{fx}\asymp\sqrt{u_R}$，以及
$$
             U_{ff;xx}\lesssim b_R\quad(j\in\mathcal A)
$$
由[三点交换和一访行和 (2)–(3)](../virial/charge.md#所有尺度)先在两条 $f$ 腿求和，再用 $B_R\asymp b_R$。事实上对任何满足 $B_R\lesssim b_R$ 的半径均成立，并不使用该半径的非高斯下界。固定 $R$ 先取充分大的自由盒，对全部 $x$ 在同一条普通 $ff$ 桥上用 (2) 和 (6)。取 $\theta=3/4$，令 $A$ 为 $Q_{R/2}$ 内终态 $F_{fx}(r)\le\theta m_x$ 的点集。则
$$
  R_{ff}(x\in A)\gtrsim u_R^2/b_R,\qquad
  R_{ff}|A|\gtrsim R^3 u_R^2/b_R .
$$
这类点可以远多于原路实际所访的点，后者在同一盒内期望至多 $C R^3 b_R$，由[普通一访](../../switch/visit/ordinary.md)。在荷比有严格幂降时，两者之比至少为 $c(u_R/b_R)^2$。因此若由标记时刻控制普通路的几何，还须区分受先前削弱影响的点和实际到达点。这里没有得到触盒概率的上界。
