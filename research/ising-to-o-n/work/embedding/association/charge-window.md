# 普通端、二荷与三荷的尺度比较

本页整理三维最近邻零场铁磁 XY 的一条证明链。先取普通自由立方盒热力学极限，$\beta_\chi\le\beta\le\beta_m$。除明确标出的反设或充分条件外，不假设两个温度端点相等、临界指数存在或标度极限唯一。以下为研究推导，待复核。

## 主要结论

写 $c(P)=\langle z^P\rangle$，$o$ 为原点，$g(r)=c(o-r e_1)$，$k_m(r)=c(mo-m r e_1)$。全空间普通与二荷二点记为 $G,K$，其在 $Q_R=[-R,R]^3$ 中的和分别为 $X_R,Y_R$。令
$$
       w(R)=R^3 k_2(R),\qquad V(R)=R^3\sqrt{k_3(R)g(R)}.
$$

1. [三荷的边界幂](third-boundary.md#结论)证明
   $$
          Y_R=R^{o(1)}
                 \quad\Longrightarrow\quad
          \limsup_R\log_R V(R)=0 .
   $$
   总有 $V(R)\le w(R)\lesssim Y_R$。因此在 $\beta_\chi$，若 $V(R)$ 或 $V(R)/w(R)$ 有任一严格负幂上界，就有[非高斯重构子列](../../large-charge/chargecriterion.md)。这还不是每条子列的结论。
2. [温度区间](temperature-interval.md#单个普通指数或三荷指数)只要求上端 $\gamma$ 的 $Y_{\gamma,R}=R^{o(1)}$。若 $[\beta_\chi,\gamma]$ 内某一点的 $X_R$ 有指数 $3/2+\delta$，$\delta>0$，或 $k_3(R)$ 有指数 $-9/2-\delta$，则在整个区间上 $X_R,g(R),k_2(R),k_3(R)$ 的幂指数分别为 $3/2+\delta,-3/2+\delta,-3,-9/2-\delta$，且估计一致。$\delta=0$ 时只在所引页面的量词下成立。
3. [有限窗口](third-window.md#有限窗口)在全部二进尺度合格时给出三荷的加权下界。特别若 $g(R)\asymp R^{-3/2}(\log R)^p,\ k_2(R)\asymp R^{-3}(\log R)^q$，就有 $\limsup_R (\log R)^4 V(R)^2>0$。若只知道 $X_R\lesssim R^{3/2}(\log R)^p$，$p\ge0$，则[普通盒和的定量余项](third-envelope.md)仍给某个有限 $c$ 使 $\limsup_R(\log R)^c V(R)^2=\infty$。这里和前两项的格点估计都不要求 Wick 分解。

第一项的比值有一个具体的轨迹解释。取 $x=Re_1$，在有限自由盒内独立抽两份散度均为 $P=2o-2x$ 的有向流。反向第二份，叠加编号箭头，在 $o$ 补一正一负外腿，逐点均匀配对。由[背景开迹的一访式](../../switch/background.md#定理)，这条从 $o$ 回到 $o$ 的标记迹访问 $x$ 的概率为
$$
         \frac{c(P+o-x)c(P+x-o)}{c(P)^2}.
$$
固定 $R$ 后取自由极限，所得概率趋于 $V(R)^2/w(R)^2$。因此在 $\beta_\chi$，全尺度 Wick 反设要求这份远访概率沿某列半径为 $R^{-o(1)}$。并未把它换成两条开迹的相遇概率。

## 一荷远端与普通臂

用[一荷系数](../../xy-threshold/separation.md) $a_P=\lim_{|x|\to\infty}c(P-x)/G(x)$，其中 $P$ 总荷一。$A(i)=a_{2o-i}$ 是从 $o$ 出发的普通单臂在 $i$ 的一访概率，$t=A/G$ 在无穷远[趋零](../../xy-threshold/zero.md)。设
$$
           H(i,j)=c(2o-i-j),\qquad F(i,j)=a_{3o-i-j}.
$$
二者都是未除去外腿权重的读数。例如 $H(i,i)=K(i)$，$F(i,i)$ 还保留一根已经送远的普通腿。

* [逐点损失](three-loss.md)与[异根耗尽](three-shell.md)给出 $\sum_i F(i,i+u)\gtrsim1$，下界不随位移 $u$ 变化。其输入是普通臂[最后离盒](last-exit.md)后的剩余长腿为零。相应[有限普通桥的损失](finite-loss.md)与[驻留时间的局部下界](dwell-ratio.md)给出[跨壳比较](transit.md)，不要求跨过的区间内普通二点有倍增下界。
* 在任意两枚远负荷 $y,z$ 的二荷极限中，考虑 $b(i)=\lim c(3o-i-y-z)/c(2o-y-z)$。它满足[三角式](second-residence.md#结论) $|b(i)A(j)-b(j)A(i)|\le F(i,j)\le b(i)A(j)+b(j)A(i)$。即使在每个点分别取这些 $b$ 的下确界 $b_*$，仍有[共同发散](second-minimum.md#结论) $\sum_i A(i)b_*(i)=\infty$。不需要已知二荷极限唯一。

## 二荷纪录与三荷传递

取 $r_j=2^j$，$0<\lambda<3/2$。若
$$
       M_j=\max_{0\le l\le j}2^{-\lambda(j-l)}\sqrt{w(r_l)}
                    \le C_0 \sqrt{w(r_j)}
$$
则称 $j$ 合格，$C_0=1$ 时称为二荷纪录。

* [多标记驻留](residence-power.md)用任意大的奇数阶使分格误差可和。在合格尺度 $R$ 的固定倍厚壳上，$G\asymp g(R)\asymp X_R/R^3$ 且 $A\asymp\sqrt K\asymp\sqrt{k_2(R)}$。[有限桥](harmonic-bridge.md#结论)再给出 $H(i,j)\asymp g(R)\sqrt{k_2(R)}$，此处 $o,i,j$ 两两距离都要与 $R$ 可比。该证明借助[分离解析图](harmonic-array.md)及[普通端的移动](harmonic-move.md)。
* [同点发散](third-diagonal.md)在 $1/2<\lambda<3/2$ 时证明仅计每个二荷纪录内侧的固定倍厚壳就有 $\sum_i F(i,i)/t(i)=\infty$。关键是背景 $2o-v-\infty$ 的反向核和两次访问。将更远的任意壳与最后的二荷纪录相联系，费用的衰减指数是 $\lambda-1/2$。
* 若 $X_R=R^{3/2+o(1)}$，对 $F(i,i)/K(i)$ 用[增量比较 (3)](third-boundary.md#固定阶增量的一次比较)和[同号镜像 (5)](harmonic-chart.md#反射后多放一个标签)即可。若 $X_R$ 有严格超过 $3/2$ 的上增长指数，则改用[平面三荷检测 (5)–(8)](third-peak.md#平面上的窗口)及[温度纪录比较](temperature-peak.md#纪录比较)。这一部分只需平面内两端的比值下降，不使用平面检测页另列的全尺度 Wick 反设。
* [三荷的级数](third-series.md)把 $F(i,i)/K(i)$ 的变化先传给分离的 $F(u,v)/H(u,v)$，再沿二进尺度相加。这样保留了 $g(R)/\sqrt{k_2(R)}$ 的增益。进一步用有限桥替代无限臂的总损失，即得[有限窗口](third-window.md)。

## 还差的格点输入

在 $\beta_\chi$ 的全尺度 Wick 反设下，[荷二增长判据](../../large-charge/chargecriterion.md)使 $Y_R$ 至多次幂增长。若普通盒和有严格超过 $3/2$ 的上增长指数，[正密度结论](peak.md#结论)还迫使一批二荷纪录上的 $w$ 和 $R^{3/2}A(R e_1)$ 同时无界。三荷的边界幂说明，不能仅凭 $k_2=o(g^2)$ 把更高荷视作在所有大尺度都多衰减一个固定幂。尚需排除 $V(R)/w(R)$ 反复达到次幂量级，或在这一分支上直接得到非消失的磁四阶亏损。

此处普通物理桥的二次谐波标记、商 $F/H$ 及整数荷交换使用了单位圆结构。在 Ising 中同点平方恒为一，不能逐字移用这些标记。与 Ising 共用的是选取纪录、在真实开迹上作一访和二访、再用反射正性把分离读数送入标度极限的步骤。
