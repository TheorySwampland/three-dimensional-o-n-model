# 从一条有隙匹配列恢复整个临界区间的接近方式

**条件推导，待复核。** 固定[单侧 GG 与单位磁通](calibrate.md#问题与最小二点输入)，只在本页要求观察长度 $R_j$ 递增趋于无穷且 $R_{j+1}/R_j\to1$。即使每个 $R_j$ 只给**一个**质量 $t_j$、不知如何调节，也能从任一有隙的二点匹配推回整个下侧接近过程。本页不将一般稀疏子列换成这种列；任意同列的校准另见[一枚方差](calibrate.md)。

## 结论

假设存在 $t_j$ 及各自选定的一侧，满足
$$
        F_{R_j,t_j}(p):=c_e^2 R_j f_{t_j}(p^2/R_j^2)
                    \longrightarrow F(p)\qquad(p>0),               \tag{1}
$$
目标 $F$ 有[质量表示 (2)](calibrate.md#问题与最小二点输入)，支撑下端 $g>0$，$F(p)\asymp p^2/(1+p)$。按[全频比较](../thermal/symbol.md#结论)这适用于任意标准柱界下正有限缩放质量的实际 XY 流二点。亦可按[减少输入](calibrate.md#测量输入可再减)只给一组窗口的值。结论如下。

* $G(p)=F(p)/p$ 必严格增加，并有有限严格正极限 $K=\lim_{p\to\infty}G(p)$。特别 $F$ 的高端质量谱满足 $\rho^X([0,M])\sim(2K/\pi)M$。非单调的 $G$ 或持续振荡的 $G(\infty)$ 都会排除 (1)。
* $t_j$ 必从下方趋向一个有限的 $t_*$，不要求逐项单调。这个值由同一份 GG 唯一决定，且
  $$
  \boxed{\quad
   \begin{array}{ll}
      t<t_*:&\displaystyle\lim_{R\to\infty} c_e^2 R f_{t+}(R^{-2})=0,\\[3pt]
      t\ge t_*:&\displaystyle
           \liminf_{R\to\infty} c_e^2 R f_{t-}(R^{-2})\ge K .
   \end{array}
         \quad}                                                    \tag{2}
  $$
  故所有可能满足 (1) 的有隙目标都必须给同一个 $t_*$。它在[校准候选窗](corridor.md#结论)内，界于有限横向系数的终点和正 Maxwell 原子的起点之间。仅 (2) 没有证明这两个端点重合。
* 固定任意一枚光滑紧支实窗 $h$，$\operatorname{curl}h\ne0$，用[单位响应 $Q_{R,h}$](calibrate.md#问题与最小二点输入)定义
  $$
         q_h(a)=\int a F(|p|/a)|P_T(p)\widehat h(p)|^2
                                      \frac{d^3p}{(2\pi)^3},
   \quad
         \ell_h(t)=\sup\{R>0:Q_{R,h}(t+)\ge q_h(1)\}.
  $$
  则在 $t<t_*$ 充分接近时，$0<\ell_h(t)<\infty$，且 $\ell_h(t)\to\infty$。所有这种长度渐近等价。对**任意** $t\uparrow t_*$、$R\to\infty$，两端真空均有
  $$
  \boxed{\begin{array}{ll}
       R/\ell_h(t)\to a\in(0,\infty):&
                F_{R,t\pm}(p)\longrightarrow a F(p/a),\\
       R/\ell_h(t)\to\infty:&
                F_{R,t\pm}(p)\longrightarrow0,\\
       R/\ell_h(t)\to0:&
               \displaystyle\liminf F_{R,t\pm}(p)\ge Kp .
        \end{array}}                                              \tag{3}
  $$
  若有任一 $t_c\ge t_*$ 的一侧满足 $c_e^2 R f_{t_c}(R^{-2})\to K$，最后一行变为全极限等式，且 (2) 在 $t_*$ 左端真空也相应取等。这里 $t\uparrow t_*$ 只要求从下方趋近，不要求单调。

因此若另有第二条同样稠密尺度的成功列，其目标也满足本页假设，那么两个目标只差长度单位；用各自流隙校准后必须相同。式 (3) 各行取到等式时，完整谱的[加权弱收敛及分离核](calibrate.md#谱本身的传递和不可见端)同时成立。这里没有用 GG 的点单极谱底预先选定观察长度。

## 比较不同观察长度

若 $i,j\to\infty$，$R_i/R_j\to a>1$ 而 $t_i<t_j$，按响应序有
$$
           F(p)\le a F(p/a)\qquad(p>0).
$$
在零处 $F(p)/p^2\to\chi\in(0,\infty)$，立即矛盾。若 $t_i=t_j$ 且选了同侧或第 $i$ 份为左侧，仍有此矛盾。因此在任何 $1+\epsilon\le R_i/R_j\le B$ 上，充分大时 $t_i\ge t_j$；若有等号则两侧必须严格向上跃变。由于在此两长度之间还可选一个比值与两端各离一固定距离的中间长度，故大 $j$ 必有 $t_i>t_j$，实质量本身严格分开。对 $R_i/R_j\ge2$ 的任意大比值，把对数区间等分成每小段长度介于 $(\log 2)/2$ 和 $\log 2$ 的段，内部端点用最近的 $\log R_l$ 代替。原列相邻对数步趋零，所以逐段比较即可。由此
$$
          R_i/R_j\ge1+\epsilon,\quad j\gg_\epsilon1
                         \quad\Longrightarrow\quad t_i>t_j .       \tag{4}
$$
现在沿任意给定 $a>1$ 取比值趋于 $a$，反向的序给 $F(p)\ge aF(p/a)$。故 $G$ 不减，且因正半轴解析和 $G(0+)=0$，严格增加。上盖与下盖给 $K\in(0,\infty)$。高端谱渐近由 $M^{-1}F(Mp)\to Kp$ 与[加权弱收敛](calibrate.md#谱本身的传递和不可见端)得到，目标为常数密度 $2K/\pi$。

$t_j$ 在有限段内有界。确实任一有隙定质量 $t_-$ 处，$F_{R,t_-}(p)\le\chi_{t_-}p^2/R$，故在其下不可能满足 (1)。有正零原子的 $t_+$ 处 $F_{R,t_+}(p)\ge c_e^2 R w_{t_+}$，同样排除其上。取[校准轴的两端](corridor.md#结论)即可。因此 (4) 蕴含 $t_j\to\limsup_i t_i=:t_*$ 且最终 $t_j<t_*$。这是从真空单侧序推出的定向性，未预设 (1) 为单调曲线。

## 一切下侧温度及长波尺度

对任意 $R\to\infty$，取 $R_i\sim R/a$，$a>0$ 任定。由 (1) 和[频率等度性 (5)](calibrate.md#确定一个实际质量)，
$$
                F_{R,t_i}(p)\longrightarrow a F(p/a)=pG(p/a).
                                                                    \tag{5}
$$
固定 $t<t_*$ 时，这是一致支配 $F_{R,t+}$ 的上端，令 $a\to\infty$ 即给 (2) 第一行。固定 $t\ge t_*$ 时，(5) 下盖 $F_{R,t-}$，令 $a\downarrow0$ 即可。换用任意一枚方差同样成立，因为 (5) 在各固定 $a$ 下可支配积分。

对 $t<t_*$ 取满足 $t_j<t$ 的最后一个 $j=j(t)$，记 $L(t)=R_j$。则 $j\to\infty$，$t_{j+1}\ge t$。任何固定 $\epsilon>0$ 下，由 (4)，在充分靠近时
$$
      R_i\ge(1+\epsilon)L(t)\ \Longrightarrow\ t_i>t,\qquad
      R_i\le L(t)/(1+\epsilon),\ i\gg_\epsilon1
                                          \ \Longrightarrow\ t_i<t .
$$
若 $R/L(t)\to a\in(0,\infty)$，分别用比 $L(t)$ 多、少固定小比例的两份 (5) 夹住 $F_{R,t\pm}$，再令比例趋零，得 (3) 第一行。若 $R/L(t)\to\infty$，任一固定 $b>0$ 都能选到 $R_i\sim R/b$ 的严格上端，令 $b\to\infty$。若 $R/L(t)\to0$，同法取下端，令 $b\to0$。额外的上界来自 $F_{R,t_c}$。这些证明允许 $R$ 取任意实数，未改变原来 (1) 所测试的序列。

对一枚固定 $h$，$q_h(a)$ 连续严格递减，$q_h(\infty)=0$，$q_h(0+)=K\int |p||P_T\widehat h|^2\,d^3p/(2\pi)^3$。上段对方差的版本说明，若 $0<\epsilon<1$，$t$ 充分近 $t_*$ 时，一方面 $(1-\epsilon)L(t)$ 处两侧方差都大于 $q_h(1)$，另一方面**所有** $R\ge(1+\epsilon)L(t)$ 处都小于 $q_h(1)$，后一断言可从任意失败列提取比值极限反证。故 $\ell_h(t)/L(t)\to1$，且把定义中的比较点一换为 $a$ 就得到 $a\ell_h(t)(1+o(1))$。由此得到 (3)。同一推理也给原成功列的 $L(t_j)/R_j\to1$，用 (4) 在略短、略长两种比例上夹逼即可。

若第二目标为 $\widetilde F$，由 (2) 它有同一个 $t_*$。在第二成功列看 $R/\ell_h(t)$ 的任意广义比值极限。无穷给零，零则给 $\widetilde F(p)\ge Kp$，都与有隙假设矛盾。正有限比值 $a$ 给 $\widetilde F(p)=a F(p/a)$，由 $G$ 严增还可见 $a$ 唯一。这就证得目标的唯一性，未使用临界端的额外上界。

## 对磁荷及中间区的限制

由[低频系数](../gauge/spectrum.md#两个随质量单调的量)，每个 $t<t_*$ 必有 $w_{t+}=0$，每个 $t\ge t_*$ 必有 $\chi_{t-}=\infty$。对 $t<t_*$ 还可用[弱磁通与点幂次](../diagonal/power.md)，在其适用的正质量增量上，每个固定 $b\ne0$ 的定标单极二点均有严格快于 $1/|x|$ 的幂上界。对右连续侧的额外热压强跳跃，本页没有作排除。

当 $t\uparrow t_*$，(3) 给
$$
          \limsup \ell_h(t)m_J(t\pm)\le g,\qquad
          \liminf \frac{\chi_{t\pm}}{\ell_h(t)}
                                 \ge \int M^{-2}d\rho^X(M)>0 .
$$
如果额外知道同一长度下的单极分离二点有正有限极限，且其轴向指数率为 $g/2$，则也有 $\limsup\ell_h(t)m_1(t\pm)\le g/2$。这是因为每个实单极二点的正时间矩满足 $S(r+s)\le e^{-m_1s}S(r)$，保留任意正间隔后可传给极限。若再有真实流隙 $\ell_h(t)m_J(t\pm)\to g$，则[一般质量上界](flux.md#结论)给
$$
                   \ell_h(t)m_1(t\pm)\to g/2,\qquad
             \liminf\ \ell_h(t)\inf_{b\ne0}m_b(t\pm)\ge g/2.
$$
然而 $\ell_h$ 的定义只用完整固定窗方差。它不会自动排除一批比 $1/\ell_h$ 更轻、总谱权为 $o(1/\ell_h)$ 的质量。这一步与[阈值下端的加权弱收敛](calibrate.md#谱本身的传递和不可见端)必须区分。
