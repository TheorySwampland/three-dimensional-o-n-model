# 从单侧占据到迟返命中

**研究推导，待复核。** 取[两档迟返](pairing.md)中三维临界自由 XY 的母根 $R$、普通桥 $\mu_{ff}$、标记积分 $\mathscr M$。取宏观有界格胞 $U$ 包含标记位置，取固定 $h>0$，令 $V=U+Q_{\lceil 3hR\rceil}$。端窗仍与 $V$ 保持正相对间隙。设每个固定的这种 $h$ 及任意 $\varepsilon>0$ 都有 $c_{h,\varepsilon}>0$，使
$$
      \limsup_R\mathscr M\left\{
              \min(S_v^+,S_v^-)<c_{h,\varepsilon}\Gamma_R\right\}
                               \le\varepsilon,                     \tag{1}
$$
其中 $S_v^\pm$ 是由时刻 $v$ 在前后分别首达与 $x_v$ 相距 $\lceil hR\rceil$ 以前的实际时间。则
$$
 \boxed{\quad
    \lim_{\delta\downarrow0}\limsup_R\mathscr M
      \{\text{任一向首达后还访问 } x_v+Q_{\lfloor\delta R\rfloor}\}
            =0 .
       \quad}                                                       \tag{2}
$$
这里控制一次纯步列命中，不要求回来的路停留任何给定的时间。

## 一个可取的输入

对每个固定 $l\ge1$，设沿所取列有[相遇费用](cost.md)中可用的更小一组 $s_l$，按 $l$ 增大严格递减，$R/s_l$ 对固定 $l$ 有界；各自有[两档估计 (1)](pairing.md#只在指定半径用二荷历史)的 $t_l$，常数统一于各固定 $l$，且
$$
               \sup_{l\ge1}\limsup_R W_R/W_{s_l}<\infty .
$$
则[首达前的时间 (6)](power.md#首达前取得两份时间)的证明原样给 (1)。确实给定 $h,\varepsilon$ 后只需查某段有限的 $l$，而每个相应级的迟返时间上极限除以 $\Gamma_{s_l}$ 后为 $O_h(2^{-\beta l})$。这里只要求较小组的数目趋于无穷，无须与 $\log R$ 同阶，也无须 $\log W_R=o(\log R)$。

## 用余下时间测已经到达过的小邻域

先考虑由 $v$ 向过去首达以后还访问该小盒的情形。在正向时间中，这意味着某次到访 $y$ 与 $x_v$ 相距至多 $\delta R$，且该次到访以后、到达 $v$ 以前已有一整段长至少 $c\Gamma_R$ 的时间在 $V$ 内，$c=c_{h,\varepsilon}$。不满足时间要求的标记在 (1) 中。由[整个格胞时间高矩](pairing.md#只在指定半径用二荷历史)，还可限全程在 $V$ 内时间至多 $H\Gamma_R$，取固定 $H$ 充分大，费用上极限至多 $\varepsilon$。

沿正向路仅在 $V$ 中增加时钟。在累计时间达到 $kc\Gamma_R/4$ 的那一次停留结束后，于下一次到达 $V$ 时停下，$1\le k\le\lceil4 H/c\rceil$，不预读这次停留。每个 $k$ 单用原路，若没有相应到达则不用这一项。因为一次停留至多一且 $\Gamma_R\to\infty$，至少一次这样的停止已经读过 $y$，且停后仍含标记 $v$。例如选取落在所述长段中间一半的门槛即可。

对每个停止，在 $U$ 内取 $E$ 为所有已读位置的 $\lfloor\delta R\rfloor$ 邻域，未停时取空。由[小盒命中 (1)](../../non-gaussianity/transport/box.md)，
$$
                   \int |E| R^{-3}\,d\mu_{ff}\lesssim\delta+R^{-1}.
$$
由[体窗的停后小集 (4)](../axis/marked.md#体窗的停后小集)，有某个固定 $\theta>0$ 使
$$
           \int T^+(E)\,d\mu_{ff}\lesssim\Gamma_R(\delta+R^{-1})^\theta.
$$
这次直接取[单纪录形式 (2)](../axis/cell.md#单个超一次纪录上的停后小集)中的 $\rho\in(3-\alpha,3)$ 和[体窗求和](../axis/marked.md#体窗的停后小集)即可，$\theta<1-\rho/3$，归一单位取 $\Gamma_R$，无需三半附近的历史界。由 $x_v\in E$，该项的全部标记时间由 $T^+(E)$ 上界。故 (2) 对过去方向的上极限至多 $2\varepsilon$，因为只加固定多个停止。反读整桥可处理向未来的迟返，送 $\varepsilon\downarrow0$ 即得。
