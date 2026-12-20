# 普通平方泡图在全部大半径超过对数

**研究稿，待复核。** 取三维零场最近邻铁磁 XY，在磁化率发散阈值 $\beta_\chi$ 先取自由盒热力学极限。$G(x)=\langle s_0\cdot s_x\rangle$，$g(r)=G(re_1)$。用最大范数，写
$$
 Q_R=\{x:|x|\le R\},\quad X_R=\sum_{Q_R}G,\quad
 \mathcal B_R=\sum_{Q_R}G^2,\quad D_R=X_R^2/R^3,\quad
 Y_R=1+\sum_{j=1}^R jg(j),\qquad a_i=2^{3i/2}g(2^i).
$$
这里 $Y$ 是轴向加权和。以下不作四点 Wick 反设。

## 全尺度结论

有
$$
 \boxed{\qquad
 \frac{\mathcal B_R}{\log R}\to\infty,\qquad
 D_R\mathcal B_R\to\infty .
 \qquad}                                                            \tag{1}
$$
更强地，任取 $p>0$、$0<\alpha<1/2$，
$$
 \boxed{\qquad
 \frac1n\sum_{i=\lceil\alpha n\rceil}^{n}a_i^p\to\infty,\qquad
 \frac{\mathcal B_R-\mathcal B_{\lfloor R^\alpha\rfloor}}
      {\log R}\to\infty .
 \qquad}                                                            \tag{2}
$$
[平方平均纪录 (1)](bubblemean.md)对历史最大值有双对数幂速率。本页的结论沿全列，不给出发散速率。证明中唯一新的模型输入是[严格反射增益 (1)](shallowtriangle.md)，该估计在荷二比不消失的分支使用了[无穷根迹](rootunconditional.md)。临界性由这一输入及自由态红外上界进入。

## 可以扣除多少内壳

对任意 $0\le m<n$，置
$$
 b_i=2^{-i/2}Y_{2^i},\qquad
 T_m=\inf_{i\ge m}2^i g(2^i)Y_{2^i}.
$$
严格反射增益给 $T_m\to\infty$。轴值递减给 $Y_R\ge c R^2g(R)$，故 $b_i^2\ge c T_m$ 对 $i\ge m$ 成立。按二进区间求和有
$$
 b_i\le 2^{-(i-m)/2} b_m+
       C\sum_{j=m}^{i-1} 2^{-(i-j)/2} a_j\qquad (i>m).
$$
令 $\ell_m=C_0+\lceil\log_2^+(b_m^2/T_m)\rceil$，其中 $\log_2^+ t=\max(0,\log_2 t)$，$C_0$ 取充分大的绝对整数。则 $i\ge m+\ell_m$ 时第一项至多是下界的一半。对余下卷积取 $p$ 次幂求和，$p\ge1$ 时用几何权的 Jensen 不等式，$p<1$ 用次可加性，得到
$$
 \boxed{\quad
    \sum_{j=m}^{n-1} a_j^p
       \ge c_p T_m^{p/2}(n-m-\ell_m+1)_+ .
 \quad}                                                             \tag{3}
$$
更精确地，用实际的 $b_i^p$ 替代右侧逐项的 $T_m^{p/2}$ 同样成立。这允许内壳异常大，代价至多为其归一化加权和的对数。由[位置比较](../infrared/scale.md)，在互不相交的一范数壳 $2^{j-1}<|x|_1\le2^j$ 上 $G(x)\ge g(2^j)$，于是
$$
     \sum_{j=m}^{n-1}a_j^2
       \le C\big(\mathcal B_{2^n}-\mathcal B_{\lfloor 2^m/8\rfloor}\big).
                                                                    \tag{4}
$$
同一壳比较给 $\sum_{j=0}^n a_j^2\le C\mathcal B_{2^n}$。因而 $Y_R^2\le C R\mathcal B_R$ 也可直接在一维和上用 Cauchy–Schwarz，$\sum_{j\le R}j^2 g(j)^2\le C\mathcal B_R$ 用一范数球面得到。又 $X_R\gtrsim R^3g(R)$，故 $D_R\mathcal B_R\gtrsim(Rg(R)Y_R)^2\to\infty$。

由红外上界 $Y_{2^m}\le C2^m$，故 $\ell_m\le m+C$。在 (3) 取 $n=\lfloor\log_2 R\rfloor$，$m=\lceil\alpha n\rceil+5$，只要 $\alpha<1/2$，右侧保留正比例的项。结合 (4) 即得 (2) 及 (1)。

## 更短的外部区间

若 $\limsup \log X_R/\log R\le 3/2+\sigma$，$0\le\sigma\le1/2$，则 (2) 适用于所有
$$
                         0<\alpha<\frac1{1+2\sigma}.
$$
事实上 $g(r)\lesssim X_r/r^3$，故 $b_m\le C_\epsilon 2^{(\sigma+\epsilon)m}$，用 (3) 即可。特别地，若每个方差归一磁场子列极限的四点都满足 Wick 分解，则由[行列式估计 (1)](conedrop.md)可取 $\sigma=1/6$，故 (2) 成立至任意固定 $\alpha<3/4$。

[独立重配链的共同访问 (1)–(2)](densityfree.md)还有一个直接的概率推论。两条独立无穷单荷加真空重配链在 $Q_R$ 内的不同公共点数除以 $\log R$ 依概率趋于无穷。确实，对固定 $M>0$ 取 $t=M\log R/\mathcal B_R\to0$ 用该文低尾即可。

(3) 给出的是内壳和的下界。所需全尺度比较 $\mathcal B_R\lesssim D_R$ 还要求内壳和被末尺度控制。即使每个 $a_i$ 都趋于无穷，也不能单由数列发散得到这一步。
