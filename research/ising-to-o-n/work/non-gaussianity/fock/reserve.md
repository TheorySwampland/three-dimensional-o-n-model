# 任意弱端桥上磁自配的负矩与双端代价

**研究推导，待复核。** 取有限零场铁磁球面图，允许任意平方半径表 $q$，实际腿用 $X_i=\sqrt{2q_i}s_i^1$ 的规范。$V$ 表单实轴二点，$\mu_{wu}$ 表 $w\to u$ 普通桥，质量 $h=V(w,u)>0$，端窗 $w,u\ge0$。沿真实前缀取当前表 $q_t$、二点 $V_t$ 和时长 $\zeta$，末图记星号，期望 $\mathbb E_{wu}$ 除以 $h$。给第三窗 $f\ge0$，写
$$
      P_t=V_t(f,f),\qquad a=V(w,f),\qquad b=V(u,f).
$$

## 一致负矩

对 $N\ge2$，有绝对常数 $\theta>0$ 使
$$
          \boxed{\qquad
               \mathbb E_{wu}\left(\sup_{0\le t\le\zeta}
                              \frac{P_0}{P_t}\right)^\theta\le C
           \qquad(P_0>0). \qquad}                                    \tag{1}
$$
在任何真实停时重新开始，允许据已知资料选取 $f$。这里不要求两端有响应下界。

