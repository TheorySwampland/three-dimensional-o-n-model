# 只给磁质量倍增区间的局部热差上界

**条件推导，待复核。** 三维最近邻自由 XY。以 $G_c$ 表 $\beta_\chi$ 的点积，$X_r=\sum_{x\in Q_r}G_c(x)$。由[磁质量反函数](inversion.md)，每个 $T>0$ 确定 $b(T)=m^{-1}(1/T)$。记
$$
   G_T=G_{b(T)},\qquad \chi(T)=\sum_x G_T(x),\qquad
                  D_T(x)=G_{2T}(x)-G_T(x)\ge0 .
$$
本页 $G_T$ 的下标是**真实指数长度**。临界点的盒和用 $X$，热图的整格和用 $\chi$，两者的下界比较是目标之一。

## 只用一项输入

假设有 $C<\infty$，对所有充分大的二进 $T$ 和所有二进 $1\le r\le T$，
$$
        \boxed{\qquad \sum_{x\in Q_r}D_T(x)
                       \le C (r/T)^2 X_T .\qquad}                    \tag{S}
$$
右端使用临界盒和 $X_T$。按 $\chi(T)$、$\chi(2T)$ 或 $\chi(2T)-\chi(T)$ 中任何一项替代它也足够，由[层谱尾](limit.md#同一格距和磁单位)已有 $\chi(2T)\lesssim X_T$。在使用 (S) 之前没有假定反向可比。

(S) 只在 $r/T$ 小时有内容。一个充分条件为
$$
  \|D_T\|_{\ell^3(Q_T)}\lesssim X_T/T^2,                              \tag{1}
$$
用 Hölder 即可。也可把 $D_T$ 换为
$$
  \int_{b(T)}^{b(2T)}
       \sum_{ij\ {\rm 无向邻边}}
              \operatorname{Cov}_{\beta}(s_0\cdot s_x,s_i\cdot s_j)
                         \,d\beta .                                  \tag{2}
$$
在每个固定温度区间，(2) 与 $D_T(x)$ 相等，见[有限图积分再穷竭](inversion.md#温度导数的两侧)。不必要求每个温度分别有相同的集中度上界。**尚未对自由 XY 证明 (S)。**

## 一条共同格距列上的结论

可取[双向非高斯复返](../../../ising-to-o-n/work/non-gaussianity/selection/return.md)的同一条临界格距列 $1/R$。若另有[周期柱曲率的尾部下密度输入](../current/density.md)，则可取该页给出的磁场与全阶流共同复返列，并保留它的临界结论。以下都先选一次临界列。在此列上，(S) 给出对每个 $0<\mu<\infty$ 的以下结论，常数可在正紧段统一。

* 精确逆温 $b(R/\mu)$ 的磁化率满足
  $$
                    \boxed{\qquad \chi(R/\mu)\asymp_\mu X_R.\qquad}   \tag{3}
  $$
  取相同临界磁单位 $(R^3 X_R)^{-1/2}$，每个热磁聚点在分离支撑上非零，[可见磁谱底](limit.md#一个二阶矩与一个层谱检验)为某个 $M_\mu\in[\mu,\infty)$。每个非零电荷的磁谱底为 $|q|M_\mu$，中性去真空为 $2M_\mu$。[单流 Ward](../current/start.md#一条可直接使用的临界列)有非零分离读数。
* 短距离磁盒有相对恢复。对 $1\le r\le R$，
  $$
       0\le 1-\frac{\sum_{Q_r} G_{R/\mu}}{X_r}
                             \lesssim_\mu (r/R)^\eta                 \tag{4}
  $$
  其中 $\eta>0$ 固定。这也给非负小窗的二点恢复。对于固定非负非零紧支光滑窗，将其缩至 $r/R$ 的大小，热与冷方差之差除以临界方差至多为同阶量。只需按格点积窗估计分子，用窗在某个小盒的正下界和固定倍率盒和比较估计分母，取 $r$ 充分大。
* 可在同一列再抽一次得到所有固定 $\mu>0$ 的磁矩极限。若有上述尾部下密度输入，还能同时取全阶混合流，得到[共同局域重构](../insertion/selected.md)及非高斯热磁场，真空流谱支撑至少为 $2\mu$，见[热侧双流](../bound/heating.md)。未从磁谱底等号推出流谱取等。
* 记 $\nu_\mu$ 为热磁极限的点积位移测度，$\lambda\in(0,2)$ 为临界复返场在两个伸缩方向的盒和指数。在参数趋向零和无穷时，均有
  $$
    \boxed{\qquad
         \nu_\mu(\mathbb R^3)=\mu^{-\lambda+o(1)},\qquad
         M_\mu=\mu^{1+o(1)},\qquad
         \xi_{2,\mu}=\mu^{-1+o(1)} .
    \qquad}                                                         \tag{5}
  $$
  $\xi_{2,\mu}^2=\int y_t^2\,d\nu_\mu/(2\nu_\mu(\mathbb R^3))$。这里先取格距极限。式 (5) 没有给固定 $\mu$ 的 $M_\mu=\mu$，准确偏差还可用[双流中点](midpoint.md#一个判据和定量的余项)判断。

## 同时保住临界的两个方向

所需原格条件是存在 $\eta>0$，对全部整数 $1\le s\le R\le l$，
$$
      c(l/s)^\eta\le X_l/X_s\le C(l/s)^{2-\eta}.                     \tag{6}
$$
[磁四阶亏损的双向选列](../../../ising-to-o-n/work/non-gaussianity/selection/anchor.md#同时向两边计数)已有此式。说明为何可将它放到全阶流的**同一**列上。令 $E$ 为磁亏损高于一个小固定门槛的二进指标，所有长前缀下密度至少为 $a>0$，由[四阶亏损的正频率](../../../ising-to-o-n/work/non-gaussianity/selection/density.md)。在[全阶流的选列步骤](../current/density.md)中，去掉前后各 $o(N)$ 步后仍有至少 $a_1 N$ 枚联合标志。其统一柱上界及严格增长纪录给固定四阶亏损，见[两源四阶界的用法](../bound/selection.md#只测标准柱的充分条件)。把 $E$ 的门槛再取小使这些标志都在 $E$ 中。

只删去从某一侧读起、有一段 $E$ 密度小于 $\alpha$ 的 $E$ 中指标。对过去一侧，贪心选不交失败区间，删去至多 $\alpha N$ 个 $E$ 点。对未来一侧，一个起点不晚于 $N$ 的失败区间必结束于 $2N/a$ 以前，只须取 $\alpha<a/2$。故至多再删 $2\alpha N/a$ 个 $E$ 点。取 $\alpha$ 足够小使两项和小于 $a_1N/2$。由[一次增长及一次谱降 (2)](../../../ising-to-o-n/work/non-gaussianity/selection/anchor.md#两个单步增量)沿两边累乘即得 (6)。将剩下的共同标志写入经验表再取复返点，保留原有全部包络。此处用了全部磁亏损指标的正**下**密度，没有把联合好前缀误作在每个更大前缀中都稠密。

## 从一组增量到短距离

对 $t=R/\mu$ 及 $1\le r\le t/2$，取 $T_0$ 是不大于 $t$ 的最大二次幂。由逆温的单调及左连续，
$$
    \sum_{Q_r}(G_c-G_t)
      \le\sum_{j\ge0}\sum_{Q_r}D_{2^jT_0}
      \lesssim r^2\sum_{j\ge0}\frac{X_{2^jT_0}}{(2^jT_0)^2}.            \tag{7}
$$
$r$ 不是二次幂时向上取整。用 (6)，$T\ge R$ 的部分至多 $C r^2 X_R/R^2$。$T_0\le T<R$ 时只有依赖 $\mu$ 的有界多项，$T_0\asymp_\mu R$。再由 (6) 的 $l=R,s=r$ 版本得到 (4)。若 $t/2<r\le R$，放大常数即可。

固定充分小的 $\epsilon_\mu>0$，取 $r=\lfloor\epsilon_\mu R\rfloor$，右端可小于一半。因 $X_r\gtrsim_{\epsilon_\mu}X_R$，这给 (3) 的下界。上界是层谱尾。由 (6) 的下幂，临界位移测度无原点原子，故[磁非退化判据](limit.md#一个二阶矩与一个层谱检验)适用。

同时取参数时，将[单指数磁窗](turn.md#定温和二分)中的 $F_R$ 直接复合 $b(R/\mu)$，它在 $\mu$ 上有界不增。按有理指标和至多可数个跳点取共同 Helly 子列，再用[磁矩增量 (4)](turn.md#磁矩随参数的连续性)得到全部磁矩极限。若还需全阶流，同时对[带源纯虚偏移](source.md#全阶共同选列)的可数族作同一步骤即可。两源转角比较及[四阶判据](source.md#热磁场的非高斯性)给非高斯热磁场。无额外流输入时，任意预定可数个 $\mu$ 的一般单流可以共同再选列，所有 $\mu$ 的梯度槽已由磁矩决定。

## 变动参数的两个端点

令 $M_c(s)=\nu_c(Q_s)$，$s$ 为物理长度。先固定 $\mu$ 和 $0<\ell\le1/(2\mu)$，在 (7) 用 $r=\lfloor\ell R\rfloor$。$X_{\lfloor sR\rfloor}/X_R\to M_c(s)$。不需要 $T_0/R$ 有极限，用 $2^jR/(2\mu)\le 2^jT_0\le 2^jR/\mu$，结合 (6) 给右端可和上盖，得
$$
 0\le M_c(\ell)-\nu_\mu(Q_\ell)
       \lesssim \ell^2\sum_{j\ge0}\frac{M_c(2^j/\mu)}{(2^j/\mu)^2},
 \qquad \nu_\mu(\mathbb R^3)\lesssim M_c(4/\mu).                      \tag{8}
$$
后一式在层谱尾截到 $\lceil4R/\mu\rceil$。这些常数都与 $\mu$ 无关。由[双向复返](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#结论)，$M_c(s)=s^{\lambda+o(1)}$ 在零和无穷两端成立。因 $\lambda<2$，级数为 $\mu^{2-\lambda+o(1)}$。在跨过物理尺度一的情形，将级数分开并对两段分别用 $\lambda\pm\epsilon$ 的幂求和即可。

固定 $0<\epsilon<1/4$。在 $\mu\to\infty$ 时取 $r_2=\mu^{-1-\epsilon}, r_1=\mu^{-1-2\epsilon}$，在 $\mu\downarrow0$ 时取 $r_2=\mu^{-1+\epsilon}, r_1=\mu^{-1+2\epsilon}$。于是 $r_1<r_2$，$M_c(r_1)=o(M_c(r_2))$，且 (8) 在 $r_2$ 的右端为 $o(M_c(r_2))$。故热测度在两盒之差的质量至少为 $M_c(r_2)/2$。联合 (8) 上界并令 $\epsilon\downarrow0$ 给出总质量的幂次。

由[层谱边缘 (4)](limit.md#一个二阶矩与一个层谱检验)及立方对称，
$$
   \frac{M_c(r_2)}{2\nu_\mu(\mathbb R^3)}
            \le 3e^{-M_\mu r_1},
   \qquad
     \xi_{2,\mu}^2\gtrsim r_1^2\frac{M_c(r_2)}{\nu_\mu(\mathbb R^3)} .
$$
因而 $\mu\le M_\mu\lesssim_\epsilon (1+|\log\mu|)/r_1$。再用 $\xi_{2,\mu}\le1/\mu$，送 $\epsilon\downarrow0$ 即得 (5)。

## 条件的范围

若 (S) 的二次幂可换成 $q>2$，则 (7) 中直接用滑动红外 $X_T\lesssim(T/R)^2 X_R$，可在所有尺度得 (3)、(4)。有 (6) 时只须 $q>2-\eta$，(4) 的指数相应改为 $q-2+\eta$。又可把 (S) 的常数换成随 $T$ 变化的非负 $C_T$，只要沿所选 $R$ 对每个固定整数 $h$ 都有
$$
            \sup_R\sum_{j\ge h}2^{-\eta j} C_{2^jR}<\infty
$$
（只计 $2^jR$ 已定义的项），(3)、(4) 仍成立。这最后的放宽不直接保证变动参数的 (5)。
