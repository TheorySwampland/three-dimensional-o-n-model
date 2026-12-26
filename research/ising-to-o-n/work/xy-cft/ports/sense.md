# 同时保留白噪声与真相位的整层配对

**原格推导，待复核。** 沿用[任意局部相位的真后验](phase.md)的 W、H 和原格，及[圆周报告](circle.md)的指标、支撑表和终端。取互不接触的 $B_i=Q_{4r}(x_i)$，内片为 $A_i=Q_r(x_i)$。终端 $T$ 与初始表 $D$ 由 $B_i$ 并集以外的真角与私有随机数产生，允许完整终端。$\phi_i$ 为事前所选的任意同转相位。给定全格或任意子表上的实际白噪声
$$
          Y_x=\sqrt{u_x/\chi_r}s_x+\xi_x,\qquad
                             0\le u_x\le u<\infty .
$$
在这张表之外，另给每个相位一份有噪圆周报告 $V_i$，以 $\phi_i$ 为中心，条件密度为
$$
       1-e^{-t}+ e^{-t}P_\lambda(v-\phi_i),\qquad
       \widehat P_\lambda(n)=e^{-\lambda |n|} ,
$$
$\lambda>0$ 固定，$t$ 在 $[1,2]$ 均匀。两种报告及各位置的私有噪声都独立。令 $\mathcal F=(D,Y,V,t)$。

## 配对

