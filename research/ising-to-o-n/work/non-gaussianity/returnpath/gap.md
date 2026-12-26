# 用近点对的内尺度越过二荷时间的一个增长门槛

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[该点的周期热力学极限](../../continuity/sphere.md)。令
$$
     z=s^1+\mathrm i s^2,\qquad
     X_R=\sum_{y\in Q_R}\langle z_0\bar z_y\rangle,\qquad
     b_R=\sqrt{\langle z_0^2\bar z_{Re_1}^2\rangle},\qquad
     x=\limsup_R\log_R X_R,\quad p=\limsup_R\log_R(R^3 b_R).
$$
先取热力学极限，再送尺度。无须 W。以下得到
$$
                 \boxed{\qquad p>12/11 .\qquad}                    \tag{1}
$$

沿用[两种插值系数的门槛选择](peak.md)，新增[两个三腿点的增益](triad.md)。在每个门槛以下，两枚相近的孤立端点给出这项增益。三枚以上的端点聚集时，由树上位置数减少补回同一项。这样，选取内辅助尺度时可直接用上一步的门槛。

## 磁尺度与游程

反设 $p\le12/11$，写
$$
        e=1/11,\qquad \beta=2-e,\qquad
        \lambda=1.6047,\qquad \zeta=1/20000.
$$
由[外壳中的移腿 (1)](../newton/pin.md)及[普通上增长](../splice/cut.md)，
$$
                      p<47/42\le x<3-\lambda .
