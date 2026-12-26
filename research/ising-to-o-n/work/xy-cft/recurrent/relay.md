# 首入时两根磁腿通过未动内盒的比值

**研究推导，待复核。** 取[普通桥停时](stopping.md)的三维零场自由 XY，$\beta_\chi$。在原格点的实际普通桥上，考察一个小盒的首次入步。当时未改内盒允许用两个普通二点构造一个有界比值。其平方积分由两团同号四点控制。下文的超三半增长只差该有界量在实际触盒条件下不太小，未证明此条件。

## 首入的精确公式

先在有限图。写 $\mu_{ff}$ 为非负起止权 $f$ 的普通桥有限测度，不必归一。$g$ 是非负概率权，支于 $D$。取 $A\supset D$，初始 $f$ 在 $A$ 外。在首次进入 $A$ 时停止，记命中事件为 $T$，位置为 $y$，尚未在此扣时间。各点原耦合乘以此前未用时间份额的平方根 $p_i$，磁腿也带该因子。记此刻二点为 $F^p$，同号四点为 $U^p_{ab;gg}=\mathbb E_p[Z_a Z_b\bar Z_g^2]$，$W=F_{gg}$ 用未改图。以下两个量只在 $T$ 上计算，
$$
          L=\frac{F^p_{yg} F^p_{fg}}{W F^p_{yf}},\qquad
             B=\frac{U^p_{yf;gg}}{W F^p_{yf}} .
$$
则
$$
 \boxed{\qquad
       \int_T B\,d\mu_{ff}=\frac{U_{ff;gg}}W,\qquad
                        \frac{L^2}{1+L}\le B\le 2L .
          \qquad}                                                   \tag{1}
