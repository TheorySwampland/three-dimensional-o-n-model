# 终点接近单根纪录时的相对三半幂

研究推导，待复核。沿用[带终点窗的命中常数](aperture.md)和[分离相遇](link.md)，保留 $a_i$ 对最大指标 $N$ 的依赖。固定整数 $h$，全页在 $N/h\le i\le N$ 操作。按[两类高度段](altitude.md#两种固定块的估计)取短段收益 $\delta_0$，$B$ 为 $y_i$ 的上界且 $B\ge2$。固定 $0<\tau<\min(\delta_0/(8B),1/4,\epsilon)$，$\epsilon$ 是[严格上幂](seal.md)的常数。$J_i$ 是斜率 $1+\tau$ 的历史，$H_i$ 是斜率 $1/2$ 的历史。小量 $\tau$ 可取有理数。另写
$$
      J_i^\star(\sigma)=\max_{0\le l\le i}
                      [(3/2+\sigma)(i-l)-x_i+x_l].
$$

## 结论

存在 $\sigma>0,\eta>0,\ C<\infty$，使 $N/h\le p\le n\le N,\ J_p=0$，且
$$
                   a_n\ge a_i-\eta(n-i)\qquad(p\le i\le n)          \tag{1}
$$
时，
$$
      \boxed{\quad
          x_n-x_i\ge (3/2+2\sigma)(n-i)-C
                              \qquad(p\le i\le n).
          \quad}                                                    \tag{2}
$$
另有不需 (1) 的初步全历史结论。$h$ 充分大固定后，取充分小的 $\sigma>0$，
$$
                    J_n^\star(2\sigma)=o(n).                       \tag{3}
$$
(3) 的误差依赖格距，不能拿它单独替代 (2)。下文把 $\sigma$ 留有余量。

## 从有界普通历史起算

每个 $M<\infty,\epsilon'>0$ 有
$$
      J_i\le M,\quad N/h\le i\le j\le N
        \quad\Longrightarrow\quad
             a_j-a_i\le\epsilon'(j-i)+C_{h,M,\epsilon'} .           \tag{4}
$$
若失败，取 $\delta<\epsilon'/2$。在 $[i,j]$ 取使 $\widehat a_n-\delta n$ 最大的 $n$，其中 $\widehat a=a-W$ 是[窗校正](aperture.md#分母与结论)。则 $n-i\to\infty$，且对 $i\le l\le n$，
$$
       a_n-a_l\ge\delta(n-l),\qquad
                   x_n-x_l\ge(1+\delta)(n-l)-C.
