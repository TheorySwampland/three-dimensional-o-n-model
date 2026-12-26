# 大曲率迫使随机真角后验出现强的单点预测

三维 $\beta_\chi$ 自由 XY，假设[非零全格距磁极限](../normalization.md)，$q=2\Delta\in(1,3/2)$。取两端固定零角的标准柱，若曲率无界，取任意趋于无穷的曲率纪录 $T=\mathcal T_R$。以下为研究推导，待复核。

## 结论

在左端和中面之间取相隔固定比例的完整内段 $D_0$，再取同类柱段 $D$，将 $D_0$ 向两侧各增厚至少 $cR$。各段均含完整横截面，$M=|D|\asymp R^3$，$B=M a_R^2=R^{3-q+o(1)}$。将 $D$ 的每点以概率 $p$ 独立保留，给出掩膜 $S$ 和其上全部真角。存在固定 $p_1<1,\gamma>0$ 及一个先验确定的实读数 $g=g(s_{D_0})$，满足
$$
      |g|\le1,\qquad
      \sum_i\mathbb E|\partial_{\theta_i}g|^2\le C/R^2 .
$$
记 $g_S=\mathbb E[g\mid s_S]$，$i\notin S$ 时令 $b_i(S)=g_{S\cup i}-g_S$，并记
$$
 \lambda(p)=
   \frac{\mathbb E_p\mathbb E|\sum_{i\notin S}b_i(S)|^2}
        {\mathbb E_p\mathbb E\sum_{i\notin S}|b_i(S)|^2},
 \qquad
 \ell(p)=\frac{p}{1-p}\big(\lambda(p)-1\big).
$$
$\mathbb E_p$ 只对掩膜平均。对每个固定的
$$
              1<\kappa<\frac12+\frac1{3-q}
$$
当 $R$ 充分大时，必有 $T^\gamma/B\le p\le p_1$ 满足
$$
 \boxed{\qquad
       \ell(p)\ge \kappa+
           \frac{p\,\mathcal B(p)}{2\mathcal A(p)},\qquad
       \mathcal A(p)\ge c_1 R^{-2}.
 \qquad}                                                           \tag{1}
$$
其中
$$
 \begin{aligned}
   \mathcal A(p)&=\frac1{1-p}\mathbb E_p\mathbb E
                               \sum_{i\notin S}b_i(S)^2 ,\\
   \mathcal B(p)&=\frac1{(1-p)^2}\mathbb E_p\mathbb E
       \sum_{i,j\notin S,\ i\ne j}
          |g_{S\cup\{i,j\}}-g_{S\cup i}-g_{S\cup j}+g_S|^2 .
 \end{aligned}
$$
特别 $\lambda(p)>1/p$，且超出的部分至少是 $(\kappa-1)(1-p)/p$。这是对同一份真实后验的单点函数给出的 Rayleigh 商，再以各自二阶矩之和作权平均。结论对每个 $R$ 给一枚 $p$，未断言它趋零。

## 两个取样端

用[固定柱的有界低能读数](visible.md#三个不相容的代价)，取固定截断后除以常数，使 $|g|\le1$ 且
$$
   \mathbb E[(F+G)g]\ge c\sqrt T,\qquad
   \sum_i\mathbb E|\partial_{\theta_i}g|^2\le C/R^2 .
$$
$F,G$ 为左右端角得分。设 $p_0=T^\gamma/B$，由[稀疏真角小盒 (1)](patch.md)取半径零及其允许的 $\gamma$，则
$\mathbb E_{p_0}\mathbb E[(F+G)g_S]=o(\sqrt T)$。而 $(F+G)$ 在整个 $D$ 上的预测二阶矩至多 $C T$，见[固定端单侧界](visible.md#单侧真记录的角信息)。所以
$$
        \mathbb E_{p_0}\mathbb E|g-g_S|^2\ge c_2>0 .                \tag{2}
$$

另有固定 $p_2<1$ 足够接近一，使
$$
                  \mathbb E_{p_2}\mathbb E|g-g_S|^2\le C/R^2.         \tag{3}
$$
确实，$D\setminus S$ 的连通分支若相交 $D_0$ 又可一步到达柱内 $D$ 之外，必有至少 $cR$ 个点。对任一根，含该根且大小为 $k$ 的连通集数至多 $C^k$，例如对生成树作深度优先遍历即可编码。故存在此类分支的概率至多 $C M e^{-c_3 R}$。在其余掩膜下，给定 $s_S$ 后，所有接触 $D_0$ 的分支相互独立，各自为固定外部的有限 Gibbs 律。大小为 $k$ 的分支，密度相对乘积 Haar 的上下界之比至多 $e^{Ck}$，因此由圆的 Poincaré 不等式及张量积，分支条件方差受 $e^{Ck}$ 乘分支角导数能量控制。对这些分支再作一次方差张量积，最后对掩膜取平均。每点的期望费用至多 $\sum_{k\ge1}C^k (1-p_2)^k e^{Ck}<\infty$，因为原图与掩膜独立。这给 (3)。

## 精确的二阶差

置 $Q(p)=\mathbb E_p\mathbb E g_S^2$。独立保留的微分及条件期望正交性给 $Q'=\mathcal A$，而
$$
             Q''=\mathcal B-\frac{2}{p}\,\ell\,\mathcal A .          \tag{4}
$$
为证，固定 $i,j\notin S$，令
$d=g_{S\cup\{i,j\}}-g_{S\cup i}-g_{S\cup j}+g_S$。则
$\mathbb E[d b_i]=\mathbb E[d b_j]=-\mathbb E[b_i b_j]$。故二阶差恰为 $\mathbb E d^2-2\mathbb E[b_i b_j]$。按有序对求和，除去对角的交叉和为
$(\lambda-1)(1-p)\mathcal A$，再乘 $(1-p)^{-2}$ 即得 (4)。

## 必须付出的积分

固定 $p_1=(1+p_2)/2$，由 (3) 可取 $s\in[p_2,p_1]$ 使 $\mathcal A(s)\le C/R^2$。取 $c_1>0$ 固定，令
$$
   L=\int_{p_0}^{p_1}\mathbf1_{\{\mathcal A\ge c_1/R^2\}}
       \left[\ell(p)-\frac{p\mathcal B(p)}{2\mathcal A(p)}-1\right]_+
                                                      \frac{dp}{p}.
$$
由 (2)–(3)，$Q$ 非常数，因此 $\mathcal A$ 在开区间内严格正。用 (4) 对 $\log\max(\mathcal A,c_1/R^2)$ 微分，从 $s$ 往回积分，得 $p_0\le p\le s$ 时
$$
          \mathcal A(p)\le C R^{-2} p^{-2} e^{2L}.
$$
而 $Q(s)-Q(p_0)\ge c_2/2$。故必有
$$
 \boxed{\qquad
           L\ge \tfrac12\log(R^2p_0)-C
             = \frac{q-1}{2}\log R
                           +\frac{\gamma}{2}\log T+o(\log R).
 \qquad}                                                           \tag{5}
$$
因 $\log(1/p_0)\le (3-q+o(1))\log R$，这也给 (1)。

因此若能对该低能读数证明 (5) 中的积分为 $o(\log R)$，或者只对 $\ell$ 的超额作同样控制，就排除曲率无界。无需对所有后验或所有外角控制算子范数。不过此处尚未用 XY 的结构证明这种上界，特别是不能把真实平均的条件协方差与依同一报告选出的随机函数当成独立量。
