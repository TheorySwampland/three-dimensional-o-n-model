# 跨越对数多个自然尺度时表律的密度

研究推导，待复核。采用[真实环带及定标](../passage/scale.md)的三、四分量假设 (A)。在零场真实律中抽半径平方表 $a$，记表律为 $\lambda_q$。给定表后活动角图取全格自由极限。$R$ 跑二进值，$V_R\subset Q_{C R}$ 为预定的区域，$C$ 固定。取
$$
        w=h\mathbf1_{V_R},\qquad
          h\ \text{二进},\qquad
          h_R\le h\le (\log R)^B h_R,\qquad
                   h_R=1/(R^3a_R),\quad a_R=\sqrt{g_R}.
$$
$B$ 任意固定正整数。记
$$
       L(a)=\log E_a\exp\Big(\sum_i w_i X_i\Big),\qquad
       \lambda^{w}(da)=e^{L(a)}\lambda_q(da)/\lambda_q(e^L).
$$
按[活动律识别](../enhancement/interior.md#结论)，这正是加真实局部场后的表律。区别于[整格齐次场的表序](../passage/field.md)，本页可传递非单调的好表事件。

## 结论

对几乎每个好 $q$、每个固定 $D$、所有充分大 $R$，任意可测 $0\le f\le1$，
$$
          \boxed{\quad \lambda^w(f)
                       \le e^2 \lambda_q(f)+O_D(R^{-D}).\quad}       \tag{1}
$$
可以先给定可数种区域序列。证明先控制上倾斜的对数，不对 $e^L$ 用固定次数 Taylor 逼近。

## 局部化

令 $M=R^8$，$L_0$ 为 $Q_{4M}$ 内自由角图的对数增权。由责任场的单调性，
$$
              0\le L-L_0\le \sum_i w_i B_M(i),                      \tag{2}
$$
其中 $B_M(i)$ 为以 $i$ 为心、半径 $M$ 的外界全正角、外端半径取一时的零场磁化。确实在 $Q_{4M}$ 外加硬端只增大沿 $tw$ 的单点磁化。若对应的角图边界场为 $u$，则由 Ward 及横向核递减
$$
      m_i(tw+u)-m_i(tw)\le (K^\perp_{tw+u}u)_i\le m_i(u).
$$
后者以上述 $B_M$ 为上界，再积分即可。

取足够小的 $\alpha>0$，在 $I_R=[q,q+R^{-\alpha}]$ 上使用如下两项估计，记 $S_z$ 为全格零场条件角图中的
$$
       S_z=R^{-3}\sum_{i\in Q_{C R}}
                             \langle\cos(\theta_z-\theta_i)\rangle_a .
$$
对任意固定 $D'>0$，除去 $O_{D'}(R^{-D'})$ 的表概率，
$$
     \max_{z\in Q_{4M}} S_z\le R^{1/20}g_R,\qquad
     \max_{i\in Q_{C R}} B_M(i)\le R^{-2}.                           \tag{3}
$$
这里可用 $I_R$ 内所有有零场表极限的好参数，右侧 $g_R$ 一律取中心 $q$。先在中心参数看。第一项用[磁行的正矩](../enhancement/tail.md)或[普通二点正矩](../enhancement/unit.md)及 $X_R\asymp R^3g_R$ 求和。如需除去半径，给定其它点时两枚端点取半径至少一半的概率有正底，角二点只增，故各阶范数仍可用。$z$ 远离窗口时用二点的位置比较及递减的轴值。第二项用[硬端小盒 (1)](../enhancement/dock.md#结论)及 $V_M\lesssim a_M\lesssim M^{-1/2}$，$V_M$ 在此指所引文的磁化包络。三分量见[相对幂及移用](../loading/ratio.md)。合起来用每个固定阶的范数及多项式个点的并界。

说明如何一致到 $I_R$。对任意预给定的非降表函数 $0\le H\le R^{C'}$ 考虑 $z\mapsto \lambda_z H+R^{-C''}$，它非降，取对数后在内闭参数段上的全变差为 $O(\log R)$。故其在 $I_R$ 两端的对数增量对 $q$ 积分至多 $O(R^{-\alpha}\log R)$。二进 Markov 给几乎处处该增量至多 $R^{-\alpha/2}$。应用于 (3) 中两份最大值的每个整数次幂，$C''$ 可预先取任意大即得。可数个 $\alpha$ 及阶数一同选。端点若需用非降延拓，取右端稍外一个好点即可。

## 对数增权的上偏差

同一变差估计用于 $L_0$ 时，预给定所有 $R^{-4}\le h\le R^{-1}$ 的二进值，每个 $R$ 只有 $O(\log R)$ 个。由给定表的横向核单调及 Ward 有
$$
        0\le\lambda_q L_0\le C h^2 R^6g_R\lesssim(\log R)^{2B}.
$$
故在 $I_R$ 上 $\lambda_z L_0-\lambda_q L_0=o(1)$ 一致。取
$$
      F=\mathbf1_{\{L_0>\lambda_q L_0+1\}},\qquad p(z)=\lambda_z F .
$$
这是一个固定的非降柱测试，阈值在沿 $z$ 变化时不动。于 (3) 首项的好表，
$$
   \mu_i=\langle\cos\theta_i\rangle_{a,w,Q_{4M}}
                   \le C h R^3\max_z S_z
                   \lesssim (\log R)^B R^{1/20} a_R \le R^{-2/5}
$$
由同一响应界。故在此表及所有较低表，各坐标有 $0\le\partial_{a_i}L_0\lesssim R^{-4/5}$，按[小场配分导数 (3)](../passage/field.md#有限周期上的截断)。对几乎处处 $z\in I_R$，按[上偏差概率的微分](../enhancement/tail.md#从偏差概率求导)，
$$
      \tfrac12 p(z)\le\operatorname{Cov}_{\lambda_z}(F,L_0)
                   \le C R^{-4/5}p'(z)+O_{D'}(R^{-D'}).             \tag{4}
$$
具体在 $\lambda_z(\cdot\mid F=1)$ 与 $\lambda_z$ 的有序耦合中，若高表为好表，均值差至多上述坐标导数界乘各坐标差之和。乘回 $p(z)$ 得各 $\operatorname{Cov}(F,a_i)$ 之和，由[被动键的支付](../passage/price.md#只改变待用位置上的被动键)控制。高表坏时乘回概率只付 (3) 和 $L_0$ 的确定多项式上界。对 $F$ 的导数不等式可先在周期上对连续递增权积分再逼近严格阈值，如所引上偏差证明。

取 $\alpha<1/2$。单调函数的奇异增量非负，(4) 由右端往回积分，得到对 $z\in[q,q+R^{-\alpha}/2]$ 的
$$
             p(z)\lesssim_{D'}R^{-D'}+
                          \exp(-c R^{4/5-\alpha}).                 \tag{5}
$$

## 带真实场取表

[真实小场的表序 (1)](../passage/field.md#结论)用于 $Q_{4M}$，多项式指数及例外幂取充分大。因 $h\le R^{-1}$，可先得某个 $\sigma>0$，再选有理数 $0<\alpha<\min(\sigma,1/2)$。真实局部场至多为整格场 $h$。故 (3) 的第二项及 (5) 的上偏差事件均可在 $\lambda^w$ 下使用，后者只读 $L_0$，前者只读 $B_M$。除去 $O_D(R^{-D})$，有
$$
     L\le L_0+C h R^3 R^{-2}
       \le\lambda_q L_0+2\le\log\lambda_q(e^L)+2 ,
$$
用 (2)、实际 $h\lesssim R^{-9/4}(\log R)^B$ 和 Jensen。于此事件逐表的密度至多 $e^2$，即证 (1)。
