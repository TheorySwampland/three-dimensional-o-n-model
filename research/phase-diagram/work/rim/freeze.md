# 依次把一个连通集的自旋钉在纵轴两端

研究推导，待复核。接[整星的剥腿](../enhancement/peel.md)和[硬钉两号](pin.md#钉一根绝对坐标)。有限各向同性四分量单位球面图，正键强在固定正紧段，度数有界，$h_j X_j$ 的场任意非负。在所用有限点集 $S$ 上假定 $h_j\le H$。令
$$
       F=\prod_j X_j^{k_j},\qquad B_j=\operatorname{Cov}(F,X_j^2).
$$
$k_j$ 为任意非负整数。对 $I\subset S$，令 $\mu_I$ 保持原来的作用，只把 $I$ 的先验改为纵轴上 $\pm1$ 等概率，**符号仍参与作用和取样**。以上标 $I$ 表在这张图上计算，$M_I=\mu_I F$。则有
$$
 \boxed{\quad
   0\le M_S-M_\varnothing+
        \sum_{\substack{ij\ \text{真边}\\i,j\in S}}
                \operatorname{Cov}_{\mu_S}(F,X_iX_j)
        \le C^{|S|}\prod_{i\in S}(1+k_i)^{5/2}
                              \max_{i\in S} B_i .
       \quad}                                                       \tag{1}
$$
这里每项非负。$S$ 本身不需连通，若连通且 $o\in S$，可将最大值换成 $B_o$，只改 $C$。确实残余横轴等价给 $B_i=\frac32\operatorname{Cov}(F,|P_i|^2)$，且[半径邻点比较](neighbor.md#半径)只用全表格序和 $E[F\mid(|P_l|^2)]$ 递增，后者对这里的 $F$ 仍由圆周 Ginibre 成立。

## 单点费用和端点导数

固定一批已有的钉点 $I$，另允许在未钉点加 $t_j X_j^2$，$0\le t_j\le1$。以下两式均在上述额外项保留时成立。取 $i\in S\setminus I$，有
$$
 \begin{aligned}
   0\le M_{I\cup\{i\}}-M_I
                      &\le C(1+k_i)^{3/2} B_i^I,\\
   0\le\sum_j J_{ij}\operatorname{Cov}_{\mu_{I\cup\{i\}}}(F,X_iX_j)
                      &\le C(1+k_i)^{5/2} B_i^I .
 \end{aligned}                                                       \tag{2}
$$
钉后 $t_i$ 项为常数。写出[剥腿的端点估计](../enhancement/peel.md#先到含场轴再只补很短的横向长度)在此处所需的改变。

第一，固定另一个未钉点 $j$ 的 $b=X_j^2$ 后，仍可绕 $X$ 转动，只在 $j$ 取 $(\sigma\sqrt b,0,\sqrt{1-b},0)$。既有钉点不变。第一圆周的所有两号硬钉可同时用正的 $\cos 2\theta$ 作用趋于无穷实现。在未钉点，$t_j X_j^2$ 也在活动读数的正锥内。故[剥腿 (2)](../enhancement/peel.md#任意实坐标字的条件协方差与剥腿)对任意纵向实单项式仍成立，已钉点删去 $X_j^2$ 则是恒等式。特别地在同一点的两个重复标签可从 $E[F_0 X_j^2 M]$ 删去而不降低这个上界，$F_0,M$ 都是其它实单项式，也允许含 $j$。这是因为给定 $b$ 后 $F_0 M$ 的条件均值非负。

第二，在 $i$ 处取 $(\sigma\sqrt u,0,\sqrt v,0)$，$0\le u,v\le1$，$\sigma$ 仍以公平号为先验。记配分和均值为 $Z(u,v),G(u,v)$。该页的 $Z^2\partial_u G,-Z^2\partial_v G$ 仍有非负幂级数。对第一式，外腿直接求导项变为 $k_i G/(2u)$，乘配分平方后用单份角正性。$t_i$ 项抵消于均值，配分另乘 $e^{t_i u}$。实矩形上的配分比仍有一致上下界。写 $F=X_i^{k_i}F_0$，在删去 $i$ 的图上取
$$
 L=h_i+\sum_j J_{ij}X_j,\qquad
 N(u)=\frac{Z(u,0)}{Z(0,0)}[G(u,0)-G(0,0)] .
$$
$k_i=0$ 时 $e^{-t_i u}N(u)$ 是该页 $C_{2n}$ 的级数。$k_i>0$ 时 $G(0,0)=0$，并有
$$
 e^{-t_i u}N(u)
       =\sum_{\substack{m\ge0\\m\equiv k_i\ (2)}}
                    \frac{E[F_0 L^m]}{m!}u^{(m+k_i)/2}.
$$
对后一式使用[剥腿 (3)](../enhancement/peel.md#任意实坐标字的条件协方差与剥腿)的 $T_m$ 版本，$F_0$ 始终保留。上段已说明删腿后仍是上界。故两种情形都有 $N'(1)\le C(1+k_i)N(1)$。不读 $F_0$ 的次数。

第三，令 $\phi(a)=G(a,1-a)$，$a=X_i^2$。由上面的非负性及配分比较，
$$
 \begin{aligned}
 G(1,0)-G(0,0)&\le C[G(1,0)-G(1/4,0)],\\
 0\le G(u,0)-G(u,\delta)&\le C\delta[G(u,0)-G(u,3/4)]
                        \qquad(0\le\delta\le1/4).
 \end{aligned}
$$
这是分别对 $\partial_u G$ 和 $-\partial_v G$ 的未归一递增式分段积分。又 $N$ 的系数非负，$Z(u,0)$ 不减，故
$$
  \sup_{0\le u\le1}\partial_u G(u,0)
       \le C(1+k_i)[G(1,0)-G(0,0)] .
$$
先在 $v=0$ 上把 $u$ 从一退到 $1-\delta$，再用第二行补到 $v=\delta$，即得
$$
     \phi(1)-\phi(1-\delta)
                 \le C(1+k_i)\delta[\phi(1)-\phi(1/4)].
$$
取 $\delta=c/(1+k_i)$ 足够小。$a$ 的边缘与 $\operatorname{Beta}(1/2,3/2)$ 一致可比，所以比较 $a\ge1-\delta$ 和 $a\le1/4$ 给出
$$
            \phi(1)-\phi(1/4)\le C(1+k_i)^{3/2} B_i^I .
$$
又 $\phi(1/4)-M_I\le C B_i^I$ 由单调和[阈值积分](pin.md#一次纵向响应的曲率)。$M_{I\cup\{i\}}=\phi(1)$，故 (2) 第一式成立。对于第二式，端点处
$$
 2\partial_u G(1,0)
   = k_i M_{I\cup\{i\}}+
      h_i\operatorname{Cov}_{\mu_{I\cup\{i\}}}(F,X_i)
       +\sum_j J_{ij}\operatorname{Cov}_{\mu_{I\cup\{i\}}}(F,X_iX_j).
$$
各项非负。代入刚才的上界即得。

## 先在另一个点加有限的二次项

以下从无额外 $t$ 开始。对 $i,j$ 不同且均未钉，以 $+j$ 记在 $j$ 增加 $X_j^2$ 到指数。则
$$
   e^{-1}B_j^I\le M_{I,+j}-M_I\le e B_j^I,\qquad
             B_i^{I,+j}\le e(B_i^I+B_j^I).                         \tag{3}
$$
前一式用 $\operatorname{Cov}_{\mu_I}(F,e^{X_j^2})$ 除以 $\mu_I e^{X_j^2}$。按 (2) 证明中给定 $X_j^2$ 的单调性，指数的斜率在 $[1,e]$ 即够。后一式先取
$$
 B_i^{I,+j}\le
          \operatorname{Cov}_{\mu_I}(F,X_i^2 e^{X_j^2}) .
$$
这是改权的商法则，减去的项为非负，分母至少一。对每个 $X_i^2 X_j^{2n}$ 依次剥掉 $j$ 的 $n$ 对，费用至多 $B_i^I+n B_j^I$，求和证 (3)。

现在先钉 $i$ 后对 $j$ 试验，
$$
 \begin{aligned}
 B_j^{I\cup\{i\}}/e
  &\le M_{I\cup\{i\},+j}-M_{I\cup\{i\}}\\
  &\le [M_{I\cup\{i\},+j}-M_{I,+j}]+[M_{I,+j}-M_I]\\
  &\le C(1+k_i)^{3/2}(B_i^I+B_j^I).
 \end{aligned}                                                       \tag{4}
$$
末行分别用了 (2)、(3)。逐次用 (4) 控制所有尚未钉住位置的最大 $B$，再逐次用 (2) 第一式累加，得到 (1) 的均值差项。对一条 $ij$ 边可重排钉点次序，最后才钉 $i$，以 (2) 第二式收这条边，前面仍用 (4)。钉完后的图与次序无关。边强有正底，边数至多为度界乘 $|S|$，故这些费用可并入 (1) 的常数。
