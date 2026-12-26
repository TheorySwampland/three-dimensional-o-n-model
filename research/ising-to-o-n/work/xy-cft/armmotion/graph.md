# 物理网上严格类空图的传播

**研究推导，待复核。** 取[轴向模群得到的物理网](boost.md) $\mathcal F$。只需平移协变、可加性和[水平投影 (1)](boost.md#水平投影与物理网)。以下给 [Ising 的图面传播条件](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Propagation.lean#L15)在每一磁聚点上的证明。

设 $f:\mathbb R^2\to\mathbb R$ 的 Lipschitz 常数 $\kappa<1$，$\Sigma$ 为图 $\{(f(x),x)\}$。对任意物理空间上的冯诺依曼代数 $\mathcal A$，记
$$
       V_{\mathcal A}
           =\bigcup\{V:\ V\text{ 时空开集},\,
                                  \mathcal F(V)\subset\mathcal A\}.
$$
由可加性，$\mathcal F(V_{\mathcal A})\subset\mathcal A$。给定 $p=(t,x)$，若 $\Sigma$ 上所有与 $p$ 因果相连的点都在 $V_{\mathcal A}$ 中，则
$$
                         \boxed{\qquad p\in V_{\mathcal A}.\qquad}  \tag{1}
$$

只证 $t>f(x)$，另一侧把时间次序反过来即可；等号时条件已含结论。取
$$
        C=\{(s,y): f(y)\le s\le t-|x-y|\}.
$$
其空间半径至多 $(t-f(x))/(1-\kappa)$，故 $C$ 紧。若 $C\setminus V_{\mathcal A}$ 非空，取其中时间最早的一点 $(s_0,y_0)$。它不在图上，故 $s_0> f(y_0)$。选 $0<d<(s_0-f(y_0))/(1+\kappa)$。在 $s_0-d$ 时刻，闭盘 $\overline B(y_0,d)$ 上的每一点仍在 $C$ 中，故均在 $V_{\mathcal A}$ 中。由开性，某 $r>d$ 的同心稍大盘也在该时刻的 $V_{\mathcal A}$ 内。因此
$$
                \alpha_{s_0-d}(\mathcal R(B(y_0,r)))
                         \subset\mathcal F(V_{\mathcal A})
                         \subset\mathcal A .
$$
由水平投影，该开盘的时空发展代数也包含于 $\mathcal A$。它包含 $(s_0,y_0)$ 的一个邻域，与选取矛盾。由此得 (1)。

特别若开集 $U$ 在 $\Sigma$ 上的因果影全部落在时空开集 $V$ 内，则 $\mathcal F(U)\subset\mathcal F(V)$。实际使用时也允许落在不同开集之并中，只须相应的局域代数都包含在给定的 $\mathcal A$ 内。取 $\mathcal A$ 为某些互相接触片的并代数时，仍须单独证明缝上的点局部可读。对任一整体推进、平移、镜像后的图及影子，用[物理协变性](boost.md#从一只真楔沿整个外部传播)即得同一结论。
