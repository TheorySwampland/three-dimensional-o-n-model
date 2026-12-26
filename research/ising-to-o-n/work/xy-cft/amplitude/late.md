# 固定两端的普通桥在走远后返回起点小盒

**研究推导，待复核。** 沿用[停时稀疏集](sparse.md)的三维零场临界自由 XY 与非零全格距磁极限。以 $\Pr_{a\to t}$ 记按质量归一的单份普通桥。距离取最大范数。设 $D=|a-t|$，$\sigma_R$ 是首次到达距 $a$ 为 $R$ 的点。则存在 $C,\eta>0$，对任意 $1\le h\le R\le D$，
$$
 \boxed{\qquad
   \Pr_{a\to t}\{\sigma_R\text{ 以后曾到达 }a+Q_h\}
                                           \le C(h/R)^\eta .
 \qquad}                                                            \tag{1}
$$
允许 $t$ 在无穷远，有限端点也不必对任何位置求平均。事件只要求一次几何到达，不设在小盒内的停留时间下界。思路来自[终点窗下的迟返](../../non-gaussianity/fourarm/terminal.md)，在换终点之后查新桥是否曾到过原来那枚**确定**终点的小邻域。

## 一枚未动的标记

先记录[同一点的换腿](../../non-gaussianity/interiorbox/mark.md#在同一个点换腿)在此处的输入。给一张任意削弱的图，在 $y+Q_{Ll}$ 内仍完整，$L$ 取充分大的固定常数。$u$ 在该大盒外，$|y-a|\ge s\ge4l$，$a$ 可在削弱区。$H_{u a}^*(y)$ 为当前带实际振幅的 $C_*(2y-u-a)$。则
$$
         H_{u a}^*(y)\lesssim
                    \frac{g_s}{l^3 g_l}
                       \sum_{w\in y+Q_l} H_{u w}^*(y).                \tag{2}
$$

为说明这里不需要磁高斯或荷比慢变，取 $y+Q_l$ 中的两枚点 $v,w$，只对它们彼此及距 $y$ 都至少 $c l$ 的项求和。则
$$
                 \sum_{v,w}' H^*_{v w}(y)\gtrsim l^6 b_l g_l .
$$
确实可先将 $y$ 也在一小盒中移动，三者分属间距约 $l$ 的小盒，直径及三盒总跨度可先缩至 $l/4$ 内。在全格用[分离三点](../../embedding/association/harmonic-bridge.md#结论)得下界。$H_{v w}(y)$ 是 $v\to w$ 在 $y$ 的时间积分两倍，三者求和后由[全程二次矩](occupation.md#允许重访)、[六面命中上界](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)和 Cauchy，去掉出半径 $L l/2$ 大盒的路至多损失 $C l^9 b_l g_l\sqrt{g_{\lfloor Ll/4\rfloor}/g_l}$。未出路径删去盒外边后权不减。取 $L$ 大，选一枚平移前的好标记，将此自由盒平移至该标记落在 $y$，由 Ginibre 恢复当前图。小的有界 $l$ 可用有限连通子图及调整常数。

写 $F$ 为当前二点。用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
 \begin{aligned}
   H^*_{v w}(y) F(y,u)&\le H^*_{u v}(y) F(y,w)+H^*_{u w}(y) F(y,v),\\
   H^*_{u a}(y) F(y,w)&\le H^*_{u w}(y) F(y,a)+H^*_{a w}(y) F(y,u).
 \end{aligned}
$$
首行求和给 $\sum_w' H^*_{u w}(y)\gtrsim l^3 b_l F(y,u)$，只要求 $c l\le |w-y|\le l$。次行在同一短壳求和，$F(y,w)\gtrsim g_l$ 由留盒，$H^*_{a w}(y)\lesssim b_l g_s$ 由[单远端](../../large-charge/onefar.md#结论)，即得 (2)。

## 路径曾到过另一枚固定终点

把普通桥反读成 $t\to a$。取 $\delta=h/D$，仅需处理小的 $\delta$。在任一到达步按已读资料停止，采用[停时稀疏集](sparse.md)的记号。设
$$
        A=\{\operatorname{dist}(a,\mathcal P)\le h\},
               \qquad U=a+Q_{\lfloor D/8\rfloor}.
$$
未停止时取空事件。则存在 $\chi>0$ 使
$$
           \mathbb E_{t\to a}
                    \left[\mathbf1_A\sum_{y\in U}T_y^+\right]
                                      \lesssim\delta^\chi\Gamma_D.    \tag{3}
$$
这里停止规则可以知道确定点 $a$ 的位置。换另一枚终点时仍沿用同一规则，不预读实际终点的标签。

取 $e=\delta^{1/20}, f=\delta^{1/40}, l=\lfloor eD\rfloor, s=\lfloor fD\rfloor$。距 $\mathcal P$ 不超过 $2Ll$ 的部分用[后段时间 (1)](sparse.md)付 $C e^\theta\Gamma_D$。距 $a$ 不超过 $2s$ 的部分用[小盒上占据 (1)](occupation.md)付 $C f^{5/4}\Gamma_D$。对于其余 $y$，当前 $y+Q_{Ll}$ 确实未改动。在停下的图上用 (2)，因为单访正是时间的两倍，保持同一个前缀并按 $w$ 重排得到
$$
  \mathbb E_{t\to a}\left[\mathbf1_A
                \sum_{y\ \mathrm{其余}} T_y^+\right]
   \lesssim \frac{g_s}{G(t,a) l^3 g_l}
            \sum_{\substack{w\in a+Q_{\lfloor D/4\rfloor}\\ |w-a|\ge s}}
              \int \mathbf1_{\{\gamma\cap(a+Q_h)\ne\varnothing\}}
                              \sum_{y\in U}T_y\,d\mu_{t w}.
$$
$\mu_{t w}$ 只除真空配分。每次换端都保留了 $A$ 中的那次历史到达，放开停止条件后只要求全程曾到达即可。各 $y$ 共用同一规则，固定 $w$ 后不会多计同一个 $y$ 的时间。

对各 $w$，命中质量由[小盒命中](../../non-gaussianity/transport/box.md)至多 $C(h/s)g_s$。与全程二次矩合用，上式除以 $\Gamma_D$ 后至多
$$
       C \frac{D^3g_s}{l^3 g_l}\sqrt{\frac{h g_s}{s g_D}}
           \lesssim e^{-3} f^{-3/2}(\delta f^{-5/2})^{1/2}.
$$
这是 $\delta$ 的正幂，证明 (3)。

## 在真终端的首段内停止

令 $d=R/D$。先证明有固定 $P,\chi_1>0$ 使
$$
   \Pr_{a\to t}\{\sigma_R\text{ 后抵达 }a+Q_h\}
                           \le C d^{-P} \delta^{\chi_1}.             \tag{4}
$$
取 $S$ 为从 $a$ 起首次到达距 $a$ 为 $\lfloor R/16\rfloor$ 前的时间。由[首达幂下尾](first.md)，当 $v\Gamma_D\ge16$，
$$
               \Pr\{ S\le v\Gamma_D\}
                             \lesssim d^{-P}v^c
$$
对某个 $c>0$ 成立，使用 $\Gamma_D/\Gamma_{\lfloor R/16\rfloor}\lesssim d^{-3}$。$R$ 有界时直接加大 (4) 的常数与 $P$。

去掉这个小时间事件，以及 $U$ 内总时间大于 $\Gamma_D/v$ 的事件，后者概率至多 $C v$。沿 $t\to a$ 正读，在 $U$ 内累计时间达到每个 $jv\Gamma_D/8$ 后的下一到达步停止，$1\le j\le\lceil8/v^2\rceil$。若发生 (4) 所计的事件，则正读曾到达 $a+Q_h$，接着经过半径 $R$，最后才是长度大于 $v\Gamma_D$ 的终段。这段都在 $U$ 内。每次停留至多一，故其中存在上述一次停止，已发生 $A$，且剩余 $U$ 内时间至少 $v\Gamma_D/4$。逐次用 (3)，费用至多 $C v^{-3}\delta^\chi$。取 $v=\delta^{\chi/6}$，可先缩小 $\chi$，由 $\delta\ge1/D$ 得到所需的 $v\Gamma_D\ge16$。这就证明 (4)。

## 远端可以跨无限多层

令 $r_j=2^jR$，$L_j=\lceil r_j(r_j/h)^\lambda\rceil$，取 $0<\lambda<\chi_1/(2P)$。在 $D\ge 16L_j$ 的各层，考虑首达 $r_j$ 后、首达 $2r_j$ 以前的返回。用[前缀全变差 (2)](fresh.md#真实前缀)将终点换成距 $a$ 为 $16L_j$ 的固定点，误差至多 $C(r_j/L_j)^{\eta_0}$。由 (4)，换端后的概率至多 $C(L_j/r_j)^P (h/r_j)^{\chi_1}$。二者均可作几何求和。

首个 $D<16L_j$ 的层若存在，则 $r_j\le D$，由 (4) 一次处理从该层起的所有晚返。若 $D=\infty$，每次有限步的返回都已在前述某一层计入。这证明 (1)。
