# 删标记的留数前缀

## 比单根交错弱的条件

取[首根删点](first-delete.md)的归一化 $U=\mathbf1$，$N=2\alpha\ge2$。记 $F=F_S$，$F_+=F_{S+j}$，$S$ 有 $n$ 枚标记。假设旧根 $0<r_1<\cdots<r_n$ 全单，写
$$
      R(x)=\frac{F_+(x)}{F(x)}
              =-x+d+\sum_{i=1}^n\frac{c_i}{x-r_i},
        \qquad C_k=\sum_{i\le k} c_i .
$$
相对[新增一点的留数记号](../../infrared/wave-root.md#对数导数和所需的协方差)，本页用半平方频率，且标记除以二。该文的 $t_i$ 对应 $r_i=t_i^2/2$，该文的 $r_\nu$ 对应本页 $c_\nu/r_\nu$。

考察条件
$$
                           C_k\ge0\quad(1\le k\le n).                  \tag{1}
$$
这允许后面的根有负留数。它直接给 $c_1\ge0$，故 $F_+(r_1)\le0$，新增标记的首根不增。此外对 $s\ge0$，
$$
       R(-s)=s+d-\sum_i\frac{c_i}{s+r_i},\qquad
       (-1)^{m+1}\frac{d^m}{ds^m}[R(-s)-s]
             =m!\sum_i\frac{c_i}{(s+r_i)^{m+1}}\ge0
                   \quad (m\ge1).
$$
最后一步按递减权求和分部。特别地，径向标记在实场中的均值增长率至少为自由高斯的增长率。由此得到[主子积和式比较的充分条件](../../infrared/wave-root.md#对数导数和所需的协方差)。任意阶数下的 (1) 仍未证明。

## 共同增量保持留数前缀

在全部点上加入一份共同的独立高斯，方差记作 $t$，新点也一起加入。则 (1) 从 $t=0$ 传递到任意 $t>0$。若旧根在 $t=0$ 单，传递后的所有不等号均严格。这是[谱余项流](../flow.md)中马氏交换对另一个量的应用，这里不需控制任意有符号方向。

由[径向热算子](repeat.md#树上可把源和重复点分开)，
$\dot F=-\mathcal D_\alpha F,\ \dot F_+=-\mathcal D_\alpha F_+$，其中
$\mathcal D_\alpha=x\partial_x^2+\alpha\partial_x$。因此
$$
     \dot R=-x R''-(\alpha+2x F'/F)R'.
$$
在每个旧根处取一次极点的系数，得到
$$
 \boxed{\qquad
       \dot c_i=2r_i+
           \sum_{j\ne i}\frac{2(r_i c_j-r_j c_i)}{(r_i-r_j)^2}.
       \qquad}                                                        \tag{2}
$$
确实 $R'=-1-\sum c_i/(x-r_i)^2$，$F'/F=\sum1/(x-r_i)$。三阶极点消去，$2x F'/F$ 给 $2r_i$。交叉项
$2x c_i/[(x-r_i)^2(x-r_j)]$ 在 $r_i$ 处给 $-2r_j c_i/(r_i-r_j)^2$，在 $r_j$ 处给 $2r_j c_i/(r_i-r_j)^2$。已有的[根流](repeat.md#laguerre-微分的根流)保证旧根保持正且互异。

在 (2) 中对 $i\le k$ 求和。跨越 $k$ 的交换项对 $c_i$ 的系数为
$$
 d_i=\begin{cases}
        -\displaystyle\sum_{j>k}\frac{2r_j}{(r_i-r_j)^2},&i\le k,\\
         \displaystyle\sum_{j\le k}\frac{2r_j}{(r_i-r_j)^2},&i>k .
      \end{cases}
$$
在 $k$ 两侧分别递减。于是
$\dot C_k=2\sum_{i\le k}r_i+\sum_{i<n}(d_i-d_{i+1})C_i+d_n C_n$
只可能在 $C_k$ 上有负系数，源项严格正。首次接触零的论证给结论。

## 最末前缀与两枚旧标记

置 $A$ 为旧协方差，$b$ 为新旧交叉列，$B=A^{-1}$，$u=B\mathbf1$。由逆 $M$ 与超调和条件有 $b=Av,\ v\ge0,\ \sum v_i\le1$。则
$$
 \begin{aligned}
       C_n&=\operatorname{tr}(G W),\\
       G&=(\alpha-1)I+\mathbf1\mathbf1^\mathsf T,\qquad
       W=\operatorname{diag}(b)A+A\operatorname{diag}(b)-bb^\mathsf T .
 \end{aligned}                                                        \tag{3}
$$
事实上旧根之和是 $\operatorname{tr}(G A)$，可在[覆盖展开](first-delete.md#插入标记的公式)中只取一条矩阵弧读出。再用[根处微分](../../infrared/wave-root.md#根处公式)，各 $c_i$ 是沿 $W$ 对 $r_i$ 的协方差方向微分。也可直接在插入公式的 $R$ 中读出 $x^{-1}$ 的系数。由于
$$
    B W B=B\operatorname{diag}(b)+\operatorname{diag}(b)B-vv^\mathsf T
$$
非对角非正，且行和为 $v(1-\sum v_i)+\operatorname{diag}(b)u\ge0$，故 $W$ 半正定。$G$ 也半正定，给出 $C_n\ge0$。

当旧标记至多两枚时，(1) 成立。除了 (3)，只需[三枚标记的首根比较证明](first-delete.md#三个标记)给出的 $F_+(r_1)\le0$。这里用的是首根处的函数符号本身。

## 更弱的 Laplace 条件

即使不要求 (1)，以下性质仍由共同增量保持，
$$
           g(s)=\sum_i c_i e^{-r_i s}\ge0\qquad(s\ge0).              \tag{4}
$$
这仍给首根比较及实场均值的上述每阶符号，前者取 $s\to\infty$，后者用正权积分。为看出 (1) 蕴含 (4)，只须对指数权求和分部。以下仍以 $t$ 表示共同方差，点表示对 $t$ 求导，撇号表示对 $s$ 求导。

置 $f(s)=\sum_i e^{-r_i s}$。由 (2) 或分式的热方程，
$$
 \boxed{\quad
  \dot g(s)=s^2g'(s)+(2-\alpha-2n)s g(s)
       +2\int_0^s[-f'(s-v)]\,v g(v)\,dv-2f'(s).
       \quad}                                                       \tag{5}
$$
例如，以 $\mathcal L h(x)=\int_0^\infty e^{xs}h(s)\,ds$，$x<r_1$，
有 $F'/F=-\mathcal L f,\ R=-x+d-\mathcal L g$，这两处左边按 $x$ 求导或取值。由热方程在无穷远读出 $\dot d=\alpha+2n$。代回得到
$$
  \mathcal L\dot g=
       -x\mathcal L(s^2g)-\alpha\mathcal L(sg)
          +2x\mathcal L f\cdot\mathcal L(sg)
          +2n+2x\mathcal L f .
$$
用 $x\mathcal L h=-h(0)-\mathcal L h'$ 及卷积公式便得 (5)。

为证明保持性，把 $e^{r_1 s}g(s)$ 在 $s=\infty$ 的值补为 $c_1$。它在紧化的 $[0,\infty]$ 上连同时间导数都连续，因为任意有限时间内各根间距有正下界。在某一时刻若 (4) 成立，每个有限的零点处有 $\dot g>0$。确实正的内点为极小点，(5) 的积分非负且末项严格正。$s=0$ 处也由 (5) 得出。若无穷处 $c_1=0$，则由 (2)
$$
       \dot c_1=2r_1\left(1+\sum_{j>1}\frac{c_j}{(r_j-r_1)^2}\right)
           =2r_1\left(1+\int_0^\infty s e^{r_1 s} g(s)\,ds\right)>0 .
$$
所以每个非负时刻后紧邻的小时间内严格正，且不可能从严格正首次接触零。紧化步骤排除了从无穷远出现负号。于是 (4) 保持。

## 对角块以及从它出发的闭包

设旧协方差为对角阵，$A_{ii}=a_i$，$r_i=\alpha a_i$ 已按升序排列且互异。此处允许给定任意 $b_i=a_i v_i$，$v\ge0,\ \sum v_i\le1$。即使在增添一个新点后未必有逆 $M$ 性，(1) 仍成立。直接用插入公式可得
$$
          c_i=2r_i b_i-\alpha b_i^2
                    -2r_i\sum_{j\ne i}\frac{b_i b_j}{r_i-r_j}.
$$
前缀内的无序对总贡献为 $-2b_i b_j$，跨越前缀的贡献非负。因此
$$
   C_k\ge 2\alpha\sum_{i\le k} a_i b_i
           -(\alpha-1)\sum_{i\le k}b_i^2-\left(\sum_{i\le k} b_i\right)^2
       \ge\alpha\sum_{i\le k}a_i b_i .
$$
最后用 $b_i\le a_i$ 和 $\sum b_i/a_i\le1$。

现在把所有旧方差一齐加上公共部分，令 $A=\operatorname{diag}(a_i)+t\mathbf1\mathbf1^\mathsf T$，$b=Av$。若 $\sum v_i=1$，则给新点也加同一份增量，恰得到所需的 $b$，故 (1) 保持。若 $\sigma=\sum v_i\in(0,1)$，对 $b_*=Av/\sigma$ 先用上一步。由插入公式，原 $b$ 对应的 $c_i$ 等于
$$
           \sigma^2 c_i(b_*)+2\sigma(1-\sigma) r_i \beta_i(b_*),
 \qquad
   \frac{b_*^\mathsf T M(x)}{F(x)}
                      =\sum_i\frac{\beta_i(b_*)}{r_i-x}.
$$
这里 $\beta_i(b_*)\ge0$。这是[根的速度](../../infrared/wave-root.md#根处公式)与 $b_*$ 的内积。故 (1) 对任意这类 $b$ 成立。$\sigma=0$ 时留数全零。各 $a_i$ 有重复但最后的根单时，由极限处理。

此外，允许给 $F_+$ 和 $F$ 共同乘上任意由独立标记组给出的固定多项式，留数表只插入零项。之后可再加公共高斯，并继续这样的两种操作。这给出允许初始块中有负的单个留数的闭包。各阶段的单根与根不重合要求可在只需末端根单时，由对子块作任意小的正比例缩放来处理，见[直和与树](../flow.md#直和与树)。
