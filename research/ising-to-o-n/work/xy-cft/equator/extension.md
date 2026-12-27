# 球面常数在真实长度上的 Lipschitz 延拓

**研究推导，待复核。** 在三维临界自由 XY 的磁聚点集 $K$ 上，记 $F$ 为伸缩不动子集，$m$ 为[连续角势](../secant/continuity.md)。对[原格绝对长度的任一有限极限段](length.md#对任何有界长度的晚期访问) $\gamma:[0,L]\to K$，记 $E=\gamma^{-1}(F)$。存在一个与访问无关的连续实函数 $\mathcal J$，满足
$$
 \boxed{\begin{aligned}
       \mathcal J(P)&=m(P)\qquad(P\in F),\\
       |\mathcal J(\gamma(u))-\mathcal J(\gamma(v))|
                       &\le C |u-v|,\\
         (\mathcal J\circ\gamma)'(u)&=0
                   \qquad\text{在 }E\text{ 的几乎处处}.
 \end{aligned}}                                                      \tag{1}
$$
不要求 $E$ 是区间。第二行在所有时刻成立，第三行只要求不动时刻。$\mathcal J$ 在非不动聚点无需与角势相同。

## 用局部点均值读取强源的有限部

取 $K$ 上光滑磁坐标的实函数 $h=h(Q)$，在 $F$ 上为磁维数，值域在 $[.45,.8]$。具体用两枚非负光滑紧支窗，彼此距离大于二，逆解它们在单位距离定标下的二点
$\iint f_1(x)f_2(y)|x-y|^{-2h}dx\,dy$。该函数严格递减，逆函数在 $[1/2,3/4]$ 对应的值域附近光滑，向其余部分作光滑截断。按[长度导数](length.md#对任何有界长度的晚期访问)，$h\circ\gamma$ 有共同 Lipschitz 上盖，且在 $E$ 上几乎处处
$$
               (h\circ\gamma)'(u)=-4\pi\lambda_{A_u}
$$
由[二点尺度响应](../isolation/insertion.md#单磁腿附近)给出。置 $d=3-h$，$\tau=1/d$。这里 $\tau$ 为源强的幂，原来真实绝对长度中的 $\nu$ 仍只作散度的包络指数。

固定一枚非负光滑单位积分窗 $\psi$ 于单位球内。对 $0<\sigma\le1$，置
$$
 \begin{aligned}
      w_\sigma(x)&=(1+\sigma |x|^2/4)^{-1},\qquad
       q_{\sigma,h}=w_\sigma^d,\qquad
       p_{\sigma,h}=\psi w_\sigma^{-h},\\
     M_Q(\sigma)&=\left.\partial_r
          \Lambda_Q(q_{\sigma,h}+r p_{\sigma,h})\right|_{r=0}.
 \end{aligned}                                                       \tag{2}
$$
对 $P\in F$，这正是[立体图中的点均值 (3)](../hitting/sphere.md#用球面齐次性固定一枚点) $M_P(\sigma)$。确实齐次球源经放大至 $T^\tau$、$T=\sigma^{-1/(2\tau)}$ 后，原欧氏图中每个 $x$ 处的均值等于 $w_\sigma(x)^h M_P(\sigma)$，与 $p_{\sigma,h}$ 积分消去这个权。选中央窗使 (2) 在全部 $K$ 上只需普通对数配分微分。

先把 $h$ 看成独立实参数。用[真实曲线上的范数](density.md)，$M_Q(\sigma)$ 在 $\sigma=0$ 有光滑右延拓，且存在 $b_j$ 使
$$
      \left\|M(\sigma)-\sum_{j=0}^N b_j\sigma^j\right\|_\gamma
                              \le C_N \sigma^{N+1}.                 \tag{3}
$$
同一式允许任意固定次 $h$ 微分，$\sigma$ 微分则相应扣幂。说明这一点。把 $q_{\sigma,h}$ 截在 $B_l$ 中，所得为 $M_l(\sigma)$。在 $0\le\sigma\le c/l^2$，(2) 所用的源在 $B_{2l}$ 有共同正下界，$r$ 可取 $[0,1]$。由[远处换源 (2)](density.md#结论)，
$$
   \|\partial_\sigma^j\partial_h^k(M_{2l}-M_l)(\sigma)\|_\gamma
                         \le C_{jk}e^{-c_{jk} l}.
$$
事实上参数区间归一后的各阶窗上盖及 (1) 所需的衰减常数都至多是 $l$ 的固定幂。任意中间截断也同理。对 $M_l$ 本身各阶界为 $C_{jk}l^{C_{jk}}$。对 $0<\sigma\le1$，用 $[\sigma/2,\sigma]$，$q_{\sigma,h}$ 和归一参数微分后的各窗有 $A(1+|x|)^{-4-\delta}$ 的上盖，可取 $\delta=1/5$，$A=C_{jk}\sigma^{-C_{jk}}$。因为 $2d\ge4.4$，$h$ 微分带来的对数也能吸收。因此若 $\sigma l^2\le c$，有
$$
       \|\partial_\sigma^j\partial_h^k(M-M_l)(\sigma)\|_\gamma
                         \le C_{jk}\sigma^{-C_{jk}} e^{-c_{jk} l}.
$$
先在 $\sigma=0$ 作截断差的二进和得到各系数 $b_j$，再取 $l=C_N'\log(e/\sigma)$，对 $M_l$ 用 Taylor 式到多一阶，余下的对数由多取的一阶吸收，得 (3)。常数 $C_N'$ 可依赖所需导数阶。最后将参数改回 $h(Q)$，(3) 保留，因比较两个时刻时可先固定 $h$，再用一次 $h$ 导数估计及 $h\circ\gamma$ 的共同上盖。

## 从积分定义延拓

记 $V=2\pi^2$。定义
$$
 \begin{aligned}
   \widehat F_Q(T)
       &=\Lambda_Q(q_{1,h})
                  + V\int_1^T t^{3\tau-1} M_Q(t^{-2\tau})\,dt ,
                      \qquad T\ge1,\\
   \mathcal J(Q)
       &=-\Lambda_Q(q_{1,h})+\frac V\tau (b_0/3+b_1)\\
       &\hspace{11mm}
           -\frac{V}{2\tau}\int_0^1
                     [M_Q(\sigma)-b_0-b_1\sigma]\sigma^{-5/2}\,d\sigma .
 \end{aligned}                                                       \tag{4}
$$
$b_j$ 在此取 $Q$ 自身的参数。由 (3) 可按整个 $\|\cdot\|_\gamma$ 积分，给出 (1) 第二行及 $K$ 上的连续性。改变积分变量就有
$$
     \widehat F_Q(T)
           =\frac V\tau\left(\tfrac13 b_0 T^{3\tau}
                                  +b_1 T^\tau\right)-\mathcal J(Q)
                                                     +E_Q(T),
       \qquad
       \|E(T)\|_\gamma\le C T^{-\tau_*}(1+\log T),                 \tag{5}
$$
其中 $\tau_*=\min_{[.45,.8]} (3-h)^{-1}>0$。带对数的部分只来自积分端点 $T^{-2\tau}$ 在两个时刻的变化。可先把 $h$ 作为独立参数对尾部微分。

对 $P\in F$，由[球面压强 (3)](../hitting/sphere.md#用球面齐次性固定一枚点)有 $\widehat F_P(T)=F_P(T)=\log E_P e^{T\widehat X(1)}$。比较[强场有限部 (1)](../hitting/sphere.md#结论)和 (5)，再用[整圈两向极限 (1)](loop.md)，得 $\mathcal J(P)=-\mathcal F(P)=m(P)$。

## 确认不动时刻的导数

为区别在整个 $K$ 上的表达，记
$$
                     G_Q(T)=\Lambda_Q(Tq_{1,h}).
$$
对固定 $T$，$\widehat F(T),G(T)$ 都沿 $\gamma$ 为 Lipschitz 函数，后者用[体源代价 (1)](density.md#结论)。二者在 $E$ 相同，故在 $E$ 几乎处处导数相同。下面说明同样在这些时刻
$$
           (G_{\gamma(u)}(T))'=
                  \mathcal D_{A_u} F_{\gamma(u)}(T).                \tag{6}
$$
右边是[球面孔的扣除 (1)](../hitting/marginal.md)。这里 $A_u$ 取[真实长度的插入 (2)](length.md#对任何有界长度的晚期访问)，可预选下述全部试验所需的可数族。只须对正整数 $T$ 证明。

先把源截在 $B_N$，然后取展开中的第 $p$ 个普通矩。在 $S^3$ 上取 $p$ 枚两两互离的光滑窗，弱星趋于同一球窗 $\mathbf1_{B_N}$，上盖可依赖 $p,N$，在立体图中支撑于 $B_{2N}$。按[同一点的多个窗](../hitting/infinitesimal.md#用互离窗实现同一点的指数)可以逐枚构造。拉回欧氏图都乘 $w_1^{3-h}$。这些真实矩沿曲线有共同 Lipschitz 界，虽每一步互离但**不要求互离距离统一**。确实[体源微分 (8)](insertion.md#传到体源)在其证明中先逐阶给出 $C_N^{p+1}(p!)^\lambda$ 的绝对积分上盖乘各窗上确界，碰撞积分不使用窗的导数。窗权含 $h$ 的变化可先用固定 $h$ 再按普通偏导，或在固定支撑上用 $h$ 多项式逼近连同该偏导。这样 (2) 型真实长度插入可用于全部窗，按[坐标和参考二点的变换](../hitting/infinitesimal.md#用互离窗实现同一点的指数)，导数正好是各自球面扣除。

普通矩沿 $\gamma$ 逐点趋于同窗的矩。固定任一聚点，弱星收敛给出对应磁窗的二阶收敛，因为二点在紧图内局部可积，可用有限和简单张量作一阶积分逼近。普通 Wick 上盖给其余阶收敛。在 $E$ 上，球面扣除亦收敛，由[有界球面窗的统一孔误差 (3)](../hitting/infinitesimal.md#一致有界球面窗的孔)及取混合系数。共同 Lipschitz 界保证极限导数是原导数的弱星极限，故可以乘 $\mathbf1_E$ 再传递。确切地，对光滑测试先分部积分，然后用一阶可积的测试逼近，$\mathbf1_E$ 乘任意有界测试均可用。在 $E$ 上的候选极限由球面扣除逐点读出，以上盖和支配收敛识别。这个论证不要求 $E$ 为区间。

现在对同窗的普通矩按 $T^p/p!$ 求和。其导数用**同窗**的 $C_N^{p+1}(p!)^\lambda$，由体源微分的证明直接取得，无须保留前面各步的互离近似窗的高度。因 $\lambda<1$，可取任意固定 $T$。在 $E$ 上，所有球面响应的和按[共同逼近 (5)](../hitting/infinitesimal.md#用互离窗实现同一点的指数)的证明给出指数的球面响应。相除得到对数配分的导数。最后送 $N\to\infty$。按[体源代价及参数微分 (1)](density.md#结论)，沿曲线的 Lipschitz 界对这个截断一致，虽可依赖 $T$。球面窗弱星趋于一，故 $E$ 上的响应按相同孔估计收敛。再乘 $\mathbf1_E$ 作弱星传递即得 (6)。

## 三个固定场强后取极限

置
$$
         \sum_{i=0}^2 l_i(h)z^i=
                \frac{(z-2^\tau)(z-2^{3\tau})}
                            {(1-2^\tau)(1-2^{3\tau})}.
$$
由 (5)，
$$
        \left\|\mathcal J+\sum_{i=0}^2 l_i(h)\widehat F(2^iT)\right\|_\gamma
                                     \le C T^{-\tau_*}(1+\log T).
$$
在 $E$ 上取导时，(6) 和 $h$ 的导数给出的组合恰是[三份场强的零导数逼近](../hitting/infinitesimal.md#在三份场强上同时消去发散项)，故对共同有界的 $A_u$ 趋于零。取整数 $T\to\infty$，(1) 第三行得证。

(1) 的关键是 (5) 中的余项还控制**曲线上的 Lipschitz 常数**。如果只在不动场集上一致逼近函数值并逼近形式响应，未必能排除经过无穷多段非不动过渡时发生的奇异下降。
