# 任意固定真荷的次幂替换

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，只假设[非零磁场全格距极限](../normalization.md)及[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。记
$$
      C(P)=E z^P,\qquad g_R=C(0-R e_1),\qquad a_R=\sqrt{g_R},
           \qquad L(R)=\exp(C_*\sqrt{\log(2+R)}).
$$
$C_h(P)$ 表示有非负纵场 $h$ 的读数，集合下标表示该集合硬钉正。以下 $L$ 在各式中可改变常数 $C_*$，允许依赖固定腿数与分离模板。无需预设磁反演、应力非退化、三荷不可见或任何单环报告假设。

## 小盒替换

若有限图含 $Q_{10r}$ 的全部格边，外部图任意，外接只经盒的边界，$P$ 是盒外 $k$ 枚同号正腿，允许重合，则
$$
       \boxed{\qquad
          C_{Q_r}(P)
             \le \frac{L(r)}{(r^3 a_r)^k}
                  \sum_{w_1,\ldots,w_k\in Q_{10r}}
                             C(P-w_1-\cdots-w_k).
               \qquad}                                             \tag{1}
$$
与[固定剂量的硬端替换](../winding/replace.md)相比，这里只付内盒半径 $r$ 的次幂损失，外腿的位置和信号大小都不进入。允许外部另外接线，外部点振幅可写入耦合及读数。

证明沿用该文的[缩盒递归](../winding/replace.md#可缩小的待处理盒)。给每座半径 $l$ 的当前硬盒留出十倍空间。由[格距依赖的中间正场 (1)](graded.md#中间正场的格距依赖检验)，在完整自由 $Q_{10l}$ 中取支于 $Q_{6l}\setminus Q_{2l}$ 的非负场 $w$，可令
$$
     0\le w_i\le L(l)/(l^3 a_l),\qquad
     2\big(\exp F_{Q_{10l}}(Q_l,\partial Q_{8l}\mid w)-1\big)
                         \le\epsilon
$$
于一切 $l\ge l_0(\epsilon)$，$\epsilon>0$ 可预先任取。再加外图及外场 $v$ 只减小混合压强，因给定 $\partial Q_{8l}$ 全正时内盒的条件密度不变，原边缘密度只增，见[保留任意外图](../winding/pressure.md#保留任意外部图的硬端替换)。因而[一次替换 (5)](../winding/replace.md#环内换一次)给
$$
           C_{v+Q_l}(P)\le C_{v+w}(P)+\epsilon C_{v+\partial Q_{8l}}(P).
$$
首项去掉一座待处理硬盒。次项按正腿的实际场端分片再缩盒，一次只留至多 $k$ 组硬、软标签，新半径在 $[\eta l,l/4]$，$\eta>0$ 只依赖 $k$。小于 $l_0$ 时用边界邻点的有界纵场。每个历经 $n$ 次次项的末叶上，全部有限场相加后的逐点上界为
$$
                       C_{k,l_0}\eta^{-3n} L(r)/(r^3 a_r),
$$
因为 $L(l)\le L(r)$，$a_l\ge a_r$。把[直接场端展开 (7)](../winding/replace.md#每次只保留有明腿直接到达的支撑)用于各叶。叶子数至多 $D_k^{n+1}$，故只须选 $\epsilon$ 使 $D_k\epsilon\eta^{-3k}<1$。代价 $L(r)$ 只出现 $k$ 次，全吸入新常数 $C_*$，即得 (1)。

## 任意内团与真荷

设 $P$ 为 $Q_{\lfloor R/8\rfloor}$ 中任意 $k$ 枚正腿，$Y$ 为 $k$ 枚普通点，第一坐标大于 $4R$，大小 $O(R)$ 且两两相隔固定正比例。令 $\vartheta$ 为第一坐标 $2R$ 处的整面反射。则
$$
      \boxed{\quad
          a_R^{-k}C(P-Y)\lesssim_k\sqrt{C(P-\vartheta P)}
           \le C_{\partial Q_R}(P)\le L(R)a_R^{-k}C(P-Y).
             \quad}                                                 \tag{2}
$$
这里常数可依赖模板所在的紧集及最小分离。最左侧用反射正性及普通腿的 Wick 上界，中间用两内盒的条件独立与全正比较，见[同号内团 (1)](../winding/group.md)。最右侧先如[多片处理](../winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)把外沿分成有限多片，按实际配偶只留至多 $k$ 片，扩大合并到十倍空间互离的宏观小盒，十倍盒都在 $E_R=Q_{2R}\setminus Q_{\lfloor R/2\rfloor}$。从这些小盒同时用上节递归，末叶逐点剂量上界至多多一个固定倍数。得到
$$
     C_{\partial Q_R}(P)\le \frac{L(R)}{(R^3 a_R)^k}
                \sum_{w_1,\ldots,w_k\in E_R} C(P-w_1-\cdots-w_k).
$$
在半径 $R/2$ 用[同号内团的任意模板比较](../winding/template.md)，各项不超过 $C_k C(P-Y)$，包括 $w_i$ 重合。这给出 (2)。

特别令 $P=k\cdot0$，记
$$
 v_{k,R}=a_R^{-k}C(k\cdot0-\textstyle\sum_j [R u_j]),\quad
 c_{k,R}^2=C(k\cdot0-k\cdot R e_1),\qquad m_k(R)=C_{\partial Q_R}(k\cdot0).
$$
取任何互异非零固定点 $u_j$。由[任意阶的普通腿比较](../pole/signal.md#一般阶与单腿反射)，$v_{k,R}$ 在固定倍率间双向可比。由 (2) 和轴上单调性，在全部尺度有
$$
       \boxed{\qquad
        v_{k,R}\lesssim_k c_{k,R}\lesssim_k m_k(\lfloor R/4\rfloor)
                                  \le L(R)v_{k,R}.
             \qquad}                                                \tag{3}
$$
故三者有相同的对数增长率上下极限。[一荷硬端的直接比较](direct.md)针对三荷的次幂下界由此可免去共同子列，且推广到所有固定阶。未证明三者在常数倍内可比。

## 远端含任意接线

对 $R\ge 32r$，以 $\tau$ 表两套接线后的普通点积，$T$ 为它们在全正方向的扭角曲率。则
$$
 \boxed{\quad
       \tau(Q_r,Q_R^c)+T(Q_r,Q_R^c)
                   \le L(r)\,\frac{a_R}{a_r},\qquad
       C_{Q_r}(y)\le L(r)\,\frac{g_R}{a_r}
                         \quad(|y|_\infty\ge R).
       \quad}                                                       \tag{4}
$$
第一式把 $Q_R^c$ 先接成一根明腿，在 (1) 取 $k=1$。任意 $w\in Q_{10r}$ 与该接线点的点积至多 $C a_R$，由[全正边界](../crown.md)。标准柱曲率界和[两角比较](../../lee/series.md#串联与分片)允许把点积换为曲率。第二式无需接线，直接用普通二点上界。

另记 $b_R=c_{2,R}$。若 $R\ge2048r$，$R_1\ge R_0\ge R$ 是 $x,y$ 到原点的最大范数距离按降序排列，$\Pi$ 为未归一普通开路，则
$$
 \begin{aligned}
         \Pi_{xy}\{\text{碰 } Q_r\}
            &\le C_{Q_r}(x+y)\le L(r)\,g_{R_1} b_{R_0}/b_r,\\
         \Pi_{xx}\{\text{碰 } Q_r\}
            &\le L(r)\,b_{|x|_\infty}^2/b_r .
 \end{aligned}                                                      \tag{5}
$$
对 (1) 取 $k=2$ 后原样用[实际触及 (8)](../winding/replace.md#实际触及)的裂腿计算即可。

(4)、(5) 对 $r\le R^{1-\delta}$ 可把 $L(r)$ 吸到 $(R/r)^\eta$，$\delta,\eta>0$ 任意固定。若 $r$ 与 $R$ 成固定比例，在先送格距的极限则没有这一步。
