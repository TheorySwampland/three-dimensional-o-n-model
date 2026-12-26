# 六次加权和与两次减除的多项式余量

**原格定理，研究推导待复核。** 取[轴向三频](sextic.md)记号，$0<b\le\beta_\chi$。有共同常数使
$$
           \boxed{\quad
              \sum_{|y|\le R}|y|^6 |K_{ij}(y)|\le C R^6 d_3(R).
                \quad}                                                    \tag{1}
$$
特别可以去掉直接按[九次距离上盖](sextic.md#选择反设尺度)分壳出现的对数。另有二、四次齐次矩阵多项式 $Q_{2,R},Q_{4,R}$，系数一致有界，使
$$
    \widehat K(p/R)=Q_{2,R}(p)+Q_{4,R}(p)+E_R(p),
         \qquad |E_R(p)|\le C d_3(R)(1+|p|^6).                               \tag{2}
$$
在离零紧集 $E_R$ 各固定阶导数同样为 $O(d_3(R))$。式 (2) 的零阶增长界适用于全空间。没有断言提取的四次多项式旋转协变。下页[三个倍率的单窗](three-scale.md)只用到这些接触项的次数。

## 对数的去除

沿用[四次加权和](../current/sum.md#整层与有权选尺度)的有权选择。取 $R=2^n$，$r_j=2^j$，令
$$
       w_j=r_j^9 N(r_j),\qquad W=\sum_{j=0}^n w_j,\qquad
       B=R^6d_3(R),\qquad
       P(l)=-\sum_{y\in\mathbb Z^2} K_{11}(l,y).
$$
对固定 $t>0$，
$$
              \sum_{j=0}^n r_j^7 P(\max(1,\lfloor t r_j\rfloor))
                                   \le C_t B .
$$
的确，按[切向层和](../current/difference.md#一层只漏掉库仑项)逐谱点 $E$ 读核。$E\le1$ 时总和至多 $C_t\min(R^6,E^{-6})$。$E>1$ 时从 $t r_j\ge10$ 开始总和至多 $C_t e^{-3E}$，两项都由 $C_t R^6(x_R/(x_R+\lambda))^3$ 上盖。余下有限个小半径用 $P(l)\le C$ 和 $B\gtrsim1$。

取 $0<\epsilon<1$，令
$$
        M_j=\sum_{i=0}^n 2^{-\epsilon|i-j|}w_i
                                  +2^{-\epsilon(n-j)}B .
$$
若 $W/B\to\infty$，依 $w_j/W$ 抽取 $j$。由 $\sum M_j\le C_\epsilon(W+B)$，可要求 $M_j\le A w_j$ 且 $A$ 固定充分大。任一固定初末段的概率趋零，因各固定初始 $w_j$ 有界，而全部 $w_j\le C B$ 由[点态式 (1)](sextic.md)。前段层和界又使 $r_j^7 P(\max(1,\lfloor t r_j\rfloor))/w_j$ 依概率趋零。故沿进一步子列可选 $j,n-j\to\infty$，满足上述好权条件，并对所有正有理 $t$ 保留此趋零。

取 $L=r_j,\ a=L^3 N(L)$。与[四次式 (4)](../current/sum.md#整层与有权选尺度)相同，
$$
       \frac{L^3}{a}N(l)
           \le C A
                   \begin{cases}
                      (L/l)^{9+\epsilon}&(1\le l\le L),\\
                      (L/l)^{9-\epsilon}&(L\le l\le R),\\
                      (L/l)^{3-\epsilon}&(l\ge R).
                   \end{cases}
$$
前两行由二进单调和 $M_j\le A w_j$，末行由 $B/w_j\le A(R/L)^\epsilon$ 和 $l^3 N(l)\le C d_3(R)$，后者在 $l\ge R$ 由 $d_3(l)\le d_3(R)$。将 $-L^3 K(\lfloor LX\rfloor)/a$ 按[选尺度紧性](sextic.md#选择反设尺度)取离点极限。因 $R/L\to\infty$，它在任意 $|X|>1$ 具有 $O(|X|^{-9+\epsilon})$ 的衰减，短距增长指数 $9+\epsilon<11$。最外幂 $3-\epsilon>2$ 足以传递每一固定正时间的平面和，于是层和先在有理点为零，再由连续性处处为零。但[八次排除](octave.md)给仅剩库仑项，这与远端衰减和 $-C_{00}(e_0)=1$ 冲突。遂得 $W\le C B$。壳内任一方向按中面反射和轴向比较，半径 $r_j$ 的六次加权和由 $C w_{j-h}$ 上盖，$h$ 固定，最初有限段费用有界。向上补至二进数即得 (1)。

## 频率侧

将 $\widehat K(p/R)$ 的空间和按半径 $R$ 的固定光滑截断分成内外两段。沿用[内外分解](../current/subtraction.md#收敛和一次减除)，外段零阶有 $C d_3(R)$ 上界，离零紧集亦有任意固定阶导数上界。这里说明所需输入。外段每个半径 $L\ge R$ 的二进壳，用点态式和差分后，任意固定 $j$ 阶导至多
$$
           C_{j,l} d_3(R) (L/R)^j(1+L|p|/R)^{-l}
$$
由格点分部求和。$|p|<1$ 的零阶和先在 $R$ 至 $R/|p|$ 去掉相位，各壳只多 $O(L|p|/R)$。常数项按该页的[离散守恒 (4)](../current/subtraction.md)控制，一次配对截断线性函数只留下两端环带的 $O(d_3(R))$，内段的零阶 Taylor 常数也这样控制。

内段减到四次 Taylor。中心反演使所有奇项消失，(1) 直接给 (2) 的余项，包括各阶导数在离零紧集上的同一上界。系数本身按原始 $|K(y)|\le C(1+|y|)^{-3}$ 逐壳求和有界。第一格动量盒外，$\widehat K$ 一致有界，且 $d_3(R)|p|^6\gtrsim1$。对两个齐次项另用 (1)，因非零键中点间距有绝对正下界，$Q_{l,R}$ 系数至多 $C R^{6-l}d_3(R)$，$l=2,4$。这给全空间的增长界。
