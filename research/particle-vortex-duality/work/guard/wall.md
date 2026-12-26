# 开盒中固定物理磁窗的平均方差

**研究推导，待复核。** 用[精度可降低的开盒](open.md#开盒)。取 $A\ge21$ 为固定整数，$H$ 为停止高度，$a_H=d5^{-H}$，$L=d5^{AH}$。令 $Q$ 是边长 $L$ 的半开格盒，$D$ 为向各面外扩 $20d$ 的开盒子复形。端点可按最细格取整，多余的一两层可以省去。$Q$ 在高度 $H$ 的格上对齐。每层先送大周期，继而 $N\to\infty$，最后 $H\to\infty$。

## 结论

给定一个严格支在一枚 $d$ 盒内部的光滑实向量窗 $u$，逐壁按轴向量反射复制到 $Q$ 的全部 $d$ 盒，记为 $u_i$，$m=(L/d)^3$ 是盒数。用动能单位
$$
                Y_N(u)=\epsilon^{3/2}\sum_p (*u)_p\,\mathfrak f_p ,
$$
测试取面心值。固定 $t_N\to t$，则
$$
 \boxed{\qquad
   \limsup_{H\to\infty}\limsup_{N\to\infty}
       \frac1m\sum_{i=1}^m\mathbb E_{D,t_N}Y_N(u_i)^2
                         \le \mathbb E_{t+}Y(u)^2 .
 \qquad}                                                            \tag{1}
$$
右边是单侧连续真空。本页只用[周期二次源在零点的右导数](../diagonal/endpoint.md#结论)，允许热折点。

特别在 $P$ 可微的质量，令 $C_N$ 为无偏周期热力学聚点的动能单位协方差，$C_{N,D}$ 为开盒协方差。对 $u=e_j\psi$，$\psi$ 关于各胞中面对称，开盒内每个 $d$ 胞只取这个固定形状的三个分量。写 $T$ 为从格面到这些读数的线性算子，则
$$
     \Delta_{N,H}=T(C_{N,D}-C_N|_D)T^\mathsf T\succeq0,\qquad
     \|\Delta_{N,H}\|\le C_\psi,\qquad
     \limsup_H\limsup_N L^{-3}\operatorname{tr}\Delta_{N,H}=0 .
                                                                    \tag{2}
$$
因为各列测试互相正交、范数有界，[开盒序 (2)](open.md#开盒)给前两项。由[无偏周期联合极限](../gauge/unique.md#结论)，每一列的真空方差收敛到对应右端。此处固定 $H$ 时只有有限个列。反射只改相应分量的符号。若增加 $D\setminus Q$ 中的整胞和部分胞测试，只要每个坐标支在自己的胞内、范数有界，由算子界多付 $O_\psi(L^2)$ 的迹。

## 终点读数的两向比值

先在有限环面，$\mathbb P_0$ 为无偏齐次律，$\mathbb P_1$ 为[外域高质量、小精度](open.md#从一张环面取得)的 $\mathbb P_{M,\zeta}$。对两者用同一正增广。[外壁公式 (3)–(4)](../gauge/boundary.md#只保留一份无违反的权重)以 $Q$ 为内盒，标记深区覆住 $D$ 外部，乘无违反因子 $\mathcal D$。其在所用守卫事件 $\mathcal E$ 上为一。两份 $\mathcal E$ 的概率均至少 $1-\delta_H$，$\delta_H\to0$，由[统一守卫 (3)](open.md#守卫不受外部精度影响)。这里在 $Q$ 扩大 $12d$ 内使用守卫，外面尚有足够余量。原格增添的非负密度只读深保留处的模长和实面，故完全进入外部因子。即使它无界也可作非负截断后单调收敛。

高度 $H$ 在 $Q$ 内的复标量与内部键合记为 $x$，跨盒键记作 $v$，其余终点与保留数据记作 $w$。设 $\mathcal U$ 是 $Q$ 内允许模长 $C_0\ell_H^2$ 及存在共同小规范的区域，规范中内部键角至多 $C_1 g_H\ell_H^2$。$S(x)$ 为[远离盒壁的有效密度](../gauge/boundary.md#远离盒壁的有效密度)的 $S_Q^{t_N}$。取任意非负终点函数 $B(x)$，令
$$
             I(B)=\int_{\mathcal U} B(x)e^{-S(x)}\,dx .
$$
固定 $w$，以 $f(x,v;w)$ 表带 $\mathcal D$ 的终点密度，两份律分别计算。用 $\mathcal U^+$ 表含原可用终点和[跨壁拼接](../gauge/boundary.md#终点的两种读数)所得终点的放宽允许域。记
$$
     I_w^+(B)=\int_{\mathcal U^+}B(x)f(x,v;w)\,dx\,dv,\qquad
     I_w^0(B)=\int_{\rm 可用}B(x)f(x,v;w)\,dx\,dv .
$$
对每一份可用的 $x,v$，以及任意 $x'\in\mathcal U$，可按外部及新内部各自的小规范拼好所有跨键 $v'$，每键任选一段宽度 $2g_H$ 的弧。所得表在 $\mathcal U^+$ 中，$\mathcal D$ 的正积分公式适用。由[远离盒壁的有效密度 (4)](../gauge/boundary.md#远离盒壁的有效密度)，
$$
    f(x',v';w)\ge e^{-b_H+S(x)-S(x')} f(x,v;w),
        \qquad b_H=C\eta_H L^3+C a_H^{-6} L^2,\qquad \eta_H\to0 .
$$
比较时只对新实现作一次支在 $Q$ 内的规范对齐，不将依赖实现的规范用作积分变量换元。该比较对每份起始实现分别使用，两份起始实现之间无需选相同的外部规范。

对目标 $x',v'$ 积分，得
$$
      I_w^+(B)\ \ge\ (c g_H)^r e^{-b_H} I(B) e^{S(x)} f(x,v;w)
$$
对每份可用的 $x,v$ 成立，其中 $r=O(a_H^{-2}L^2)$ 为跨键数。两边乘 $e^{-S(x)}B_0(x)$ 对可用起点积分，左边可扩大到 $\mathcal U$ 并用跨键全 Haar 体积一。于是
$$
       I_w^0(B_0) I(B)
              \le e^{b_H}(c g_H)^{-r} I(B_0) I_w^+(B).
$$
在第一份律中令目标函数为一，在原真空中令起点函数为一。分别积分外部数据，即有
$$
 \begin{aligned}
    \mathbb E_1[\mathbf1_\mathcal E B(x)]
       &\le e^{b'_H} I(B)/I(1),\\
    \mathbb E_0[\mathcal D\mathbf1_{\mathcal U^+}B(x)]
       &\ge (1-\delta_H)e^{-b'_H}I(B)/I(1),
                    \qquad b'_H=b_H+r|\log(cg_H)|=o(L^3).
 \end{aligned}                                                      \tag{3}
$$
第一行用所有终点总积分至多一，第二行用原可用终点质量至少 $1-\delta_H$。$0<I(1)<\infty$ 由固定高度站项有界及小角、单位盘的正体积得到。

## 平方窗

令 $Z_{i,H}$ 为用终点面主角除以 $g_H$ 代替 $\mathfrak f$ 的高度 $H$ 测试，按 $a_H^{3/2}$ 归一，采样 $u_i$。在 (3) 两边的被积式上均有
$$
                 Z_{i,H}=(v^H_i,\mathfrak f)
$$
对确定的最细表 $v^H_i$。确实所有被读面的后代远离保留区，正活动窗内最细面有主支且每一步主角足够小，按[真实粗面递推 (8)](hole.md#保留端的真实粗面)逐次平均。只需内区在 $\mathcal D$ 权中的实际小窗，不要求第二行的全部细数据都在原守卫事件上。作为**线性**真面读数，$Z_{i,H}$ 也延拓到未截断配置。与 $Y_N(u_i)=(v_i,\mathfrak f)$ 的差满足
$$
     \|v_i-v^H_i\|_2\le C_u a_H.
$$
按[转置平均误差](../insertion/variable.md#复制一个大窗)，权重归一且移动至多 $C a_H$。固定窗与各胞壁有正距，故充分大 $H$ 时不同胞的这批表支撑互离。

在 (3) 取 $B=\exp(s\sum_i Z_{i,H}^2)$，固定充分小 $s>0$。在左边第一行先条件于 $\mathcal E$ 用 Jensen。由[开盒上界 (2)](open.md#开盒)的有限参数次高斯界，每一项在去掉 $\mathbf1_\mathcal E$ 时只多付 $C_u\delta_H^{1/2}$ 的均值误差。在右边第二行可放开全部限制，使用真实线性读数。得到
$$
 \frac1m\sum_i\mathbb E_1 Y_N(u_i)^2
       \le C_u(a_H+\delta_H^{1/2})
          +\frac{2b'_H+2|\log(1-\delta_H)|}{sm}
          +\frac1{sm}\log\mathbb E_0\exp(s\sum_i Z_{i,H}^2).
                                                                    \tag{4}
$$
在最后一项用平方和的 $1+a_H,1+1/a_H$ 比较，再作 Cauchy。将 $s$ 换成 $2s(1+a_H)$、分母换成 $2sm$ 后，可把 $Z_{i,H}$ 换成 $Y_N(u_i)$，另付 $O_u(a_H)$。确实误差平方和的指数矩以独立标准高斯线性化，用支撑互离和范数界得到每项对数 $O_u(s a_H)$。

固定 $H,N$，先在 (4) 左边送 $M\to\infty,\zeta\downarrow0$ 得开盒。右边的真空期望由[逐胞反射上界](../bound/chess.md#带实面源的棋盘)至多为将该平方窗复制到全环面后的每胞值的 $m$ 次幂。此处直接将非负指数作为各侧字母，在镜面内无支撑，Cauchy 证明逐字适用，也可先截断。选环面为 $d$ 盒的任意充分大偶倍数，先后送周期及 $N$，由[二次压强](../diagonal/quadratic.md#结论)，(4) 最后一项变成至多
$$
              d^3\frac{\Pi(t,2s(1+a_H))-P(t)}{2s}+O_u(a_H).
$$
先送 $H\to\infty$，再送 $s\downarrow0$，由[右导数](../diagonal/endpoint.md#结论)得 (1)。
