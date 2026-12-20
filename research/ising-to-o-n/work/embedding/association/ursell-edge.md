# 四点响应的最优单边系数

在[路径余量](ursell-path.md)的有限零场铁磁 Ising 图上，令
$$
       A=G_{ac}G_{bd}+G_{ad}G_{bc},\qquad
       D=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d).
$$
偏导 $'$ 指增加任意一条边 $e$ 的强度。在 $a=b$ 或 $c=d$ 时 $D\equiv0$，下文取 $a\ne b,\ c\ne d$，允许两对之间有重复标号。

设 $c,d$ 有一条强度为 $J\ge0$ 的直接边。没有直接边时可取 $J=0$。则
$$
 \boxed{\qquad
       D'\ \le\ \operatorname{sech}(2J)\, A'.
       \qquad}                                                       \tag{1}
$$
换言之，$-U'(a,b,c,d)\ge(1-\operatorname{sech}(2J))A'$。这里 $U$ 为四阶 Ursell 函数。该系数在只指定 $J$ 的意义下最优。

## 非负外场下截断二点的边响应

先证一个较一般的引理。对有限铁磁 Ising 图，在场 $H\ge0$ 下分别记磁化和截断二点为 $M_i(H),C_{ij}(H)$。$G_{ij}$ 只指零场二点。则
$$
           \boxed{\quad \partial_{J_e} C_{ij}(H)
                           \le \partial_{J_e} G_{ij} .\quad}          \tag{2}
$$
这也适用于将任意一组自旋固定为正的情形。左侧允许为负。

