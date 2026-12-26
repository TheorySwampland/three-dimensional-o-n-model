# 二荷与反号一荷在任意外部磁词中的主项

**研究推导，待复核。** 采用[完整匹配界](match.md)的三维零场临界自由 XY 与非零全格距磁极限。取 $\rho=1\vee |o-x|_\infty$，$R\ge20\rho$。写
$$
      A(o,x)=\lim_{|v|\to\infty}\frac{H_{ov}(x)}{G(x,v)},
       \qquad H_{ov}(x)=C(o+v-2x).
$$
这是从 $o$ 出发的[普通单臂一访系数](../../xy-threshold/fusion.md#两次极限)。有 $A(o,x)\asymp b_\rho$，由[原格两近腿](../pole/lattice.md)与[一远端界](../../large-charge/onefar.md#结论)给出。允许 $o=x$，此时 $A=1$。写 $\mathcal W_x(E)=\mathcal W(E\cup\{x\})$ 为[不计号完美匹配](match.md)之和，$x$ 另作一枚标签。

## 任意外部普通腿

给 $n$ 枚普通腿，位置表为 $E$，到 $x$ 的距离都至少 $R$。允许远端距离比任意、彼此任意重合。它们的带号荷表记为 $P$，$z^P$ 为相应复单项式。则
$$
 \boxed{\begin{aligned}
   |\langle (z_o\bar z_x^2-A(o,x)\bar z_x) z^P\rangle|
                       &\le C n\,g_\rho d_R\,\mathcal W_x(E),\\
             |\langle z_o z_x^2 z^P\rangle|
                       &\le C n\,b_R\,\mathcal W_x(E).
 \end{aligned}}                                                     \tag{1}
$$
常数与 $n$ 无关。第一行的自然单位是 $b_\rho\mathcal W_x(E)$，余项相对它有 $O(n d_R/d_\rho)$ 的上界。因此 $n$ 固定时至少有一个严格的 $(\rho/R)^\delta$ 因子，任意 $0<\delta<D_2-2\Delta$ 均可。这里没有要求外部磁词能被一张镜面隔开。

只需证明总荷为零的情况。若一枚双荷位于 $x$，其余 $k$ 条普通腿 $F$ 距它至少 $R/5$，则
$$
                     C(\pm 2x+P_F)\le C k\, b_R\,\mathcal W(F).      \tag{2}
$$
将双荷与真空[交换](../../large-charge/dipole.md)，抽出两枚普通伙伴 $u,v$，付 $H_{uv}(x)\le C b_R G(u,v)$。余腿用普通配对。每个匹配至多被用 $2k$ 次。证明 (1) 第二行只须先抽出 $o$ 的一枚反号伙伴 $z\in E$。对余表用 (2)，再以 $G(o,z)\le C G(x,z)$ 求和即可。

## 一枚辅助外腿

证明第一行，此时 $P$ 总荷一。取 $w$ 距 $x$ 恰为 $\lfloor R/4\rfloor$。由[三角式](../../large-charge/collisionlimit.md#两条格点比较)及一远端界，
$$
 \left|\frac{H_{ow}(x)}{G(x,w)}-A(o,x)\right|
      \le G(o,x)\limsup_{|v|\to\infty}
                      \frac{H_{wv}(x)}{G(x,v)G(x,w)}
      \le C g_\rho d_R.                                             \tag{3}
$$
比较两个乘积
$$
           C(P+o-2x)G(x,w),\qquad C(P-x)H_{ow}(x).
$$
差方向上的荷依次为 $P+o-w-x$ 与 $P+x-w-o$。从第一图的指定 $o$ 腿出发，接至指定 $x$ 腿时反转这一段，与第二图从指定 $x$ 腿接至指定 $o$ 腿的项保权对应。其它情况在两幅图分别从 $o$ 或 $x$ 出发，只能接至 $w$ 或 $P$ 上一枚负腿 $z$。分别反向后，两个乘积的绝对差至多为
$$
       C(P+w-2x)G(o,x)
        +\sum_{z\in E_-} C(P+z-2x)\,C(w+o-x-z).                     \tag{4}
$$
这里 $E_-$ 为负腿子表。即使外点重合，标号不合并。两边剩下的非负部分各自都不超过同一个右端。

首项用 (2)，并以 $\mathcal W(E\cup\{w\})\le C\mathcal W_x(E)$。和内第二因子至多 $G(w,x)G(o,z)+G(w,z)G(o,x)\le Cg_\rho G(x,z)$。第一因子用 (2) 于删去 $z$ 的表。枚举 $x$ 的配偶后，共得 $C n b_R g_\rho\mathcal W_x(E)$。除以 $G(x,w)\asymp g_R$，用 (3) 及 $C(P-x)\le\mathcal W_x(E)$，即证第一行。

## 对一张反射面的范数

取一张格点或半格点坐标反射面，$x$ 距该面 $R$，镜像点用 $'$ 表示。采用复反射内积。则
$$
 \boxed{\qquad
        \big\|z_o\bar z_x^2-A(o,x)\bar z_x\big\|_{\rm RP}
                          \le C \sqrt{g_R}\,g_\rho d_R .
 \qquad}                                                          \tag{5}
$$
若 $o=x$ 则为零。否则把 $z_o\bar z_x^2$ 正交投影到 $\bar z_x$，投影系数为 $H_{o x'}(x)/G(x,x')$。由[两枚带辅助腿的二荷 (3)](match.md#两枚带辅助腿的二荷)，正交余项的范数平方至多 $C g_\rho^2 b_R^2/g_R$。将系数改为 $A(o,x)$ 时再用 (3) 的同一证明即可。因而对任意反射对侧的向量可乘其反射范数使用 (5)。这不是对任意六面外部条件期望的最大范数估计。
