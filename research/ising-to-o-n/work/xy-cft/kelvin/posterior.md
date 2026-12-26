# 时间杀死后，普通桥的协方差只付两个相交代价中较小的一个

**研究推导，待复核。** 先在有限零场铁磁 XY 图，度数和边强一致有界，平方半径初值 $q=\mathbf1$。取任意确定的非负速率 $V$，按[根闭迹过程](../drift/soft.md)运行一单位时间，末态记 $Q$。$F^Q_{ab}=\sqrt{Q_a Q_b}\langle z_a\bar z_b\rangle_{\sqrt Q J\sqrt Q}$，$z_a$ 为单位圆自旋。$a,b$ 允许非负线性组合。给定端点对 $(a,b)$，记
$$
    m(q)=F^q_{ab},\qquad M=m(\mathbf1),\qquad
    H_w=\int\mathbf1_{\{w\in\gamma\}}\,d\Pi^{\mathbf1}_{ab}(\gamma).
$$
$H_w$ 由[普通单访](../../switch/visit/ordinary.md)等于 $\langle \bar z_w^2 z_a z_b\rangle$，亦允许端点在 $w$。记
$$
 \epsilon_w=\sup_{r\le\mathbf1,\ r_w=1}
      \int (1-e^{-V\cdot T(\sigma)})\,d\Pi^r_{ww}(\sigma).
$$
$\Pi$ 含外端半径，$T$ 为实际时间表。

另取任意指定配对的一组普通链 $\Gamma$，读数
$A(q)=\int a(\Gamma)\,d\Pi^q$，其中 $a\ge0$ 只读步列及**绝对**时间，可对端点另作非负积分。设原图的总读数有限。令
$$
 U_w=\int a(\Gamma)\mathbf1_{\{w\in\Gamma\}}
                           e^{-V\cdot T(\Gamma)}\,d\Pi^{\mathbf1}.
$$
则
$$
 \boxed{\qquad
  |\operatorname{Cov}(A(Q),m(Q))|
       \le C \sum_w U_w \min\{M\epsilon_w,H_w\}.
 \qquad}                                                         \tag{1}
$$
尤其取 $A=m$ 得方差上界。这里 $U_w$ 仍保留全部时间衰减。若只用 $H_w$ 项，(1) 对任意速率一致，含趋于无穷的硬杀死。还可以把右边在每条 $\Gamma$ 上先截到 $M$ 再积分。

## 近段用全部删除记录

从初值 $r$ 运行。全部跳变记录 $\mathcal D$ 包括时刻和每条根闭迹的步列及时间，累计删除量记 $L=L(\mathcal D)$。若 $r'\le r$，只在 $N$ 内可能不同，则在没有访问过 $N$ 的记录上，相同记录在 $r'$ 下的密度不低于在 $r$ 下的密度。确实每刻总速率 $V\cdot(r-L_{\rm 已删})$ 降低。各次根闭迹的密度乘积则除公共步列和时间测度外只有
$$
                      Z(r-L)/Z(r).