$$
用[两个不减函数](../splice/chain.md#两个不减函数)的 $\Phi,g,h$，对数以 $R$ 为底。特别在 $[0,2]$ 上，
$$
 \begin{gathered}
     g(u)=\Phi(u)-u,\quad h(u)=\max_{0\le y\le u}(\beta y-\Phi(y)),\\
     (\lambda-1)u\le g(u)\le 2u,\qquad (1-e)u\le g(u)+h(u),\qquad
       h(u)\le k_1 g(u),\qquad k_1=(\beta-\lambda)/(\lambda-1).
 \end{gathered}
$$
有 $1\le\Phi'\le3$ 几乎处处。以 $\lesssim_*$ 表示可乘任给正幂 $R^\epsilon$。二荷包络只需 $B_r\lesssim_* r^{-\beta}$，因而也允许 $p=12/11$。

给定第一平面平方振幅，独立读取该条件角图上两条未归一桥 $P,Q$，先预定四个点端，限制两桥留在 $Q_{C R}$。所有质量包括初始振幅的平均。顺 $Q$ 列出对 $P$ 整迹的接触，令 $\ell_i$ 为相邻两项端距的对数，距离使用 $1\vee|\cdot|_\infty$。取门槛 $0<t<1$，选全部 $\ell_i\ge t$ 的游程，条数为 $m$。在固定正的门槛下限上，除去联合质量的任给负幂例外，$m$ 有固定上界，且相邻所选游程间的连接段端距对数至多 $t/\omega+o(1)$，$\omega<1$ 可先取充分接近一。这里[薄片位移](slab.md)和[所有大游程的条数](finite.md)只用[逐处衰减幂](slow.md#逐处只用二荷的分离代价) $q\beta/2$ 和 $8\beta/5>3$。

## 保留门槛以下的端点费用

对 $0\le u\le t$，置
$$
 \mathcal E(u,t)=
    \max_{0\le y\le u}
    \left[\tfrac12\min\{h(t)-h(u),\,\Phi(u)-\Phi(y)\}
                                -(h(u)-h(y))\right]_+ .           \tag{2}
$$
在[三腿点对界](triad.md#结论)中取相应 $y$，$\kappa$ 为上式中的最小值，即可收取 (2)。这是因为 $\min(\kappa/2,(\kappa-2D)_+)\ge(\kappa/2-D)_+$ 对 $D\ge0$ 成立。对固定 $u$，关于 $t$ 不减，且
$\mathcal E(u,t)-\mathcal E(u,l)\le (h(t)-h(l))/2$ 于 $u\le l\le t$。函数在两个变量上均为 Lipschitz，常数不依赖 $R$。

沿用[树上的两张表](balance.md#两张角表的费用)，固定 $m\ge1$、距离二进档、访问次序及重合型。令 $s_v$ 是每枚编号端点到最近其它编号的距离对数，上截到 $t$。取 $0<\rho\le1/5$，记
$$
 \begin{aligned}
   A(l)&=(2-\rho)\Phi(l)-(3+\rho e/2+\zeta)l,\\
   B(u)&=(3+\rho e/2)u-(1+2\rho)\Phi(u)-(4+2\rho)h(u),\\
   J(u)&=(3+\rho e/2)u-(1-\rho)\Phi(u).
 \end{aligned}
$$
这里 $A,B$ 是对数幂函数，区别于二点量和二荷包络。每档的位置和质量的负对数至少为
$$
 \sum_i\big(A(\ell_i)+\zeta\ell_i\big)
   -\tfrac12\sum_v\big(B(s_v)-(1-\rho)\mathcal E(s_v,t)\big)
                    -3(1/\omega-1)mt-C_1-o(1),                   \tag{3}
$$
游程求和仅含所选者。$C_1$ 不依赖 $m,t$，次数固定后允许任意小幂误差。

证明 (3)。去掉 $\mathcal E$ 就是[选定门槛上的树估计](../splice/chain.md#在选定门槛上使用树估计)，以 $I_0^{1-\rho} I_5^\rho$ 上控 $I_1$。这里 $I_0$ 中保留了全部所选开段及按到达次序切开的一条 $P$。

对 $0<w<t$ 把距离对数至多 $w$ 的编号连边。若两枚编号在某段门槛上恰成一个分量，则它们有相同的 $s_v=u$。令 $l$ 为该分量并入第三枚编号的门槛，上截到 $t$。这些二元组彼此不交。组内端点位置不同时，在 $I_0$ 的物理表上每处有三腿，组内至多一条指定边。确实每处有两条 $P$ 腿和一条所选开段腿，$P$ 的首访次序至多连接它们一次，开段端距对数至少为 $t$。把删步邻点按[指定配对移回](offset.md#按指定配对移动一步)，由 (1) 的[三腿点对界](triad.md#结论)可在原有 $4h(u)$ 外再收取 $\mathcal E(u,l)$，各组分开选内辅助尺度。若两位置相同，则并成一处，有两条 $P$ 外腿及两条开段外腿，用[逐处估计](pair.md#结论)收取 $3h(l)$，也足够。固定普通桥端若占据组内或离分量太近，可先将各组允许的外距统一缩小八倍，此后每个普通端至多影响一组。缺入步和不满足上述外腿数的首末编号亦只影响有界枚，均可由 $C_1$ 支付。

其余增益来自位置和。若分量数为 $q(w)$，则
$$
       q(w)=m+\tfrac12\#\{v:s_v>w\}
                         -\sum_{\rm 分量\ D} (|D|/2-1)_+ .
$$
在[生成树积分 (6)](balance.md#在生成树上积分)中保留末项，即对每个至少三枚的分量多收取 $J'(w)(|D|/2-1)\,dw$。在 $h'>0$ 处有 $\Phi'=\beta-h'$ 几乎处处，所以 $J'\ge1+h'\ge2h'$。每枚在至少三枚分量中的编号可分得至少 $J'/6\ge h'/3$。这足以补到 (3) 每枚所需的 $(1-\rho)\mathcal E(s_v,t)/2$。确实，曾在二元组的编号自 $l$ 起一直在至少三枚的分量中，差额至多为 $(h(t)-h(l))/4$。未在二元组的编号可直接从 $s_v$ 起计。证明了 (3)。

## 第一种系数

先取 $\rho=0.064$，记
$$
   P_*(t)=\max_{0\le s\le t}
               \big(B(s)-(1-\rho)\mathcal E(s,t)\big).
$$
给定 $t_0\in(0,1)$，称门槛 $0<t\le t_0$ 可用，若
$$
                   P_*(t)\le A(l)\quad(t\le l\le2).               \tag{4}
$$
将证存在绝对常数 $K_1>1$，若区间 $[T,t_0]$ 中没有可用门槛，则
$$
                  h(t)<k_2 g(t)\quad(T\le t\le t_0/K_1),
                    \qquad k_2=0.35 .                             \tag{5}
$$

按[追踪最大值](peak.md#追踪已经出现的最大值)设
$$
 \begin{aligned}
  b&=(1+e-4\rho+2.5 e\rho)/(1-e), & c&=3-b,\\
  C&=(1+\rho+\rho e/2+\zeta)/(1-e), & d&=2-\rho-C,\qquad a=d-C k_1.
 \end{aligned}
$$
则 $A\ge dg-Ch\ge a g,\ B\le b g-c h$。取 $\xi=0.4$，直接计算有
$$
 \begin{gathered}
   a>0.171,\quad b=0.9344,\quad c=2.0656,\quad
              C>1.17,\quad 0.762<d<0.763,\\
   b\ge\xi,\quad c\ge3\xi,\quad 1-\rho\ge2\xi,\quad
   (b-\xi k_1)^2<4(c-\xi)a k_1,\quad
               b(b-d)< k_2(cd-bC).                               \tag{6}
 \end{gathered}
$$

假定有一点 $t_1\ge T$ 满足 $h_1\ge k_2 g_1$，其中 $h_i=h(t_i),g_i=g(t_i),P_i=P_*(t_i)$。只要还在不可用区间，就定义
$$
             t_{i+1}=\max\{l\in[t_i,2]: A(l)\le P_i\}.
$$
如前，由严格不可用性与连续性，$t_i<t_{i+1}\le L t_i$，其中 $L=\max\{2,2b/(a(\lambda-1))\}$。若仍在区间内，则 $P_{i+1}>P_i$。因 $\mathcal E(s,t)$ 对 $t$ 不减，取得新最大值的 $s$ 一定在 $(t_i,t_{i+1}]$ 内。

此时在 (2) 用 $y=t_i$。令 $\Delta h=h_{i+1}-h_i,\ \Delta g=g_{i+1}-g_i$。因为 $\Phi(s)-\Phi(t_i)\ge g(s)-g_i$，
$$
  \min(\Delta h,\Delta g)
     \le 2\mathcal E(s,t_{i+1})+3(h(s)-h_i)+(g_{i+1}-g(s)).
$$
乘 $\xi$ 并用 (6)，得到
$$
               P_{i+1}\le b g_{i+1}-c h_i
                               -\xi\min(\Delta h,\Delta g).        \tag{7}
$$

写 $r_i=P_i/h_i$。这些比值为正，因为不可用且 $A\ge a g$。起点 $r_1\le b/k_2$。设 $z=h_i/h_{i+1}$ 及 $U=g_{i+1}/h_{i+1}$，则
$$
              U\le\min\left(\frac{r_i z}{a},
                                      \frac{r_i z+C}{d}\right).
$$
第一步暂去掉 (7) 末项，有
$$
                r_2\le b C/d+\max(0,b r_1/d-c)\le b/k_2 .
$$
最后一步用 (6) 和 $b C/d<1.44$。

对于 $i\ge2$，已有 $d g_i-C h_i\le P_{i-1}<P_i$。故 $g_i/h_{i+1}\le (r_i+C)z/d$。代入 (7) 得
$$
    r_{i+1}\le
        b U-c z-\xi\min\left(1-z,
                             U-\frac{(r_i+C)z}{d}\right).           \tag{8}
$$
右侧对 $U$ 不减，故可代入其上界。

代入后的函数在切换点 $z_* =a/(k_1 r_i)$ 两侧分别是两个仿射函数的最大值。只需估计 $0,z_*,1$ 三个值，因 $r_i\ge a/k_1$，切换点不超过一。

* 在零点，上界为零。
* 在切换点，$U=1/k_1$，第二个最小值的后项为 $C(1-z_*)/d\ge1-z_*$。于是上界为
  $$
     \frac{b-\xi k_1}{k_1}
                  -\frac{(c-\xi)a}{k_1 r_i}
       \le r_i-\left(2\sqrt{\frac{(c-\xi)a}{k_1}}
                      -\frac{b-\xi k_1}{k_1}\right).
  $$
  括号为固定正数。
* 在一点，上界为 $b(r_i+C)/d-c$。对 $r_i\le b/k_2$，它小于 $r_i$ 一个固定正数，正是 (6) 的末项。

故经过至多固定步数必离开区间。取 $K_1$ 为 $L$ 的充分大固定次幂，便得 (5)。

## 第二种系数

若 (5) 适用，在 $[T,U_0]$ 上改用 $\rho=0.16$，$U_0=t_0/K_1$。此时只要求存在 $t\in[T,U_0]$ 满足
$$
                  B(s)\le A(l)
                          \qquad(0\le s\le t\le l\le U_0).        \tag{9}
$$
注意右端 $l$ 有上截。对本段的 $A,B$ 重算 $b,c,C,d$，取 $a=d-C k_2$，则仍有 $A\ge a g$ 于本段内。直接得
$$
       0.106<a<b=0.536<d,\qquad cd>bC,\qquad b^2<4 c k_2 a .
$$

由[第二种系数的递推](peak.md#先排除高比值再排除整段不可用)，存在固定 $K_2$，可在任意 $[T,K_2T]\subset[T,U_0]$ 内取到满足 (9) 的 $t$。具体地，最大值取 $\max_{s\le t}B(s)$，向前的一步取 $l\le U_0$ 的最远许可点。只要预留的区间比大于 $2b/(a(\lambda-1))$，一步不会碰到 $U_0$。第一步后 $h_i>0$ 且 $r_i\le bC/(d-b)$，因为 $dg_i-Ch_i\le b g_{i-1}$。在该页两个分支中均有固定降幅，取 $K_2$ 足够大即可。若首步取到的许可点已超过所测小区间，亦只用了这一步的固定倍率上界。

## 外层游程只计一次

在 (3) 先取 $\omega$ 使 $3(1/\omega-1)<\zeta/2$。设 $N(t)$ 是 $\ell_i\ge t$ 的数目，$L(t)=\sum_{\ell_i\ge t}\ell_i$。对任给 $M$，除去 $O(R^{-M})$ 的联合质量，可作下列选择。所有门槛的下限在取 $R$ 大之前固定。

* 若 (4) 成立，用 (3) 对每次游程的两个编号各一次，得到 $L(t)\le C_M$，常数与门槛下限无关。确实当 $L(t)>2(M+C_1+2)/\zeta$，每档质量至多 $O(R^{-M-1})$。对固定条数上界、距离档、次序和重合型求和只损固定对数幂。
* 若用 (9)，仍选全部 $\ell_i\ge t$，其中 $\ell_i>U_0$ 的条数先由[有限条数](finite.md)控为 $C(M,U_0)$。它们在 (3) 中每条至多损固定幂，因为 $\Phi,g,h$ 有界。余下各条按 (9) 支付。故仍得 $L(t)\le C'_M(U_0)$，常数与 $T$ 无关。

这两种选择都足以按[同一根的两条角桥](balance.md#同一根的两条角桥)求和。具体地，取磁纪录列 $X_R\asymp R^3G(0,Re_1)=R^{x+o(1)}$，$G(i,j)=\langle z_i\bar z_j\rangle$。使两桥均从体窗 $\mathbf1_{Q_R}/(R^3\sqrt{a_R})$ 到 $y=0$，留在充分大固定倍数盒内。总质量至少为 $c a_R$，故可预先增大 $M$，使加上窗权后的例外均为 $o(a_R)$。取 $0<\alpha<(x-p)/4$，$Q$ 首碰 $P$ 的位置离 $y$ 不超过 $R^\alpha$ 的质量已为 $o(a_R)$。

其余部分需要在小门槛中选择一档 $v$ 满足 $vN(v)\le c_0$。先取充分小的固定 $c_0>0$ 和 $v^*<\alpha\omega/2$。记 $v_j=2^{-j}v^*$。只要 $t\le v_J$，就有
$$
                  \tfrac12\sum_{j<J}v_jN(v_j)\le L(t).
$$
先用第一种选择的常数取 $J>2C_M/c_0$，定 $t_0=v_J$。这时 $U_0=t_0/K_1$ 已固定，再取 $J'>2C'_M(U_0)/c_0$，定 $T$ 使 $K_2 T\le\min(U_0,v_{J'})$。若 $[T,t_0]$ 有满足 (4) 的门槛，则用 $J$。否则 (5) 成立，用 (9) 和 $J'$。因此所需的 $v$ 总能在固定有限列中取得。这里没有要求 $C'_M(U_0)$ 在 $U_0\downarrow0$ 时一致有界。

由位移及 $v^*<\alpha\omega/2$，所选游程的对数和至少为 $\alpha-o(1)$。用所引[同根两桥的末段位置和](balance.md#同一根的两条角桥)，各档质量至多为
$$
          C_*a_R R^{-(2\lambda-3)\alpha
                              +(3-\lambda)(c_0+v^*)/\omega}.
$$
因 $2\lambda>3$，预取 $c_0,v^*$ 充分小后仍是 $o(a_R)$。这与正底矛盾，证明 (1)。

由[移腿稿的末段](../newton/pin.md#合计)，$\lambda=1.6047$ 在 $p\le12/11+\epsilon_1$ 下仍可使用，某个 $\epsilon_1>0$ 即可。以上所有数值判据均严格，特别 $8\beta/5>3$。故把 $e$ 略增，按 $\beta=2-e$ 重取 $h$，同样可排除 $p\le12/11+\epsilon_2$，其中 $0<\epsilon_2\le\epsilon_1$。这里未给出 $\epsilon_2$ 的具体数值。
