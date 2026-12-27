# 无限桥的反向命中与旧起点的响应

**研究推导，待复核。** 取[无穷远转移](infinite.md#逐个真实步的极限)的三维零场最近邻球面，固定有限 $N\ge3$，先在偶周期磁化率端点取同温度周期热力学极限，假设 W。用[钉点首达](gate.md#一个点处的第一刀)的实际腿、$G_q,B_i^q,P_q,\kappa=N/2$。$q$ 是有限个位置被改成正平方半径、其余为一的表，$0<q\le1$。先固定起点 $a$，允许随后重取一份实际前缀的活动点及余图作 $a,q$。

## 从一根无穷远腿看第二根

一枚标签 $\infty$ 是在有限图公式先送热力学极限、再把 $\delta_x/G(0,x)$ 送到 $|x|\to\infty$ 的极限。同一矩中只放一枚。于是
$$
 \begin{aligned}
   H_i(q)&=G_q(i,\infty)=h_i(q),\\
   D_i^q(l)&=\frac{B_i^q(l,\infty)}{H_i(q)}
       =\frac{r_i}{\kappa+1}
                       \frac{P_q(l,\infty)}{P_q(\infty)},\\
   K_q(i,a)&=\langle\bar z_i^2 z_a^2\rangle_q,\qquad r_i=\sqrt{q_i}.
 \end{aligned}
$$
这里 $P_q$ 的钉点是 $i$。由[局部有号测度](infinity.md#结论)和[钉点换算 (1)](gate.md#一个点处的第一刀)，任意固定有限表 $A$ 的 $P_q(\infty,A)$ 有极限，不要求二荷纪录。$H_i(q)>0$。以 $\tau_i$ 记 $a\to\infty$ 桥对 $i$ 的首次入步。令 $p=q_{\tau_i}$，只在成功时读数，$p_i=q_i$。对任意非负有限窗 $l$ 有
$$
 \boxed{\begin{aligned}
   \Pr_{a,\infty}^q(\tau_i<\infty)
       &=\frac{\kappa+1}{q_i}
                         \frac{H_i(q)}{H_a(q)}D_i^q(a),\\
   \mathbb E_{a,\infty}^q
        \left[\mathbf1_{\{\tau_i<\infty\}}\frac1{H_i(p)}\right]
       &=\frac{\kappa G_q(a,i)}{q_i H_a(q)},\\
   \mathbb E_{a,\infty}^q[D_i^p(l)\mid\tau_i<\infty]
       &=\frac{r_i}{\kappa+1}
          \frac{P_q(a,\infty,l)}{P_q(a,\infty)}
           \le D_i^q(l).
 \end{aligned}}                                                      \tag{1}
$$
首式在 $a=i$ 时右端是一。特别在原图从零出发，$D_i^{\mathbf1}(0)$ 正好是无限桥命中 $i$ 的概率除以 $\kappa+1$。

说明取限。固定有限表的修改时，无论是有限点端桥或其无穷远极限，任一步列及时间的前缀密度均可用原图同样前缀的常数倍上控。事实上分子里的径向幂和未归一末图点端分子在改小半径时都不增加，初始分母按[逐边比较 (1)](infinite.md#有限改动后的换端)支付固定常数。故[全部局部访问](late.md#无穷远桥的全部局部访问)关于迟返的截断同样适用，固定 $i$ 的命中及命中前全报告按全变差取限。为见全报告可先只读出一个大盒以前的前缀，盒内步数用同文所引的访问指数矩截断。$D_i^p(l)$ 不超过 $G_p(i,l)$，由[钉点同号比较](gate.md#已经命中时的任意阶)可知，故有固定上界。固定有限报告时可逐点换端。将[命中公式 (3)](gate.md#已经命中时的任意阶)传到极限即得首末两式，末式也允许将 $l$ 换成固定多枚同号腿，用对应的 $P$ 比。第二式直接在命中前缀中约去 $H_i(p)$。剩下的裸测度总量是 $\kappa G_q(a,i)/q_i$，因为以 $i$ 为真终点时首达后的质量是 $q_i/\kappa$，且必命中。此步无须交换无界逆矩的极限。

## 反向再试一次

在读到 $i$ 时，从**原起点** $a$ 在其余图 $p$ 上独立再开一条到无穷远的真桥，记在该图命中 $i$ 的概率为 $U(p)$。此时原起点处允许已经扣量。则
$$
 \boxed{\qquad
    \mathbb E_{a,\infty}^q
      \left[\mathbf1_{\{\tau_i<\infty\}}\,
              \frac{H_a(p)}{H_i(p)}\,U(p)\right]
         \le \frac{\kappa(\kappa+1)}{2q_i^2}
                      K_q(i,a)\frac{H_i(q)}{H_a(q)} .
     \qquad}                                                       \tag{2}
$$
确实被积式在命中时等于 $(\kappa+1)D_i^p(a)/q_i$。将 (1) 首末两式相乘，用
$$
       P_q(a,\infty,a)\le P_q(a,a)P_q(\infty)
$$
及 (1) 所用的球面积分常数即得 (2)。这不要求 $P_q(a,\infty)$ 有独立正底。若 $a=i$，两边都是一。在 (2) 将首达事件缩小为获胜于任意候选集的事件仍成立。

## 连续时间的同一费用

沿 $a\to\infty$ 真桥，以 $I_t$ 为当前位置，$q_t$ 为截至实际时刻 $t$ 的余表，含此次停留中已过的部分。则
$$
 \boxed{\begin{aligned}
    \mathbb E_{a,\infty}^q\int_{I_t=i} D_i^{q_t}(l)\,dt
       &=\frac{\langle\bar z_i^3 z_a z_l z_\infty\rangle_q}
                                                {6H_a(q)},\\
    \mathbb E_{a,\infty}^q\int_{I_t=i}
                   \frac{D_i^{q_t}(a)}{q_{t,i}}\,dt
       &\le \frac{\kappa}{\kappa-1}\,
               \frac{\kappa}{2(\kappa+2)}
                   \frac{K_q(i,a)}{q_i}\frac{H_i(q)}{H_a(q)} .
 \end{aligned}}                                                     \tag{3}
$$
第一行的 $\langle\cdot\rangle_q$ 仍指只取一枚无穷远腿。特别它对 $l=a$ 也可由 (1) 精确算出，
$$
 \mathbb E_{a,\infty}^q\int_{I_t=i}D_i^{q_t}(l)\,dt
        =\frac{q_i}{\kappa+2}
               \mathbb E_{a,\infty}^q
                   [\mathbf1_{\{\tau_i<\infty\}}D_i^p(l)] .
                                                                    \tag{4}
$$

先把 $\infty$ 换成普通正终窗 $f$。在 $t$ 切开，前面是 $a\to i$ 的完整桥，后面质量为 $G_{q_t}(i,f)$，约去 $D$ 的分母。余下 $B_i^{q_t}(l,f)$ 是两条从 $i$ 出发的有编号桥的联合质量。三桥在 $i$ 的三枚同号腿可任意排列，故总质量为三荷除以 $6$，证明第一行。与 (1) 的有限端版本比较，按[球面系数 (1)](gate.md#一个点处的第一刀)即得 (4)。传到无限桥时，$D$ 有界且原起图在 $i$ 的累计时间至多 $q_i$，用 (1) 所述截断方法即可。

若另除以 $q_{t,i}$，保留三桥时它等于第一条桥读完后的 $i$ 处剩余预算。给定后两条桥的步列及实际时间，将它们先读，则第一条原始预算 $u$ 不超过 $q_i$。由[命中比例](../traceaxis/slope.md#同一点的时间分布)，它在 $i$ 的时间为 $uV$，$V$ 服从 $\mathrm{Beta}(1,\kappa)$，因为此桥以 $i$ 为一端。因此
$$
      \mathbb E[(q_i-uV)^{-1}]\le
                       \frac{\kappa}{(\kappa-1)q_i}.
$$
这是在**未加筛选**的三桥测度上，使用的换序与[去掉其它桥的预算](../overlap/vacant.md#有其它桥时将命中换成时间)相同。再用 (4)、(2)，得第二行。对带逆幂的左边只须用非负截断取下极限。

## 原图上的可和性

取 $q=\mathbf1$、$a=0$，$H_i(\mathbf1)=1$。若
$p_*=\limsup_{R\to\infty}\log_R(R^3b_R)<3/2$，则对任给
$0<\gamma<3-2p_*$，
$$
 \begin{aligned}
     \mathbb E_{0,\infty}\sum_{\tau_i<\infty}
       (1+|i|)^\gamma\,
           \frac{H_0(q_{\tau_i})}{H_i(q_{\tau_i})}U(q_{\tau_i})
             &<\infty,\\
     \mathbb E_{0,\infty}\int_0^\infty
           (1+|I_t|)^\gamma\,\frac{D_{I_t}^{q_t}(0)}{q_{t,I_t}}\,dt
             &<\infty .
 \end{aligned}                                                       \tag{5}
$$
确实 $K(i,0)\le C_\epsilon(1+|i|)^{2p_*-6+\epsilon}$，用[轴值上界](../../large-charge/tensorhardy.md#轴值和盒内和)于同一球谐，再按壳计数。这两式适用于所有固定 $N\ge3$。

在 $N=3,4$ 还有
$$
   \boxed{\qquad
      \mathbb E_{0,\infty}\int_0^\infty (1+|I_t|)^\gamma
            \frac{q_{t,I_t}}{H_{I_t}(q_t)}
                \left|\frac d{dt}H_0(q_t)\right|\,dt <\infty .
       \qquad}                                                       \tag{6}
$$
在一次停留内部用[半径导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)于 $G_{q_t}(0,x)/G(0,x)$。给定有限前缀，导数换端也由[局部有号测度](infinity.md#结论)得到，因为只在有限集改边。故 (6) 中除权重外的被积量至多为常数乘 (5) 次行的 $D_{I_t}^{q_t}(0)/q_{t,I_t}$。这说明若途经远处时活动点响应除以自身预算增长至多为某个小于 $3-2p_*$ 的幂，则旧起点的无穷远响应沿无限桥有有限总变差。此处未把这个增长条件用于真首达点，也没有直接删掉 (6) 中的活动点分母。