$$
这里 $Z$ 是半径 $\sqrt r$ 的真空配分。$L$ 支撑在 $N$ 外，两次削弱即减去 $L$ 与减去 $r-r'$ 所动的**边**可重合。逐边看，两者的任一次相对乘子固定，与另一次独立，故由 Ginibre 单调性有 $Z(r'-L)/Z(r')\ge Z(r-L)/Z(r)$。零半径可取极限。这样两律可以在 $r$ 下未触及 $N$ 的全部记录上耦合。

若 $r_w=1$，则
$$
     \Pr_r\{\mathcal D\text{ 触及 }w\}
            \le C\mathbb E_r L_w\le C\epsilon_w .                  \tag{2}
$$
确实首次访问该点的跳变前，当前平方半径仍为一。给定该跳步列及其它点时间，$w$ 处若有 $n\ge1$ 次停留，其总时间密度正比于 $s^{n-1}$ 乘余图配分，$0<s<1$。配分比有一致上下界，故 $s\ge1/2$ 有固定正条件概率。最后一个界由[时间衰减](../../non-gaussianity/interior/damping.md)对普通根闭迹使用，$\mathbb E_r L_w$ 正好是定义 $\epsilon_w$ 时的该项。

## 远段用独立第二条桥

设 $D$ 为一张 $[0,1]$ 表，支撑于 $B$。用 $Q^r$ 表初值为 $r$ 的末态。则
$$
 \left|\mathbb E_{\mathbf1-D}m(Q^{\mathbf1-D}+D)
                         -\mathbb E_{\mathbf1}m(Q)\right|
             \le 2\sum_{w\in B}H_w .                               \tag{3}
$$
先去掉 $m$ 参数中的 $+D$。对任意 $s+D\le\mathbf1$，Ginibre 给 $m(s+D)-m(s)\ge0$，同时该差不超过 $s+D$ 图的 $a\to b$ 桥触及 $B$ 的质量。因为避开 $B$ 的步列在削弱后只增重，仍可用上面的配分比比较。逐点单访由同号矩的单调性支付，每点至多 $H_w$，外端半径至多一。

去掉 $+D$ 后，两项均为初值图上的同一种时间衰减桥。初值 $\mathbf1-D$ 图与初值 $\mathbf1$ 图相比，未衰减测度的差的负部只在触及 $B$ 的步列上，故质量至多 $\sum_{w\in B}H_w$。绝对时间使用同一测度空间，避开 $B$ 后的时间单纯形一致。又未衰减总质量不增，故正部亦至多此数。乘以 $[0,1]$ 衰减后积分即得剩下的界。

按[偏置环境 (1)](../drift/soft.md)，给定第一组 $\Gamma$ 及其 $T$，协方差中的差为
$$
        \mathbb E_{\mathbf1-T}m(Q^{\mathbf1-T}+T)
                          -\mathbb E_{\mathbf1}m(Q).
$$
把 $\Gamma$ 的访问点分成 $N,B$，令 $D=T\mathbf1_B$。由 (2)，从 $\mathbf1-D$ 与 $\mathbf1-T$ 出发的记录耦合，费用至多 $C\sum_{w\in N}\epsilon_w$。在同记录上加回各自的首次删除量后，参数都等于 $\mathbf1-L$，两个 $m$ 完全相同。于是第一项可换成 (3) 第一项，费用至多 $C M\sum_{w\in N}\epsilon_w$。再用 (3)，逐点取较小者，乘 $a(\Gamma)e^{-V\cdot T}$ 积分即得 (1)。

## 任意时间杀死下的两端浓缩

在三维最近邻自由临界 XY 的任意有限削弱图，取 $R\ge2$。用[格距比较](tree.md)的记号，
$$
 a_R=X_R/R^3,\qquad E_R=R^{-2\sigma}X_R^2/R^3 .
$$
外端位于 $Q_{LR}$，每枚或为点，或为逐点不超过 $R^{-3}$ 的非负窗，可重叠。取两对端点 $(a,b),(c,d)$，所有选为点的标签两两距离至少 $\eta R$。由 (1) 及[两路相遇和](tree.md#两路的相遇)，
$$
 \boxed{\quad
    |\operatorname{Cov}(F^Q_{ab},F^Q_{cd})|
                               \lesssim_{L,\eta} a_R^2 E_R .
 \quad}                                                           \tag{4}
$$
$\sigma>0$ 只依赖模型。确实 $U_w$ 可去衰减，再将两个单访都用 Ginibre 放大到全格。其余完全是两路相遇和的近端、外部估计。特别地任意两窗允许取相同的一对，故随机二点对其均值的均方偏差有同一上界。由[衰减公式](../../non-gaussianity/interior/damping.md)，其均值就是按实际时间杀死的原图二点。这里未指定杀死位置或强度。

## 一枚公共端点

取 $a=c=i$ 为公共点，$b=d=f$ 是 $Q_{LR}$ 内的窗，$i$ 亦在此盒。写 $D_R=X_R^2/R^3$。若 $V$ 支撑与 $i$ 相距至少 $\eta R$，则在 $|w-i|_\infty\le\eta R/2$ 有
$$
              \epsilon_w\lesssim_{\eta} R^{-1-2\sigma}D_R .       \tag{5}
$$
确实，若从 $w$ 回到 $w$ 的根闭迹触及速率支撑，在距 $w$ 介于 $\eta R/8$ 和 $\eta R/4$ 的壳内至少访问 $c_\eta R$ 个点。每点单访质量按 Ginibre 至多为全格二荷，
$K(w-u)\lesssim_\eta R^{-2\sigma}a_R^2$，见[全方向同号幂降](../drift/cone.md)，可取小一些的共同 $\sigma$。求和即得 (5)。这是**任意**削弱图的估计，未直接使用要求反射对称的根闭迹触面界。

该条件下，取 $1\le h<\eta R/4$，将 $H_w$ 用同号幂降控制。由 (1) 有
$$
 \frac{\operatorname{Var}(F^Q_{if})}{a_R^2}
     \lesssim_{L,\eta} E_R
       + R^{-1-2\sigma}D_R X_h
       +\sum_{h\le l\le C_\eta R}^{\rm dyad}
                  l^{-2\sigma} X_l^2/l^3 .                         \tag{6}
$$
上式按从 $h$ 依次倍增取壳。半径至少 $\eta R/2$ 的部分沿用 (4) 的近远求和。小于 $h$ 时用 $H_w\lesssim_L a_R G(w-i)$ 及 (5)。中间每壳有
$$
       H_w\lesssim_L a_R l^{-\sigma}G(w-i),
       \qquad l\le |w-i|_\infty\le 2l .
$$
这是因为[两路相遇和](tree.md#近一枚腿和远离全部腿)中乘在 $i$ 腿上的衰减至多 $C l^{-\sigma}$，乘在 $f$ 腿上的衰减求和后至多 $C_{L,\eta}R^{-\sigma}a_R$。这给出 (6)。若去掉 $V$ 的支撑条件，只要求 $0\le V\le \log^2 R/R$，则由[偏置后逐点损失](../drift/soft.md#偏置后的逐点损失)中任意初值估计，(6) 的第二项可换成 $C R^{-\delta} X_h$，$\delta>0$ 仅依赖模型。若较早尺度有高峰，这两种形式都留有中间壳代价，未得到公共端贴在软墙上时的相对浓缩。
