# 只限制活动点相对导数的有号上冲

**研究推导，待复核。** 接[活动点的末图缺口](../traceaxis/charge.md)，三、四分量。这里不用沿主桥控制绝对导数的总和，也不需要逐图上界末态磁窗。只要一项沿途有正有负的积分的上冲不太大，就从初始的**小缺口**推出所有前缀的控制。

固定任意探针 $P$，可取普通二点或该文的平衡表。沿主桥的实际时间 $t$ 读，寿命 $\zeta$，记
$$
   P_t=P(q_t),\quad M_t=\mathbb E[P_\zeta\mid\mathcal H_t],\quad
   D_t=P_t-M_t,\qquad p=P_0,\qquad d_0=\mathbb E D_0 .
$$
$M$ 是鞅，$P$ 连续有界变差且非负。按[当前点的直接代价 (1)](../traceaxis/charge.md#当前点的直接代价)，
$D_t\ge0,\ q_{t,i_t}|\partial_{q_{i_t}}P_t|\le C D_t$。定义
$$
   A_t=-\int_0^{t\wedge\zeta}
              \frac{\partial_{q_{s,i_s}}P(q_s)}{D_s}\,ds,
        \qquad A^+=\sup_t A_t .                                      \tag{1}
$$
零分母取零。每条有限轨迹的最终平方半径逐点正，故该积分路径上绝对有限。$A^+$ 只取累积值的上确界，不把负段去掉。则对 $h\ge0,\ a>0$，
$$
 \boxed{\quad
 \Pr\{\sup_t |P_t-p|>a\}
        \le\Pr\{A^+>h\}+C e^h d_0/a .
 \quad}                                                              \tag{2}
$$
在初窗方差一，探针即 $V_q(f,f)$ 时，$d_0\le\sqrt d$，其中 $d$ 是初图同窗亏损，来自[一根外腿 (1)](../amplitude/tilt.md#一根外腿的高阶相对估计)。故 $d\to0$ 时 (1) 的上冲紧就够了，甚至可用依概率小于 $(1/2-\delta)\log(1/d)$，$\delta>0$。这还给出[实场到无场的转移](entropy.md)，由[末态的指数尾](change.md#只用末态的证明)即得。若有确定的 $h$ 且 $\Pr(A^+>h)$ 很小，(2) 对外端没有额外代价。

## 积分因子

由 $dP_t=D_t\,dA_t$，
$$
        Z_t=e^{-A_t}D_t\ge0,\qquad
        dZ_t=-e^{-A_t}dM_t,\qquad
        dM_t=-e^{A_t}dZ_t .                                         \tag{3}
$$
第一式中的 $Z$ 是非负局部鞅。停在 $A$ 首次达到 $h'>h$ 时，$e^{A_t-h'}$ 是有界可预测乘子，故 $D_t$ 直接用非负上鞅的极大不等式，$M_t-M_0$ 则用下一节的弱一阶界。再由 $P_t-p=(M_t-M_0)+D_t-D_0$，令 $h'\downarrow h$ 即得 (2)。可以先把 $A$ 下方也截在 $-L$，此时固定有限图上 $Z$ 有界，最后 $L\to\infty$；这一步不需要 $A$ 下界在图列上一致。

## 一个弱一阶估计

设 $Z$ 是有界非负鞅，$Y=\int H\,dZ$，$|H|\le1$ 可预测。则
$$
             \Pr\{\sup |Y|>a\}\le 6\,\mathbb E Z_0/a .               \tag{4}
$$
取第一次 $Z$ 或 $|Y|$ 到达 $a$ 的时刻，最晚在过程终止时停止，记为 $\tau$。令 $E=\{Z_\tau>a\}$，有 $|Y_{\tau-}|,Z_{\tau-}\le a$，若在零时已停则按无跳处理。因 $[Y]\le[Z]$ 逐增量成立，且 $|\Delta Y_\tau|\le|\Delta Z_\tau|$，
$$
 \begin{aligned}
 \mathbb E[Y_\tau^2\mathbf1_{E^c}]
   &\le \mathbb E\big([Z]_\tau-(\Delta Z_\tau)^2\mathbf1_E\big)
                 +2a\,\mathbb E[|\Delta Z_\tau|\mathbf1_E]\\
   &\le 5a\,\mathbb E Z_0 .
 \end{aligned}
$$
第一行在 $\mathbb E Y_\tau^2=\mathbb E[Y]_\tau$ 两端去掉 $E$ 上的末跳平方，再估交叉项。第二行用 $\mathbb E[Z]_\tau=\mathbb E Z_\tau^2-\mathbb E Z_0^2$，在 $E$ 上有 $Z_\tau^2-(\Delta Z_\tau)^2\le2a Z_\tau$，零时已停的部分由 $-\mathbb E Z_0^2$ 抵消。结合 $\Pr\{\sup Z\ge a\}\le\mathbb E Z_0/a$ 得 (4)。采用有限寿命的有界图即可。

## 任意分拆

取非负分拆 $P=\sum_j P_j$，下标 $j$ 可为普通两端的位置对。写 $p_j=P_{j,0}$，$d_j=\mathbb E D_{j,0}$，按各自的 (1) 得 $A_j^+$，以及
$$
       r_j=\Pr\{A_j^+>h\},\qquad p=\sum_j p_j,\quad
       d_0=\sum_j d_j.
$$
则
$$
 \boxed{\quad
 \mathbb E\sum_j\sup_t(p_j-P_{j,t})_+
     \le \sum_j p_j r_j+
            C e^h d_0\log\!\left(1+\frac{p}{e^h d_0}\right).
 \quad}                                                              \tag{5}
$$
确实只需将 (2) 在 $0<a<p_j$ 上积分，使用
$\int_0^p\min(1,b/a)da\le C b\log(1+p/b)$，再按 $d_j$ 作 Jensen。零值按连续性处理。在末态，两侧绝对偏差之和的期望至多为 (5) 右端两倍，因为总的末态均值不超过 $p$。若另对总探针使用 (2)，则由点态
$$
       \sup_t\sum_j|P_{j,t}-p_j|
          \le\sup_t(P_t-p)_++2\sum_j\sup_t(p_j-P_{j,t})_+
$$
给出整张表在全部前缀的同时控制。对普通两端也可只用 (5) 先给出末态总探针，再用[末态控制全部前缀](lock.md)。

这条判据与[逐项熵](../traceaxis/charge.md#全部非负分拆)的差别在于允许正负导数在 (1) 内相消。它没有给出实际临界列上的 $A^+$ 紧性。