使用 [Camia、Jiang 与 Newman 勘误引理 1 及式 (15)](https://arxiv.org/abs/2611.09151) 的双流分解。沿用[删去一个分量](ursell-path.md#删去一个分量)的记号，$w_S^{xi}$ 为零场下双流的 $x,i$ 分量质量，$\bar S$ 表示删去 $S$ 的诱导图。任一标号已删的单点均值或截断二点均取零。以 $Z(H)$ 记配分，置
$$
        w_S^{xi}(H)=w_S^{xi}
           \left(\frac{Z_{\bar S}(H)/Z_{\bar S}(0)}
                            {Z(H)/Z(0)}\right)^2 .
$$
双流分量公式在实场给出
$$
 \begin{aligned}
      C_{xi}(H)&=\sum_S w_S^{xi}(H),\\
      \partial_{J_{uv}} M_i(H)
         &=\sum_{(x,y)=(u,v),(v,u)}\ \sum_S
                              w_S^{xi}(H)\, M_y^{\bar S}(H).
 \end{aligned}                                                       \tag{3}
$$
第一式可将虚场恒等式的分母乘回再解析延拓，因为有限图上一切未归一配分和矩都是整函数。在实轴上配分为正。第二式亦可由第一式直接推得。确实
$\partial_{J_{uv}}M_i=\partial_{H_i}(C_{uv}+M_uM_v)$，
且 $\partial_{H_i} C_{uv}=\partial_{H_v} C_{ui}=\partial_{H_u}C_{vi}$。
将这两个相等的导数取平均，利用
$$
       \partial_{H_k} w_S^{xi}(H)
              =-2w_S^{xi}(H)(M_k(H)-M_k^{\bar S}(H))
$$
就得到 (3)。

由 Griffiths 的删边比较，所有 $M_k-M_k^{\bar S}\ge0$，所以 $w_S^{xi}(H)\le w_S^{xi}(0)$。由 (3) 第一式，在全图及任何诱导图上都有 $0\le C_{xi}(H)\le G_{xi}$。再对 (3) 第二式用 $\partial_{H_j}$，得
$$
 \begin{aligned}
   \partial_{J_{uv}}C_{ij}(H)
      &=\sum_{(x,y),S} w_S^{xi}(H)
          [C^{\bar S}_{yj}(H)
            -2M_y^{\bar S}(H)(M_j(H)-M_j^{\bar S}(H))]\\
      &\le \sum_{(x,y),S} w_S^{xi}(0)G^{\bar S}_{yj}
        =\partial_{J_{uv}} G_{ij}.
 \end{aligned}
$$
末式是在零场使用同一个等式。把部分场送到正无穷即可固定对应自旋。所有导数都能写成有限个自旋矩的多项式，故逐项收敛。这就证明 (2)。

## 端点插值

先取 $e$ 异于该边。写 $h=\tanh J$，删去这条直接边时的量加下标 $0$，并令
$$
 \ell=G^0_{cd},\qquad V_0=A_0-D_0,\qquad
            B_0=G^0_{ac}G^0_{bc}+G^0_{ad}G^0_{bd}.
$$
加回直接边时，每个自旋矩用 $1+h\sigma_c\sigma_d$ 重加权，分母为 $1+h\ell$。例如 $G_{ac}=(G^0_{ac}+hG^0_{ad})/(1+h\ell)$。于是
$$
         A(h)=\frac{(1+h^2)A_0+2hB_0}{(1+h\ell)^2},\qquad
         D(h)=\frac{(1-h^2)D_0}{(1+h\ell)^2}.                        \tag{4}
$$
第二式亦可直接微分 $G_{ab}$ 对所加边强得到。

置 $q=2h/(1+h^2)$。因 $\operatorname{sech}(2J)=(1-h^2)/(1+h^2)$，将 (4) 对 $e$ 求导后，(1) 等价于
$$
          V_0'+qB_0'\ \ge\
                 \frac{2h\ell'}{1+h\ell}(V_0+q B_0).                 \tag{5}
$$
在 $h=0$，由 [Camia、Jiang 与 Newman 勘误定理 1](https://arxiv.org/abs/2611.09151) 的四点情形，有 $V_0'\ge0$。也可直接用[删分量式 (4)](ursell-path.md#删去一个分量)。
在 $h=1$ 处需要更精确的比较。在删边图上把 $c,d$ 都固定为正，分别记钉住后的均值、二点及截断二点为 $M^+,G^+,C^+$。由全局反号对称，
$$
      M_a^+=\frac{G^0_{ac}+G^0_{ad}}{1+\ell},\qquad
      G^+_{ab}=G^0_{ab}+\frac{D_0}{1+\ell}.
$$
因此
$$
       \frac{V_0+B_0}{(1+\ell)^2}
           =\frac{G^0_{ab}+\ell G^+_{ab}}{1+\ell}-C^+_{ab}.
                                                                    \tag{6}
$$
右侧随每条边强不减。事实上 $G^+_{ab}\ge G^0_{ab}$ 且 $\ell'\ge0$。又
$(C^+_{ab})'\le (G^0_{ab})'$ 由 (2) 得到，
$(C^+_{ab})'\le (G^+_{ab})'$ 则用 $M_a^+ M_b^+$ 递增。对 (6) 求导即得
$$
                V_0'+B_0'\ge\frac{2\ell'}{1+\ell}(V_0+B_0).
$$
若 $e$ 也连接 $c,d$，钉住后它只给配分多乘常数，两种钉住后的读数导数均为零，这一步同样成立。

取两个端点的凸组合有
$$
     V_0'+qB_0'\ge q\,\frac{2\ell'}{1+\ell}(V_0+B_0).
$$
由于 $\ell',V_0,B_0\ge0$，只需逐项比较。$B_0$ 项用 $h(1+\ell)\le1+h\ell$，$V_0$ 项用
$$
   q(1+h\ell)-h(1+\ell)
     =\frac{h(1-h)[1+h-(1-h)\ell]}{1+h^2}\ge0 .
$$
这就证明 (5)。若 $e$ 正是所加边，(4) 给 $D'\le0$，而 $A'\ge0$，故 (1) 仍成立。

## 尖锐性与可缩并子图

取四点链 $a,c,d,b$，中心边强 $J$，两臂边强的双曲正切分别为 $s,t$。由树上的边符号独立，$D=(1-h^2)st$，$A=(1+h^2)st$。取 $e$ 为任一臂上的边，另一臂的边强为正，(1) 即取等号。因此即使限定在树上，该系数亦不能统一降低。

也允许把 $c,d$ 之间的直接边换成一个任意有限零场铁磁子图，只要它和其余图仅在 $c,d$ 两点相接，且 $a,b$ 不在子图内部。将子图内点积分，余下配分只读 $\sigma_c\sigma_d$，等价于一条边，$h$ 等于该子图单独计算的 $c,d$ 二点。若 $e$ 在子图外，直接使用 (1)。若 $e$ 在子图内，则 $h$ 随 $J_e$ 递增，由 (4) 仍有 $D'\le0$。

这个缩并要求所取子图只有两个接点。全图中的任意长路径通常不具备此性质，可另用[路径余量](ursell-path.md)。将 (1) 中的 $h$ 换为未删任何边的全图 $G_{cd}$ 是否总成立，本页未决定。
