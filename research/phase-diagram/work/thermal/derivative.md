# 有序分支内磁化对真实温度的导数

三维最近邻单位球面铁磁，任一固定整数 $N\ge2$，$J$ 是有序集中的任意紧区间。$p(\beta,h)$ 为每点压强，纵向场为 $hT$，$M(\beta,h)=\partial_h p$，$m(\beta)=M(\beta,0+)$。下列结果依赖[混合累积量](cascade.md)，为研究推导，待复核。

## 结论

在 $J$ 上，对任意 $0<\gamma<1/4$、$0<\eta<2/3$，
$$
       \boxed{\qquad m\in C^{1,\gamma}(J),\qquad
                              p(\cdot,0)\in C^{2,\eta}(J).\qquad}   \tag{1}
$$
具体地，取 $h=R^{-2}$，$R$ 充分大，$\epsilon>0$ 任意，
$$
 \boxed{\begin{aligned}
    |\partial_\beta M(\beta,h)-m'(\beta)|&\le C_\epsilon R^{-1/3+\epsilon},\\
     |\partial_\beta^2 M(\beta,h)|&\le C_\epsilon R^{1+\epsilon},\\
    |p_{\beta\beta}(\beta,h)-p_{\beta\beta}(\beta,0)|
                                     &\le C_\epsilon R^{-1+\epsilon},\\
     |p_{\beta\beta\beta}(\beta,h)|&\le C_\epsilon R^{1/2+\epsilon}.
 \end{aligned}}                                                     \tag{2}
$$
零场导数满足只用平移不变零场态的公式
$$
    \boxed{\qquad m m'=-\sum_{n\,\mathrm{二次幂}} \sqrt n\,K_0(U,X_n).
                                   \qquad}                          \tag{3}
$$
$U$ 为全图无向近邻点积和，$X_n=(\mathcal A_n-\mathcal A_{2n})/\sqrt n$ 为[不变块频带](cascade.md#记号与结论)。$K_0$ 是每点协方差在正场体极限后撤场的极限，下文[能量谱与固定窗](kernel.md)给出零场绝对可和的协方差解释。各频带在 (3) 中也按绝对值可和。

## 由频带相加

用[每个频带撤场](smooth.md#每个频带撤场的精度)的记号
$$
     S_h(n)=\mu_h |\overline s_{B_n}|^2,\qquad
      F_h(n)=S_h(n)-S_h(2n),\qquad F_h^+(n)=S_h(n)-M(\beta,h)^2 .
$$
每个固定 $n$ 和 $h>0$ 有 $\partial_\beta F_h(n)=2\sqrt n K_h(U,X_n)$，因为有限图的频带均值为 $V F_h(n)/2$，取体极限由[累积量的有限图比较](cascade.md#体量与有限图)给出。由该文 (3)、(4) 对任意 $0<b<5/6$，在 $n\le R$ 时
$$
 \begin{aligned}
      |\partial_\beta F_h(n)|&\le C_b n^{1/2-b},\\
      |\partial_\beta F_h(n)-2\sqrt n K_0(U,X_n)|
                                 &\le C_b\sqrt n R^{-b}.
 \end{aligned}
$$
固定 $n$ 撤场时函数值趋于 $F_0(n)$，导数一致收敛，故 $F_0(n)$ 可微，第二行中的极限就是其导数。在零场，
$$
                 m^2=1-\sum_n F_0(n)
$$
由定向态的遍历定理。取 $b>1/2$，则导数级数一致绝对收敛，$m$ 连续可微并得到 (3)。

取不超过 $R$ 的最大二次幂 $n_1$，
$$
       M(\beta,h)^2=1-\sum_{n<n_1}F_h(n)-F_h^+(n_1).
$$
末项的温度导数由[纵横谱导数 (7)](cascade.md#一份能量的起始值)及 $\int W_{n_1}d\lambda=n_1^{-3}$ 控制，至多 $C_\epsilon R^{-1/3+\epsilon}$。前面截断各档相对零场的导数差，以及零场所余尾项，均至多 $C_b R^{1/2-b}$。取 $b$ 充分靠近 $5/6$，用 $M-m=O(R^{-1})$ 及 $m$ 严格离开零，即得 (2) 首行。

## 比热和导数连续模

[混合累积量 (2)–(3)](cascade.md#记号与结论)中用两份 $U$，由 $K_h(U,U)=p_{\beta\beta}(\beta,h)$ 和 $\partial_h K_h(U,U)=\partial_\beta^2 M$ 得到 (2) 第二、三行。撤场时二阶偏导的一致极限是零场压强的二阶偏导，可以用[上一步的比热](smooth.md#有序区的比热)，也可由函数值收敛和二阶导数一致收敛直接得到。再用三份 $U$ 的 (2) 得最后一行。这里正场的导数与交换次序也可直接在有限图计算，联合累积量在固定正场小邻域一致收敛。

温差 $u$ 很小时，前两行给
$$
       |m'(\beta+u)-m'(\beta)|\le C_\epsilon
                 (R^{-1/3+\epsilon}+|u| R^{1+\epsilon}),
$$
取 $R=|u|^{-3/4}$。后两行同样取 $R=|u|^{-2/3}$，即得 (1)。作为另一种读法，$e=p_\beta$ 满足
$$
         e(\beta,h)=e(\beta,0)+h m'(\beta)+O_\epsilon(h^{7/6-\epsilon}),
$$
直接对第一行用 $\partial_h e=\partial_\beta M$ 积分即可。

在实际开链问题中，(3) 允许在有序集内部直接计算温度导数。该式尚无确定符号，且常数依赖有序紧区间，不能据此排除有限有序右端。
