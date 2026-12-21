# 只在原点加一个单侧源的热响应

沿用[单点高次球谐](point.md)的模型。给定 $0<\alpha<\theta$，$m_*(\alpha)>0$，取任意**有限**的实际键集 $S$，允许包含任意大的原点邻域。保留 $S$ 内的逆温为 $\alpha$，在外部把所有耦合一起从 $\alpha$ 增至 $\theta$。令 $K_{S^{\mathrm c}}$ 为外部的格边副本总数。

在边长 $n$ 的偶环面加齐次场 $hX$，再选择是否在原点加
$$
                  e^R z_0,\qquad z=X+\mathrm iY ,
$$
这里写的是指数中的项。普通图期望记为 $\mathbb E$，加了该项的图期望记为 $\mathbb E_R$。都用[平面定向展开](point.md#搬运一张给定的标签表)。新项给出任意数量 $Q$ 的同号标签，系数为 $e^{RQ}/Q!$，归一后的图律是实际概率。以下为研究推导，待复核。

## 外部任意远也成立的等式

$\nu_\beta$ 表示齐次场选择的零场平移遍历态。把 $\nu_\theta$ 按
$$
                   \exp\left((\alpha-\theta)\sum_{g\in S} C_g\right)
$$
重权并归一，所得概率为 $\nu_{\theta;S}$。则
$$
\begin{aligned}
 I_R(S)&=\lim_{h\downarrow0}\lim_{n\to\infty}
   \int_\alpha^\theta
     (\mathbb E K_{S^{\mathrm c}}-\mathbb E_R K_{S^{\mathrm c}})
                                 \frac{d\beta}{\beta}\\
 &=\log\nu_\alpha(\exp(e^R z_0))
                 -\log\nu_{\theta;S}(\exp(e^R z_0)).
\end{aligned}                                                       \tag{1}
$$
先在有限图积分，配分对数的导数即相应的副本数期望除以 $\beta$。固定 $S,R$，两个端点都只需对齐次场施加固定有限改动，故由[正场极限](../../continuity/face.md#极限和范围)可传入。复源的归一化配分比至少为一，因不选标签给一，其余项积分非负。

若 $m_*(\theta)=0$，则 $\nu_{\theta;S}$ 在共同正交群下不变，(1) 末项恒零。故
$$
                \boxed{\quad I_R(S)=I_R(\varnothing)
                    =\log\nu_\alpha(\exp(e^R z_0))\asymp R^3 .
                          \quad}                                  \tag{2}
$$
用了[整函数增长式 (3)](point.md#单点全纯源)。常数与 $S$ 无关。每个 $R$ 都可以重新选择 $S$，例如把距原点 $\exp(R^2)$ 内的全部键固定在 $\alpha$，再按 (1) 的次序取极限。这里改动了积分中途的图，不能直接从 $I_R(\varnothing)$ 的被积函数扣去这些键。若能从任一有序 $\alpha$ 出发，对所要比较的 $\theta$ 找到一列 $R\to\infty$ 和 $S_R$ 使 $I_R(S_R)=o(R^3)$，就能传递有序。事实上只要有一组 $R,S$ 严格小于 (2) 中间的精确值也够。

## 齐次变温下单点源附近的正响应

现在取 $S=\varnothing$，不要求 $\theta$ 无序。令 $D_r$ 为从 $[-r,r]^3$ 到外面的所有边，$K_{D_r}$ 为对应的副本数。在 $\alpha$ 所在有序分支内取非退化的紧区间 $J\subset [\alpha,\theta]$，这样的区间由[连续性](../../continuity/sphere.md)存在。则有 $c,\epsilon_0>0$，使 $0<\epsilon\le\epsilon_0$ 固定、$R$ 充分大时
$$
 \boxed{\quad
    \lim_{h\downarrow0}\lim_{n\to\infty}
       \int_\alpha^\theta\sum_{0\le r<\epsilon R}
           (\mathbb E_R K_{D_r}-\mathbb E K_{D_r})
                         \frac{d\beta}{\beta}
                       \ge c\epsilon R^3 .
       \quad}                                                       \tag{3}
$$
这个符号与 (2) 中所需的总亏损相反。

事实上每份图在 $D_r$ 上的定向流绝对值至少为 $Q$ 减去内盒中的普通场腿总数，直接把逐点的两荷平衡相加即可。对固定 $R,r$，每个内点的普通场腿数的期望至多为 $h\exp(e^R)$，这是对该点普通场求导，再用有界自旋和归一化下界。故固定 $r,R$ 时，
$$
   \lim_{h\downarrow0}\lim_{n\to\infty}
       (\mathbb E_R K_{D_r}-\mathbb E K_{D_r})
    \ge \partial_R \log\nu_\beta(\exp(e^R z_0))
                                      -6\theta(2r+1)^2 .
$$
这里左端和 $\mathbb E_R Q$ 的极限存在，因又分别是对固定边和对数源强的局部导数，分子可用有界局部插入计算，分母至少为一。整个固定 $R,r$ 表达式也有与 $\beta\in[\alpha,\theta]$、体积和小正场无关的界，所以可对 (3) 的局部项交换积分与极限。

上式右侧首项在全区间非负，在 $J$ 上至少为 $c_J R^2$。后者用[单点高次球谐](point.md)式 (1)–(3)，其中 $m_*$ 在 $J$ 上有统一正下界，故各比较常数可统一。于是右端对 $\beta$ 积分、对 $r$ 求和后至少为 $c'_J\epsilon R^3-C\epsilon^3 R^3$，取 $\epsilon_0$ 足够小即证 (3)。

两种改动区分如下。若目标温度无序，真实齐次变温时，(2) 与 (3) 要求 $\epsilon R$ 以外的亏损超过 (2) 的值至少 $c\epsilon R^3$。若把内区键一直固定，则不管选多大内区，整个外部按新图计算的净亏损都须恰等于 (2) 的值。两者尚未给出外部亏损的单侧上界。
