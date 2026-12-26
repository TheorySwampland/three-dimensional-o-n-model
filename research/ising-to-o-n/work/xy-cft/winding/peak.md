# 只用一列有界柱取得整块条件磁响应

**条件原格定理，研究推导待复核。** 三维最近邻 $\beta_\chi$ 全格零场自由 XY。写 $S_x=\sqrt2\,s_x$、$G(x)=E[S_x^1 S_0^1]$、$a_l^2=l^{-3}\sum_{Q_l}G$。设有[非零磁场全格距极限](../normalization.md) W，故 $a_l$ 按 $-\Delta$ 正则变化，$1/2<\Delta<3/4$。只假设
$$
                      \liminf_{n\to\infty}\mathcal T_n<\infty,      \tag{1}
$$
$\mathcal T_n$ 为[标准柱端角曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)。特别允许只有[一段对数区间上的平均界 (A)](../entropy/typical.md#连续分隔和公共权重)。

## 结论

沿任一列 $\mathcal T_n\le B$，存在固定整数 $K$，使对 $r=K n$ 的充分大项，$\mathscr E_r=\sigma(s_{Q_r^c})$，有
$$
    \boxed{\quad
      E\operatorname{Var}\!\left(
                  (r^3 a_r)^{-1}\sum_{Q_r} S_u^c
                                     \ \middle|\ \mathscr E_r\right)\ge c_B .
         \quad}                                                     \tag{2}
$$
两色 $c=1,2$ 都成立。具体地，存在 $Q_{r+1}$ 上的实测试 $W_c$ 满足
$$
 \begin{split}
       E[W_c\mid\mathscr E_r]&=0,\qquad \|W_c\|_p\le C_{p,B}
                                                  \quad(1\le p<\infty),\\
       w_c^a(u)&=E[S_u^a W_c\mid\mathscr E_r],\\
       \sum_{u\in Q_r} E w_c^a(u)&= r^3 a_r\delta_{ac},\qquad
       \left\|\sum_{u\in Q_r} v_u w_c^a(u)\right\|_2
                                    \le C_B r^3 a_r\|v\|_\infty .
 \end{split}                                                        \tag{3}
$$
最后一项对所有确定的复表成立。与[逐点一致范数可和](bath.md)相比，(3) 在求和后才取二阶范数。这足够用于[单个尺度的反演](scale.md)。

## 选磁场强度

设 $I=Q_{\lfloor r/4\rfloor}$，令
$$
       L=(r^3 a_r)^{-1}\sum_{I} S_u^c,\qquad
       M=(r^3 a_r)^{-1}\sum_{Q_r} S_u^c,\qquad
       Z_t=\frac{e^{t L}}{E e^{tL}},\qquad b_t=E[Z_t L].
$$
对于任意大的固定整数 $m$，取 $t=C_0 m^{3-\Delta}$，在 $r\to\infty$ 后有
$$
                      \liminf_r b_t\ge c_0 m^\Delta,               \tag{4}
$$
$c_0,C_0$ 与 $m$ 无关。事实上如[磁增压下界](bath.md#在核心中取得任意大的平均增量)，在 $I$ 内放 $m^3$ 个边长 $\lfloor r/(4m)\rfloor$ 的立方块。每个块在 $L$ 的同一单位下二阶矩下极限至少为 $c m^{-6+2\Delta}$，由正则变化得到。用 Ginibre 逐块乘回指数，取对数后除以 $t$，即得 (4)。由增场的非负性，$E[Z_t M]\ge b_t$。

记 $M=M_0+M_1$，其中 $M_1$ 仅取距 $Q_r^c$ 小于 $6n$ 的点。$M_0$ 上用[任意角度与对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，在每点周围另给出半径 $5n$ 盒的外角，再用[一臂上界 (5)](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)。得
$$
              \|E[M_0\mid\mathscr E_r]\|_\infty
                    \le C\sqrt B\, a_n/a_r
                    \le C'(1+\sqrt B) K^\Delta                     \tag{5}
$$
对每个固定 $K$ 的充分大 $n$ 成立。到此只用了一根半径 $n$ 的柱。

## 薄层用倾斜熵支付

有 $\log E e^{v M_1}\le C v^2/K^2$ 对实 $v$ 成立，常数与 $K$ 无关。实际上单层在此单位下的方差至多 $C/r^2$，因为由[两尺度幂界](bath.md)及 $2\Delta<2$，一张边长 $O(r)$ 的面内任意行的 $G$ 和至多 $C r^2 a_r^2$。薄层至多用 $C n$ 张这样的面。二阶用三角不等式，再按正系数的[同色 Wick 界](../../os/cluster.md#分量不等式)得指数上界。条件 Jensen 给 $E[M_1\mid\mathscr E_r]$ 同一个上界。因
$$
                     E Z_t\log Z_t\le t b_t ,
$$
对两种符号用熵变分并优化 $v$，得到
$$
           \big|E[Z_t E[M_1\mid\mathscr E_r]]\big|
                                   \le C K^{-1}\sqrt{t b_t}.        \tag{6}
$$
取 $m=\lceil A K\rceil$，先取固定 $A$ 足够大使 (5) 小于 $b_t/4$。再取 $K$ 充分大，(6) 除以 $b_t$ 至多为 $C_A K^{1/2-\Delta}$，也小于 $1/4$。这里要使用严格的 $\Delta>1/2$，只用固定倍率的正则变化即可。没有在薄层按各个更短的柱求和。事实上，(1) 在此只需换成一列半径 $l$ 上 $W_l/a_l$ 一致有界，其中 $W_l$ 为正边界中心磁化。直接用该列作 (5) 的内层深度即可。

于是令 $W_c^0=Z_t-E[Z_t\mid\mathscr E_r]$，$E[M W_c^0]\ge b_t/2$。以此数作分母得到 $W_c$，两色交叉总响应因内部反射为零。对固定 $t$，正系数 Wick 给 $Z_t$ 的所有固定阶矩界。最后对确定表 $v$，用条件 Jensen 和 Cauchy 得
$$
              \left\|\sum_u v_u w_c^a(u)\right\|_2
                         \le \|W_c\|_4\left\|\sum_u v_u S_u^a\right\|_4
                         \le C_B r^3 a_r\|v\|_\infty .
$$
末步把系数取模再用 Wick。$W_c$ 的支撑和 $w_c^a(u)$ 只读外邻点由最近邻条件律给出。证明 (3)，将 $M-E[M\mid\mathscr E_r]$ 与 $W_c$ 配对即得 (2)。
