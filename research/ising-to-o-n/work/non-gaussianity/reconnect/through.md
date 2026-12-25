# 两个共点荷之间保留两根外腿

**有限图推导，待复核。** 把[同一条桥留给末图的磁能量](../stair/energy.md#末图上的二次型)推广到任意固定有限整数 $N\ge3$。用三个同纵轴的复零方向，把两根外腿的直接配对消掉。不同访问次序仍作和，没有要求逐次序的异轴负关联。

## 有限图比较

取有限零场铁磁单位球面图，允许各点有不同的确定半径，记 $\mathbf S$ 为实际自旋乘 $\sqrt2$。设
$$
      e=(e_1+\mathrm i e_2)/\sqrt2,\qquad
      c=(e_1+\mathrm i e_3)/\sqrt2,\qquad
      z=e\cdot\mathbf S,\qquad C=c\cdot\mathbf S .
$$
两点 $i,j$ 可以重合，$w,f$ 为任意非负窗。置
$$
 \begin{aligned}
      H_m&=z_i^m\bar z_j^m,\qquad
      K_m=\langle H_m\rangle,\qquad K_0=1,\qquad
         G(w,f)=\langle z_w \bar z_f\rangle,\qquad K_1=G(i,j),\\
      L_m(w,f)&=\langle H_m C_w C_f\rangle,\qquad
      D(w,f)=G(i,w)G(j,f)+G(i,f)G(j,w).
 \end{aligned}
$$
对每个整数 $m\ge1$ 有
$$
        \boxed{\qquad
             0\le L_m(w,f)\le C_m K_{m-1}D(w,f).
               \qquad}                                            \tag{1}
$$
左侧严格只读从 $i$ 到 $j$ 的 $m-1$ 条链及从 $i,j$ 各到一枚外腿的两条链，两个方向都保留。这里的 $C_m$ 与图、两根间的距离和非负窗无关。

### 只取四个新标签

先设各点半径严格正且图连通。由[偶数背景上的四枚标签 (2)](../replica/crossweak.md#偶数背景及两枚外腿)，取 $H_m$ 为背景，新增 $z_i,\bar z_j,C_w,C_f$，记
$$
           A_m(w)=\langle H_m z_i C_w\rangle,\qquad
           B_m(w)=\langle H_m\bar z_j C_w\rangle.
$$
则
$$
        K_m L_{m+1}(w,f)
          \lesssim K_{m+1}L_m(w,f)
                     +A_m(w)B_m(f)+A_m(f)B_m(w).                  \tag{2}
$$

为明确分量数，这一步只用[同纵轴稳定性](../insert/phase.md#同一纵轴和多种横向零向量)。在 $H_m$ 的每个标签上作一次微分后代零，四根新腿各自只截取零次和一次。后一步可对单变量稳定多项式取倒数多项式、高阶导数后再倒回，恢复一次系数时作正伸缩，最后取稳定逼近极限。给新腿各乘任意正权 $x_1,\ldots,x_4$，再把四个源都换成 $t$，所得偶多项式 $p_0+p_2t^2+p_4t^4$ 的根都在虚轴。故 $p_0p_4\le p_2^2/4$。在 $\prod x_i=1$ 下把二阶系数的每对互补项调相等，因 $x_1x_2,x_1x_3,x_1x_4$ 可独立取任意正数，平方和即给 (2)。有零项时先把二阶各系数增大任意小量，只在右端调权后取极限。

在 $A_m(w)$ 中 $C_w$ 只能和一枚 $z_i$ 配对。因 $c\cdot e=1/2$，
$$
       A_m(w)=\tfrac12\langle z_i^{m+1}\bar z_j^m\bar z_w\rangle
                      \lesssim_m K_m G(i,w).
$$
最后一式对 $w$ 与真空作[多标签交换](../../large-charge/labelexchange.md#多标签交换)，所有可能的伙伴都在 $i$。同理 $B_m(w)\lesssim_m K_m G(j,w)$。

另一方面
$$
          P(x)=\sum_{l\ge0}\frac{K_l}{(l!)^2}x^l
             =\left\langle\exp\big(\sqrt x(z_i+\bar z_j)\big)\right\rangle
$$
在负实半轴以外无零点，由[两个独立荷源 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)取实部为正的平方根即可。它是阶至多 $1/2$ 的整函数，$P(0)=1$，故为 $1+\lambda x$、$\lambda>0$ 的有限或收敛无穷乘积。系数对数凹给
$$
          K_{m+1}K_{m-1}\le ((m+1)/m)^2 K_m^2,\qquad m\ge1 .     \tag{3}
$$
在 (2) 取 $m=0$，因 $L_0=0$ 得 (1) 的首步。再由 (3) 归纳即可。一般图由正强度、正半径逼近。所有计算只对带编号的腿，故各位置允许重合。

## 同一条桥末图上的磁能量

沿用[两次时间切口](../stair/energy.md#两次时间标记与一条额外的桥)的实际桥 $\mu_{wf}$、位置 $I_t$、寿命 $\tau$、占时 $T_i$、末图平方半径 $q_*$ 及末图磁二点 $G_*$，置
$$
       P_{ij}=\int d\mu_{wf}\int_{0<t<s<\tau}
                   \mathbf1_{\{I_t=i,I_s=j\}}G_*(i,j)\,dt\,ds .
$$
则有
$$
       L_3(w,f)=\tfrac92(P_{ij}+P_{ji}),\qquad
       P_{ij}+P_{ji}\lesssim K_2 D(w,f).
$$
事实上切成 $w\to i,\ i\to j,\ j\to f$，另有末图的一条 $i\to j$。在 $L_3$ 的配对中 $w,f$ 不可互配，且 $i,j$ 各自内部不可配。指定 $w$ 接到 $i$ 后，$f$ 必接 $j$，合计 $3^2\cdot2!$ 种标号。每种两根外腿的方向各付 $1/2$，两条中段的方向内积都为一。此处使用[指定配对的实际时间](../tensor/cut.md#原格点恒等式)，方向内积以 $\mathbf S$ 的规范计算。$i=j$ 时也保留两处切口的身份。

因此对任意非负权 $a$ 有
$$
 \boxed{\qquad
     \int G_*(aT,aT)\,d\mu_{wf}
            \lesssim \sum_{i,j} a_i G(w,i)
                    \langle z_i^2\bar z_j^2\rangle a_j G(j,f) .
          \qquad}                                                 \tag{4}
$$
确实对两个时间次序求和，$D$ 中的两项贡献相同。也可把 $a_ia_j$ 改成任意逐项非负对称表。整个论证保留的是两次序之和，此处尚未在单独的 $P_{ij}$ 上删掉 $D$ 的第二项。

## 末图半径的负幂

设原图为单位球面，各点边强和至多 $J_0$。那么 (4) 左边的 $T_i$ 可换为
$$
        T_i q_{*,i}^{-\epsilon},\qquad
                         0<\epsilon<N/4,                            \tag{5}
$$
常数另依赖 $N,J_0,\epsilon$。因而也可用 $T_i(1+\log(1/q_{*,i}))^p$，$p$ 为任意固定非负数。

确实按[空槽的分配](../stair/energy.md#停留时间可带对数权)，将末图 $G_*$ 开成第四条链，再看完整配对。在点 $i$ 给定接合数 $d_i$，仅空槽已给出参数为 $(N/2,d_i)$ 的 Beta 比例，$d_i=0$ 时恒为一。原末图的 $q_{*,i}$ 不小于此比例。其 $-2\epsilon$ 次矩为
$$
       \frac{\Gamma(N/2-2\epsilon)\Gamma(N/2+d_i)}
            {\Gamma(N/2)\Gamma(N/2+d_i-2\epsilon)}
                  \le C(1+d_i)^{2\epsilon}.
$$
两处用 Cauchy，因此 $q_{*,i}^{-\epsilon}q_{*,j}^{-\epsilon}$ 按完整配对的代价至多 $C\exp(d_i+d_j)$。在 $i,j$ 各把平方半径乘 $\mathrm e$，重合时乘两次，配对权恰吸收此指数因子。改动位置的全部作用之和一致有界，故真空配分的比也有常数上界。由放大图上的 (4) 的逐对证明，只须把放大图的 $K_2,G(w,i),G(j,f)$ 及另一方向的相应量分别和原图比较。

### 在非负平面表中放大一颗星

以下说明所需的放大比较不依赖振幅格条件。给定各点平面外的全部坐标，平面角的条件积分为普通零场圆周图。积分以前的边作用分成余色的点积和非负角强度乘角差余弦。把某一星的平方半径放大固定倍数时，在单位球面变量上比较，余色作用的改变量有常数界，标签的显式半径改动也有常数界。角积分中每张待比较的平衡表的分子都是非负的。故只需在余色固定时上控角表的**未归一**积分。

记被放大的点为 $o$，暂将其所有角边强度乘 $t$，其中 $1\le t\le \mathrm e$。用 $\zeta_x=e^{\mathrm i\theta_x}$，以圆括号表示删去点 $o$ 后的归一化角期望，记
$$
           V=\tfrac12\sum_{l\sim o}J^{\rm ang}_{ol}\,\zeta_l,
            \qquad v=(|V|^2)\lesssim_{J_0}1 .
$$
若两端表在 $o$ 有 $d$ 根同号腿，在 $b$ 有相反的 $d$ 根，必要时整体共轭。积分 $o$ 后，除去与 $t$ 无关的因子，所得为
$$
        \sum_{l\ge0}\frac{t^{d+2l}}{(l+d)!l!}\,M_l,\qquad
        M_l=(\bar\zeta_b^{\,d} V^{l+d}\bar V^l).
$$
有 $M_1\lesssim_d v M_0$，只须把 $\bar V$ 与真空作一次多标签交换。相同点的两端表视为 $d=0$。

若放大的星心不是两端，则此处只需两根普通腿 $a,b$。取 $d=0$，改用
$$
                 M_l=(\zeta_a\bar\zeta_b V^l\bar V^l).
$$
一次六腿交换 $\bar V$ 与真空，若它接 $V$，给 $v M_1$。若接 $\zeta_a$，余下 $V^2\bar V\bar\zeta_b$ 再对 $\bar V$ 交换，给 $C v(V\bar\zeta_b)$。所以
$$
       M_2\lesssim v M_1+v(\zeta_a\bar V)(V\bar\zeta_b)
                   \lesssim v M_1 .
$$
末步对 $(\zeta_a\bar V)(V\bar\zeta_b)$ 用[四标签交换](../../large-charge/labelexchange.md#三角不等式)得到上界 $C(M_1+vM_0)$，再用圆周 Ginibre 于 $\cos(\theta_a-\theta_b)$ 与 $|V|^2$ 得 $vM_0\le M_1$。交换式可先对窗逐点计算，再按全部系数非负求和。

两种情形下
$$
                 P(x)=\sum_{l\ge0}\frac{x^l M_l}{(l+d)!l!}
$$
的根全在负实半轴或零。事实上保留原有的 $d$ 枚 $\bar\zeta_b$ 标签，或另一个情形的 $\zeta_a,\bar\zeta_b$，其余源取 $\sqrt x(V+\bar V)$。所得为 $x^{d/2}P(x)$，用标签微分以后的平面稳定性即可。$P$ 仍是阶至多 $1/2$ 的整函数，若恒零则无需比较。可先给删点图添小正边及给 $V$ 加小正窗，使所有 $M_l$ 严格正。

记 $p_l=M_l/((l+d)!l!)$，由实负根乘积的 Newton 不等式，$(l+1)p_{l+1}/p_l$ 随 $l$ 不增。也可在有限乘积上对 $l$ 次导数用对数凹性后取极限。第一种情形由 $M_1$ 的界从 $l=0$ 起统一有界，第二种由 $M_2$ 的界从 $l=1$ 起统一有界。故两种情形都有
$$
                t^d P(t^2)\lesssim_{d,J_0} P(1)
                             \qquad(1\le t\le\mathrm e).
$$
取回可能的零值，再按余色积分即得所需的两种比较。对两颗星依次使用，星强和始终只变固定倍，证明 (5)。这里对高于一的荷只放大了它自身的端点，对单荷则允许放大任意星。

## 单独的访问次序

取 $w=\delta_x,\ f=\delta_y$。令 $P^{(m)}_{ij}(x,y)$ 为接成 $x$ 到 $i$、$m-1$ 条 $i$ 到 $j$ 和 $j$ 到 $y$ 的一份指定配对质量，单位仍如 (4)。那里的 $P_{ij}$ 即 $m=3$。有
$$
 \boxed{\begin{aligned}
 P^{(m)}_{ij}(x,y)\lesssim_m K_{m-1}\big[
    &G(x,i)G(j,y)\\
    &+\min\{G(x,j)G(i,y),\,G(x,y)G(i,j)\}\big].
 \end{aligned}}                                                    \tag{6}
$$
确实 (1) 给最小值中的第一项。另取 $z_x\bar z_i^m z_j^m\bar z_y$，此表也包含所选配对。将 $z_x$ 与真空交换，若抽到 $\bar z_y$ 则上界付 $C_m G(x,y)K_m$，若抽到 $\bar z_i$ 则再抽 $\bar z_y$，只能付 $C_m G(x,i)G(j,y)K_{m-1}$。用 $K_m\le C_m G(i,j)K_{m-1}$ 即得 (6)。

在三维最近邻原图的[偶周期磁化率端点](../../continuity/endpoint.md)，先送热力学极限。记
$$
     r(a,b)=1\vee |a-b|_\infty,\quad
     X_l=\sum_{|h|_\infty\le l}G(0,h),\quad
     U(a,b)=X_{r(a,b)}/r(a,b)^3 .
$$
则不需另加倍增假设就有
$$
          P^{(m)}_{ij}(x,y)
                 \lesssim_m K_{m-1}U(x,i)U(j,y).                    \tag{7}
$$
此处只须对有限配对积分取极限，或把左边先读成有限步数的下界再逐步放开。由[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)及轴向单调性，凡 $r(c,d)\ge r(a,b)/2$，均有 $G(c,d)\lesssim U(a,b)$。设 $r(x,i)=l\ge l'=r(j,y)$，另一种次序交换两对即可。边 $xj,ij$ 之中至少一条长达 $l/2$，$xy,iy$ 中同样。若两条长边已经组成 (6) 最小值中的一份配对，就已足够。若它们都经过 $x$，则 $ij,iy$ 中至少一条长达 $l'/2$，取它与经过 $x$ 的另一条不共点长边。若都经过 $i$，则改用 $xj,xy$。这里共点只按四个编号判断，实际位置可以重复。于是 (6) 至多给 (7) 的右侧。

两式可以对 $x,y$ 先逐点计算再按非负窗求和。(7) 的左边还可带 (5) 的权，取固定度数时直接用[指定配对的边重数 (2)](edgecount.md#结论)和空槽估计即可，不需交换访问的次序。
