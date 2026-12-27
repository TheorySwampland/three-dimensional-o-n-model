# 增长钉集的边界平均及参与变差的位置数

**研究推导，待复核。** 取[增长的钉集](../rise/wall.md#结论)的三维最近邻零场 $N=3,4$，偶周期磁化率端点原温度周期热力学极限，$p=9/8$。$w,f$ 为该页两枚非负体窗，按普通桥自身质量归一。沿用实际位置 $I_s$、余表 $q_s$、终时 $T$、$h_s=G_{q_s}(I_s,f)/q_s(I_s)$、$d\ell_s=ds/q_s(I_s)$。设某列上
$$
             A=\mathbb E\int h_t^2\,d\ell_t\ge R^{-1/8+\alpha},
                  \qquad \alpha>0,\qquad
             d\nu=A^{-1}h_t^2\,d\ell_t\,d\mathbb P_{wf}.
$$
不要求 W。以下处理同一时刻 $t$、同一条路，既保留多个可能钉半径，又看清钉集和**新到位置之间**的距离。

## 两种必要条件

令 $x=I_t$。固定 $0<\eta<1$，取充分小的 $\delta>0$，$d=\lfloor R^\delta\rfloor$，$r=\lfloor R^\eta\rfloor$，取 $2\delta<\eta$。记
$$
                 E_x=\int_{|I_s-x|_\infty\le 10d}h_s^2\,d\ell_s
$$
为整条路在此盒的平方权。以下距离为最大模。对 $a\in[d,2d]$，从 $t$ 起照所引页增长钉集
$$
        D_s(a)=\bigcup_{t\le u\le s,\ |I_u-x|\le a}
                              \{I_u\text{ 及其一步邻点}\},
                  \qquad M_s(a)= M_{D_s(a)}^{q_s}(f) .
$$
$M$ 是把这些点钉成同向单位向量后的磁化。$\operatorname{av}_a$ 用实半径上的均匀概率。对 $s>t$ 写 $j=I_s$，定义
$$
       P_v(s)=\frac{U_j^0(f,v)}{q_s(j)} ,
       \qquad U_j^0(f,v)=
                 \langle z_j^2\bar z_f\bar z_v\rangle_{q_s}.
$$
若 $j\notin D_s(a)$，用[无截断的导数](../../../../phase-diagram/work/turn/pin.md#钉住一批点)有
$$
        |d_s M_s(a)|\le C \sum_{u\in D_s(a),\ v\sim u} P_v(s)\,d\ell_s .
                                                                  \tag{1}
$$
只读开停留内的连续变差，$j\in D_s(a)$ 时连续变化为零。

取 $0<\zeta<7/16$，写 $l=\lfloor d^\zeta\rfloor$。对于任一点集 $B_0$，定义
$$
     J_t(B_0)=\operatorname{av}_a
           \int_{\substack{t<s<T,\ j\notin D_s(a)\\ |j-x|<r}}
              \sum_{\substack{u\in D_s(a),\ v\sim u,\ v\notin B_0\\
                                  |j-v|\ge l}}
                                P_v(s)\,d\ell_s .
$$
$(u,v)$ 作为有向邻点对逐对计。在积分中 $v$ 距离某个自 $t$ 起已访的点至多两步，$j$ 已越过球 $Q_a(x)$。有如下结论。

1. 任取 $0<\gamma<7/8-2\zeta$。有 $c>0$，以 $1-O(R^{-c})$ 的 $\nu$ 概率，
   $$
       \boxed{\qquad E_x>d^\gamma h_t^2
               \quad\text{或}\quad J_t(\varnothing)\ge c h_t .\qquad}   \tag{2}
   $$
   例如可取 $\gamma=3/4,\ \zeta=1/32$。所以平方权没有在中心小盒中放大时，边界外的新点不能只靠极近的旧钉点支付变差。
2. 另有充分小的 $\gamma_0,\theta,c>0$，以 $1-O(R^{-c})$ 的 $\nu$ 概率，
   $$
       \boxed{\quad E_x>d^{\gamma_0}h_t^2
          \quad\text{或}\quad
       \inf_{\#B_0\le R^\theta} J_t(B_0)\ge c h_t .
              \quad}                                               \tag{3}
   $$
   $B_0$ 可以看完全部路径再选。在第二种情形，长距离项中有至少 $R^\theta$ 处可能的 $v$；特别能在它们中取 $R^{\theta/2}$ 处，两两距离至少 $R^{\theta/7}$，直接按格点球体积贪心即可。

(2)、(3) 都在衡量上界 (1) 中必须剩下的费用，没有给其各项反向导数下界。第二式中 $\gamma_0$ 可比第一式的 $\gamma$ 小很多。

## 最短的一段

将路径限于一个充分大的多项式盒，去掉余量过小、局部迹过密及[逐项最大导数核](../flux/maximal.md#一个活动区间)的例外。各步只要求固定多个幂次参数。在任一这样的大盒内可以支付任给负幂的例外；在选择 $t$ 后的 $\nu$ 律仍然如此。确实 $h_s\le C\|f\|_1$，每点总对数时间的各固定阶矩受访问概率乘常数控制。留盒时先限制 $t$ 在一个较小的多项式盒内，再把整桥留在充分大的盒，按[起端和末端的二次可积性](../rise/reverse.md#起端和末端的二次可积性)的外档和[留盒](../rise/wall.md#初值与末值)即可。特别可要求 $h_t\ge R^{-11/16}$，见[选中的时刻](../flux/dry.md#选中的时刻)。

在这条完整活动段上写
$$
        b_y=\left(\int_{I_s=y} h_s^2\,d\ell_s\right)^{1/2}.
$$
用 $D_{q_s}(v,y)=U_y^0(v,f)/(2q_s(v)G_{q_s}(y,f))$。于是
$$
                 P_v(s) = 2q_s(v) h_s D_{q_s}(v,y),
                         \qquad y=I_s .
$$
若 $v=y$ 可按 $P_v(s)\le C h_s$，由同号矩或单点旋转即得。单点对数时间至多 $C'\log R$，所以在 $y$ 处的 $h_s\,d\ell_s$ 总量至多 $C\sqrt{\log R}\, b_y$。对门槛 $h_s<R^{-C_0}$ 先单列，因 $D$ 由两次首步比较一致有界，$C_0$ 可取充分大，合计只损任给路径上的负幂。

取计数测度上的矩阵 $D^*(v,y)$，用上述导数核在 $y$ 为活动点、$v$ 距已读位置至多两步时的逐项上确界，门槛为 $R^{-C_0}$；对角用固定常数。则
$$
               \|D^*\|_{\rm op}\lesssim_*1,\qquad
               \|\mathbf1_{\{|v-y|\ge l\}}D^*\|_{\rm op}
                                           \le R^{-\xi_0}            \tag{4}
$$
对某个 $\xi_0>0$。后式直接用[同段选时](../flux/maximal.md#一个活动区间)。首式在任意小幂处截断，近端按行列和，其余按同段选时。固定错位只用到两步，允许矫正极小门槛的常数。

把 $J_t(\varnothing)$ 中的 $|j-v|\ge l$ 换成 $|j-v|<l$，记为 $J_t^{\rm near}$。固定 $t,s,u,v$，若一份半径允许该项，则
$$
                 |v-x|-2\le a < |j-x|.
$$
故半径平均的贡献至多 $(l+2)/d$。可以先去掉依赖半径的其它限制，只留 $v$ 距已读迹至多两步且 $|v-x|\le 2d+2$，$j\in Q_{4d}(x)$。$u$ 至多六种。对 (4) 用 Cauchy，[真实迹的局部计数](../rise/vector.md#三维临界的两种列界)给第一端二范数至多 $C_* d^{9/16}$，第二端为 $b$ 限制在 $Q_{4d}(x)$。从而
$$
          \boxed{\qquad
              J_t^{\rm near}
                     \lesssim_* d^{-7/16+\zeta} E_x^{1/2}+R^{-10}.
                       \qquad}                                     \tag{5}
$$
若 $E_x\le d^\gamma h_t^2$，右侧为 $o(h_t)$，严格有幂次余量。这一步用一次半径平均，$t$ 本身没有被移到附近，也不用在 $Q_{4d}$ 的点上作均匀分布假设。

## 两份端项

在从 $t$ 开始的每份钉集中，$M_t(a)\ge c_0 h_t$，此后加点只向上跳。末值至多用 $Q_{2d+2}(x)$ 的末表邻腿求和。按[增长钉集的末值 (4)](../rise/wall.md#初值与末值)，$\delta$ 足够小后，以 $\nu$ 概率 $1-O(R^{-c})$ 对全部 $a$ 同时有 $M_T(a)=o(h_t)$，其中只需用最大半径。对 $|j-x|\ge r$ 的全部右侧 (1) 更可放开钉集的选择，只按第一端 $|v-x|\le 2d+2$ 与已读迹两步邻域。用 (4) 的后式改取距离 $r/2$，得到未对 $x$ 求和以前的上界
$$
         C\sqrt{\log R}\sum_{|v-x|\le2d+2}
                              (\mathbf1_{\{|v-y|\ge r/2\}}D^*\,b)_v
                                      +R^{-10}.
$$
这里矩阵截断在乘 $b$ 之前。前一项关于 $x$ 的平方和至多 $C(\log R)d^6 R^{-2\xi_1}\sum b_y^2$，$\xi_1>0$ 先按 $\eta$ 选定。用单点总对数时间的上界和 $\mathbb E\sum b_y^2=A$，取 $\delta\ll\xi_1$，故以 $1-O(R^{-c})$ 的 $\nu$ 概率此项也是 $o(h_t)$。由此把 (1) 从 $t$ 积到终点并平均，再用 (5)，即证 (2)。

## 可以事后除掉一批位置

置 $Z_v=(\mathbf1_{\{|v-y|\ge l\}}D^*\, b)_v$，仍是先截矩阵再乘向量。按 (4)，$\sum_v Z_v^2\le R^{-2\xi_0}\sum_y b_y^2$。对任意时刻 $t$，从 $J_t(\varnothing)$ 除去至多 $R^\theta$ 处 $v$ 时，损失同时至多为
$$
                  W_t=C \sqrt{\log R}\, R^{\theta/2}
                    \Big(\sum_{|v-x|\le 2d+2} Z_v^2\Big)^{1/2}
                           + R^{-10}.
$$
以下只记右端首项为 $W_t^\circ$。设 $E_x\le d^{\gamma_0} h_t^2$。固定 $v$，把所有满足此条件且 $|I_t-v|\le2d+2$ 的时刻合计，则
$$
         \int \mathbf1_{\{|I_t-v|\le 2d+2,\ E_{I_t}\le d^{\gamma_0}h_t^2\}}
                   \,d\ell_t\le d^{\gamma_0}.
$$
事实上 $E_{I_t}$ 覆盖所有这些时刻的平方权，故每个入选的 $h_t^2$ 至少是这个总量的 $d^{-\gamma_0}$ 倍。这里 $h_t>0$ 在实际桥上成立。由此
$$
      \int\mathbf1_{\{E_{I_t}\le d^{\gamma_0}h_t^2\}}
                            (W_t^\circ)^2\,d\ell_t
               \le C\log R\, R^{\theta-2\xi_0}
                              d^{\gamma_0}\sum_y b_y^2.
$$
先固定 $\delta,\zeta$ 后选 $\gamma_0,\theta$，使
$\gamma_0<7/8-2\zeta$ 且 $\theta+\delta\gamma_0<2\xi_0$。取期望并除以 $A$，便能在 (2) 中去掉这些位置，得到 (3)。

这里 (5) 只用到了邻盒内的全部平方权，而非某个预知的相对占时下界。若用[同根体窗与未来平方权](../flux/exitmass.md#用倒数把高点搬到续路)，未来已有相应放大时本页第一种情形自然成立。要从 (3) 再推矛盾，仍须处理局部平方权确实放大的情形，或利用许多互离的旧钉点都参与长距离项这一条件。
