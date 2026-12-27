# 只凭地方支配给整盒的单向对数下界

**研究推导，待复核。** 沿用[外圈试验](color.md)的 $Q,q,R,L,I,J_i$。$F_s$ 取[平滑势](../analytic/commute.md#回到实际报告)，以 $F_{s,r}=\Pi_r^q F_s$ 表给出 $B_r$ 的条件期望。给一份质量至多一的记录对子测度 $\xi(dy,dy')$，支在外圈相同的表对 $y_{\Lambda\setminus C}=y'_{\Lambda\setminus C}$ 上。取任意 $A\ge1$，只要求
$$
       \xi_{y'}\le A q_\Lambda,\qquad
       \xi_{y_{J_i}}\le A q_{J_i}
                   \quad(i\in I,\ J_i\subset U).                   \tag{1}
$$
则在 $\xi$ 质量至多 $A(1+R)^C e^{-cL}$ 的集合以外
$$
 \boxed{\qquad
       \log \frac{q_\Lambda(y)}{q_\Lambda(y')}
           \ge \sum_{i\in I}
                 \left(\tau_i F_{s,3L}(y)-\tau_i F_{s,3L}(y')\right)
                         -(1+R)^C e^{-cL}.
       \qquad}                                                      \tag{2}
$$
$c,C$ 只依赖单律共同上盖。尤其 $y$ 在整盒上可能远比 $q_\Lambda$ 集中。

## 只留局部的坏集

先按 $\xi$ 再按 $T_{y,y'}$。对每个 $i\in I$，将[混差的局部对数 $h_i^{[L]}$](../analytic/rewrite.md#补真角的端点对)与 $a_i$ 比较。失效事件 $|h_i^{[L]}-a_i|>e^{-c_0L}$ 只看 $i+B_{L+2}$ 的联合资料。两份样本分别都允许丢掉质量 $A(1+R)^C e^{-c_0 L}$。确实，对有撇项用 (1) 首项和[地方补读的 (7)](../analytic/rewrite.md#地方补读的例外集)。无撇项按[有限范围](color.md#有限范围)回到同一记录的试验，分别用 (1) 次项或首项，再用[校准 (2)](color.md#在同一记录上校准)和同一 (7)。这里和以下可预先缩小 $c_0>0$。

在有撇项用 (1) 首项再付同阶质量，以[真实补读比较 (2)](color.md#在同一记录上校准)将 $i\in U$ 的 $h_{D,i}$ 换成 $a_i$。对 $i\in I\setminus U$ 有 $a_i(X,y)=a_i(X',y')$，因为它们所见的前位都在 $K$，所见报告完全相同。合[试验的两式 (1)](color.md#地方抽样)与[逐样本改写 (3)](../analytic/rewrite.md#精确的两端式)，在留下的集合上
$$
           H=\sum_{i\in I}\delta(\tau_i A_{s,L})
                                  +O(R^3 e^{-c_0L}).                \tag{3}
$$
这一步给出对数的相消。所有含原格跨边的大项在恒等式中处理，未拿原格面数乘以地方总变差。

## 截幅后取平均

取 $M=e^{\eta L}$，$\eta>0$ 充分小，$A^M$ 为 $A_{s,L}$ 在 $[-M,M]$ 的截断。按[联合矩 (2)](../analytic/rewrite.md#精确的两端式)，用任意固定大阶 $u$，$Q$ 下去尾的概率及一阶费用至多 $C_u M^{1-u}$。先取 $\eta<c_0/20$，再取 $u>1+2c_0/\eta$。和上节一样，在 $\xi T$ 下两份样本中有任一项需截幅的总质量至多 $A(1+R)^C e^{-c_0L}$。记上节保留且各项均未越界的事件为 $G$。

在同一记录试验下，给定 $y$ 以后第 $i$ 项 $\tau_i A^M(X,y)$ 的期望与 $\tau_i F_{s,3L}(y)$ 的差，在 $q_\Lambda$ 的一阶均值至多 $(1+R)^C e^{-c_0 L/2}$。为此先用[校准 (2)](color.md#在同一记录上校准)恢复真实条件平均，付 $C M R^3 e^{-c_0L}$，再在真律去截幅。最后将真律下的 $\tau_i A_{s,L}$ 先给定全部报告再投影到 $\Lambda$，用[联合预测 (2)](../analytic/rewrite.md#精确的两端式)及平滑势的指数尾。$c_0$ 预先小于这些固定一阶指数。对有撇读数可以省去校准。

这一估计可以直接转给 $\xi$。在 $J_i\subset U$ 的位置，同一记录试验中无撇项的平均值和目标预测都只读 $y_{J_i}$。在其余位置，按[有限范围](color.md#有限范围)两者都可改读 $y'$。令
$$
       S^M=\sum_{i\in I}\delta(\tau_i A^M),\qquad
       S_F=\sum_{i\in I}\delta(\tau_i F_{s,3L}).
$$
逐项转移后有
$$
       \int |E_{T_{y,y'}} S^M-S_F|\,d\xi
                             \le A(1+R)^C e^{-c_0 L/2}.             \tag{4}
$$

## 只在好集上作 Jensen 估计

删去 $\xi$ 质量至多 $A(1+R)^C e^{-c_0 L/4}$ 的表对，可同时令 (4) 中的被积函数至多 $e^{-c_0 L/4}$、$t=T_{y,y'}(G)\ge1-e^{-c_0 L/2}$。对每对余下的表，有
$$
 \begin{aligned}
     \log E_T e^H
        &\ge \log t+E_T[H\mid G]\\
        &\ge S_F-O\left(R^3e^{-c_0 L}
                   + e^{-c_0 L/4}+ (1+R^3 M)e^{-c_0 L/2}\right).
 \end{aligned}
$$
第二步在 $G$ 上用 (3)，并用 $\|S^M\|_\infty\le C R^3M$ 去条件。由[积分式 (1)](color.md#地方抽样)得 (2)。全程未在 $G^c$ 上以对数矩计费，那里 $\exp H$ 非负即可。
