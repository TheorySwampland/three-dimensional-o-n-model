# 真质量尺度上一对固定倍率的比较

**研究推导，待复核。** 记 $R=m(\beta)^{-1}\to\infty$，$n=\lfloor R/8\rfloor$，$g(k)=G_\beta(ke_t)$，$H_k=\sum_{x_t=k}G_\beta(x)$，$a=\lim e^{mk}H_k$，$\chi=\sum_x G_\beta(x)$。本页只讨论热图自身，全部读数都不需用临界磁单位。没有证明所有真实自由 XY 都满足下文的 (2)。[格点 Green 函数混合](example.md)说明原子与反射性质本身允许违反 (2)。

## 下限和可用的上界

对每个 $d>0$ 及 $k\ge dR$，
$$
  H_k\le C_d k^2g(k),\quad
  g(k)\ge c_d a k^{-2} e^{-mk},\quad
  \sum_{j\ge k}H_j\ge c_d R a e^{-mk}.                              \tag{1}
$$
第一式用[横向方壳](midpoint.md#多远以后无需再测)，其余两式用原子。特别地，任意固定厚度的指数尺度立方环带在同温磁化率中的比例至少为常数乘 $R a/\chi$。即取 $0<c<C$，$cR\le|x|_\infty\le CR$ 时，点积至少为 $g(\lceil 3 CR\rceil)\gtrsim_C a/R^2$。

下列三个量的有界性等价。
$$
          \boxed{\quad
               \frac{g(n)}{g(\lfloor3R\rfloor)},\qquad
               \frac{g(n)}{g(2n)},\qquad
               \sup_{k\ge0}\frac{g(n+k)}{g(2n+k)}.
           \quad}                                                    \tag{2}
$$
后两项相同，因为 $\log g$ 凸。若第二项至多为 $C$，逐段支付 $C$ 至多 $25$ 次便到第一项。也可把第一项的 $3$ 换成任意大于 $1/8$ 的固定数。注意证明只将终点移远，并未把起点自由移近。

由 (1) 及 $g(n)\lesssim\chi/R^3$，
$$
                  \frac{g(n)}{g(\lfloor 3R\rfloor)}
                           \lesssim \frac{\chi}{R a}.                 \tag{3}
$$
若有与 $n$ 同阶的 $h<n$，$n-h\asymp R$，可将右端换为 $C H_h/a$，因该层 $|x_\perp|_1\le n-h$ 的每项至少为 $g(n)$。还可换为 $C H_h/H_{\lfloor3R\rfloor}$，由 (1) 即得。这些充分条件只测零横动量。反过来 (2) 只保证对每个 $1/8\le b<c$，$H_{\lfloor bR\rfloor}\asymp_{b,c} H_{\lfloor cR\rfloor}\asymp_{b,c}R^2g(n)$，取任意正比例的横向小片用相邻的较远倍数下盖即可。

## 双流开迹的实际损失

用[中点概率](midpoint.md) $p(r)=g(r)^2/g(2r)$。对于同一个 $\beta$，
$$
 \boxed{\qquad
       \log\frac{g(n)}{g(2n)}-mn
       =\tfrac12\sum_{j\ge1}2^{-j}
                          \log\frac{p(n)}{p(2^j n)} .
 \qquad}                                                            \tag{4}
$$
每项非负。这是将 $\log p(r)=2\log g(r)-\log g(2r)$ 代入，末项只剩轴向指数率。由 (1)，$p(2^j n)\gtrsim a/(2^j n)^2$，故尾部满足
$$
  \sum_{j\ge l}2^{-j}\log\frac{p(n)}{p(2^j n)}
         \lesssim 2^{-l}\bigg(1+l+\log^+\frac{n^2p(n)}{a}\bigg).
                                                                        \tag{5}
$$
因为 $p(n)\le1$、$a\ge1$，(2) 成立当且仅当 (4) 的和只取到 $2^j\le\log(2R)$ 时一致有界。特别地，只要在这些尺度有 $p(2^j n)\ge c\,2^{-qj}p(n)$，任一固定 $q$ 皆可。可以直接测试双流开迹在同温度加倍端距后的中点访问，省去了临界点比较。若 (2) 不成立，沿失败列对每个 $0<\alpha<1$ 都有
$$
     \max_{1\le 2^j\le\log(2R)}
        2^{-\alpha j}\log\frac{p(n)}{p(2^j n)}\longrightarrow\infty .
$$

还有一个只用一层距离的等价表述。以 $\lambda$ 表轴向单点的转移谱，$g(r)=\int v^r d\lambda(v)$。则 (2) 等价于存在固定 $B,c>0$，使
$$
      \int_{e^{-B/R}\le v\le e^{-m}} v^n\,d\lambda(v)
                                        \ge c g(n).
$$
事实上 $g(2n)/g(n)$ 是该加权概率下 $v^n$ 的均值。取 $B$ 足够大可使其余部分对均值的贡献任意小。有界 $B$ 只给出某个固定倍质量窗在**已传播的单点向量**中有正权，既不要求原子保留，也没有给出相对于 $\chi$ 或临界 $X_R$ 的比例。

## 与磁场的关系

若 (2) 成立，则用 $g(n)$ 作单位时，物理距离 $1/8$ 及以外的各固定有界壳上二点有一致正上下界。各半径小于 $1/8$ 的壳及原点仍须另控。若再有
$$
                       \chi\lesssim R^3g(n),                           \tag{6}
$$
则用 $\chi$ 替代[磁场极限](limit.md)中的 $X_R$ 可得到非零有隙磁场和[单位荷单流](../current/start.md#一条可直接使用的临界列)。实际上 (6) 本身已足够，由 $g(\lfloor n/2\rfloor)\lesssim\chi/R^3$ 和对数凸性推出 (2)，由整格几何尾给所有测试的矩紧性。保证临界磁单位可用还需要另一侧的 $\chi\gtrsim X_R$，例如可用[原单位中点概率判据](midpoint.md#一个判据和定量的余项)。不能把仅在 (2) 起点之后的相对上下界等同于 (6) 或这项临界比。
