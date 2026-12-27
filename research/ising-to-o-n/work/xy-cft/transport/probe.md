# 驻点出发的任意有限阶横向检验

**研究推导，待复核。** 用[终点检验](terminal.md)、[约化理想](reduced.md)及[约化解析图](graph.md)。全程在一份固定磁聚点、给定通道和检测柱的芽上工作。写
$$
     S=\mathbb C\{x\},\quad R=\mathbb C[[x]],\qquad
       I_F=(F_1,\ldots,F_r)R,\quad \sqrt{I_F}=(g)R .
$$
$F$ 是柱的中心漂移。$\mathcal Z(x)$ 是约化图的任一全纯延拓。取 $n\ge1$，增加 $n$ 组各 $r$ 个变量 $u=(u_1,\ldots,u_n)$，赋 $u_j$ 权 $j$。设
$$
       A=x+\sum_{i=1}^n u_i s^i,\qquad T_j p=[s^j]p(A) .
$$
这给 $T_0 p=p$，$T_j p$ 是 $u$ 的权 $j$ 齐次多项式。系数属于 $S$ 或 $R$，视 $p$ 的取法而定。

## 只用解析系数

取[磁表上的矩阵](terminal.md) $B$ 及归一场 $W$。下式只需求到指定的有限阶，对 $x$ 仍用收敛运算。
$$
    Y(0)=\mathcal Z(x),\qquad \partial_sY=W(Y)\partial_s A,\qquad
       L_j=[s^j]\int_0^s B(Y)\partial_s A\,ds .
$$
故 $[s^j]Y$ 在任一预留稍弱的表空间中有全纯系数，$L_j\in S[u]^r$。两者亦是权 $j$ 齐次。特别 $L_1=B(\mathcal Z)u_1$。定义
$$
     \mathfrak a_n=\sqrt{(g,L_1,\ldots,L_n)S[u]},\qquad
     \mathfrak a_0=(g)S .
$$
则
$$
      \boxed{\quad
          \mathfrak a_n R[u]=
                 \sqrt{(F,T_1 F,\ldots,T_n F)R[u]} .
         \quad}                                                    \tag{1}
$$
右端恰好检验形式方程在横向变量 $s$ 至第 $n$ 阶消失。这里在包含**所有**基点变量与方向变量的环内取根式，允许基点为一般素点，方向的常数项也无需预定。

## 从弧得到 (1)

先在 $\mathbb C[[x,u]]$ 证明根式相同。只须在每条形式复弧上比较共同零性。若某一方中有元素不在另一方的根式中，取包含另一方、不含该元素的素理想，再取[不杀掉该元素的形式弧](wedge.md#选一份不落在其它分支上的形式弧)，即知这一判据。

记弧为 $(a(t),u(t))$。常数阶条件都是 $g(a)=0$，亦即 $F(a)=0$。此时 $\mathcal Z(a)=Z_a$。以 $s$ 为第一顺序、$t$ 为第二顺序，[高幂代入的比较](terminal.md#高幂代入的极限)给 $F(A)$ 与 $\int B(Y)\partial_s A\,ds$ 非零时有相同双重首项，也可同时全零。因此 $T_j F$ 在弧上对 $j\le n$ 全部消失等价于 $L_j$ 在弧上对 $1\le j\le n$ 全部消失。注意相等的是第一枚非零系数的最低 $t$ 项，未将整枚系数认成相等。

再把收敛方程的根式从完成前传到完成后。在 $\mathbb C\{x,u\}$ 用[完成的素性](https://arxiv.org/pdf/2008.13130#page=11)及有限交的正合性，根式与完成可交换。无论收敛或形式，有限个权齐次生成元的理想，收缩回关于 $u$ 的多项式环，仍由原来的生成元生成。确实对每个指定权取系数，只需各乘子的有限个 $u$ 单项式。根式也可如此收缩，且在多项式环内权齐次，因为保持 $u_i\mapsto c^i u_i$，可取有限个 $c$ 插值。

具体地，设 $\mathfrak b$ 为 $\mathbb C\{x,u\}$ 中收敛方程的根式。其中任意 $h$ 的每个 $u$ 齐次分量都属于 $\mathfrak a_n$。由 $h^k$ 落在原理想先取最低权，再消去这个分量并逐权重复即可。于是 $\mathfrak b\,\mathbb C[[x,u]]=\mathfrak a_n\mathbb C[[x,u]]$，向右包含用逐权截断及完成中理想闭性。再将两边的形式根式按权收缩到 $R[u]$，得 (1)。

## 有限检验的理想

令 $S_n=S[u_1,\ldots,u_n]$，$R_n=R[u_1,\ldots,u_n]$。取
$$
     K_n^S=\{p\in S:T_jp\in\mathfrak a_n,\ 0\le j\le n\}
$$
及把系数和理想都扩充后的 $K_n^R$。在 $n=0$ 时便是约化理想。以下有一个下标上的细节。若给定的短弧不能延长一阶，仅检验能延长者可能会少掉约束。因此取
$$
        H_n^S=\bigcap_{j=0}^n K_j^S,\qquad
        H_n^R=\bigcap_{j=0}^n K_j^R .
$$
它们都是理想，由 $T_j(pq)=\sum_{i=0}^j T_i p\,T_{j-i}q$ 即得。有
$$
        \boxed{\qquad H_n^R=H_n^S R,\qquad
                  I_F\subset H_n^R\subset\sqrt{I_F} .\qquad}       \tag{2}
$$
第一式逐次归纳。在 $H_{n-1}^S$ 上，$T_i p$ 对 $i<n$ 已在 $\mathfrak a_n$ 中，因为 $\mathfrak a_i S_n\subset\mathfrak a_n$。故
$$
      H_{n-1}^S\longrightarrow (S_n/\mathfrak a_n)_n,\qquad
                               p\mapsto T_n p
$$
是 $S$ 线性的，右下标表示权 $n$ 的分量。核恰为 $H_n^S$。右端是有限 $S$ 模，张量到 $R$ 后恰为 $(R_n/\mathfrak a_n R_n)_n$。同一乘积公式说扩张后的映射就是 $H_{n-1}^R$ 上的 $T_n$。完成正合，得到第一式。另两项包含由 (1) 与 $n=0$ 即得。

(2) 未以降链条件保证稳定。下一步用[有限个赋值](valuation.md)证明有限截断的充分性。
