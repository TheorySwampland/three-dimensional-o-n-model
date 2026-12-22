# 由中心方差确定的一段真实换场

**研究推导，待复核。** 取[双场验时](../longitudinal/drop.md)和[逐阶保持](../longitudinal/retain.md)的条件，$N\ge3$，W、可积纪录，场为 $t_A X_f+t_B Z_f$，$G(f,f)=1$。本页先令 $t_A,t_B\to\infty$，不要求增速相同。所有箭头在每个固定场强先对热力学、格距取上极限。两块均允许任意正维数，特别包括条件 XY 图。记 $t=t_A$，$T_*=\min(t_A,t_B)$。

用同一条整图真实桥和余图振幅的联合测度 $\mathbb M$，$r^+$、$r^-$ 是把整条桥时间补给 $A$、补给 $B$ 时的两份起始 $A$ 振幅。设 $0\le g\le C f$ 光滑，$W=L(g/p)/\alpha$，$J=g(z)/f(z)$，如[振幅速率](speed.md)。记
$$
 \begin{aligned}
       m_r(g)&=\langle X_g\rangle_{A,r,tf},\qquad
           S_g=t(X_g-m_r(g)),\qquad V_r=\langle S_g^2\rangle_{A,r,tf},\\
       K_r(u)&=\log\langle e^{uS_g}\rangle_{A,r,tf},\\
       R(u)&=
         \frac{P_{r^-}(t(f+ug))}{P_{r^-}(tf)}
         \frac{P_{r^+}(tf)}{P_{r^+}(t(f+ug))}.
 \end{aligned}
$$
这是在 $A$ 图换真实纵场时**同一条路径**的密度比。$u\ge0$ 时 $K_r(u)\ge0$。以下没有用零点处所有系数趋零来交换无穷级数。

## 结论

对每个固定 $u\ge0$ 和 $0<\gamma<1/4$，有
$$
   \boxed{\quad
       \int_{\{K_{r^+}(u)\le T_*^\gamma\}}
            \big(|R(u)-e^{-uW}|+|\log R(u)+uW|\big)\,d\mathbb M
                            \longrightarrow0 .
       \quad}                                                        \tag{1}
$$
若 $T_*\ge t^\beta$，$0<\beta\le1$ 固定，则存在 $c=c(C,\beta)>0$，使对每个固定 $M\ge1$ 及
$$
                       0\le u\le c/\sqrt M ,
$$
在 $\{V_{r^+}\le M\}$ 上，$R(u)-e^{-uW}$ 的绝对值积分趋零。若 $A$ 是 XY 或 Ising 块，收敛还可对该 $u$ 区间在积分内取上确界，且适用于任意固定有限次范数。特别对于每个固定整数 $j>0$，
$$
   \limsup_{\text{大场}}\limsup_R
      \int \sup_{0\le u\le\epsilon}|R(u)-e^{-uW}|\,d\mathbb M
                                      \le C_j\epsilon^j              \tag{2}
$$
在这两种块和所述增速下成立，$0<\epsilon\le c$。式 (2) 是小参数的任意幂误差，尚未断言每一个固定正参数的误差极限为零。

## 截断两个边缘

