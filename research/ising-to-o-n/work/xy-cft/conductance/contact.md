# 同终点与两条开迹的全部交点

**有限图研究推导，待复核。** 取铁磁 XY，纵场 $h\ge0$，约定同[场端与份额](partner.md)。这里用两条开迹实际相遇的位置交换尾段。保留相遇次数和权重便不必把其中一条缩成消圈路。所得恒等式把一份配对中的相遇与另一份配对的同终点事件相接，给出关于正场响应的一个判据。

## 交点上的两次配对

仍用[双份展开](../../lee/partner.md#两次独立配对)。$n$ 为有标号的场边和普通边重数表，$\mathscr P$ 为差方向的开迹集。一个场边标号只在一条开迹上，每条开迹各有两枚末端，允许位置相同。给定 $n$ 后，另一方向的配对与这份配对独立同律。令
$$
  p_{ab}=\Pr\{a,b\text{ 在另一份中互配}\mid n\}
       \quad(a\ne b),\qquad p_{aa}=0 .
$$
这里 $a,b$ 总指具体场边标号，故每行和为一。若开迹 $\gamma$ 以 $a,b$ 为端点，写 $p_\gamma=p_{ab}$。令
$$
    N=|\mathscr P|,\qquad B=\sum_{\gamma\in\mathscr P}p_\gamma .
$$
即 $B$ 是给定 $n$ 和第一份配对后，两份共有的端点对数的条件均值。

每个点将单位一均匀分给当地所有配对段和一份余量，$R_{\gamma,x}$ 为开迹 $\gamma$ 在 $x$ 的总份额，含全部重访。对确定的 $w_x\ge0$，写
$$
 I_{\gamma\eta}=\sum_x w_x R_{\gamma,x}R_{\eta,x},\qquad
 L_\gamma=\sum_{\eta\ne\gamma}I_{\gamma\eta},\qquad
 S=\sum_\gamma L_\gamma,\qquad
 A=2E\sum_\gamma p_\gamma L_\gamma .
$$
这里只计两条**不同**开迹。定义 $\gamma(a)$ 为 $a$ 的开迹。对任意 $a\ne b$ 逐重数表有
$$
 \boxed{\quad
    2E[\mathbf1_{\gamma(a)=\gamma(b)} L_{\gamma(a)}\mid n]
      =E[\mathbf1_{\gamma(a)\ne\gamma(b)}
               I_{\gamma(a)\gamma(b)}\mid n].
       \quad}                                                   \tag{1}
$$

事实上先把方向忘掉，给定 $n$ 后一份配对的权正比于 $2^{\#\text{闭圈}}$，因为各开迹也有两个可能方向而条数固定。对某点 $x$，设当地有 $d$ 个配对段。不同两段的份额乘积均值为 $1/[(d+1)(d+2)]$。在含 $a$ 的开迹上选一段，在另一条开迹上另选一段，两段都在 $x$。拆开以后有四条各通向一枚场端的支路。将四个半边重新两两配对的三种办法权重相同，不改动任何已存在的闭圈，恢复后仍有两条不同开迹。若四个末端中有 $b$，则一种接法把 $a,b$ 配在同条上，另两种使它们分开。每种接法都可由结果和所选的两段恢复，含 $a$ 的一段可辨认。逐点乘 $w_x$ 求和即得 (1)。

记 $Q=E\sum_{\gamma\ne\eta} I_{\gamma\eta}^2$，对序对求和。于是
$$
 \boxed{\qquad
      A^2\le E(N-B)\,Q .
       \qquad}                                                    \tag{2}
$$
为证，写 $p_{\gamma\eta}^{\rm out}=\sum_{a\in\partial\gamma,b\in\partial\eta}p_{ab}$。将 (1) 乘 $p_{ab}$ 再对有序 $a,b$ 求和，得
$$
      2A=E\sum_{\gamma\ne\eta} p_{\gamma\eta}^{\rm out} I_{\gamma\eta}.
$$
对固定 $\gamma$，外向各项之和是 $2(1-p_\gamma)$，平方和至多 $4(1-p_\gamma)$。Cauchy 给 (2)。相遇处若有许多开迹叠在同一点，(1) 仍按每一对分别计算。同一对反复相遇的代价则留在 $Q$ 中。

## 二次谐波的场强导数

将全部场同时乘 $s$，令
$$
  U_x(s)=\langle\cos 2\theta_x\rangle_{s h},
      \qquad U_x=U_x(1).
$$
下文的一撇、两撇均指在 $s=1$ 的普通导数。则
$$
 \boxed{\begin{aligned}
        ES&=\sum_x w_x U_x^2,\\
        4A&=\operatorname{Cov}(S,B)+
                   \sum_x w_x[(U'_x)^2-U_x U''_x].
   \end{aligned}}                                                \tag{3}
$$
首行也是[不同开迹的切口计数](../amplitude/share.md#不同开迹和两种重叠)的同点式。下面给出保留端点标号的证明。

双份物理角为 $\alpha+\delta,\alpha-\delta$，故在 $x$ 插入 $\cos4\delta_x$ 的均值是 $U_x^2$。把它写成四条实色腿与 $\Re(1,\mathrm i)^{\otimes4}$ 的收缩。在 $\delta$ 方向，无标配对段中要拆出两个不同段，给标记腿使用。标记腿直接互配时无迹。拆出处若有一段沿配对走到另一标记端口，中间只缩并单位矩阵，仍由无迹性得到零。因此保留下来的恰是两条不同开迹上的两个段。对一组无序的原半边对，拆出的四头有三种补回方式。$4!$ 种标号腿的安放除以三，再乘局部配对系数比 $1/[4(d+1)(d+2)]$，正是对有序段计 $1/[(d+1)(d+2)]$。普通场端给第一轴单位向量，四重收缩等于一。这证明首行。

另取实 $t$，把两份物理场改成 $(1-t)h,(1+t)h$。在上述展开中，一枚场端的因子便由
$2h_j\cos\alpha_j\cos\delta_j$ 换成
$$
       2h_j(\cos\alpha_j\cos\delta_j+
                         t\sin\alpha_j\sin\delta_j).
$$
取 $t^2$ 的系数相当于选无序的两枚不同标号 $a,b$，把两个方向对应的场端都调到第二轴。在 $\alpha$ 方向给 $p_{ab}$。没有 $\cos4\delta_x$ 插入时，$\delta$ 方向只在一条开迹上选到两枚场端才有贡献，故双份配分除以 $t=0$ 的值后，二次系数为 $EB$。

有四重插入时，先看在 $x$ 标好的 $\gamma,\eta$ 两条开迹。两枚选出的场端如另在同一条未标开迹上，贡献仍为一。若在四条拆出支路的末端中选任意两枚，四重收缩变成 $-1$。其它项为零。故对 $\alpha$ 方向积分后合计为
$$
    B-p_\gamma-p_\eta
        -\sum_{\{a,b\}\subset\partial\gamma\cup\partial\eta} p_{ab}.
$$
最后一项按相遇权求和取均值给 $-3A$，因为其中同条的部分给 $-A$，异条的部分由 (1) 给 $-2A$。前面三项给 $E(SB)-A$。因此，除以变化后的配分时，二次系数等于 $\operatorname{Cov}(S,B)-4A$。另一方面该期望直接为
$\sum_x w_x U_x(1-t)U_x(1+t)$。比较即得 (3)。以上逐次操作可在固定图的绝对收敛指数列内进行。

## 齐次场的检验

取有限周期图，$h>0$ 常数，$w_x=1$，体积 $V$。记 $M=\langle X_0\rangle_h$，$U=U_0$，$a=h\partial_h\log M$。由[配对终点的前四式](../../lee/partner.md#两次独立配对)，$EN=VhM$，$EB=VhM a$。若 $U>0$，上式给
$$
  \boxed{\quad
   0\le \frac{\operatorname{Cov}(S,B)}{V U^2}
          -\left.\frac{d^2}{ds^2}\log U_0(s)\right|_{s=1}
     \le 4\sqrt{\frac{hM(1-a)}{U^2}\,
                          \frac{Q}{V U^2}}.
        \quad}                                                     \tag{4}
$$
其中 $Q/(V U^2)$ 有直接的取样意义。按 $I_{\gamma\eta}$ 选一对不同开迹后，再读同一对的总相遇权。$A/(V U^2)$ 则读这两条迹各自端点在另一独立配对中仍配在一起的概率之和。

例如若沿一列 $s_0\to\infty$ 的盒和场，有 $U\gtrsim b_{s_0}$ 与 $Q/(V U^2)\lesssim s_0^3 b_{s_0}^2$，其中 $b_j^2=\langle z_0^2\bar z_{j e_1}^2\rangle$ 用三维临界自由态，则 $s_0^3 hM\to0$ 迫使 (4) 中间的量趋零。这里需要实际配对的重复相遇上界，单条迹的长度矩尚不够。另须控制协方差项，不能据 (4) 直接推断纵向响应有界或[标准柱曲率](../../large-charge/frequency.md)有界。
