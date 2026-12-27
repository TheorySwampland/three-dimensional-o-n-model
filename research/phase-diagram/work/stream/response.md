# 被动场固定为正时，四分量的反向比较只损截断次数

后续的[向内抽样](inward.md)与[总响应](full.md)已将四分量的弱块比较推进至整个参数范围。[相界](graph.md)给出无余项的传递。

研究推导，待复核。用[有被动场的实际平面](cone.md)及其 $g$，仍在 $t=0$。三、四分量，$0<h\le1$。三维有限偶环面上有
$$
 \boxed{\qquad
   -\partial_h g\le C h^{-1}\partial_u g,\qquad
   -\partial_\kappa g\le C
      \frac{\log(e/h)}{\log(2+\log(e/h))}\,\partial_u g .
       \qquad}                                                     \tag{1}
$$
四分量第二项用的是另一平面的有场截断，费用只看 $h$，不看周期或所求响应。三分量的第二项可以只付常数。所有上界与[真响应 (1)](cone.md#真响应)一起使用。

## 场强

在真实径向律 $\lambda$ 上用 $b_i=1-a_i$，给定表后的被动单点 $m_i=E[Z_i\mid b]$，被动边 $H_{ij}=E[Q_i\cdot Q_j\mid b]$。给定表后活动 $V^{-1}|\sum P|^2$ 的均值 $f$ 递减，$m_i,H_{ij}$ 递增。在四分量时
$$
   m_i\le C b_i,\qquad
     h\partial_h m_i\le m_i,\qquad
              h\partial_h H_{ij}\le 4 m_i m_j
$$
由[固定半径的实场界](../passage/local.md#一次场导数)。设 $M=\sum_x m_x$，交换对数配分的两次求导得
$$
      2 b_i\partial_{b_i} M
          =m_i+h\partial_h m_i+\kappa\sum_{j\sim i}\partial_h H_{ij}
          \le C b_i/h .
$$
于是 $C h^{-1}\sum b_i-M$ 随整表递增。与 $-f$ 用 FKG 即得第一项。在三分量时，可直接在[单个符号的标量比较](../axis/comparison.md#标量比较)中将一条普通边改为 $i$ 的场腿。其证明中 (3) 右端的导数改为 $h\,\partial_{b_k}m_i$ 的固定倍，$k\ne i$，场腿的系数只放在左侧读数 $h m_i$，比较 $[1/2,1]$ 倍的 $\sinh,\cosh-1$ 不需场的下界。故有 $h\operatorname{Cov}_\lambda(-f,m_i)\le C\operatorname{Cov}_\lambda(-f,b_i)$。普通边同一页已给常数上界。

## 另一圆周的一条边

只处理四分量。固定 $e=ij$，给定 $b_i=z$ 的径向律记为 $\lambda_z$，$G(z)=\lambda_z(-f)$。对整数 $k\ge2$ 取 $s=(1-1/k)z$。给定其余半径，写 $\mathcal A(z)$ 为被动条件角配分。对每个 $l\ne i$，有
$$
    0\le \partial_{b_l}H_e(z)
       \le C\partial_{b_l}H_e(y)
         +C k^{-k/4} h^{-1} e^{-c h\,d(l,e)}
                                     \qquad(s\le y\le z).          \tag{2}
$$
右侧不取其余半径的平均。$d(l,e)$ 是到任一端的最小格距。

具体地，
$$
   2 b_l\partial_{b_l}H_e
     =\mathbf1_{\{l=j\}}H_e+
        \kappa\sum_{f'\ni l}\operatorname{Cov}_b(Q_i\cdot Q_j,Q_{f'})
                   +h\operatorname{Cov}_b(Q_i\cdot Q_j,Z_l).
$$
$Q_{f'}$ 在这里指被动点积。乘 $\mathcal A^2$ 后各项关于普通键与场的局部缩放有非负级数。用两角和差写每项，场和普通边同为余弦，两个差的符号相抵，得到平方。按 $b_i^{1/2}$ 展开时，次数包括读数在本点的显式半径。按 $b_l^{1/2}$ 时亦然，非零项是偶次且右侧至少用一次 $l$，故已能除以 $b_l$ 并保留非负系数。

取触及 $i$ 的普通作用与本点场的两份合计次数不超过 $k$，在两份读数中至多另有固定次数。这些项在 $y$ 处至少保留固定比例，且单点变化的配分比有固定界。在余下的项把 $b_l$ 提到一，只付配分比常数。将触及 $i$ 的大次数标号改小，仍须保留导数在距支撑很远处的空间衰减。以下分开做两份上界再取几何平均。

* 在原高次数部分先只用 $\mathcal A^2$ 归一，固定 $b_l=1$，把触及 $i$ 的普通作用和该处场放大 $k$ 倍，逐项只放大指数中的作用项，不放大读数。去掉次数限制后，全部读数有界，只改动固定条边，故余量至多 $C e^{Ck} k^{-k}$。
* 在未放大的图上，舍去高次数限制且仍取 $b_l=1$，原导数至多 $C h^{-1} e^{-c h\,d(l,e)}$。普通边项由[条件角图的单键比较及场路步数尾](../passage/local.md#磁词对边的响应)。场项可将 $Z_l$ 作一枚实腿，$e$ 作指定边，直接用该页 (2) 再按 (1) 保留到达所需的步数。显式项只有 $l=j$。

因 $e^{Ck/2}k^{-k/2}\le C' k^{-k/4}$，即得 (2)。

## 条件协方差

令 $w=d\lambda_s/d\lambda_z$，$c\le w\le C$。活动角配分的对数混合导数非负，被动角配分的 $\partial_{b_i}\log\mathcal A$ 包含 $\kappa H_e/(2b_i)$，其余项亦随 $b_l$ 递增。故
$$
 -\partial_{b_l}\log w
  \ge\frac{\kappa}{2}\int_s^z\partial_{b_l}H_e(y)\frac{dy}{y}
  \ge \frac c k\left[\partial_{b_l}H_e(z)
                         - C k^{-k/4}h^{-1}e^{-c h\,d(l,e)}\right] .
$$
这说明 $Ck(1-w)-H_e(z)+\sum_{l\ne i}e_l b_l$ 递增，其中 $e_l=C k^{-k/4}h^{-1}e^{-c h\,d(l,e)}$。对 $\lambda_z$ 用 FKG，
$$
 \operatorname{Cov}_{\lambda_z}(-f,H_e)
    \le C k[G(z)-G(s)]
          +\sum_{l\ne i} e_l\operatorname{Cov}_{\lambda_z}(-f,b_l).
$$
用了 $-f$ 随 $z$ 递增，故 $\lambda_s[-f(z,\cdot)]\ge G(s)$。对 $z$ 积分，第一项仍按[阈值比较](../axis/comparison.md#标量比较)至多为 $C k\operatorname{Cov}_\lambda(-f,b_i)$，因 $s\ge z/2$，此处 $b_i$ 先验均匀。各个条件协方差平均不超过整个协方差，因为两个条件均值同向单调。补回 $\operatorname{Cov}(G(z),\lambda_z H_e)$ 只多 $C\operatorname{Cov}_\lambda(-f,b_i)$，由 $H_e$ 有界及同一阈值比较。

在所有 $e$ 上求和，固定 $l$ 的误差系数至多 $C k^{-k/4}h^{-4}$，格点距求和在周期上同样成立。取 $k$ 为 (1) 中对数比的充分大固定倍向上取整即可。这个证明没有让被动场降到零，正场只在 (2) 的第二份上界中用来支付任意远的尾。
