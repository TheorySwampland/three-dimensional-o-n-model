# 两种律的全部预测增量可同时比较

取有限的递增资料 $\mathcal A_0\subset\cdots\subset\mathcal A_m$，概率 $P\ll Q$，$d=D(P\Vert Q)$，$F$ 为任意模至多一的实或复测试。用
$$
          M_i^\lambda=E_\lambda[F\mid\mathcal A_i],
             \qquad \Delta M_i^\lambda=M_i^\lambda-M_{i-1}^\lambda .
$$
则对绝对常数 $C$，
$$
 \boxed{\qquad E_P\sum_{i=1}^m |\Delta M_i^P-\Delta M_i^Q|^2
                     \le C d .\qquad}                              \tag{1}
$$
两份预测都沿 **$P$ 的同一历史** 取值。无需似然比的一致上下界。可数步由单调极限取得。

## 有界预测的平方和

对任一模至多一的鞅 $M$，从任一停时 $\tau$ 之后开始，实际与可预测的两个平方和
$$
          T_\tau=\sum_{i>\tau}|\Delta M_i|^2,\qquad
          B_\tau=\sum_{i>\tau}E[|\Delta M_i|^2\mid\mathcal A_{i-1}]
$$
均有 $E[\exp(c T_\tau)+\exp(c B_\tau)\mid\mathcal A_\tau]\le C$，$c>0$ 绝对。事实上两个和的剩余条件均值都不超过一，每项至多四。对任一和按指标非降的次序展开 $n$ 次方，付 $n!$。由最后一个指标开始求和，允许与前一指标相等，此时至多付四，严格大于的项条件平均至多付一，故得到 $5^n n!$ 的条件矩界。

下文还要用到一个换测度推论。若随机量 $X$ 在某律 $\lambda$ 下有 $E_\lambda e^{|X|/b}\le C_0$，则当 $D(\nu\Vert\lambda)\le1$，
$$
            |E_\nu X-E_\lambda X|
                       \le C(C_0)b\sqrt{D(\nu\Vert\lambda)} .        \tag{2}
$$
由指数展开，中心化后在 $|\theta|\le c(C_0)$ 有
$\log E_\lambda e^{\theta(X-E_\lambda X)/b}\le C(C_0)\theta^2$。
熵变分取 $\theta$ 为正负 $c(C_0)\sqrt{D(\nu\Vert\lambda)}$ 即得。

## 共同参考律

令 $R=(P+Q)/2$。对 $\lambda=P,Q$ 之一，记 $l=d\lambda/dR$，
$l_i=E_R[l\mid\mathcal A_i]$。由 $0\le l\le2$ 和平方 Hellinger 距离的熵界，
$$
             E_R(l-1)^2
             =\tfrac12\int\frac{(dP-dQ)^2}{dP+dQ}\le d .
$$
写 $B_i=E_R[(l-1)F\mid\mathcal A_i]$，则
$l_i M_i^\lambda=M_i^R+B_i$，故
$$
   l_i(\Delta M_i^\lambda-\Delta M_i^R)
      =\Delta B_i-M_{i-1}^\lambda \Delta l_i
                         +(1-l_i)\Delta M_i^R .                    \tag{3}
$$
零密度处取任意有界预测版本。前两项平方和的 $R$ 均值均至多 $d$。最后一项将 $l_i$ 换成 $l_{i-1}$ 只需再计 $4\sum_i|\Delta l_i|^2$ 的常数倍。对余项，若 $|1-l_{i-1}|>a$，则在 $i$ 之前已经首次超过水平 $a$。从该停时后对 $\sum|\Delta M_i^R|^2$ 取条件期望至多一。按 $2a\,da$ 积分，再用 Doob 二次不等式，得
$$
 E_R\sum_{i=1}^m |1-l_{i-1}|^2|\Delta M_i^R|^2
               \le E_R\max_i|1-l_i|^2\le4d.
$$
因此将 (3) 的平方按 $l_i\ge1/2$ 求和，其 $P$ 均值也至多 $Cd$，因为 $P\le2R$。

## 低密度后的所有步

取 $\tau=\inf\{0\le i\le m:l_i<1/2\}$，空集取 $\infty$。由上面的极大估计，$\{\tau<\infty\}$ 在 $P,Q,R$ 下的概率都至多 $Cd$。首次低于阈值的那一步用有界性，严格以后的 $\Delta M_i^R$ 用 $P\le2R$ 及停时条件平方和，两处在 $P$ 下均至多付 $Cd$。$\lambda=P$ 时 $\Delta M_i^P$ 在停时后同样处理。

还剩 $\lambda=Q$ 时的 $\Delta M_i^Q$。令 $T_\tau$ 用 $Q$ 鞅计算，$\tau=\infty$ 时取零。由第一节的**条件**指数矩，
$$
            E_Q e^{cT_\tau}\le1+C Q(\tau<\infty)\le1+Cd .
$$
熵变分给 $cE_P T_\tau\le d+\log(1+Cd)$。故两组 $\Delta M_i^\lambda-\Delta M_i^R$ 的全部平方和在 $P$ 下均至多 $Cd$，得到 (1)。
