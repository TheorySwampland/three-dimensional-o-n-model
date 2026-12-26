# 原格流的全距离双边界和升温质量函数

**条件推导，待复核。** 先只假设三维临界自由 XY 的标准柱曲率一致有界，$\beta_c=\beta_\chi$。以下使用[缩放流谱底 (1)](edge.md)。设 $b\in[\beta_c/2,\beta_c]$，磁质量 $m=m_{\rm ax}(b)$，$\xi=1/m$，$m=0$ 时为无穷。令
$$
          L_b(n)=\mathbb E_b j_i(0)j_i(ne_\tau)
           \quad\text{或}\quad -\mathbb E_b j_\tau(0)j_\tau(ne_\tau),
                    \qquad i\ne\tau,\quad n\ge1 .
$$
两种选择分别用切向和法向的实际正向键流。

## 逐距离及谱权

对每个 $\epsilon>0$，有 $c_\epsilon>0,C<\infty$，使
$$
    \boxed{\qquad
        c_\epsilon\, (1+\min(n,\xi))^{-4}e^{-(2+\epsilon)mn}
               \ \le L_b(n)\le\
        C (1+\min(n,\xi))^{-4}e^{-2mn}
                \qquad(n\ge1).
    \qquad}                                                        \tag{1}
$$
尤其临界轴向两种流在所有距离上都是 $n^{-4}$ 量级。没有对两侧的常数随 $\epsilon\downarrow0$ 作定量估计。