置 $X_* =t[m_{r^+}(g)-m_{r^-}(g)]$。按[磁化下降](../longitudinal/drop.md#在同一份实走时间上取等)，$X_*-W$ 在 $\mathbb M$ 的二阶范数趋零。置
$$
        D=(1+uJ)e^{-uW},\quad
        \Delta=K_{r^-}(u)-K_{r^+}(u)-u(X_*-W).
$$
于是 $D e^\Delta=(1+uJ)R(u)$。对任意模不超过一的 $r^+$ 函数 $H$，
$$
         \int H D(e^\Delta-1)d\mathbb M\longrightarrow0              \tag{3}
$$
一致成立。对 $D$ 一项，用[一次换端的速率 (1)](speed.md#一次受控换端的振幅误差率)。对 $D e^\Delta$ 一项，在 $r^+$ 的 $A$ 图上改用新场，并把终端换成 $f+ug$，总质量恰是新场下 $\langle X_f\rangle_{A,r^+,t(f+ug)}/t$。这个读数在原有场振幅律下趋于一。说明此处在有补块场时使用[换场结论](../longitudinal/change.md#磁化与配分)的理由。只需纵向均值本身，沿 $z$ 变场的第 $j\ge1$ 次导数在零点是 $t^{-2}$ 乘 $S_f,S_g$ 的条件累积量，按[双场下的中心矩](../longitudinal/drop.md#原图的有界误差)有界后趋零。零次由磁高斯及 Jensen。实线段 $0\le z\le u$ 附近的解析上界与原文相同，纵向均值的正实部及 Harnack 控到原点的固定倍数，常数允许依赖固定 $u,C$。因而由正规族得到实参数的均值收敛。对一维角图同样只需纵向 Lee–Yang 和正实部。此证明不在变场后重抽振幅。

令 $B=T_*^\gamma$，$K_c(r)=\min(K_r(u),B)$。按[有速率的两份边缘](speed.md)，
$$
        \left|\int D\big(K_c(r^-)-K_c(r^+)\big)d\mathbb M\right|
                  \lesssim_u B\,T_*^{-1/4}+o_R(1) .                \tag{4}
$$
事实上分别给定每个起始振幅，在相应一块读真实桥，都可将 $D$ 的未归一积分换成一。$K_c$ 在两边都取同一个 $A$ 图函数，绝不把 $K_c(r^-)$ 改用 $B$ 块角图的配分。$D$ 所用的 $W,J$ 是相同的真实读数。

令 $E=\{K_{r^+}(u)\le B\}$。在 $E^c$ 上 (4) 被积式非正。在 $E$ 上 $K_{r^-}-K_{r^+}\ge K_c(r^-)-K_c(r^+)$。故由 (4)、$D$ 的有界性及 $X_*-W\to0$，
$$
                  \liminf \int_E D\Delta\,d\mathbb M\ge0 .
$$
与 (3) 合用给 $\int_E D(e^\Delta-1-\Delta)\,d\mathbb M\to0$。因 $(e^{\Delta/2}-1)^2\le e^\Delta-1-\Delta$，用 Cauchy 及 (3) 得
$\int_E D |e^\Delta-1|\,d\mathbb M\to0$。从而得到 $R$ 的绝对差。

为得 (1) 中无 $D$ 权的对数差，先在 $W$ 有固定上界处用上面两式得 $\int_E D|\Delta|\to0$，再用 $W$ 的一致矩知 $\mathbf1_E\Delta\to0$ 依测度。其正部由 $(\log R(u))_++uW$ 控制，一致可积，因为 $\int R(u)$ 由 (3) 一致有界。另一方面，(4) 中改 $D=1$ 也成立，甚至只需[加一桥的估计](speed.md#多加一条桥的误差)。按相同的截断方向得到 $\liminf\int_E\Delta\ge0$。这就同时控制了负部，证明 (1)。

## 在虚轴的短段限制对数

说明如何使 $E$ 包含只由中心方差检验的事件。只需考虑 $m_r(f)/t\le2$，其补集在 $r^+$ 边缘的质量趋零，由原图磁高斯与中心矩界。关于 $R$ 的一次绝对差也可舍去该补集，因为 (3) 允许取相应指示，$D$ 有界且 $1+uJ\ge1$。

存在只依赖 $C$ 的 $a_0>0$，在 $|z|\le2a_0$，$K_r(z)$ 在零点取零的分支全纯且
$
                            |K_r(z)|\le C' t^2 .
$
的确在稍大圆盘上 $\Re(f+zg)\ge f/2$，故用角图 Lee–Yang。中心化对数的实部由沿非负场的均值及磁压强控制。具体在实场 $s f$ 上，$m_{sf}(f)/s$ 随 $s>0$ 不增，由负实零点乘积。因而沿 $s\le C''t$ 把增量压强上控为 $O(t m_r(f))$；中心化项用 $m_r(g)\le C m_r(f)$，复场取模用真实部分和同向磁矩的正系数。再用实部上界估小圆盘内的对数模即可。

若另有 $V_r\le M$，则 $|y|\le a_1/\sqrt M$ 时
$
       |\langle e^{\mathrm i yS_g}\rangle_r-1|\le y^2 M/2 .
$
取 $a_1\le\min(1,a_0)$，该线段上 $|K_r(\mathrm i y)|\le 1$，因为整段的特征函数都留在以一为心、半径 $1/2$ 的盘内。在半径 $d=a_1/\sqrt M$ 的右半圆盘，对 $\log|K_r|$ 用两常数定理。实点 $0<u<d$ 的半圆弧调和测度是 $\omega=(4/\pi)\arctan(u/d)$，从而
$
                         |K_r(u)|\le (C't^2)^\omega .
$
固定例如 $\gamma=1/8$，取 $c>0$ 足够小，使 $u\le c/\sqrt M$ 时 $2\omega<\beta\gamma$，便有 $K_r(u)\le T_*^\gamma$ 于充分大 $t$。这给所称的真实参数结论。

若 $A$ 块是 Ising 或 XY，给定 $r^-\le r^+$ 时两张角图的非负纵向磁化逐项有序。确实给非负场添共同轴点，在 Ising 用 Griffiths，在 XY 用 Ginibre，外腿的实际半径也有序。因此 $u\mapsto R(u)$ 非增，$0<R(u)\le1$。用有限实参数分格夹住两侧函数，$e^{-uW}$ 的参数费用由 $W$ 的一阶矩控制，得区间上确界结论。有界性给任意固定次范数。最后 $V_{r^+}$ 有全部固定阶的一致矩，由[双场中心矩](../longitudinal/drop.md#原图的有界误差)及 $r^+$ 边缘密度即得。取 $M=(c/\epsilon)^2$，在 $V_{r^+}>M$ 上只付该事件的质量，便有 (2)。没有从全部固定阶矩直接假定实指数一致可积。