$$
次式由[直接覆盖](altitude.md#两种固定块的估计)。$a_i$ 有固定下界，故 $a_n\ge\delta(n-i)-C$。这里临时用一个更小的历史斜率 $1+\tau'$，取 $0<\tau'<\min(\tau,\delta/2)$。由 $J_i\le M$ 拼接，$n$ 处的该历史有界。在最后 $\lfloor c\delta (n-i)\rfloor$ 个位置里选该历史为零的一处 $m$，$n-m\asymp_\delta n-i$，同[排除单根正幂](altitude.md#排除真表单根常数的正幂增长)。区间中 $a_l\ge\delta(n-i)/2$，用 $c$ 充分小。对 $\widehat a$ 用[有限块平均 (6)](altitude.md#有限块的平稳平均)，此处只需**未校正**的 $\min a_l\to\infty$。确实其作用仅在跳步时消去固定的 $K^8$ 项，见[等比例降图](aperture.md#等比例降图与高度)。于是 $\delta\le \tau'$，矛盾。该结论对任意给定的有界 $J$ 常数适用。

## 从一处 $J=0$ 走到近纪录

先证存在 $c>0,\eta_1>0$，使从 $J_m=0$ 开始、$T=n-m$、且
$$
       a_n-a_l\ge-\eta_1 T\qquad(m\le l\le n)
$$
的区间都有 $x_n-x_m\ge(3/2+c)T-C$。反之可取 $T\to\infty$，上式容差趋零，$\limsup(x_n-x_m)/T\le3/2$。取平稳经验极限，同记 $I,\mathcal G,\mathcal B$，连同相对位置 $t=(l-m)/T$ 一并记录。在任何 $J_l\le M$ 的根上，由 (4) 及近纪录，
$$
                            a_l=a_n+o(T) .                          \tag{5}
$$
先固定 $M$。$a_n\ge-o(T)$ 用 $a_m$ 有固定下界。

若 $a_n/T$ 依子列有严格正下界，则
$$
             \pi(\mathcal G)=1,\qquad (x_n-x_m)/T\to2 .             \tag{6}
$$
说明[有限块平均 (6)](altitude.md#有限块的平稳平均)的细化。仍取固定大块长 $D$。在非高斯的合用事件 $E_{D,b}$，块 $(i,j]$ 首 $\alpha D$ 步内有合用处 $l$，其 $J_l\le b$。由 (5)，$a_l$ 至少为 $T$ 的固定正比例，且 $\widehat a_l-\widehat a_i\le(l-i)+C$。因此若 $a_j$ 未达到此次固定跳步的门槛，则 $\widehat a_j-\widehat a_i\le-\gamma D/2$ 已成立，因为 $W_j-W_i\ge0$；达到门槛时仍由跳步与覆盖有同一上盖，取 $\alpha=\gamma/4$，$D$ 足够大。故在该平均右侧还可减去 $(\gamma/2)\pi(\mathcal B)$，不用对整段取最小值。$I$ 部分由[第二种历史的扣费](ceiling.md#只有高斯和无界历史的尾区间)严格为负，只要有正质量，因为 $J_m=0$。左侧 $\liminf(\widehat a_n-\widehat a_m)/T\ge0$。所以只能有 (6)。这一推论不需反设的平均增量上界。

另一个情形 $a_n=o(T)$。若 $\pi(\mathcal B)=0$，同样得到 (6)。若 $\pi(\mathcal B)>0$，在相对位置上取该部分的本质上确界 $b>0$。于是 $\int_{t<b}v_0>0$，用[非高斯部分 (2)](top.md#结论)及平移不变性。取 $l$ 使 $(l-m)/T\to b,\ J_l=o(T)$。可使
$$
              x_l-x_m\ge\tfrac32(l-m)+c_1T-o(T),\qquad c_1>0 .
$$
在 $b$ 任意小的左邻域固定 $J_l\le M,\ D_l\ge d_*$ 的正质量根，$M,d_*$ 可随邻域变。用[相遇的相对费用 (2)](link.md#结论)从 $m$ 走到 $l$，由 (5) 有 $a_m=o(T)$。先固定邻域再作对角线，$c_1$ 用 $b$ 以前某个固定子段的 $v$ 总增量即可。若 $b<1$，则 $(l,n]$ 的极限没有 $\mathcal B$，且 $a_n-a_l\ge-o(T),\ J_l=o(T)$。仍用前述有限块平均和第二历史，得到该段的平均增量为二。合并必严格超过三半，矛盾。这证明了所需的 $c,\eta_1$。

## 补齐所有内端

设 $J_l=0$，直到 $q>l$ 之间再无零点，允许 $q$ 自身为零点或尚未返回。则 $x_q-x_l\le(1+\tau)(q-l)+B$。另一方面
$$
       B\#\{l<j\le q:H_j=0\}\ge x_q-x_l-(q-l)/2
$$
因为 $H_l=0$，可对历史最大值增量求和。由[短段 (3)](altitude.md#两种固定块的估计)用于 $\widehat a$，加回 $W_q-W_l$ 后得
$$
                         a_q-a_l\le C-c_2(q-l)                     \tag{7}
$$
某个 $c_2>0$。这里 $\delta_0$ 可先缩小到小于一，$\tau$ 的选择给严格余量。

给 (1) 的任意 $i$，取 $l\le i$ 为 $[p,i]$ 中最后一处 $J_l=0$，$q$ 为其下次返回或 $n$，取较早者。$i=l$ 无须移位。将 (7) 与 (4) 从 $q$ 到 $n$ 合用，在 $q=n$ 时后一项为零。由 (1) 得
$$
           (c_2-\eta)(i-l)\le C_{\epsilon'}+
                              (\epsilon'+\eta)(n-i).
$$
先把 $\epsilon',\eta$ 取充分小。对 $[l,n]$ 已有上一节的三半加 $c$ 结论，因 $\eta\le\eta_1$。$x_i-x_l\le2(i-l)+C$，故得 (2)，可先使 $2\sigma<c/2$。

## 无条件的历史项

相邻两处 $J=0$ 的间距在指标 $n$ 附近为 $o(n)$，由[带误差的一次幂 (5)](ceiling.md#从盒和到每个点)。此处可先取 $\tau$ 小于该严格余量。对 $N=n$、$n/h\le i\le n$，若 $n-i\ge\epsilon' n$，两端各移至邻近的 $J=0$ 处，代价 $o(n)$，可在较宽的 $2h$ 范围工作。右端有 $a\ge-C$，区间上 $\max a\le o(n)$，故上一节以前的近纪录条件成立，容差趋零。这给
$$
                   x_n-x_i\ge(3/2+c)(n-i)-o(n).
$$
余下的距离至多 $\epsilon'n$，最后送 $\epsilon'\downarrow0$，对全部位置成立。$i<n/h$ 时，以[严格绝对下幂 (1)](ceiling.md#无序带的普通点积严格慢于三半幂)及 $x_i\le 2i+C$，取 $h$ 充分大即可。这就证明 (3)，还可使其中 $2\sigma$ 换成 $4\sigma$，只须一开始把 $\sigma$ 留小。