由[整桥自配下界](../nullcone/balance.md#结论)及[弱端指数尾](../nullcone/orbit.md#有横向平面的有限图)，或在两分量用[圆周图的两侧比较](circle.md)，对任一停时 $\sigma$ 和真实前缀资料 $\mathcal H_\sigma$ 有
$$
   c P_\sigma\le\mathbb E_{wu}[P_*\mid\mathcal H_\sigma]
      \le C P_\sigma,\qquad
   \mathbb E_{wu}[P_*^2\mid\mathcal H_\sigma]\le C P_\sigma^2 .
$$
因此从任一时刻开始，末图至少保留 $c/2$ 份当前方差的条件概率有绝对正底 $p$。若从起点首次下降到 $\epsilon P_0$，在此时的资料下末图还达到 $cP_0/2$ 的条件概率至多 $2C\epsilon/c$。取 $\epsilon>0$ 使其至多 $p/2$，于是到达该低层的概率至多为 $1-p/2$。沿真实时间 $P_t$ 连续，逐层重启，故到达 $\epsilon^jP_0$ 的概率至多 $(1-p/2)^j$。取 $\epsilon^{-\theta}(1-p/2)<1$ 即得 (1)。

## 三、四分量的双端估计

以下取 $N=3,4$。记 $B_\tau=\operatorname{Var}_{[0,\tau]}P$ 为路径上的总变差，$\tau\le\zeta$ 是真实停时。任给 $\eta>0,L\ge0$，
$$
 \boxed{\quad
  \mu_{wu}\{\exists t\le\zeta:\ |P_t-P_0|\ge\eta,\ B_t\le L\}
          \ \le\ 2(\eta+L)\eta^{-2} a b .
       \quad}                                                       \tag{2}
$$
还可不截总变差，改在只换掉一个终点的桥上支付，
$$
 \boxed{\quad
  \eta^2\mu_{wu}\{\sup_t|P_t-P_0|\ge\eta\}
       \ \le\ 2\eta a b+2\int V_*(u,f) B_\zeta\,d\mu_{wf}.
       \quad}                                                       \tag{3}
$$
可以交换 $w,u$ 后从另一端使用。与[任意终窗的估计](../nullcone/change.md)相较，(2) 保留两枚实际交叉响应，同时要控制总变差。

### 两条指定桥

用 $R(i,u;f,f)$ 表同表 $i\to u$、$f\to f$ 两条指定桥的质量，$S=R(i,f;u,f)$。零场有限图上有
$$
       0\le V(i,u)V(f,f)-R(i,u;f,f)\le S
                                      \le V(i,f)V(u,f).            \tag{4}
$$
首项非负由[两块的前缀夹逼 (5)](../traceaxis/color.md#上下界与最大误差)，末项由[同号腿 (1)](../traceaxis/exchange.md#正交亏损的符号)。中间一项用 $z_i=\sqrt{q_i}(s_i^1+\mathrm i s_i^2)$，按真配对
$$
          R(i,u;f,f)+S=\langle z_i\bar z_u |z_f|^2\rangle
                      \ge V(i,u)V(f,f).
$$
确实给定这两轴的平方振幅，$z_i\bar z_u$ 可先取实部，圆周 Ginibre 给与 $|z_f|^2$ 的协方差非负；再平均两块振幅，二者的条件均值递增，使用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)。这一步也适用于 $N=2$，此时不需振幅平均，(4) 首项非负直接由圆周单调性。

### 换端以前保留第二根真桥

令 $M_t=\mathbb E_{wu}[P_*\mid\mathcal H_t]$。在未终止的当前点 $i=I_t$，置
$$
  D_t=\frac{R_t(i,f;u,f)}{V_t(i,u)},\qquad
              R_t=R\text{ 在当前图上的值},
$$
终止后置 $D_t=0$。由 (4)，$0\le P_t-M_t\le D_t$。对任一停时有
$$
                       \mathbb E_{wu} D_\tau\le a b/h .             \tag{5}
$$
确实把前缀裸密度乘回来，分母抵消，右边只须把 $w$ 到 $f$ 的真实桥接完，再读 $u\to f$；由 (4) 的末项得 (5)。在对方桥上若同一停法没有在寿命以前达成，便只会少计。对积分还有
$$
       h\,\mathbb E_{wu}\int_0^\tau D_s\,|dP_s|
                       \le\int V_*(u,f) B_\zeta\,d\mu_{wf}.         \tag{6}
$$
沿每次停留的内部切口使用刚才的换端。此处 $|dP_s|=|\partial_{q_i}V_{q_s}(f,f)|\,ds$ 只读当前图，不读后段。若 $B_\tau\le L$，左边另有 $L a b$ 上界。具体地，在 $w\to f$ 上的同一前缀一旦达到总变差 $L$ 便停止，沿此前的积分上界为 $L V_*(u,f)$，其积分至多 $Lab$。也可在每个总变差水平的首达停时直接用 (5) 后积分。

### 连续有限变差与预测

设 $\tau$ 为首次 $|P_t-P_0|\ge\eta$ 与终止的较早者；对 (2) 另加截到总变差首次超过 $L$ 的时刻，允许连续的等值段。此时 $|P_\tau-P_0|\le\eta$。由 $P$ 的连续有限变差和预测鞅的分部积分，
$$
 \begin{aligned}
   \mathbb E_{wu}(P_\tau-P_0)^2
    &=2\mathbb E_{wu}\int_0^\tau(P_s-M_s)\,dP_s
          +2\mathbb E_{wu}(M_\tau-P_0)(P_\tau-P_0) ,\\
   \mathbb E_{wu}(P_\tau-P_0)^2
    &\le 2\mathbb E_{wu}\int_0^\tau D_s\,|dP_s|
                       +2\eta\,\mathbb E_{wu}D_\tau .
 \end{aligned}
$$
第二行将第一行末项中的 $M_\tau-P_0$ 写成 $M_\tau-P_\tau+P_\tau-P_0$，移项再取绝对值。也可对确定时间分割用条件期望再取极限。有限图上 $P$ 及其半径导数在实际紧表上有界，寿命至多初始各点半径平方之和。由 (5)、(6) 得 (2)、(3)。

当 $N=2$ 时，$P_t$ 已逐份不增，直接由 (4) 得不需总变差的 $\mu_{wu}\{\sup_t |P_t-P_0|\ge\eta\}\le ab/\eta$。本页的双端推导没有把高于四个分量时的径向导数假定成非负。
