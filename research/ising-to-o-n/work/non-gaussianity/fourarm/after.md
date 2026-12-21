# 两个相近磁端在抵达小盒后的剩余时间

**研究推导，待复核。** 取三维临界自由 XY、W、无纯接触和普通上纪录，用[四段的窗口](arrival.md#一条桥上的四段)中的 $U,V',D_X,D_Y$。在普通 $a\to c$ 桥上取一枚 $x_v\in RU$ 的时间标记，$a,c\in RV'$，$|a-c|\le2\delta R$。设 $C_0$ 为任意固定大常数。从标记反读至首次进入 $a+Q_{\lfloor C_0\delta R\rfloor}$，记余下回到 $a$ 的实际时间为 $S_a$，包括入步点当次停留。仍用 $N=R^3$、$g=g_R$、$m=R^3 b_R$。时间标记以下用未定标的 $dv$。

存在 $a_0,\xi>0$ 使得对 $R^{-a_0}\le\delta\le c_1$、$0<t\le1$，
$$
 \boxed{\quad
    \frac{1}{\delta^3 N^2 g m}\!
      \sum_{a,c}\int\!\int
        \mathbf1_{\{x_v\in RU,\ S_a>tm\}}
                \,dv\,d\mu_{ac}
             \lesssim \delta^\xi/t .
     \quad}                                                        \tag{1}
$$
对 $c$ 端也成立。$Q$ 可以换成落在该邻域内、包含 $a$ 的任意固定集合，因为这只会缩短余下时间。直接按 $G(a-c)$ 计权会损失近对角的分母。这里先保留了在远处的实际标记。

## 把长时间与一次迟返分开

设 $d=\delta^\alpha$，取 $\alpha>0$ 充分小，使[普通终点迟返](terminal.md#反读发生迟返)的 $d^{-P}\delta^\chi\le\delta^{\chi/2}$。若 $S_a>tm$，从 $a$ 正读至标记前，或在 $a+Q_{\lfloor2dR\rfloor}$ 内已使用超过 $tm$，或曾达到距 $a$ 为 $dR$ 后又回到 $C_0\delta R$ 邻域。

端距小于 $\delta^2 R$ 的对，可按 $C\delta^3$ 的总费用舍去，因为每对 $\int T_{RU}\,d\mu_{ac}\lesssim g m$，由[双外腿相对矩 (3)](../interiorbox/power.md)。其余对在 $U$ 内时间的每个固定阶矩均按同一上界单位 $g m^p$ 估计。在 $a+Q_{\lfloor 2dR\rfloor}$ 内则用[任意有限端的集合矩 (3)](../../large-charge/finitebridge.md#结论)，
$$
            \int T_{a+Q_{\lfloor2dR\rfloor}}^p\,d\mu_{ac}
                     \lesssim_p g\,\delta^{-3} (m d^{5/4})^p .
$$
确实上纪录给 $g_{\lfloor c_p\delta^2 R\rfloor}/g\lesssim_p\delta^{-3}$，该页的平滑二荷尺度也由 $7/4$ 顶层界控制。取 $p>12/\alpha$ 再用 Hölder，与远处的一访相乘后，第一种情形的费用至多 $C d/t$。

## 在迟返步停下

从 $a$ 出发到达距离 $dR$ 后，第一次回到 $a+Q_{\lfloor C_0\delta R\rfloor}$ 即停。此规则不依赖终点 $c$。只需要这次停止以后的 $T_{RU}$。置 $l=\lfloor\delta^L R\rfloor$。由[近前缀时间 (3)](middle.md#前缀附近)，对每个保留的 $a,c$，距已读步列至多 $C_2 l$ 的后段时间积分除以 $g m$ 后至多 $C\delta^{-2P_1+L\gamma}$，$P_1,\gamma$ 为固定常数。取 $L$ 充分大，再取 $a_0$ 充分小保证 $l\ge\sqrt R$ 及端距下界足够。

对其余位置用边长约 $l$ 的胞及[换端一次矩](../interiorbox/power.md)。如[内点迟返](middle.md#离已读路径有空隙时换终点)，每对 $a,c$ 的这一部分至多
$$
                      C q_l g
               \sum_{z\in RU'} \mu_{az}\{\text{发生停止}\},
$$
$U'$ 是固定稍大的起点盒，离 $V'$ 仍有固定正距。右侧与 $c$ 无关，每个 $a$ 的 $c$ 至多 $C\delta^3 N$ 种。对 $z$ 固定，把 $a$ 在 $RV'$ 求和，用[离开后返回真实终点的格点估计](terminal.md#反读发生迟返)，总质量至多 $C N g\delta^{\chi/2}$。代入 (1) 后只多付 $q_l/q_R\lesssim \delta^{-\chi/4}$，取 $L$ 后用区间荷比。选取 $\xi$ 为上述几个正幂中的较小者，证明 (1)。本页不需把最后一次穿越某张面的时刻当作停止。
