# 全步列的活动响应上界

**研究推导，待复核。** 三维零场最近邻单位球面，整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)同温度的周期热力学极限。取 $3/2<\rho<2$ 的[宽二荷纪录](../twoplane/regular.md#结论)，写 $g=g_R,\ b=b_R$。非负体窗 $w,f$ 支在固定倍数的 $R$ 盒内，各项至多 $CR^{-3}/\sqrt g$，$G(w,f)\gtrsim1$。读[普通桥](../traceaxis/active.md#普通链的绝对时间)概率 $\mathbb P_{w,f}$，$\mathcal A$ 为所有到达步的时刻，起点也计一次，重复访问分别计。$I_t$ 是真位置，$q_t$ 扣到时刻 $t$ 为止。固定大盒 $Q=Q_{CR}$。

## 真实到达及停留

任取固定二次幂 $m\ge2$，记
$$
        \Lambda_m=\left(R^3 b^m g^{(1-m)/2}\right)^{1/(m^2-1)},
                    \qquad L_t=\frac{G_{q_t}(I_t,f)}{q_t(I_t)} .
$$
对任给 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
    \mathbb E_{w,f}\sum_{t\in\mathcal A:\ I_t\in Q} L_t^{m^2-1}
                     &\lesssim_{\epsilon,m} R^\epsilon\Lambda_m^{m^2-1},\\
    \sup_{t:\ I_t\in Q} L_t&=O_{\Pr}(R^\epsilon \Lambda_m).
 \end{aligned}}                                                     \tag{1}
$$
第二行含所有停留内部。第一行允许另乘从该步起至下一步前的 $L_t$ 上确界与入步值之比的任意固定次幂。这里不用 W。