令 $\lambda_b$ 为实际原格单流的正能量测度，$L_b(n)=\int e^{-(n-d)E}\,d\lambda_b(E)$，$d$ 对切向为零、法向为一，可有转移核对应的无穷能量。由[原格阈值](../mass/threshold.md#谱的下限)，测度支在 $[2m,\infty]$。对每个固定 $A<\infty$ 与 $\delta>0$，对所有充分大 $s$ 有
$$
          sm\le A\quad\Longrightarrow\quad
          c_{A,\delta}s^{-4}\le
                 \lambda_b\big([2m,2m+\delta/s]\big)
                         \le C_{A,\delta}s^{-4}.                   \tag{2}
$$
上界来自[单键能带估计 (1)](band.md#输入和格点结论)压到真空列。下界若失败，取 $s\to\infty$ 的坏列，$sm\to v$。正测度 $s^4\lambda_b(d(E/s))$ 的意思是将 $\lambda_b$ 按 $E\mapsto sE$ 推前再乘 $s^4$。这些测度在每个有限能带质量有界，且任意正 Laplace 权下有一致紧尾，由同一能带估计或先给半段正传播即可。取任一模糊极限，其 Laplace 变换正是 $s^4 L_b(\lfloor us\rfloor)$ 的分离极限。由[平面片与交换子](edge.md)，支撑从 $2v$ 开始。区间 $(2v-\delta/3,2v+\delta/3)$ 有严格正的极限质量，而格点上低于 $2sm$ 的部分恒为零，矛盾。

在 $n\le\xi$ 用 (2) 取 $s=n,\ \delta=1$ 即得下界，$n>\xi$ 时取 $s=\lfloor\xi\rfloor,\ \delta=\epsilon/2$。上界给 $L_b(n)$ 的正测度先付约 $\min(n,\xi)$ 步的能带衰减 $C(1+\min(n,\xi))^{-4}$，其余步付谱底指数。于是 (1) 在 $\min(n,\xi)$ 足够大时成立。

补充有限尺度的统一性。对有界 $n$ 且 $m$ 充分小，用已得的一枚固定大距离下界和正谱矩单调。对 $m$ 与零相隔的余下紧温带，单键谱随 $b$ 模糊连续，因为固定距离正谱矩由[亚临界的连续性](../mass/inversion.md)及局部自由态连续性给出。在此温带后者也可直接用[单端删边](collar.md#整块与整壳的总变差)，先统一近似为有限自由盒，再用有限盒连续性。由[固定温度的两类单键谱底等号](../mass/threshold.md)及 $m$ 连续，$\lambda_b([2m,(2+\epsilon)m])$ 在该紧带上一致离零。可用相同的开区间反证法。能量上盖只用总范数及 $m\le m(\beta_c/2)$。至此得全部 (1)。

一个便于比较的形式是，给任何 $A<\infty$，只要 $R\to\infty,\ Rm\le A,\ n/R\to\infty$，便有
$$
             -\frac{R}{2n}\log(R^4 L_b(n))-Rm\longrightarrow0 .
                                                                    \tag{3}
$$
确实 $1+\min(n,\xi)$ 介于 $c_A R$ 与 $1+n$ 之间，故对数中的幂因子只付 $O_A((R/n)\log(2+n/R))$，最后送 $\epsilon\downarrow0$。这里距离比可以任意快地发散。

## 同一升温列的真实质量

另取[积分热对条件](block.md)，采用任一已取得[全阶流响应极限](background.md)的共同列，令
$$
                  b_R(t)=\beta_c-t/T_R,\qquad t\ge0 ,
$$
仍以每个方向的剂量为参数。则有连续不减的函数 $\mathfrak m$，满足
$$
               \boxed{\quad
               R m_{\rm ax}(b_R(t))\longrightarrow\mathfrak m(t)
                    =\tfrac12\inf\operatorname{supp}\sigma_{\parallel,t}
                    =\tfrac12\inf\operatorname{supp}\sigma_{\perp,t}
               \quad}                                                \tag{4}
$$
在 $t$ 的每个紧集上一致。这里 $\sigma_{\alpha,t}$ 是分离单流的能量谱，不是已归一磁窗的谱。特别 $\mathfrak m(0)=0$。没有在此证明 $\mathfrak m(t)>0$ 对某个 $t>0$ 成立。

事实上给 $t_R\to t$，由[只用流方差的紧性](test.md#不需磁场的质量紧性)，$R m_{\rm ax}(b_R(t_R))$ 有界，无需磁尺度条件。若已加磁尺度，也可直接用[升温二点下界](hot.md#同一原列的结论)。任一质量聚点 $\mu$ 按[单流阈值](edge.md)给出相同的时向流谱底 $2\mu$。这一份分离核由[联合生成函数](background.md)沿原列唯一确定。具体在两流支撑互离的开区间先取光滑测试，接触项为零。原格[点流的带间估计及差分](band.md#输入和格点结论)在正时间隙上给连续插值的一致模和上界，故所有点值聚点均由这些测试确定，含空间位移为零的时间轴。由此无需再选热剂量子列。对任意移动参数的这个结论同时给连续性与紧集上一致收敛，单调性来自真实磁质量。若只假定分离两流同列收敛和原格缩放质量有界，相同的识别也成立。

由 (4) 及[化学势零区 (2)](chemical.md#先取格距极限)，同一列上每个归一化热力学化学势压强聚点的零区均恰为 $[-\mathfrak m(t),\mathfrak m(t)]$。若 $\mathfrak m(t)>0$，整个联合空间的中性去真空谱底恰为 $2\mathfrak m(t)$，因为原格偶部给出下界而流给出上界。这里没有先将该空间与磁记录生成的空间等同。

## 剂量和长度的重标

设 $s_R/R\to a>0$，沿同一列 $T_{s_R}/T_R\to b\in(0,\infty)$。用 $1/s_R$ 为新格距时的真实质量函数必为
$$
                         \mathfrak m_{(a)}(t)=a\,\mathfrak m(t/b).
                                                                    \tag{5}
$$
这只是 $s_R m_{\rm ax}(\beta_c-t/T_{s_R})$ 的重写，允许移动剂量。对 $t\le1$，取 $s\asymp R t^{-1/3}$，$t T_s/T_R\lesssim1$。对 $t\ge1$ 取 $s\asymp R t^{-1/(3-d_0)}$，仍有相同上界。故由[原格质量上界](hot.md#同一原列的结论)，
$$
             \mathfrak m(t)\le C
                \begin{cases}
                    t^{1/3},&0\le t\le1,\\
                    t^{1/(3-d_0)},&t\ge1.
                \end{cases}
$$
若 $T_R$ 按 $y>0$ 正则变化且 (4) 在全格距成立，则 (5) 强制 $\mathfrak m(t)=\mathfrak m(1)t^{1/y}$。仅有一条临界极限列时应保留 (5) 左侧的列依赖。
