# 活动响应的整数荷估计

**研究推导，待复核。** 用[全步列](../harmonic/ceiling.md#真实到达及停留)的三维最近邻零场单位球面、任意固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 的周期热力学极限、$3/2<\rho<2$ 的宽二荷纪录 $R$。仍记 $g=g_R,\ b=b_R$，并用该文的体窗 $w,f$ 及大盒 $Q$。这里不用 W。沿普通桥写 $i=I_t$ 为活动位置，$\tau$ 为寿命，$q_t$ 为当前平方半径，
$$
             L_t=\frac{G_{q_t}(i,f)}{q_t(i)},\qquad
                  d\ell_t=\frac{dt}{q_t(i)} .
$$

## 实际对数时间

任意固定整数 $m\ge2$，置 $h=m^2-1$。给定 $\epsilon>0$，
$$
 \boxed{\quad
  \mathbb E_{w,f}
        \left[\sum_{\text{在 }Q\text{ 的各次停留}}\sup_{\text{本次}} L_t^h
               +\int_0^\tau \mathbf1_{\{I_t\in Q\}} L_t^h\,d\ell_t\right]
            \lesssim_{\epsilon,m} R^{3+\epsilon}b^m g^{(1-m)/2}.
            \quad}                                                 \tag{1}
$$
特别可取 $h=8$。下面从一枚共同附加点取得整数荷，不要求 $m$ 是二次幂。

### 给定平面振幅

在任一有限图给定平面半径 $r_j\in[0,1]$，$z_j=r_j e^{\mathrm i\theta_j}$，帽表示零场条件圆周均值。取任意非负窗 $F$、真点 $i$，对 $u>0$ 记
$$
     A_d(u)=\widehat{z_i^d\exp(u(z_F+\bar z_F))},
            \qquad U_d=\widehat{z_i^d\bar z_F^d}.
$$
对整数 $k,m\ge1$，
$$
 \boxed{\qquad
     \left(\frac{u^k}{k!}U_k\right)^{m^2}
                  \le A_k(u)^{m^2}
                  \le A_{km}(m^2u).
                \qquad}                                           \tag{2}
$$
首步只取展开中的一项。加一枚单位角点 $o$，对 $j$ 的耦合为 $2u F_j r_j$。再把它转到角度零，得到 $A_k/A_0=r_i^k c(E)$，这里 $c$ 为加点图的单位角矩，$E=k(i-o)$。按[双角和差](../slow/angle.md#有限图)或[整数凸性](../../../../phase-diagram/work/fieldpower/ribbon.md#二荷偶极的三次合并)，
$$
            \log c(jE)-j^2\log c(E)
$$
在整数上凸，在 $0,1$ 处都为零。故 $c(E)^{m^2}\le c(mE)$，允许先加小正耦合再取极限。用 $r_i^{km^2}\le r_i^{km}$，得
$A_k(u)^{m^2}\le A_{km}(u) A_0(u)^{m^2-1}$。在加点图中，$\cos(km(\theta_i-\theta_o))$ 与余下指数的协方差非负，因为后者有非负的余弦展开。一次 Ginibre 比较即得 (2)。

### 从附加点退回零场

每一次在 $i$ 的停留用[全步列 (2)](../harmonic/ceiling.md#真实到达及停留)的入步分解。该步中只动 $i$，故整次上确界也受同一个数控制。
只须对每个 $i\in Q$ 估计
$$
           \int G_{\hat p}(i,F)^{m^2}\,d\mu_{wi},
$$
$\mu_{wi}$ 为未归一桥，$p$ 为其末图，$\hat p$ 只恢复 $p_i$ 为一，$F\ge w,f$ 如所引文。条件于 $\hat p$ 图上的平面振幅，取 $k=1$，用 Jensen 和 (2)，得到上界
$$
    u^{-m^2}\int\left\langle z_i^m e^{m^2u(z_F+\bar z_F)}
                       \right\rangle_{\hat p}\,d\mu_{wi}.
$$
取 $u=R^{-\epsilon/(4m^2)}$。只需在指数中保留足够大的固定次数。事实上对任意固定 $C>0$，
$$
       \int\langle e^{C|z_F+\bar z_F|}\rangle_{\hat p}\,d\mu_{wi}
                                    \lesssim_C \|w\|_1 .
$$
恢复一星只改变常数，因 $F_i$ 有界且方向密度两侧可比。在 $p$ 上将绝对值指数用两份有号指数之和支配。把旧桥放在第三轴，在[实际时间展开](../traceaxis/active.md#普通链的绝对时间)接回初图，得两枚 $\sqrt2 s^3$ 腿与初图同实窗指数的均值。两轴正交，且第三轴恰有两腿。用真点有界性和初图 $G(F,F)\lesssim1$ 的磁指数矩即得。故 Taylor 余项连同负幂前因子可取 $O(R^{-M})$，$M$ 任给。

余下的固定次零场表是
$$
              \langle z_i^m z_F^j\bar z_F^{m+j}\rangle_{\hat p}.
$$
按[全步列的恢复](../harmonic/ceiling.md#真实到达及停留)可在积分中改用 $p$，只付任意小幂及任意负幂加性误差。明确地，固定所有标签后在平面角分子只留根周围至多常数条箭，仍留至少一半；显式根腿虽可再有 $2j+m$ 个，付 $p_i$ 的固定幂仍足够。给定根的访问数和其余点时间，$p_i$ 与 $\mathrm{Beta}(N/2,n_i)$ 可比，其中 $n_i$ 是访问数。故在 $n_i\lesssim\log R$ 只付对数幂，在其余部分用访问数指数尾。

将旧桥的 $i$ 端给正号，$w$ 端放大到 $F$，放开指定配对。每个 $z_F$ 与真空作[标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，伙伴都只能是 $\bar z_F$，各付 $O_{m,j}(G(F,F))$。于是只须估计
$$
        \langle z_i^{m+1}\bar z_F^{m+1}\rangle
                           \lesssim_m b^m g^{(1-m)/2}
$$
如[同根次数 (3)](../frame/ticket.md#用到达点计算旧桥初值)。这就证明了 (1) 的第一项。

在第二项，每处所有停留的对数时间和为 $-\log q_{\tau}(i)$。由[真命中时的分布](../traceaxis/slope.md#同一点的时间分布)，给定命中时 $q_\tau(i)$ 的律为 $\mathrm{Beta}(N/2,1)$，故此和超过 $C\log R$ 的部分乘任意固定多项式都有任意小的负幂界，只须预取 $C$ 足够大。$L_t\lesssim\|F\|_1$ 由同一星恢复得到。对其余部分付 $C\log R$ 并缩小前面的 $\epsilon$ 即得。

## 到达点的失效费用

在[整盒失效的真终点估计 (1)](../frame/ticket.md#未归一的比较)的 $N=3,4$ 和原假设下，也可把二次幂 $m$ 换成任意固定整数 $m\ge2$。确实对原图条件振幅用 (2)，取 $u$ 为 $R$ 的任意小负幂。撤去振幅后对 $A_{km}(m^2u)$ 直接用上述 Taylor 展开，此时不需要恢复根或接回任何旧路。得到对任给 $\xi>0$
$$
        \pi[U_k^{m^2}]
              \lesssim_\xi R^\xi g^{1-km/2} b^{km-1}.
$$
Hölder 后沿用该页对失效组的结算即可。