把所有在 $i$ 的入步对应的裸前缀写成 $\lambda_i$，在该次入步不读 $i$ 的停留，$p$ 为当前图，$\hat p$ 仅恢复 $p_i$ 为一。用[单点恢复](../overlap/interval.md#撤掉两根的平方半径)，
$$
       G_p(i,f)/p_i\asymp G_{\hat p}(i,f) .
$$
确实可逐终点使用该页的中段证明，只在 $i$ 补根桥，另一端不变。具体在 $\hat p$ 图上沿每条路取末次 $i$ 处的出发，剩余段不回 $i$。先读剩余段，其余 $i\to i$ 桥质量至多 $2/N$。在 $p$ 图上补一次零步 $i\to i$，时间限在 $[p_i/4,p_i/2]$，质量至少 $c p_i$。两种未读 $i$ 时的密度只差单星常数。逆向上界由未归一展开在根至少有一次接合得到。终点也是 $i$ 时直接用对角值。整个本次停留过程中 $\hat p$ 不变。

相对 $\lambda_i$，原桥的后段质量正是 $G_p(i,f)$。将入步改为本次就在 $i$ 终止，停留在上述区间，密度至少 $c p_i$，$\hat p$ 仍不变。放开限制后是 $\mu_{wi}$ 的一部分，给定以该步为末步的路径时并无多重选择。因此 (1) 第一行至多为
$$
                  C_m\sum_{i\in Q}\int G_{\hat p}(i,F)^{m^2}\,d\mu_{wi},
                                                                    \tag{2}
$$
此处 $p$ 改记完整 $w\to i$ 桥的末图，$F\ge w,f$ 是同单位固定大正窗，在 $Q$ 上 $G(i,F)\asymp\sqrt g$。

在 $\hat p$ 图给出前两轴平方振幅。按[同一张角表的迭代](../frame/ticket.md#用到达点计算旧桥初值)，
$$
  (\widehat{z_i\bar z_F})^{m^2}\le
               \widehat{z_i^m\bar z_F^m}\,Z
$$
其中 $Z$ 是若干固定次的 $\widehat{|z_i z_F|^{2k}}$ 的乘幂之积。由 Jensen，(2) 每项可用此式右端的平均上控。$Z$ 的任意固定高矩在振幅和 $\mu_{wi}$ 的联合积分上有多项式上界，且多项式的次数不随高矩次数增大。事实上先用条件 Jensen 及 $|z_i|\le1$ 换为 $\langle 1+|z_F|^{2l}\rangle_{\hat p}$，$l$ 依赖阶数。若恢复根时改变了 $F$ 的那一项，删去它只需加定数，再按单星密度比较换回 $p$。将额外平衡表接回初图，指定配对后放开，同一实轴的磁矩及 Cauchy 即给上界 $C_l\|w\|_1$。故可截断 $Z\le R^\epsilon$，被删部用 $\|F\|_1^m$ 及高矩付任意负幂。

最后
$$
       \int\langle z_i^m\bar z_F^m\rangle_{\hat p}\,d\mu_{wi}
             \lesssim_{\epsilon,m}
            R^\epsilon \left\langle z_i^{m+1}\bar z_F^{m+1}\right\rangle
                        +O(R^{-10m^2}).
$$
恢复根的费用同[一星逆幂](variation.md#三项分别接回)。具体在 $p$ 下的分子对 $\hat p$ 至少保住 $c_m p_i^{C_m}$ 倍。这对所有分量都可由[角边重数](../../switch/visit/mark.md#余荷固定时的边占用矩)说明。逐个固定 $m$ 枚窗腿，在 $\hat p$ 的平面角分子上将根处入射箭数限于固定上界，仍留至少一半。根上各箭及显式腿下调时每根只付 $p_i^{1/2}$，平面外作用和配分只改一星。给定前桥步列和其余时间，若在 $i$ 访问 $n$ 次，则 $p_i$ 的条件律与 $\mathrm{Beta}(N/2,n)$ 两侧可比，故 $n\lesssim_m\log R$ 时只损对数幂。对较大的 $n$ 用[固定点访问指数矩](infinite.md#非爆炸与局部访问)，乘 $\|F\|_1^m$ 后仍可取任意负幂。换回 $p$ 时将旧桥的 $i$ 标签给正号，$w$ 放大到 $F$，于是得到所写同号表。按[同根次数 (3)](../frame/ticket.md#用到达点计算旧桥初值)至多为 $C_m b^m g^{(1-m)/2}$，其证明中关于原图的次数比较用[钉点](gate.md#已经命中时的任意阶)，适用于全部所列分量。调整 $\epsilon$ 后得 (1)。

## 无限桥

再取 W 及[无死亡](outward.md#结论)的共同子列。对从零出发的无限桥，记 $\sigma$ 为首次到达高度 $\lfloor C_0R\rfloor$ 的入步，$C_0>0$ 固定。则
$$
       \boxed{\qquad
       \sup_{t\le\sigma}
           \frac{H_{I_t}(q_t)}{q_t(I_t)}
                     = O_{\Pr}\left(R^\epsilon \Lambda_m/\sqrt g\right).
             \qquad}                                               \tag{3}
$$
用总权一的光滑体窗 $u$ 混合起点，取略高于所需高度的共同固定面。按[远壳换端](outward.md#结论)可取一枚固定正侧终窗 $f$，使普通桥未归一前缀相对无限桥的密度
$$
                  G_{q_t}(I_t,f)/(\sqrt g H_{I_t}(q_t))
$$
在到达共同固定面时离一的一次平均任意小。此处普通起窗是 $w=u/\sqrt g$，$u$ 用格点体概率权。按[整段密度鞅](drift.md#直接读到任一固定比例面)，除概率可任意小的部分，所有时刻的比值都至少 $1/2$。又普通桥以任意大概率留在某座固定倍数的盒内，用[六面界](../twoplane/cut.md#跨盒桥)。在所留事件上使用 (1)，可将其概率界乘二传给无限桥。缩至相对起点的所需面后用平移不变性撤去起点混合，得 (3)。

例如 $R^3 b,R^3g$ 的幂次均为 $9/8$ 时，$\Lambda_4=R^{-9/80+o(1)}$。这是扫遍**全程活动位置**的上界。若只在一枚真首入点测量，[三次矩](frontmoment.md#在无限桥本身上)可用 $R^2$ 替代 $\Lambda_2$ 中的 $R^3$。
