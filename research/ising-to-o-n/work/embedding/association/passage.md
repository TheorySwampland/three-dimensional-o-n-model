# 阻止冻结 Ising 磁化突变的加权级数

在三维最近邻格上令 $t_j\in(0,1)$，$r_j=\sqrt{t_j}$，考虑零场 Ising 耦合 $J_{jl}=\beta r_jr_l$。在正边界极限中记 $M_j=\langle\sigma_j\rangle^+$，在**自由**极限中记 $T_{xj}=\langle\sigma_x\sigma_j\rangle^{\rm free}$。令
$$
 D_j=\{j\}\cup\{l:l\sim j\},\qquad
 A_{xj}(t)=\left(\sum_{l\in D_j} M_l(t)\right)
                  \left(\sum_{l\in D_j} T_{xl}(t)\right).
$$
两个因子可能来自不同的 Gibbs 态。

## 下降到另一份环境

任意 $t'\le t$，若 $t'_x=t_x$，则
$$
    \boxed{\qquad
             0\le M_x(t)-M_x(t')
               \le C_\beta\sum_{j\ne x}(t_j-t'_j) A_{xj}(t).
            \qquad}                                                  \tag{1}
$$
若 $M_x(t)>0$ 而 $M_x(t')=0$，即使允许 $t_x$ 改变，也有
$$
            \boxed{\quad
            \sum_{j\notin D}(t_j-t'_j) A_{xj}(t)=\infty
                      \qquad\text{对所有有限 }D.
                  \quad}                                            \tag{2}
$$

**证明。** 在当前环境 $a$ 下记 $C^+(x,j)$ 为正边界协方差。对固定内边 $jl$，改变一条边可对正边界核作有限重加权。由 GHS，
$$
     0\le \partial_{J_{jl}} M_x
        \le M_j C^+(x,l)+M_l C^+(x,j).
$$
下界是 Griffiths，右侧减去中间项正好是三阶累积量的负值，亦可用[同向场下协方差最小](sandwich.md#两份不同场)对非负场取单侧导数。先用有限图再传极限即可。又在任意有限盒中由相同的外场比较，正边界下的协方差至多是删去所有外场后的自由二点，故
$$
           0\le C^+(x,j)\le T_{xj}(a).
$$

端点小振幅的处理使用
$$
 \begin{aligned}
       M_j(a)&\le\beta\sqrt{a_j}\sum_{l\sim j}\sqrt{a_l} M_l(a),\\
       T_{xj}(a)&\le\beta\sqrt{a_j}\sum_{l\sim j}\sqrt{a_l} T_{xl}(a)
                                                        \qquad(j\ne x).
 \end{aligned}                                                       \tag{3}
$$
有限图中第一项可把正边界合并为一枚自由鬼点，考察鬼点到 $j$ 的二点。两式都在二点的高温展开中从 $j$ 选一条出现的边，除去此边后给出邻点到目标的展开子项。再对所选边求和、用 $\tanh J\le J$。这里 $j$ 取盒内点，与外界无边，最后送盒趋于无穷。

对 $a\le t$，按链式法则及 (3)，
$$
 \begin{aligned}
   0\le\partial_{a_j}M_x(a)
     &\le\frac{\beta}{2\sqrt{a_j}}
         \sum_{l\sim j}\sqrt{a_l}
          \big[M_j(a)T_{xl}(a)+M_l(a)T_{xj}(a)\big]\\
     &\le C_\beta A_{xj}(t)\qquad(j\ne x).
 \end{aligned}
$$
最后一步只用自由二点与正边界单点随各耦合不减。若只改有限坐标，积分便得 (1)。

一般情形要从 $t$ **向下**作有限改动。在 $Q_n$ 中换为 $t'$，外面仍保留 $t$。对应正边界磁化递减且不小于 $M_x(t')$。任一局部聚点满足 $t'$ 下的 Gibbs 规格，故在每点的均值不超过该环境的正边界均值。于是极限为 $M_x(t')$，证明 (1)。这一取向允许右端只用原来全格的自由二点，无须在每个求和点引入一个接线边界。

最后，$M_x(t')=0$ 时，由 (3) 前的 Griffiths 反向下界 $M_x\ge \tanh(J_{xy})M_y$，所有点均值均为零。上下边界在有序耦合下逐点相同，故此环境下 Gibbs 态唯一。有限改变边强可按改变部分的能量重加权，保持唯一性。在任意大的固定内盒保留 $t$，只把外面降至 $t'$，所得环境仍唯一。由 (1) 任一这样的级数尾部至少为 $M_x(t)/C_\beta>0$，故只能发散。

## 两份振幅的任意耦合

取[非参考极端态](split.md) $\eta$ 和参考态 $\pi$，固定同一轴，记两份振幅平方为 $t,t'$。对二者的任意耦合，几乎必然同时有
$$
 \boxed{\begin{aligned}
       \sum_j (t_j-t'_j)_+ A_{xj}(t)&=\infty,\\
       \sum_j (t'_j-t_j)_+ A_{xj}(1-t)&=\infty .
 \end{aligned}}                                                      \tag{4}
$$
确实在第一色中将 $t$ 降到 $t\wedge t'$。降低后的环境在 $\pi$ 典型环境以下，必有唯一 Gibbs 态。第二色将 $1-t$ 降到 $(1-t)\wedge(1-t')$ 即可。

若另有[局部折叠交比下界](escape.md)，可取[整格耦合](coupling.md)，则 (4) 发生在两份振幅差的网络常返时。也可在 $0<q_0$ 的固定分层上使用该文的定量估计。举例来说，不可能在任一正概率事件上有某个 $\delta>0$ 使
$$
                 A_{xj}(t)=O\big((1+|j|)^{-2-\delta}\big)
$$
在所有远点成立。因为给定分层后，二进环上振幅平方绝对差之和的期望为 $O(R^2)$，乘所列权重后对环可求和，矛盾。第二色亦同。可以用任一确定的非负权 $w$ 代替所列幂，只要
$$
             \sum_j w_j G(j)<\infty,\qquad
                    \sum_{j,l} w_j w_l K(j-l)<\infty ,
$$
其中 $G,K$ 依[整格耦合](coupling.md)分别为参考态的一荷、二荷相关。只需在该文 (1) 中使用 $w$ 的有限截断。

## 单调输运路径上的跃变

沿[单轴路径](trajectory.md)写 $t(s)$。在起点第二色有序的事件上，对每个 $s>0$ 及每个 $x$，
$$
 \boxed{\quad
       \sum_j [t_j(s)-t_j(0)]A_{xj}(1-t(0))=\infty .
       \quad}                                                       \tag{5}
$$
因为每个正时刻第二色均唯一。这里的自由二点正是
$$
           T_{xl}(1-t(0))=\lim_{s\downarrow0}T_{xl}(1-t(s)).
$$
这是由于自由二点为有限自由盒二点的上确界，且耦合从下递增。相反，正边界磁化在这里从非零值立即跌到零，不能用同一取极限方法。

第一色也有类似的跃变限制。若在某个 $s_*>0$ 有
$$
                M_x(t(s_*))>\sup_{0\le s<s_*}M_x(t(s)),
$$
则对每个 $s<s_*$，
$$
           \sum_j[t_j(s_*)-t_j(s)] A_{xj}(t(s_*))=\infty .           \tag{6}
$$
若某一段的级数有限，则在 $s\uparrow s_*$ 时，坐标连续和支配收敛使其趋零。根 $x$ 本身的变化单独处理，因其振幅在该固定时间段上远离零，导数有有限上界。由 (1) 得磁化差也趋零，矛盾。与 (5) 不同，(6) 没有要求左极限为零。

只由[路径的增量上界](trajectory.md#第二色必须在零时刻丧失磁化)，可在相同的幂衰减条件下排除这些跃变，但目前没有证明沿路径这些随机权具有所需的求和性。
