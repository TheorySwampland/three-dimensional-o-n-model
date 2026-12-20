# 磁化率发散迫使梯度耦合附近出现复零点

## 结论

取[反向场双副本](contrast.md)，先验为两份独立的三维偶周期立方格同温零场模型，固定 $\beta>0$，$3\le N<\infty$，$V=L^3$。置
$$
 Q=\langle\nabla s,\nabla s'\rangle,\quad
 T=\sum_i(X_i-X_i'),\quad
 Z_{L,h}(z)=\mathbb E e^{z Q+h T},\quad
 B_L(t,h)=V^{-1}\log\frac{Z_{L,h}(t)}{Z_{L,0}(t)} .
$$
$z$ 是复耦合，$t$ 是它的实值，$h>0$ 为实数。$B(t,h)$ 表示先取体积的极限。对固定实参数这是有限程有界作用，切盒误差为表面积阶，极限存在。

**九阶差分判据。** 对 $a=h^{1/6}$，记
$$
 J_\beta(h)=a^{-9}\sum_{j=0}^9(-1)^j\binom{9}{j}B(j a,h).
$$
有
$$
 \boxed{\quad
          J_\beta(h)=2P_\beta(h)/h^{3/2}+O_\beta(1).
 \quad}                                                             \tag{1}
$$
因此，磁化率有限时它有界，磁化率无限时它趋于正无穷。若在每个 $0<\beta<\beta_{\rm ord}$ 有一列 $h\downarrow0$ 使 $J_\beta(h)$ 有上界，就能推出 $\beta_*=\beta_{\rm ord}$。

**复零点。** 写 $P=P_\beta(h)$，$M=M_\beta(h)$。假设 $\chi(\beta)=\infty$。每个充分小的 $h>0$ 和依此固定 $h$ 取的所有充分大偶周期格上，$Z_{L,h}$ 与 $Z_{L,0}$ **至少一个**在下述圆盘有零点，
$$
 \boxed{\qquad
          |z|\le C_\beta (h^2/P)^{1/3}\log^2(1/P).
 \qquad}                                                           \tag{2}
$$
这特别适用于 $\beta=\beta_*$。半径是 $o(h^{1/6}\log^2(1/h))$。这不是关于单层逆温度或磁场变量的零点结论。

**实轴上的累积量。** 在同样的温度条件下有一个实耦合
$0<t<C_\beta(h^2/P)^{1/3}$，使
$$
 \boxed{\quad
      V^{-1}\big(\kappa_{9;t,0}(Q)-\kappa_{9;t,h}(Q)\big)
           \ge c_\beta P^4/h^6
           \ge c'_\beta M^4/h^2\longrightarrow\infty .
 \quad}                                                             \tag{3}
$$
$\kappa_{9;t,h}$ 是按 $e^{t Q+hT}$ 归一后的九阶累积量，$t$ 可以依赖 $h,L$。故仅在零耦合本身控制若干固定阶的导数尚不够。

## 反向场的统一界

[双副本指数矩 (1)](contrast.md#结论)直接给
$$
               B_L(0,h)=2P_{\beta,L}(h),\qquad
            0\le B_L(t,h)\le C_\beta h^2 t^{-3}\quad(0<t\le1).       \tag{4}
$$
代入差分，$j\ge1$ 的每项在除以 $a^9$ 后有界，得到 (1)，再用[不可和的小场下界](field.md)。若 $\chi(\beta)<\infty$，则 $P_\beta(h)\le h^2\chi(\beta)/(2N)$。

当 $\chi=\infty$ 时，令 $\delta=A(h^2/P)^{1/3}$，取 $A$ 为充分大的固定常数，使 $C_\beta A^{-3}\le2^{-12}$。由 $P/h^{3/2}\to\infty$，$\delta=o(h^{1/6})$。先固定 $h$，再对充分大偶数 $L$ 有
$$
                B_L(0,h)\ge 3P/2,\qquad
                0\le B_L(t,h)\le 2^{-12}P\quad(\delta\le t\le1).
                                                                         \tag{5}
$$
对 (1) 的分子改取 $B_L$ 和步长 $\delta$，下界至少 $P$。九次应用微积分基本定理，分子等于
$$
                -\int_{[0,\delta]^9}
                         \partial_t^9 B_L(t_1+\cdots+t_9,h)\,d^9t .
$$
对实轴上的光滑函数，该平均必在 $(0,9\delta)$ 达到。对数配分九阶导数就是累积量，因此左端至少 $P/\delta^9$ 在某个实参数处成立。用 $P\ge hM/2$ 及 $M/\sqrt h\to\infty$ 即得 (3)。

## 从实区间推向复耦合

设 $0<R\le1$ 且两个配分函数在 $|z|<R$ 都没有零点。取在零点取实值的解析对数，令
$$
          f_j(z)=V^{-1}\log[Z_{L,j}(z)/Z_{L,j}(0)]
                                      \quad(j=0,h).
$$
因 $|Q|\le12V$，有 $\Re f_j(z)\le12R$。函数 $f_j/(24R-f_j)$ 模长至多一，在零为零，故由 Schwarz 引理在 $|z|\le R/2$ 有 $|f_j|\le24R$。于是 $B_L(z,h)=B_L(0,h)+f_h(z)-f_0(z)$ 在此盘被绝对常数控制。$n$ 次 Taylor 截断 $p_n$ 在 $[0,R/4]$ 上的误差至多 $C 2^{-n}$。取 $n\asymp\log(1/P)$ 使误差至多 $2^{-12}P$。

若 $R\le8\delta$ 已得到所需上界。否则由 (5)，
$$
        \sup_{\delta\le t\le R/4}|p_n(t)|\le 2^{-11}P,\qquad
                                  p_n(0)\ge3P/2 .
$$
把区间线性变到 $[-1,1]$。次数至多 $n$ 的实多项式在区间外 $x>1$ 处的绝对值，至多是它在区间上的最大绝对值乘 $T_n(x)=\cosh(n\,\operatorname{arcosh}x)$。确实若严格超过，调节 $T_n$ 的倍数使二者在 $x$ 相等，差在 $T_n$ 的 $n+1$ 个交替极值点变号，连同外点便有过多的根。负侧反射即可。零映到区间外，绝对坐标为 $(R/4+\delta)/(R/4-\delta)\le1+16\delta/R$，故
$$
             \tfrac32 P\le2^{-11}P\exp(C n\sqrt{\delta/R}).
$$
因此 $R\le C n^2\delta$。这对任意上述无零盘成立，且 $n^2\delta\to0$，于是放大常数即得 (2)。

用 $u_i=(s_i+s'_i)/2,\ v_i=(s_i-s'_i)/2$ 写实耦合模型，略去常数后其指数是
$$
         -(\beta-t)|\nabla u|^2-(\beta+t)|\nabla v|^2
                         +2h\sum_i v_i^1,\quad
            u_i\cdot v_i=0,\quad |u_i|^2+|v_i|^2=1 .
$$
单点参考律为两份独立球面概率在此变换下的推前。即使 $\beta\pm t$ 都严格位于无自发磁化区间内部，两种变量仍受共同的单点约束。若 $\beta_*<\beta_{\rm ord}$，可在这样的内点发生 (2)、(3)。目前未从单层无序推出这种约束模型的无零邻域或九阶差分界。
