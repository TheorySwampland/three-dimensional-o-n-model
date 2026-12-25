# 零场周期图上的磁矩变温与前列 Lee–Yang 根的速度

取三维最近邻单位球面，$N\ge2$，$J$ 是有序开集中的任一紧区间。二次幂边长 $L$，$V=L^3$，$B=|V^{-1}\sum_i s_i|^2$，$U$ 为无向近邻点积和。取 $H=hV\ge0$，下标 $H$ 表示指数加 $H\overline T$ 后的周期律，$\overline T=V^{-1}\sum_i T_i$，$T$ 是固定单位分量。$m=m_*(\beta)$，$m'$ 为[有序温度导数](mixed.md#结论)。以下为研究推导，待复核。

## 结论

对任意充分小的 $\epsilon>0$，有 $c>0$ 使得 $\beta\in J$、$1\le q\le cV$ 时
$$
   \boxed{\qquad
       \frac1q\partial_\beta\log\mu_0 B^q
       =2m'/m+O_\epsilon\big(L^{-1/2+\epsilon}+(q/V)^{1/4-\epsilon}\big).
             \qquad}                                                \tag{1}
$$
$q$ 可以不是整数。特别，对整数 $q$，记 $\mathbb E_q$ 为[全盒同色 $2q$ 标签](../../../ising-to-o-n/work/phase-diagram/quadratic.md#一结论)的图律，$\mathbb E$ 为无标签图律，$K$ 是近邻副本总数。对任意 $1\le q=o(V)$，
$$
       \frac{\mathbb E_q K-\mathbb E K}q\longrightarrow
                         2\beta m'/m .                               \tag{2}
$$
这里计入余图的全部闭圈。无需按温度积分或保持标签数固定。

令 $r_{a,L}$ 为 $\mu_0 e^{\mathrm i r\sum_i T_i}$ 的第 $a$ 个正根，$j_a$ 为 $\int e^{\mathrm i t T}d\sigma$ 的第 $a$ 个正根，$\sigma$ 是单位球面先验。对每个固定整数 $a\ge1$，
$$
  \boxed{\qquad
        V r_{a,L}=j_a/m+O_{a,\epsilon}(L^{-1+\epsilon}),\qquad
          \partial_\beta\log r_{a,L}=-m'/m+O_{a,\epsilon}(L^{-1/2+\epsilon}).
           \qquad}                                                   \tag{3}
$$
这给出[首根处两项抵消 (2)](../../../ising-to-o-n/work/phase-diagram/first.md#二只读最近邻差的两个留数)的下一阶系数，见末节。上述极限在 $J$ 上一致。没有得到温度导数的符号或直到有序集边界的常数。

## 只改变全图平均的模长权

令 $\Phi(t)=\int e^{t T}\,d\sigma$，$l=\Phi'/\Phi$，
$$
       f_H(x)=\sqrt x\,l(H\sqrt x).
$$
对任一共同转动不变量，$\mu_H$ 是 $\mu_0$ 乘 $\Phi(H\sqrt B)$ 再归一，所以改变 $H$ 时的得分为 $[f_H(B)]_H$。任意离开零的闭子区间上，$f_H$ 的前两阶 $x$ 导数统一有界，$H\ge0$ 任意。确实 $0\le l(t)\le1$、$l'=\operatorname{Var}_t T$、$l''=\mu_t[(T-l)^3]$，此处均在单个球面上。用 $T$ 的先验密度正比于 $(1-T^2)^{(N-3)/2}$，得到 $\mu_t|1-T|^k\le C_k(1+t)^{-k}$，在 $[0,1]$ 上换元 $(1-T)t$，负半边用指数尾即可。

取 $b<1$ 充分接近一，再取[有限尺寸区间](finite.md#结论)允许的充分小 $\delta>0$，写 $H_-=L^{1-\delta}$、$H_+=L^{1+\delta}$。下证
$$
 \begin{aligned}
          a_H:=\mu_H B&=m^2+O(L^{-1+3\delta}),\\
         \partial_\beta a_H&=2m m'+O(L^{1/2-b})
                    \qquad(0\le H\le H_+).
 \end{aligned}                                                       \tag{4}
$$
首式在 $H_+$ 由[有限周期的单频界 (5)](finite.md#在有限图直接估谱导数)及 $\mu_H B=M_L^2+V^{-1}[Q_\parallel(0)+(N-1)Q(0)]$ 给出。$a_H$ 非降，因为 $f_H$ 递增，且 $a_0$ 在整个 $J$ 上一致离零，由[整盒集中 (2)](round.md#固定精度的零场集中)。在 $a_H$ 处作 Taylor，借 $f_H$ 在整个 $[0,1]$ 有界，可全区间使用
$$
     |f_H(x)-f_H(a_H)-f'_H(a_H)(x-a_H)|\le C_J |x-a_H|^2 .           \tag{5}
$$
其中撇号只对 $x$ 求导。由[整盒矩 (1)](round.md#结论)，$|\partial_H a_H|\le C L^{-2}$，积分给出首式。

令 $Y=U/\sqrt V$，$X=L B$。记 $K_j(H)=\kappa_H(Y,X,\ldots,X)$，即一份 $Y$ 和 $j$ 份 $X$，$j\ge1$。$K_j$ 在任意固定阶至多为 $C_j\log(2L)$。在 $H_-$ 有
$$
                         |K_j(H_-)|\le C_j L^{-b}\qquad(j\ge2),
$$
由[有限尺寸混合估计 (1)](finite.md#结论)，因为 $X$ 扣掉常数后等于 $-2\sum_{n<L}\sqrt{n/L}\,X_n/\sqrt V$，二次幂下系数绝对和有界。对 $0\le H\le H_-$，由共同转动不变性与 (5)，
$$
          \partial_H K_j(H)=L^{-1} f'_H(a_H) K_{j+1}(H)
                                      +O_j(L^{-2}\log(2L)).           \tag{6}
$$
具体地，只需在联合累积量中加一枚 $f_H(B)$，所有其它标签均可先中心化。余项用整盒矩及 Hölder。对 $j\ge2$ 将 (6) 从上端向下积分，下一阶的上确界只乘 $C L^{-\delta}$。重复固定的 $k>b/\delta$ 次，末阶用对数上界，得到 $|K_j(H)|\le C_j L^{-b}$。这里要在选定 $\delta$ 后使用很高的固定阶，这正是[有限图区间](finite.md)要求幂次损失与阶数无关的原因。再对 $j=1$ 积分，得到 $|K_1(H)-K_1(H_-)|\le C L^{-b}$。因 $\partial_\beta a_H=\sqrt L K_1(H)$，上段 $[H_-,H_+]$ 已有该导数估计，得到 (4) 第二式。

## 实场上的能量

对 $0\le H\le H_+$，(5) 及整盒矩给
$$
  \partial_H\mu_H U
       =\operatorname{Cov}_H(U,f_H(B))
       = f'_H(a_H)\partial_\beta a_H+O(L^{-1/2}\log(2L)) .
$$
取 $b$ 接近一并缩小 $\delta$，用 (4) 将主项换成 $2m m'f'_H(m^2)$。从零到 $H$ 积分，因 $\partial_H\log\Phi(H\sqrt x)=f_H(x)$，得到
$$
    \mu_H U-\mu_0 U= m' H l(Hm)+O_\epsilon(H L^{-1/2+\epsilon}).     \tag{7}
$$
对 $H_+\le H\le h_0 V$，取 $h_0$ 充分小，有
$$
   \partial_H\mu_H U=\partial_\beta M_L(\beta,H/V)
                    =m'+O_\epsilon((H/V)^{1/4-\epsilon}).           \tag{8}
$$
这是[混合谱 (3)](mixed.md#热源波与纵向波)在零频的值，以及[近远比较](cascade.md#体量与有限图)在 $L\sqrt h\ge L^{\delta/2}$ 时的有限图传递。若 $h$ 不趋零则用固定正场的指数尾。更明确地，沿加倍列的距离尾在 $d\ge cL$ 时是固定多项式乘 $\exp[-c'\log^2(2+d\sqrt h)]$，故可取任意负幂的总误差。分子只需一枚能量和一枚纵向标签。因 $l(t)=1+O(1/t)$，两段合并得到
$$
  \mu_H U-\mu_0 U=m' H l(Hm)
        +O_\epsilon\!\left(H[L^{-1/2+\epsilon}+(H/V)^{1/4-\epsilon}]\right)
                         \quad(0\le H\le h_0 V).                    \tag{9}
$$
同理在此全区间上有
$$
           |a_H-m^2|\le C_\epsilon(L^{-1+\epsilon}+\sqrt{H/V}).     \tag{10}
$$
在上段用 $M_L=m+O(\sqrt h)$、横向零频 $M_L/h$、纵向零频 $O(h^{-1/2})$，由[有序场展开](temperature.md#结论)及同一传递得到。下段用 (4)。

## 在相切的实场上作矩倾斜

给 $1\le q\le cV$，取 $H$ 解
$$
                    H\sqrt{a_H}\,l(H\sqrt{a_H})=2q .                \tag{11}
$$
因 $a_H$ 非降且在固定正区间内，$l$ 严格递增，解唯一且 $H\asymp q$。缩小 $c$ 可使 $H\le h_0V$。相对于 $\mu_H$，用 $B^q$ 倾斜零场律在不变量上只需乘
$$
           W(x)=\frac{x^q}{a_H^q}
                    \frac{\Phi(H\sqrt{a_H})}{\Phi(H\sqrt x)}
                      \qquad(x=B)
$$
再归一。由对 $\log x$ 的一阶导 $q-H\sqrt x\,l(H\sqrt x)/2$，$0\le W\le1$ 且 $W(a_H)=1$。在 $a_H$ 附近，$\log W$ 的二阶导数至多为 $C q$ 的绝对值，用 $t l'(t)\le C$ 即可。所以全区间内
$$
                     0\le 1-W(x)\le C q |x-a_H|^2.                   \tag{12}
$$

若 $H\le L^{3/2}$，由整盒矩，$\mu_H W\ge 1-C q L^{-2}\ge1/2$，而
$$
    \frac{|\operatorname{Cov}_H(U,W)|}{q\,\mu_H W}
                   \le C\sqrt V\log(2L)L^{-2} .                    \tag{13}
$$
若 $H>L^{3/2}$，则
$$
      \|[B]_H\|_4\le C V^{-1/2}h^{-1/4},\qquad
                    \|[U]_H\|_2\le C\sqrt V .                        \tag{14}
$$
第二项用[有序不变量的协方差](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)。第一项的纵向部分，用上段的 $\partial_h M_L\le C h^{-1/2}$ 于 $[h/2,2h]$，取 $h_0$ 留出余量。因 $\sqrt V h^{3/4}\ge L^{3/8}$，可在两侧使用场增量 $\pm V^{-1/2}h^{1/4}$，给 $[\overline T]_H$ 除以 $V^{-1/2}h^{-1/4}$ 后的统一指数矩。横向分量的全图平均的八阶范数至多 $C/\sqrt H$，给定 $B$ 后对均匀方向作 $\Phi(H\sqrt B)$ 倾斜即可。因此它的平方的四阶范数至多 $C/H$，被 (14) 吸收。

由 (12)、(14) 得 $\mu_H W\ge 1-C\sqrt h\ge1/2$，缩小 $h_0,c$ 即可。(13) 左端现在至多 $C/\sqrt H\le C L^{-3/4}$。故 $q^{-1}\partial_\beta\log\mu_0 B^q$ 与 $q^{-1}(\mu_H U-\mu_0 U)$ 之差至多为 $O_\epsilon(L^{-1/2+\epsilon})$。由 (10)、(11) 和 $t l'(t)\le C$，有
$$
            \frac{H l(Hm)}q=\frac2m+O_\epsilon(L^{-1+\epsilon}+\sqrt h).
$$
代入 (9) 即得 (1)。这里 $H$ 只用于比较两个能量期望，从未对所选 $H$ 作温度微分。整数 $q$ 时 $\mu_0\overline T^{2q}=(\int T^{2q}d\sigma)\mu_0 B^q$，故配分比微分给 (2)。

## 复场根和两留数

记 $\phi(t)=\Phi(\mathrm i t)$、$F_L(z)=\mu_0 e^{\mathrm i z\overline T}=\mu_0\phi(z\sqrt B)$。在任一固定复紧集上有
$$
 \begin{aligned}
   F_L(z)&=\phi(zm)+O_\epsilon(L^{-1+\epsilon}),\\
   \partial_\beta F_L(z)&=z m'\phi'(zm)+O_\epsilon(L^{-1/2+\epsilon}).
 \end{aligned}                                                       \tag{15}
$$
首行用 (4) 及整盒矩。次行取 $U$ 和 $\phi(z\sqrt B)$ 的协方差，在 $a_0$ 处展开至一次。二阶余项由整盒矩至多 $C\sqrt V\log(2L)L^{-2}$，一次项用 (4)。$\phi$ 是偶整函数，所需的 $B$ 导数在整个 $[0,1]$ 有界。零场有限图的虚频率根都实且单，见[单根定理](../../../ising-to-o-n/work/phase-diagram/simple.md)。极限 $\phi$ 的正根也都单，由 $\phi''+(N-1)\phi'/t+\phi=0$。在前若干根的互离小圆周比较，再对单根作隐微分，(15) 首行对 $z$ 的导数用较大紧集上的 Cauchy。于是 (3) 成立。

按[原首根 (2)](../../../ising-to-o-n/work/phase-diagram/first.md#二只读最近邻差的两个留数)写 $s=r_{1,L}^2/2$，$h_{\rm res},d_{\rm res}$ 为该文的两留数，则
$$
       (N-2)h_{\rm res}-N d_{\rm res}/s
            =-\frac{4 m'}{3V m}+O_\epsilon(V^{-1} L^{-1/2+\epsilon}).
$$
两项在有序点各自具有非零极限的情形是 $N\ge3$。本式控制抵消后的真实量级，系数由[绝对可和的热响应](mixed.md#结论)给出。它仍未给任何趋向 $m=0$ 的一致系数上界。
