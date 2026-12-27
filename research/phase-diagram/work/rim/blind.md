# 不报告强轴时，实际桥两侧之间须留下大响应

**研究推导，待复核。** 接[球内弱式 (4)](ball.md#线性报告)、[同轴实柱](side.md#实际柱与强场的截断)及[切口的精确耗散](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)。下文不再更换信号测度，全部测试项都是实际柱的真实条件协方差。只未报告一个方向时，给定其余方向后，两侧只借这一个方向相连。先给逐时刻的二选一。固定漏轴后可对时间积分，只留真正来自对侧的两项。

## 同一条切口对所有轴

保留 $h=w+L+R$、$T$、$n$、$\theta$，$\Gamma\gtrsim n/\log n$。记
$$
           F=(f h)\cdot Y,\qquad G=(g h)\cdot Y ,
$$
其中 $Y\perp T$ 是单位轴。$f$ 在左端及延伸为一，只在左侧四分之一内线性降到零，$g$ 由右端对称选取。两读数均包括截断范围内的小场。

按[高斯切口](side.md#只读一道高斯切口)取时间 $\tau=k+u,\ 1/4\le u\le3/4$，$k,k+1$ 在中间三分之一内。令 $O=\Xi_\tau$，左、右相邻真实层分别为 $s_-,s_+$。给定一根单位轴 $a$，$a\cdot T\ge c_*>0$，只报告 $W=\Pi_{a^\perp}O$。$\operatorname{Cov}_W$ 表示给定这份记录后的实际协方差，向量项取欧氏范数。

固定 $\epsilon>0$。除掉时间相对测度 $o(1)$ 的切口，其余每一个切口，对**所有**允许的 $a$ 和所有 $Y\perp \{a,T\}$ 同时有如下分支。或
$$
        \boxed{\quad
        \mathbb E\operatorname{Cov}_W(F,G)\ \ge\ \Gamma/2 ,
                      \quad}                                          \tag{1}
$$
或以下两式都成立。这里 $A=\mathbb E[F\mid O],B=\mathbb E[G\mid O]$，$\bar s=(1-u)s_-+u s_+$。
$$
 \boxed{\quad
    \begin{aligned}
       \mathbb E|\operatorname{Cov}_W(B,\Pi_{a^\perp}\bar s)|^2
                                   &\ge n^{2\theta-\epsilon},\\
       \mathbb E|\operatorname{Cov}_W(A,\Pi_{a^\perp}\bar s)|^2
                                   &\ge n^{2\theta-\epsilon}.
    \end{aligned}\quad}                                               \tag{2}
$$
可在任一固定正比例内带上用相同结论。$(1)$ 不带绝对值，$(2)$ 为每个横向位置的范数平方之和。若报告整份 $O$，三项都严格为零。轴和分量可以在每个切口事先选择。

## 整桥预算和删轴后的微分

置
$$
             A=\mathbb E[F\mid O],\qquad B=\mathbb E[G\mid O],
             \qquad \bar A=\mathbb E[F\mid W],\quad
                         \bar B=\mathbb E[G\mid W].
$$
由[桥的分部](../oneaxis/angular.md#固定表的证明)及耗散，
$$
  \mathbb E F G\ge\Gamma,\quad
    \mathbb E(A^2+B^2)\le Cn,\qquad
     \int\mathbb E(|\nabla A|^2+|\nabla B|^2)\,d\tau\le C n .
                                                                    \tag{3}
$$
固定 $0<d<\min(\epsilon/4,\theta/2)$。仅需删去时间相对测度 $O(n^{-d})$ 的切口即可令
$$
   \mathbb E(|\nabla A|^2+|\nabla B|^2)\le n^d,\qquad
    \sum_{i\text{ 在两邻层}}\mathbb E T_i\le n^{2-2\theta+2d}.
                                                                    \tag{4}
$$
第二式按[整柱磁化 (1)](side.md#实际柱与强场的截断)。第一式可同时对 $Y$ 使用，因为对固定 $\tau$ 全部空轴等价，或将固定正交基的预算相加。

令 $C$ 为从两邻层到切口的系数矩阵，非零元素为 $1-u,u$。将 $\ell=fh$ 或 $gh$，应用[球内报告的分部 (4)、(5)](ball.md#线性报告)，在每侧各得到点权 $b_i^F,b_i^G$，$i$ 在横截面上。具体取相应似然给定 $W$ 后的条件均值。则
$$
       0\le b_i^F,b_i^G\le 1/c_* ,\qquad
       \mathbb E\sum_i(b_i^F+b_i^G)
            \le\sum_{j\text{ 在两邻层}}(K h)_j
            \le n^{2-2\theta+2d}.
$$
若 (1) 不成立，因
$\mathbb E[\bar A\bar B]=\mathbb E F G-\mathbb E\operatorname{Cov}_W(F,G)$，
有
$$
    \Gamma/2\le
        \mathbb E\sum_i b_i^F\partial_{W_i^Y}\bar B
          \le C n^{1-\theta+d}
                  \big(\mathbb E|\nabla\bar B|^2\big)^{1/2}
$$
及相反方向的同一式。只用 $Y$ 向分部是因为 $a$ 与 $Y$ 垂直。特别
$$
     (\mathbb E|\nabla\bar B|^2)^{1/2},
      \ (\mathbb E|\nabla\bar A|^2)^{1/2}
                       \ \ge\ c\, n^{\theta-d}/\log(2n).             \tag{5}
$$

为把 (5) 换成两侧间的量，置 $M=\bar s$，$\sigma^2=u(1-u)/\beta$。密度求导给
$$
 \nabla\bar B
    =\mathbb E[\Pi_{a^\perp}\nabla B\mid W]
       +\sigma^{-2}\operatorname{Cov}_W(B,\Pi_{a^\perp} M).
$$
第二项把 $\nabla\log p(O)$ 中只依赖 $W$ 的项消掉，$p$ 为切口密度。于是 (5) 及 (4) 给出 (2)，因 $d<\theta/2$，且 $\sigma^2$ 有正下界。左侧完全相同。

## 固定漏轴以后的整段

现在 $a,Y$ 在所取正比例子带上固定，允许随 $n$ 选择。仍只在 $u\in[1/4,3/4]$ 中检验 (1)。若有相对正比例的这些时刻不满足 (1)，则在该子带的**全部完整步**上有
$$
 \boxed{\quad
 \begin{aligned}
 \sum_k\int_0^1 u^{-2}\,
      \mathbb E|\operatorname{Cov}_W(G,\Pi_{a^\perp}s_-)|^2\,du
                         &\ge n^{1+2\theta-\epsilon},\\
 \sum_k\int_0^1 (1-u)^{-2}\,
      \mathbb E|\operatorname{Cov}_W(F,\Pi_{a^\perp}s_+)|^2\,du
                         &\ge n^{1+2\theta-\epsilon}.
 \end{aligned}\quad}                                                \tag{6}
$$
两侧给定整份 $O$ 后独立，所以每项现在都有跨过切口的两个测试。还可在两式把 $G,F$ 换成 $B,A$，由条件期望即得。这里只改变被预测的一端，不把同侧的协方差代进 (6)。

确实记 $J=\mathbb E\bar B^2$，$C_\pm=\operatorname{Cov}_W(G,\Pi_{a^\perp}s_\pm)$。给定两侧真层，$W$ 沿 $u$ 有扩散系数 $1/\beta$，向前漂移 $(\Pi_{a^\perp}s_+-W)/(1-u)$。故
$$
 \begin{aligned}
     \partial_u J
       &= -\beta^{-1}\mathbb E|\nabla\bar B|^2+
                      \tfrac{2}{1-u}\mathbb E[\nabla\bar B\cdot C_+]\\
       &=  \beta^{-1}\mathbb E|\nabla\bar B|^2-
                      \tfrac{2}{u}\mathbb E[\nabla\bar B\cdot C_-].
 \end{aligned}                                                      \tag{7}
$$
第一式可由高斯密度直接微分：给定实层的密度满足带上述漂移的热方程，将该密度先乘 $G$ 再平均给 $\rho\bar B$，直接平均给 $\rho$。在 $\int(\rho\bar B)^2/\rho$ 求导并分部即得。第二式用 $\sigma^2\nabla\bar B=(1-u)C_-+u C_+$。在每个开步的紧子区间，所有积分均有固定高斯尾。

在 $u=0,1$，$J$ 取只给定相应整层正交投影的预测平方均值，则拼接连续。以零端为例，$W/(1-u)$ 中来自右邻的移位只有 $O(u)$，相对标准差为 $O(\sqrt u)$。固定有限图时删去该移位只改动联合律总变差 $o(1)$，因 $G$ 有界，预测平方均值变化也是 $o(1)$（用有界测试的最小平方风险）。剩下是给定左端投影的趋零噪声版本，其预测平方均值由连续函数逼近和数据处理即趋到端点值。另一端同理。

在 (7) 第二式作 Young，得
$$
   \frac1{2\beta}\,\mathbb E|\nabla\bar B|^2
            \le \partial_u J+2\beta u^{-2}\mathbb E|C_-|^2 .
$$
先在每步内积分再送两端。左端可用单调极限，$J$ 差跨步累加后至多 $C n$，由 (3) 和投影收缩。对左端保留 (5) 成立的正比例时间集，就得到 (6) 第一式。反转时间即第二式。这里保留两端的奇权。如果只验中央半步，(7) 中就有一项不能沿整带抵消。

在 $a=T$ 时还可直接看到这里的隐藏变量。条件于 $W$，两层间 $T$ 以外的竖边项已经被高斯密度消去，$T$ 轴的竖边完整保留。每端另有正交投影上的线性场和单点二次修正。逐点取出不依赖自旋的常量后，在 $V=\Pi_{T^\perp}s$ 上的二次项符号为负。因而这是一根强轴、任意垂直实场和凹单点势的图，满足[一根强轴的记录判据](../turn/slot.md)的图条件。在给定全部可见坐标时，$T$ 仍是正场铁磁 Ising 符号。这里不可将 (6) 直接用只读垂直变量后的独立性消去。
