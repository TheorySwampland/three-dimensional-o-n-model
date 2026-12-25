# 两条同侧的末步首达路，在共同端点之前先相遇还是先出现负响应

**研究推导，待复核。** 在[首达下界 (10)](../next/arrival.md#只在末步碰到面)的反方向，给出一条带余项的上界。限制在 $N=3,4$ 和 $x=1$。新余项只计两条独立路的**互不相交前缀**，而且只用远距、负号、超过特定阈值的混合导数。没有控制住这个余项。以下不假设 W。

## 记号与结论

用[偶周期磁化率端点和周期极限态](../README.md#阈值态与单位)，$G(i,j)=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$，$X_R=\sum_{Q_R}G(0,j)$，$a_R^2=X_R/R^3$，$A_R=1+X_R/R$。假设 $x=\limsup\log_R X_R=1$，故 $R^3a_R^2=R^{1+o(1)}$，$G(i,j)\lesssim_\epsilon(1+|i-j|)^{-2+\epsilon}$。距离用最大模。先在充分大偶周期图计算，所有不等式先在充分大有限图读，$R$ 固定后取热力学极限；(1) 取时可对左右两边的差取上极限。

取[首达下界](../next/arrival.md)的起窗 $w$、固定大盒 $Q_{C_1 R}$、$\mathcal D_R=Q_{C_1R}\cap\{|y_1|\le R/4\}$。特别 $w$ 非负，支在所有目标高度下方，逐点至多 $C R^{-3}/a_R$，$G(w,i)\lesssim a_R$ 于任意固定倍数盒内，$G(w,w)\lesssim1$。用[绝对时间测度 (4)](../../traceaxis/active.md#普通链的绝对时间)，定义 $E_y$ 为从 $w$ 到 $y$ 整路留盒且末步才第一次到达高度 $y_1$，令
$$
 b_y=\mu_{wy}(E_y),\qquad
 \mathcal M=\sum_{y\in\mathcal D_R}
                 (\mathbf1_{E_y}\mu_{wy})\otimes(\mathbf1_{E_y}\mu_{wy}).
$$
每对路保留 $y$ 标签。总质量为 $\sum b_y^2$。分别从两起点正向读到时间 $t,s$，当前位置为 $i,j$，占时表为 $T,U$。只在两个已读前缀的顶点集不交时定义
$$
 q=1-T-U,\quad H(q)=Z(q)\prod_k q_k^{N/2-1},\quad
 V(t,s)=\big(-\partial_i\partial_j\log H(q)\big)_+ .
$$
$Z$ 是平方半径表 $q$ 的方向配分。定义 $B(t,s)$ 为 $[0,t]\times[0,s]$ 上 $V$ 的积分，矩形中各处用各自的前缀计算。以下 “可用” 指前缀不交且 $B(t,s)\le b$，其中 $b=(\log R)/32$。

取 $L=R^{1/16}$，$d=\max(|i-y|,|j-y|)$，$l=|i-j|$。对 $0<\delta\le1$，设
$$
 J=\iint_{\substack{\text{可用},\ d>L,\ l>d^{1/4}\\ V(t,s)>l^{-2-\delta}}}
                   V(t,s)\,dt\,ds .
$$
则存在 $\eta=\eta(\delta)>0$ 使得
$$
 \boxed{\displaystyle
       \sum_y b_y^2\ \le C_\delta R^{1-\eta}
                                +\int\min(1,J/b)\,d\mathcal M .}        \tag{1}
$$
尤其在[首达下界 (10)](../next/arrival.md#只在末步碰到面)的宽纪录上，若右端余项为 $O(R^{1-\eta'})$、$\eta'>0$，则每个 $\epsilon>0$ 都有
$$
                A_R\gtrsim_\epsilon(\log R)^{4/3-\epsilon}.         \tag{2}
$$
反过来，沿 $A_R=O((\log R)^\lambda)$、$\lambda<4/3$ 的这类纪录，把 $\mathcal M$ 除以其总质量，则任意固定 $0<\delta\le1$ 和每个 $0<\xi<1$ 有 $\mathbb P(J\ge(1-\xi)b)\to1$。确实该下界的证明直接给 $\sum b_y\gtrsim R a_R^{-1}\exp(-C_\epsilon A_R^{3/4+\epsilon})$。用 $\#\mathcal D_R\lesssim R^3$ 及 Cauchy，得 $\sum b_y^2\gtrsim R A_R^{-1}\exp(-2C_\epsilon A_R^{3/4+\epsilon})$。和 (1) 比较即得两项推论。

## 在首次公共点前收取密度差

在两个步列中取一对到达同一顶点 $k$ 的下标，使下标和最小，平局固定顺序。起点算第零次到达。必有这样的对，因为两路同终点。截在两次到达后、尚未付 $k$ 的停留。两条此前的顶点列不交且都没有 $k$。令 $B_*$ 为这两段的整矩形负导数积分。按[两外段的混合导数恒等式](../../stair/outer.md#先扣两外段)，把两条独立前缀改用同一张表时，联合密度除以原独立密度为
$$
      \frac{H(1-T-U)H(1)}{H(1-T)H(1-U)}\ge e^{-B_*}.               \tag{3}
$$
矩形的上边和右边均不影响二重积分。同一式适用于停留中间的两枚可用时间标记，右端换为 $e^{-B(t,s)}$。

当 $B_*>b$，该矩形内可用时间对上的 $V$ 积分至少 $b$。确实按 $t+s$ 从小到大积到 $b$，所得三角截集包含其中任一点的左下矩形。故这部分指标可用 $\min(1,J/b)$ 加以下两项上控。

* 有远离 $y$ 的近接，即某对访问位置满足 $d>L$ 且 $l\le d^{1/4}$。
* 可用时间对上 $d\le L$ 或 $V\le l^{-2-\delta}$ 的 $V$ 积分除以 $b$。

当 $B_*\le b$，若 $|k-y|>L$ 也是远离 $y$ 的近接。余下只须在 $|k-y|\le L$ 时拼合两段。

## 远离端点的近接及小响应

令 $u(r)=(1+r)^{-2+\epsilon}$，其中 $\epsilon>0$ 可任意小。单条原图桥命中 $i$ 的质量至多 $C_\epsilon a_R u(|i-y|)$，因为[命中后的单点时间比例](../../traceaxis/slope.md#同一点的时间分布)有固定均值，而一枚时间标记的积分由[同号切口](../../traceaxis/active.md#普通链的绝对时间)和[与真空抽对](../../../large-charge/labelexchange.md#多标签交换)用 $C G(w,i)G(i,y)$ 上控。

以下按 $D<d\le2D$ 分档，$D\ge L$。用独立性，近接质量至多
$$
          C_\epsilon R^3 a_R^2 D^3 D^{3/4} u(D)^2
                \lesssim_\epsilon R^3a_R^2 D^{-1/4+2\epsilon}.
$$
小响应积分在该档的质量至多
$$
 C_\epsilon R^3a_R^2
 \sum_{i,j:\ D<d\le2D,\ i\ne j}
       u(|i-y|)u(|j-y|)l^{-2-\delta}
 \lesssim_{\epsilon,\delta}
             R^3a_R^2 D^{-\delta+2\epsilon}\log(2D).
$$
这里固定 $y$ 后平移求和。$l\le D/2$ 时两个 $u$ 均取 $C u(D)$ 并对位移求和，$l>D/2$ 时各 $u$ 的和至多 $C D^{1+\epsilon}$。每点占时至多一，故仍可用命中估计。取 $2\epsilon<\min(\delta,1/4)$ 后二进求和给出幂次节省。

## 近端拼合及最高层的费用

本节各项在 (3) 中共同付一次 $e^b=R^{1/32}$，下列上界暂不含这个因子。

先处理 $B_*\le b$ 且 $|k-y|\le L$。给定切口前的两段，放开后段限制，各付至多一的余图二点。用 (3) 改成同表前缀，在 $k$ 插入一次长为 $[1/4,1/2]$ 内的停留，反向接上第二段。这次插入有常数质量下界，因为 $k$ 尚未用时，只有一星作用改变。所得为 $w\to w$ 的一条原图路，标出一次停留。由标记可恢复两段，接合点允许就是起点。全路最高层 $m$ 满足 $k_1\le m\le y_1\le k_1+L$。每枚合格标记最多对应 $C L^3$ 个 $y$。一层上这种停留的次数至多是该层占时的四倍。按[层占时 (1)](../../replica/recordtime.md#任意一层的局部时间)，$x=1$ 时固定倍数盒中每层占时同时至多 $R^\epsilon$，任意负幂质量的例外可用盒体积吸收。这里也可以直接在[分离高矩 (5)](../next/arrival.md#一用大阶时间标记控制依首达点选出的盒)中把三维分格换成二维，详见下段。因此总计至多 $C_\epsilon L^4R^\epsilon$。

具体地，在 $\mu_{ww}$ 下，对边长 $r$ 的单层方片 $F$，固定奇数 $n\ge3$，有
$$
          \int T(F)^n\,d\mu_{ww}
               \lesssim_{n,\epsilon'} a_R^2 r^{2+(n-1)\epsilon'} .
$$
确实，分离达 $r/H$ 的标记项由该 (5) 取 $\gamma=1+\epsilon'$，乘 $O(r^{2n})$。否则按占时独立抽取 $n$ 枚标记时，若分离概率小于一半，则某个子片负担固定比例占时，递推系数为 $C_n H^{-(n-1)\epsilon'}$，可取固定大 $H$ 吸收。最小片用一访和 $T_i\le1$。先固定 $0<\epsilon'<\epsilon$，再取 $n$ 足够大，Markov 不等式和 $O(R)$ 层并集即可。这也给出任意固定次幂的最大层占时积分至多 $C_\epsilon R^\epsilon$。

再处理 $d\le L$ 的可用时间对。切开两条独立桥，各自的后段质量上界为 $G_{1-T}(i,y)$、$G_{1-U}(j,y)$。由于前缀不交，两者分别至多 $C q_i,C q_j$，这是[异点端腿估计](../../stair/outer.md#把中段命中保留成一份核)和同点精确值。按同文异点混合导数界及抽对，
$$
   V G_{1-T}(i,y)G_{1-U}(j,y)
    \lesssim \frac{K_q(i,j)}{q_iq_j}
    \lesssim \frac{G_q(i,j)^2}{q_iq_j}\lesssim G_q(i,j),           \tag{4}
$$
其中 $K_q(i,j)=\langle z_i^2\bar z_j^2\rangle_q$。这一步没有小半径损失。用 (3) 后，(4) 正好允许在同表前缀之间插入一条 $i\to j$ 桥，得到 $\mu_{ww}$ 上两枚有序时间标记。两外段留盒且最高不超过 $y_1$，中段没有此限制。

取 $S=R^{1/4}$。中段若不出 $Q_S(i)$，整个合成路留在稍大的固定倍数盒，两枚标记均在最高层下方 $S+2L$ 层以内。给定标记对至多有 $C L^3$ 个 $y$，由最大层占时二次矩得 $C_\epsilon L^3 S^2 R^\epsilon$。

若中段走出 $Q_S(i)$，至少有 $c S$ 步从 $S/4$ 到 $S/2$ 的壳内出发。固定 $i,j$，在两枚时间标记之间再删一条这样的有向步 $h\to h'$。由[删步法](../velocity.md#指定步的删边)得到四条同表路径
$$
              w\to i,\quad i\to h,\quad h'\to j,\quad j\to w .
$$
给 $i,j$ 各两根正腿，余下都是负腿，放开配对后上界为
$C\langle z_i^2 z_j^2\bar z_h\bar z_{h'}\bar z_w^2\rangle$，其中 $w$ 两次独立求和。逐次与真空抽对，两个窗各付 $C a_R$，两壳点距 $i,j$ 均至少 $S/8$，各付 $C_\epsilon u(S)$。求和 $O(S^3)$ 条壳边并除以 $c S$，再数 $O(R^3 L^6)$ 个 $y,i,j$，得到
$$
              C_\epsilon R^3 a_R^2 L^6 S^{-2+2\epsilon}.
$$
此计数无需中段始终留在原盒。代入 $L,S$，近端三项分别至多 $R^{1/4+o(1)},R^{11/16+o(1)},R^{7/8+o(1)}$。再乘共同因子 $R^{1/32}$，合并远端估计即得 (1)。

## 还缺哪一种比较

若能在上述可用前缀上统一证明 $G_q(i,j)/(q_iq_j)\lesssim l^{-1-\rho}$，某个 $\rho>0$，由 $V\lesssim K_q/(q_iq_j)^2\lesssim [G_q/(q_iq_j)]^2$，取 $\delta<\min(1,2\rho)$ 就会使 $J$ 为空。实际只需 (1) 中积分的幂次节省。原图有远强于此的衰减，但 $q$ 同时扣了两条前缀，不能对任意确定性削弱套用原图界。即使 (2) 成立，它仍允许 $x=1$，也没有单独排除四点 Wick 极限。