用 $\Pi_{j,T}$ 表给定 $\mathcal F$ 后终端到第 $j$ 层局部**真相位**函数之和的投影，如[圆周报告 (1)](circle.md#原格和实验)。设 $b,d$ 有界，$m\asymp N,\ |I|\le C N^3$，以及
$$
                 J=I(T:V\mid D,Y,t=1)\le C .
$$
则任意 $\epsilon>0$ 有
$$
          \boxed{\quad \frac1m\sum_j E\|\Pi_{j,T}\|_{\rm HS}^2
                         \le C_\epsilon N^{-1+\epsilon} .\quad}     \tag{1}
$$
$J$ 只在固定时间一取值。终端为有限字母时可用熵。完整终端与全部报告及初始表之间有壳宽固定正倍的间隔、壳直径与壳宽可比时，也可直接用[整端信息](../tilt/information.md)。白噪声在这里可覆盖每个 $B_i$，包含任意相位所读的每一格。对层上任何两个归一化终端测试的投影配对，条件后可重新选择测试，仍用 (1)。

## 后验上逐项换律

把 $B_i$ 以外全部真角记作 $\tau$，即取 $\big(\bigcup_i B_i\big)^c$ 的完整记录。给定 $\tau,D,Y,T$ 时，各 $\phi_i$ 独立，其圆周密度 $w_i$ 由[贴边白噪声估计 (1)](phase.md#结论)满足
$$
 E\big[(\min w_i)^{-q}+(\max w_i)^q\big]\le C_q,\qquad
 \|\,\widehat w_i(n)\|_{L^q}\le C_q e^{-c_q |n|\sqrt{\log(2+|n|)}}
                                                                    \tag{2}
$$
对任意固定 $q\ge1$ 一致。指定 $\tau$ 后常数仍一致。下面对照[圆周报告的证明](circle.md#一枚角的耗散)，只需注意哪几处换律要付随机量。

第一，$V_i$ 的条件密度有确定的正上、下界。这在任意混合和预先给定其余 $V$ 后都成立。因而以 $(D,Y)$ 为初始表，仍有该文的 (4)、(5)，其 $J_i(t)$ 用 $V_i$ 计算。

第二，对 $1\le |S|\le d$，给定 $D,Y,V_{-S}$，再给或不给 $T=x$，记 $\phi_S$ 的密度 $g_x,g$ 与 $V_S$ 的密度 $h_x,h$。$g_x,g$ 是 $\prod_{i\in S} w_i$ 的条件平均。由 (2)、Hölder 和 Jensen，对两种密度各自按真实条件的外层变量平均，
$$
      \Big\|\sum_{|n|_1>L}|\widehat g_x(n)|\Big\|_{L^q}
                        \le C_q e^{-c_q L\sqrt{\log(2+L)}}           \tag{3}
$$
且 $g$ 同理。确实最大的一枚频率至少为 $|n|_1/d$，其它因子模不超过一。低次逆卷积的平方费用仍为 $C e^{2\lambda L}$。在该文的 (6) 中把 $g_x/h_x-g/h$ 写为
$$
       (g_x-g)/h_x + g(h-h_x)/(h h_x).
$$
首项按 (3) 及低次估计处理。第二项的 $\|g\|_\infty$ 由 (2) 有全部固定阶矩，而 $h-h_x$ 一致有界，所以任意 $0<\alpha<1$ 有
$$
    E[M_S\mid t]\le C_\alpha\left[
           e^{2\lambda L}\left(\sum_{i\in S} J_i(t)\right)^\alpha
                 + e^{-cL\sqrt{\log(2+L)}}\right].                 \tag{4}
$$
这里 $M_S$ 是真相位两个后验相对于按 $V_i$ 反移噪声的乘积参考的平方距离，再对终端后验平均。亦有任意固定阶的 $M_S$ 矩，只用 (2) 及 $h,h_x$ 的下界。

第三，$\tau,\mathcal F$ 下各相位相对于当前参考的密度在 $[c\min w_i,C\max w_i]$ 内。对固定 $\mathcal F$ 的一层 $j$，用该文的 $D_i$ 表所有包含 $i$ 的支撑的并，令
$$
                K_i=E\left[\prod_{l\in D_i}
                                     (\min w_l)^{-1}\mid\mathcal F\right] .
$$
取参考正交分解 $g=\sum_S g_S$。逐坐标取差，按该文最后一节先固定 $\tau$，有
$$
    \sum_{S\ni i}\|g_S\|_2^2\prod_{l\in D_i}\min w_l
              \le C E[|(1-P_i^\tau)g|^2\mid\tau,\mathcal F].
$$
此处 $P_i^\tau$ 是给定 $\tau,\mathcal F$ 的第 $i$ 坐标平均。左端乘积的条件平均至少 $1/K_i$。每个 $S$ 固定选一个 $i(S)\in S$，故
$$
          \sum_{S\ne\varnothing}\|g_S\|_2^2/K_{i(S)}
                          \le C d\operatorname{Var}(g\mid\mathcal F).
$$
配对再用 Cauchy 给 $\|\Pi_{j,T}\|_{\rm HS}^2\le C\sum_S K_{i(S)} M_S$。$K_i$ 的任意固定阶矩有界，由 (2) 即得。乘入 $K_i$ 后用 Hölder 插值，(4) 的幂次仍可任意接近一。

取 $L=\lceil A\log N/\sqrt{\log\log N}\rceil$，$A$ 充分大，$N$ 有界时另计。由 (4)、圆周报告的耗散界和 $O(N^3)$ 项的凹性估计，取 $\alpha$ 充分近一，除以 $m$ 即得 (1)。

## 在单盒反例中使用磁窗方向

对[单盒反例的两枚位](../tilt/step.md)，可在固定足够小的 $h$ 下选任意固定的有限片表，$B_i$ 均安放在该文可观测的薄壳中。此处用 $N$ 表沿壳厚可放的带数，常数允许依赖 $h$。取 $\phi_i$ 为一枚非零光滑两色磁窗的方向，例如
$$
         \phi_i=\arg\left(\sum_{x\in A_i}
                              f((x-x_i)/r)z_x/\sqrt{r^3\chi_r}\right)
$$
其中 $f$ 是内盒中有正平台的固定非负实窗。现有 $Y$ 也只读允许的区域。则保留 $D_0$ 作 $D$ 时，追加此处的 $V$ 仍有
$$
 \liminf_{a\to0} E\operatorname{Cov}(S,S'\mid \mathcal F)\ge c,\qquad
 \limsup_{a\to0} I((S,S'):Y,V,t\mid D_0)\le C h.                    \tag{5}
$$
确实先给每枚窗加独立方差 $\delta^2$ 的高斯，再取方向及加圆周噪声。对固定 $h,N,\delta$，这可由固定精度白噪声处理得到。由[真实磁窗密度](density.md)的有界性，原窗长度小于 $\sqrt\delta$ 的概率至多 $C\delta$。在其余事件上角偏差的平均至多 $C\sqrt\delta$，用复数归一化的差界即可。$P_\lambda$ 的一阶导数有界，所以两份报告连同原真场的联合总变差至多 $C |I|\sqrt\delta$。先送格距再令 $\delta\downarrow0$，有限终端的条件熵及平均条件协方差均连续。后一项可由有限个条件均值的平方和表示，前者用有限字母熵的一致连续性，改变条件律的平均总变差至多联合律总变差的两倍。于是得到 (5)。

试验中另有角噪声表 $V$，这在 (5) 的磁窗方向选择下可用任意高但先固定的精度近似。对于任意未知角型上的相位，(1) 仍成立，但尚未把 $V$ 归入有限精度的磁试验。
