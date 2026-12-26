# 固定主桥后再读辅助桥，两个切口的比较

**研究推导，待复核。** 在[有真实终点的比较](tip.md)中，主桥处于正的方差上冲，辅助桥可以继续走任意一段。下面用两种不同的测度替换，得到两个非负上鞅。若辅助桥本身在两次切口都不承担额外根，则前后两份倒数的平方根在条件二次均值下可由主桥的终端预报支付。两次切口的辅助桥可见位置相同且已知时，根的参数也相同。

## 两个上鞅

沿用[中途切口](two.md#顺序与记号)的有限图列及共表律，主桥先停，尚未读完。辅助桥可依赖主桥报告依次停若干次，保持向前，不能预读余段。记其中两次为 $\sigma\le\tau$，读完则保留终点，此后不变。用 $\mathcal H_s$ 记两条前缀截至 $s$ 的报告，$s=\sigma,\tau$。主桥活动点始终记为 $i$，只扣主桥的图上响应为 $W^0$，辅助桥在 $s$ 处的活动点为 $j$。用 $q$ 记此时两段都扣除的图，每次均更新 $q,j,W_{ij}$。在未读完时置
$$
  h_s=\frac{V_q(i,j)}{W_{ij}},\qquad
             U_s(g)=W^0\frac{V_q(j,g)}{W_{ij}}\quad(0\le g\le F).
$$
读完后记 $b$ 为辅助桥的终点，$W^1$ 为主桥此时响应，
$h_s=0,\ U_s(g)=(W^0/W^1)\,g_b/F_b$。

在有限图上已有
$$
          \mathbb E[h_\tau\mid\mathcal H_\sigma]\le h_\sigma,\qquad
          \mathbb E[U_\tau(g)\mid\mathcal H_\sigma]\le U_\sigma(g) .
                                                                    \tag{1}
$$
第一项把两枚活动点接成一条直接桥。若在 $\tau$ 处仍有两端，换接后从辅助桥一头反读正好能走到 $\tau$，此时的全部合法历史构成 $\sigma$ 处直接接合测度的一部分。若提前读完则左侧记零。这与[两臂换接](../overlap/meeting.md#把两根已读臂接成一条)的论证相同。也可给定 $\sigma$ 前缀后用当前的 $j\to i$ 普通桥，按同一规则走到 $\tau$，只保留未完成的部分。每次保留的余段积分给出在该处的直接接合质量。第二项取消主桥余段，用 $\sigma$ 处 $j\to g$ 普通桥，即使在 $\tau$ 以前读完也计终端。两者均用[实际时间](../traceaxis/active.md#普通链的绝对时间)消去中间配分。在不同桥表的支撑不完全相同处，只需保留共表能给正质量的报告部分。

在 $\sigma$ 以前再给定仅有主桥的报告，$U_\sigma(F)$ 的条件积分按上述取消法至多为 $V_{q_0}(w_2,F)$ 乘原主桥边缘，$w_2$ 为辅助桥起窗。故总质量一致有界，由[停时高矩](../overlap/reopen.md#两种读法)即可。$h_s$ 的总积分由两条起窗间的直接桥支付。

在联合聚点保留这些量和所需的所有中途报告。则 (1) 对极限报告仍成立。确实可乘以非负连续的 $\sigma$ 报告测试以及对右边的连续截断，先限右边有界，再在左边对非负函数取下极限。此后放开截断得所求。以下仍按原符号读极限量。

## 一枚根的两次读数

只考察主桥单独停止时 $a_0>0$ 的部分。$L(g)$ 为主桥独自的预报，$M_s(g)$ 为辅助桥的预报，读完以后为 $\varphi=\lim g_b/F_b$。用 $E_s$ 表在 $s$ 处已经读完辅助桥，或者该桥的活动编号不在[额外根的指定集](../largefield/subset.md#记号与结论)内。这是此刻报告的事件。在 $E_s$ 上令 $T_s$ 为两条前缀都已扣除时的方差上冲倒数。它几乎处处正而有限，并有
$$
        \boxed{\qquad
            U_s(g)=a_0\{T_s M_s(g)+h_s L(g)\}.
           \qquad}                                                  \tag{2}
$$
未完时，这是[两点接合比](../largefield/two.md#两臂试验)的
$V_q(j,g)/W_j=(M_s(g)+d h_s L(g))/(1+d h_s)$ 与[中途活动响应 (1)](two.md#结论)的代入。也见[大实场与部分辅助表 (3)](../largefield/posterior.md#两条桥)。完成时由[完整响应比](../largefield/ratio.md#图与停法)即得，此时 $T_s$ 记作 $T_1$。

若 $E_\sigma,E_\tau$ 均几乎必然，则 (1) 给出
$$
 \mathbb E[T_\tau M_\tau(g)\mid\mathcal H_\sigma]
           -T_\sigma M_\sigma(g)
        \le L(g)\big(h_\sigma-\mathbb E[h_\tau\mid\mathcal H_\sigma]\big).
                                                                    \tag{3}
$$
特别，若有限张有序停时表上都满足这项条件，在 $a_0\ge\delta>0$ 的部分，$T_s M_s(g)$ 是两非负上鞅之差，且其条件均值的总上升量在一次均值下一致有界，不损失停时数。这没有说明 $T_s$ 自己沿切口递增或为次鞅。

在 $E_\sigma$ 上还有
$$
 \boxed{\quad
      \mathbb E\!\left[
         \mathbf1_{E_\tau} M_\tau(g)(\sqrt{T_\tau}-\sqrt{T_\sigma})^2
                              \,\middle|\,\mathcal H_\sigma\right]
                               \le8 h_\sigma L(g).
       \quad}                                                        \tag{4}
$$
确实 $M_\tau(g)=\mathbb E[\varphi\mid\mathcal H_\tau]$，由[全程比较](../largefield/uniform.md#有限图结论)。将 $M_\tau(g)$ 换为 $\varphi$，插入 $\sqrt{T_1}$，用 $|u+v|^2\le2u^2+2v^2$。在 $\sigma,\tau$ 两处各用一次[按终点的平方界 (1)](tip.md#按辅助桥终点测试)，最后用 (1) 第一项即可。与 (3) 不同，这里允许直接删掉 $E_\tau$ 不成立的样本。

## 回到同一可见位置

在[辅助桥最后一段时间](tip.md#最后一段时间)的三维模型、W、宽纪录或可积纪录及磁链共同子列中，用 $\zeta$ 记辅助桥寿命，$X$ 为其可见路径。取任意固定紧集 $K\subset\{F>0\}$，$c,\delta>0$。取 $\mathcal H_\sigma$ 可测的 $x\in K$。在 $\tau$ 的联合报告中使用
$$
        B_r=
        \left\{\Pr\{\tau<\zeta,\ |X_\tau-x|\le r
                          \mid \mathcal H_\tau\}\ge c\right\}.
$$
取 $r$ 充分小。则对 $a_0\ge\delta$ 及 $E_\sigma$ 的报告，
$$
 \boxed{\quad
     \mathbb E\!\left[
       \mathbf1_{E_\tau\cap B_r}
                   (\sqrt{T_\tau}-\sqrt{T_\sigma})^2
                      \,\middle|\,\mathcal H_\sigma\right]
           \lesssim_{K,c,\delta}
                    \frac{h_\sigma}{G(r e_1)} .
      \quad}                                                        \tag{5}
$$
特别地，在 $E_\sigma\cap E_\tau$、$a_0>0$ 上，若辅助桥在 $\tau$ 仍有正余时的可见右点的条件律给 $x$ 正质量，则 $T_\tau=T_\sigma$。例如两处均为无跳跃的定标时间且都未终止时，在 $X_\tau=X_\sigma\in\{F>0\}$ 上两枚根相等，此时 $\sigma$ 的可见位置由此前占用确定。在起始时刻也可用已知的真实起点。

为证，取 $g=F\chi$，$\chi$ 在 $B_{2r}(x)$ 为一、在 $B_{4r}(x)$ 外为零，可对固定 $r$ 由有限张光滑表按 $\sigma$ 报告选择。由[小球预报界](tip.md#最后一段时间)，$L(g)\lesssim_\delta r^3$。在 $B_r$ 上，由[给出其它桥后的可见续路](../onset/guest.md#结论)，
$$
     M_\tau(g)\ \ge\
         \mathbb E\left[
           \mathbf1_{\{\tau<\zeta\}}\frac{(G*g)(X_\tau)}{(G*F)(X_\tau)}
                          \,\middle|\,\mathcal H_\tau\right]
                           \gtrsim_K c\,r^3 G(r e_1).
$$
右端的下界只用 $X_\tau$ 落入所选小球的部分，在该点周围另积一个半径 $r$ 的球。余时为零的分支直接舍去。将两式代入 (4) 得 (5)。沿可数 $r\downarrow0$ 用 $G(0)=+\infty$ 可知所述相等性。

这里中心在早先的报告上选，控制后一个报告中对该中心的原子或小球质量。如果两次切口落在同一枚跳内，后一个报告也可能仍给一份没有原子的右点分布；该情形不由 (5) 自动识别。
