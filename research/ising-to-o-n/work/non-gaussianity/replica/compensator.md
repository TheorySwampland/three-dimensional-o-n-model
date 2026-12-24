# 反读一条桥，把沿轨分母换成临近终点时的有界比值

**研究推导，待复核。** 用[实际时间的径向方程](radial.md#向前消耗一段停留)及[盒内前缀删除](../reconnect/hazard.md)。先给有限连通零场球面图上的等式，固定有限 $N\ge2$。再应用于给定横色后的圆周图。时间一律为实际的平方半径扣量。

## 两种终点的报告

在平方半径 $b$ 的图上从给定点 $x$ 出发，终点取非负非零窗 $P$ 或 $Q$。记
$$
       a(b,x)=V_b(x,P),\qquad c(b,x)=V_b(x,Q),
$$
并以 $\mathbb E_P,\mathbb E_Q$ 表两种归一的桥。$X_t,b_t,T$ 为当前格点、剩余平方半径及桥长。下标 $t$ 表在 $(b_t,X_t)$ 处取值，下标 $0$ 表起始值。任取 $s>0$，用终点窗 $P+sQ$ 的归一桥，在结束时另给出终点来自哪一窗。则在给出标号前
$$
          Z_t=\frac{a_t}{a_t+s c_t}
$$
是终点来自 $P$ 的后验概率，最后取实际指示。记
$$
          h_t=\frac{s Q(X_t)}{a_t+s c_t},
              \qquad H=\int_0^T h_t\,dt .
$$
这是混合试验中以 $Q$ 结束的速率和累计速率。$H$ 可在任一单独的桥上读取。若 $L_t\in[0,1]$ 只看截至 $t$ 的前缀，记 $H_L=\int_0^T L_t h_t\,dt$。有
$$
 \boxed{\qquad
    \mathbb E_P H_L=\frac{s c_0}{a_0}\mathbb E_Q[L_{T-} Z_{T-}],\qquad
    \mathbb E_P H^m\le m!\frac{s c_0}{a_0}\quad(m\ge1).
     \qquad}                                                       \tag{1}
$$
前缀读数要求可预报，临终取值只按尚未公布终点的版本计算。两窗支撑可重叠。

由[普通桥的速率](radial.md#向前消耗一段停留)，混合桥以 $P$ 结束的速率是 $P(X_t)/(a_t+s c_t)$，以 $Q$ 结束的速率是 $h_t$。因此
$$
   \mathbb E_{\rm mix}\int_0^T L_t Z_t h_t\,dt
       =\Pr_{\rm mix}(Q)\mathbb E_Q[L_{T-}Z_{T-}]
       =\Pr_{\rm mix}(P)\mathbb E_P H_L .
$$
最后一步在时间积分内对终点来自 $P$ 的指示取条件期望。每份未结束的前缀上，未来的 $H$ 增量条件均值就是未来以 $Q$ 结束的概率，至多一。由归纳，未来增量的 $m$ 次矩至多 $m!$，确实在 $m$ 次时间积分中先固定最早的一个时刻即可。保留第一个时刻的真实期望，得 $\mathbb E_{\rm mix} H^m\le m!\,\mathbb E_{\rm mix}H=m!\Pr_{\rm mix}(Q)$，再保留 $P$ 的部分即证 (1)。

旧的非截断比值也有一个鞅。沿 $P$ 桥令 $c/a$ 在结束以后取零，则
$$
                \frac{c_t}{a_t}+
                   \int_0^{t\wedge T}\frac{Q(X_v)}{a_v}\,dv
$$
是均值 $c_0/a_0$ 的非负鞅。确实对每个前缀，未来积分的条件均值恰为 $c_t/a_t$，用尚未结束的桥切口改成 $Q$ 终点即可。与 (1) 的差别在于它的二阶矩要控制 $Q$ 终点上未截断的 $c_{T-}/a_{T-}$。

## 保留盒内条件

设 $\Lambda$ 含两窗 $P,Q$。以 $a^{\rm in}(b,y)$ 表在**同一全图**上从 $y$ 到 $P$ 的普通桥中只保留整条留在 $\Lambda$ 内的质量，外点处记零。终止率仍用全图。令
$$
     Z_t^{\rm in}=\frac{a_t^{\rm in}}{a_t+s c_t}\in[0,1],\qquad
     H_L^{\rm in}=\int_0^T L_t h_t
              \mathbf1_{\{X_{[t,T]}\subseteq\Lambda\}}\,dt .
$$
在 (1) 第一式两边同时加上上标 $\rm in$ 仍为等式。确实在混合桥中给定前缀后，终点来自 $P$ 且今后不出盒的概率正是 $Z_t^{\rm in}$。所以盒外回返的代价可全部放在 $Q$ 终点以后的剩余普通桥上。

使用[盒内前缀删除](../reconnect/hazard.md#从实际时间定义的密度)的 $\Pi_{P,P},\Pi_{P,Q}$ 与 $\mathcal A_Q$。不先给定缝数。给定横坐标、整条第二桥及第一桥的外端后，把第一桥从外端向内反读，正得到上面的两种桥，$b$ 为扣掉第二桥后的平面平方半径。$a,c$ 均用这个圆周图。令 $M_P=\|\Pi_{P,P}\|,\ M_Q=\|\Pi_{P,Q}\|$；保留外端及第二桥的公共未归一权，(1) 给
$$
 \boxed{\quad
       \int H_L^{\rm in}\,d\Pi_{P,P}
               =s\int L_{T-}Z_{T-}^{\rm in}\,d\Pi_{P,Q},
          \qquad \int H^m\,d\Pi_{P,P}\le m!sM_Q .
       \quad}                                                       \tag{2}
$$
在每份 $P,P$ 历史上有 $H_L^{\rm in}\le s\mathcal A_Q$，因为 $h_t\le sQ(X_t)/a_t$，且[完整盒缝的一侧比较](../plateau/glean.md#新增普通桥的条件质量)使用的自由圆周二点至多是这里的全图二点。反读时扣掉第二桥和第一桥的已读前缀，正是原 $\mathcal A_Q$ 分母中的时间表。以上读数可以在缝数抽取以前计算。

## 可用的下尾条件

若 $L_t$ 在一次停步 $\sigma$ 和下一次停步 $\tau$ 之间为一，其余为零，则在给定 $\sigma$ 前缀后，(1) 的证明不变，$a_0,c_0$ 换为 $a_\sigma,c_\sigma$。例如若 $\tau$ 取首次离开 $\Lambda$ 或试验区的时刻，$H_L$ 在 $\tau$ 以前可读；若其后仍出盒，就不能直接算入 $\mathcal A_Q$。先不计这类路径，设
$$
              l\le \frac{s c_\sigma}{a_\sigma}\le l^{-1},
       \qquad \mathbb E_Q[L_{T-} Z_{T-}\mid\mathcal F_\sigma]\ge l ,
             \qquad 0<l\le1 .
$$
则条件于前缀，$P$ 续桥有至少 $l^5/8$ 的概率满足 $H_L\ge l^2/2$。直接用 (1) 的一、二阶矩和 Cauchy。第一式的右端若改为 $Z^{\rm in}$，同样的概率界对 $H_L^{\rm in}$ 有效，但这时成功事件可读到整条路径的末尾。

还有不需选停止规则的一式。对任意 $K\ge1$，取 $s=K$，则
$$
     e_K(P,Q;r)
       \le 2\left\{M_P-K
                \int e^{-\int_0^{T} h_t\,dt}
                         Z_{T-}^{\rm in}\,d\Pi_{P,Q}\right\}.       \tag{3}
$$
因为 $1-e^{-H_1^{\rm in}}\ge\int_0^T h_t e^{-\int_0^t h_v\,dv}
\mathbf1_{\{X_{[t,T]}\subseteq\Lambda\}}\,dt$，用 (2) 及 $(1-K\mathcal A_Q)_+\le e^{-H_1^{\rm in}}$ 即得。这里还没有证明在一系列嵌套试验区上有一致的临终重叠或足够的回返控制。