$$
事实上在 $fg$ 桥上一定命中，对[后半路 (3)–(4)](stopping.md#剩余响应与后半路)直接换端即为第一式。第二式右边用复 Wick，左边是该文 (5)。零信号的起止对可删去。

设不论怎样改动 $A$ 外部，都在当前图有
$$
        F^p_{uv}\ge c W\quad(u,v\in D),\qquad
         \sum_{v\in D}F_{uv}\le C |D| W\quad(u\in D),
            \qquad \max g_v\le C/|D| .
                                                                    \tag{2}
$$
则 $L$ 在所有首入记录上一致有界。事实上 $h_u=F^p_{uf}$ 满足
$$
      \min_{u\in D} h_u\gtrsim |D|^{-1}\sum_{v\in D}h_v
                                      \gtrsim F^p_{fg}.
$$
这是[未动内盒的反向均值 (2)](../../non-gaussianity/interior/trial.md#一条相反方向的平均值不等式)。具体地，在当前图上从 $u$ 到 $f$ 作双副本开迹，端 $f$ 带剩余幅度。读访问点 $v\in D$ 的权 $1/F^p_{uv}$ 之和。一次矩为 $\sum_{v\in D}h_v$，二次矩至多 $4\sum_{v,z\in D} F^p_{vz}h_z/F^p_{uz}\lesssim |D|\sum_{z\in D}h_z$，故由 Cauchy 得证。$p$ 在 $D$ 内恒一。在 $D$ 上已有 $F^p_{ug}\lesssim W F^p_{uf}/F^p_{fg}$，由[势的极大值估计 (2)](../../embedding/transfer.md#二点势的极大值估计)，该式乘四后适用于任意 $u$，取 $u=y$ 即得 $L\lesssim1$。

记 $P=\mu_{ff}(T)$，$\overline L=P^{-1}\int_T L\,d\mu_{ff}$。于是
$$
  \boxed{\qquad
          c\overline L^2 P\le c\int_T L^2\,d\mu_{ff}
                 \le U_{ff;gg}/W\le 2\overline L P\le C P .
       \qquad}                                                       \tag{3}
$$
故只要考察首入时一枚有界的二点比值，无需对每份已改图逐一求下界。$P=0$ 时取 $\overline L=0$。

## 实际格点的两边量级

用[母尺度](power.md)的 $u_r=X_r/r^3$、$b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle$、$d_r=b_r/u_r$。设 $r=2^i,R=2^j$，$j\in\mathcal A$，且 $r$ 只需满足
$$
             B_i=\max_{k\le i}2^{-\rho(i-k)}b_{2^k}\le C_0 b_r .
$$
固定 $0<\delta<1<H$，取 $r\le c_0 R$，$c_0$ 可依赖 $\delta,H$ 而充分小。$D=Q_{3r}(z)$，$A=Q_{K r}(z)$，其中 $K$ 充分大固定。$g$ 取 $D$ 上均匀概率。由[二荷合格性的普通比较 (3)](../../embedding/association/residence-power.md#结论)和[自由小盒下界](../../non-gaussianity/speed/arm.md#在入盒后作三角)，(2) 成立，$W\asymp u_r$。对 $f$ 只要求
$$
          \operatorname{supp} f\subset\{x:\delta R\le |x-z|\le H R\},
                         \qquad \sum f\le C u_R^{-1/2}.
$$
先在足够大的有限自由盒，继而取自由极限。则
$$
          \frac{U_{ff;gg}}W\lesssim_{\delta,H} b_R/b_r .              \tag{4}
$$
事实上 $d_r\gtrsim q_i$，$d_R\asymp q_j$，故 $d_R/d_r\lesssim(r/R)^\alpha$，见[平滑荷比 (5)](power.md#在含许多非高斯纪录的区间内支付)。固定倍数处的普通二点可比，由 (3) 所引的合格壳比较对外端也有 $t(x-z)\asymp d_R$。按[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)，内两腿间距至多 $6r$ 时，单点四点至多 $C u_R b_R/d_r$，其中真二荷三点用[两枚远腿 (7)](power.md#一对近腿和两枚任意远腿)。所需略大的合格半径可取 $8r$，固定倍数处仍合格。对两外腿求和得 (4)。

若取 $f$ 为距 $z$ 恰 $R$ 的外盒 $Q_{3R/64}$ 上的均匀概率再乘 $u_R^{-1/2}$，由[两团平均下界 (2)](../exact.md#结论)还得到相反方向。这里 $R/64$ 处也合格，因为是母尺度的固定倍数。因此对这样的 $f$，
$$
      \liminf_{\rm vol} P\gtrsim b_R/b_r .
$$
(3)–(4) 未给同阶上界。$T$ 要求首次到达 $A$，不要求之后在其中停留达到某门槛。

## 只看参与两路相遇的首入

不用每个起点窗的命中上界。取 $f$ 为 $Q_R$ 均匀权再在各大自由盒中归一成单位方差，$j\in\mathcal A$。取两条独立 $ff$ 普通桥。固定与 $j$ 无关的充分小 $\delta>0$ 及充分大 $H$。令 $\mathcal C$ 是两条桥在 $Q_{HR}$ 内有共同顶点且该点距四枚端点均至少 $2\delta R$ 的事件。有
$$
                       \liminf_{\rm vol}\Pr(\mathcal C)\ge c>0.       \tag{5}
$$
事实上[两路合并](../kelvin/tree.md#两路的相遇)与 $j$ 处四阶亏损给出相遇概率下界。出远盒的概率至多 $C/H$，用[六面截断](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)。若相遇点距一条路的端点 $x$ 小于 $2\delta R$，另一条路触及 $x+Q_{2\delta R}$。条件于第一条路，另一条路任一端的边缘密度至多 $C R^{-3}$，由二点行和得出。故另一条路有一端在 $Q_{\epsilon R}(x)$ 的概率至多 $C\epsilon^3$。两端都在其外时，由[小盒命中 (1)](../../non-gaussianity/transport/box.md)及固定倍数比较，未归一的端点对质量在取自由盒上极限后至多 $C_{\epsilon}\delta u_R$。按 $f$ 求和，固定 $\epsilon$ 再取 $\delta$，即得 (5)。

以间距 $r$ 的网格用 $O_H((R/r)^3)$ 个 $z+Q_r$ 覆盖 $Q_{HR}$。对每个 $z$，将 $f$ 限在 $z+Q_{\delta R}$ 外，不再归一，记为 $f_z$。分别在两条路上用 $f_z$ 和同一个 $g$ 读取首入时的 $L_1(z),L_2(z)$。只在两条路都触及 $z+A_0$ 且四枚端点都在 $z+Q_{\delta R}$ 外时使用，$A_0=Q_{Kr}$。取 $r\le c_0 R$，$c_0$ 充分小。若 $\mathcal C$ 成立，按事先顺序选择一个含上述共同顶点的网格盒，记其中心为 $Z$。则
$$
    \boxed{\qquad
       \limsup_{\rm vol}\mathbb E\big[\mathbf1_{\mathcal C}
               L_1(Z)^2 L_2(Z)^2\big]
             \lesssim_H (R/r)^3 (b_R/b_r)^2 = w_j/w_i .
       \qquad}                                                       \tag{6}
$$
这里 $w_i=r^3 b_r^2$。确实每个候选盒的非负贡献在放宽几何及选择限制后至多为 (3) 中平方积分的平方，因端点仍受限为 $f_z$ 且两份普通桥独立。再用 (4) 求和即可。选择可以读取整条路，甚至可在可行盒中最大化 $L_1 L_2$。因此不必在所有触盒记录或每个确定小盒上检验。

取 $\alpha$ 为[平滑荷比 (5)](power.md#在含许多非高斯纪录的区间内支付)的指数，可缩小到 $\rho-3/2$ 以下。若有 $0<\eta<2\alpha$ 使 (6) 左端在一批正上密度的 $j\in\mathcal A$ 上，对所有满足 $B_i=b_r$、$r\le c_0R$ 的 $i$ 至少为 $c(r/R)^\eta$，则有非高斯双向复返场 $\lambda>3/2$，原格实现列具有全过去超三半增长和二点局部强平方收敛。事实上此时 $w_i\lesssim 2^{\eta(j-i)}w_j$，对 $c_0R<r\le R$ 也由母尺度的固定倍数比较成立。任一 $l\le j$ 取实现 $B_l$ 的 $i\le l$，则 $B_i=b_{2^i}$，且
$$
          w_l\le 2^{-(2\rho-3)(l-i)}w_i
                               \lesssim 2^{\eta(j-l)}w_j .
$$
这正是[二荷壳条件 (4)](shell.md#交到超三半次纪录上的一个条件)。

反之，若无法以这些母尺度满足该壳条件，取任意 $0<\eta<2\alpha$。除去密度趋于零的例外后，$j\in\mathcal A$ 有趋向无穷的间距 $j-i$，其上 $B_i=b_{2^i}$，且 (6) 左边至多为 $o(2^{-\eta(j-i)})$。精确地，对每个固定 $M$，除去零上密度集合，有一枚 $i$ 使 $w_i>M 2^{\eta(j-i)}w_j$；用 $B_i$ 的最大点可把 $i$ 减小到合格指标。先取 $M$ 再送前缀长度，最后以分段常数方式放大 $M$ 即可。因 (5) 有固定底，在这种情形，相遇附近两条路的首入比值至少有一个在条件概率中按幂趋零。尚缺排除这种同时发生的退化。
