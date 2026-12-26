# 在主桥余段按格点取时间的终窗比

**研究推导，待复核。** 在[一枚格点二荷](point.md)中，$\chi_b=b_I/F_I$，$T_x$ 为主桥余段在 $x$ 的未定标时间，$m_x(b)=\mathbb E_\omega[T_x\chi_b]$。保留同一模型、纪录及条件概率。令 $p_b=G*b$。对任意固定定标紧集 $K$ 以及 $0\le b\le F$ 的固定光滑体窗，
$$
   \boxed{\quad
       \frac1{m_R}\sum_{x/R\in K}
         \left|m_x(b)-\frac{p_b(x/R)}{p_F(x/R)}m_x(F)\right|
                                \xrightarrow{\Pr}0.
         \quad}                                                     \tag{1}
$$
因此在该文联合极限中，$m(F)>0$ 的格点有
$$
           m(b)=m(F)p_b(\xi)/p_F(\xi),\qquad \xi=\lim x/R.            \tag{2}
$$
可对可数张预先指定的窗同时使用。若 $F(\xi)>0$，则这份方向与主桥在正上冲处的终点预报 $L$ 不同，且在正窗上不受任何有限常数倍的 $L$ 支配。对 $F(\xi)=0$ 的点可先取在 $K$ 的邻域有正底且支配原窗的大窗，再以真实终端的比值换回，具体见末节。

## 真时间抽点

取主桥的独立定标均匀时刻 $s\in[0,M]$，保留 $s<\zeta$，$\zeta$ 是定标寿命。记 $Y_s$ 为当前格点除以 $R$，$N_s(b)=\mathbb E_s\chi_b$ 为按真实前缀作的预报。则
$$
     \mathbb E\int_0^{M\wedge\zeta}
            \mathbf1_{\{Y_s\in K\}}
                |N_s(b)-p_b(Y_s)/p_F(Y_s)|\,ds\longrightarrow0 .    \tag{3}
$$
事实上在[可见条件续路](../duplicate/visible.md#结论)的联合聚点中，独立均匀时刻不是可见跳跃或寿命终点。报告可保留 $N_s(b)$ 和全部已走占用，因而得知可见左点。格点 $Y_s$ 正是可见右点的极限位置，准确地说，取全程占用、寿命再同取 $(s,Y_s)$ 的任一聚点，给定全程占用时后者的测度是在 $0<s<M\wedge\zeta$ 上把该占用除以 $M$。这是抽点定义及时间边缘无原子直接给出的。因此报告中的位置与可见左右点一致。按条件续路式，用终窗 $b$ 代替 $F$ 的报告密度比即 $p_b/p_F$。格上该密度比正是报告中的 $N_s(b)$，故两者在同一聚点几乎处处相等。两项有界，$p_b/p_F$ 连续，得 (3)。

右侧 $M$ 可放开。紧区总时间二次矩一致有界，而寿命依概率紧，见[时间切口与高矩](../largefield/visible.md#结论)，因此由 Cauchy 可去掉 $s>M$ 的部分。令 $\sigma$ 为原停时，在 (1) 中各位置取相应符号，选好后均由 $\omega$ 决定。在 $s\ge\sigma$ 处按条件期望把 $\chi_b$ 换成 $N_s(b)$，故 (1) 左端的一次均值至多为放开 $M$ 的 (3)。这给出 (1)，按 $U_x/m_R$ 加权便得 (2)。

## 与主桥的预报分开

在 $\{F>0\}$ 内取 $\xi$，$b=F\psi$，其中 $0\le\psi\le1$ 为在 $B_r(\xi)$ 等于一且在 $B_{2r}(\xi)$ 以外为零的光滑窗。可用可数族这样的窗，只需将中心平移至半径 $r/4$ 内的有理点并将支撑上限改为 $3r$。若 $d\ge\delta>0$，按[一次比较](phase.md#可后选窗口的尺度)，$L(b)\lesssim_\delta r^3$，而
$$
                      p_b(\xi)\gtrsim_\xi r^3G(r e_1).
$$
因 $G(r e_1)\to\infty$，这给所述分离。

若目标是对整块 $K$ 上的 $A_x$ 识别[格点式 (2)](point.md#结论)的等号，可一开始就把主终窗换成固定光滑 $\widetilde F\ge F$，在 $K$ 邻域为正，保持原停法。以下先不对大窗重新规范，应用单窗结果时按初图方差统一缩放即可。在主桥未读完报告上两份边缘的密度比为 $\widetilde L(F)$ 乘初始质量之比，故在原试验下 $\widetilde L(F)$ 依概率有正底。任意原测试窗均收入大窗测试表。由[秩一方向](../spur/direction.md#结论)及实际换端，
$$
 \begin{aligned}
        d&=\widetilde d\,\widetilde L(F)^2+o_{\Pr}(1),\\
        L(b)&=\widetilde L(b)/\widetilde L(F),\qquad
        m_x(b)=\widetilde m_x(b)/\widetilde L(F).
 \end{aligned}
$$
其中 $\widetilde d$ 表大窗的未归一方差上冲。$B_x(b,b)$ 在同一前缀上不变，而
$$
 C_x(b,b)
   =\widetilde{\mathbb E}_\omega
      [(F_I/\widetilde F_I)B_x^*(b,b)]/\widetilde L(F)
   =\widetilde C_x(b,b)+o(1),
$$
末项指误差在先取格点绝对值再除 $m_R$ 求和后依概率趋零，用[格点条件分离 (1)](point.md#结论)。于是若能在大窗试验识别等号，则原窗上的等号也成立。这里不要求原窗边界点本身的极点能由原测试表检出。
