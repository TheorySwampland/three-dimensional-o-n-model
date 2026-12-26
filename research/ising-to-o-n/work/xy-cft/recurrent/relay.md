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
