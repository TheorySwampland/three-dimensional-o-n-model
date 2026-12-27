# 交错排列的四阶张量切片

**研究推导，待复核。** 用[宽纪录的磁窗单位](spaced.md#结论)及[两对变量的正性](../summable/average.md#两对变量的正性)。以下有限图论证只需 $K v=v>0$、$\|v\|_2=1$ 和
$$
          \sup_j\sum_i \mu_i k_{ij}^p\le C,\qquad
        \mu_i=v_i^2,\quad k_{ij}=K_{ij}/(v_i v_j),\quad p>1 .
$$
宽纪录下可取 $1<p<3/\rho$。记 $\eta^4=1-\mathbb E(v^\top Y^1)^4/3\to0$。

## 任意有限分量数

用 $i,j$ 作格点单位列。对任意实窗 $|f|,|h|\le v$，存在 $a>0$ 使
$$
       \boxed{\quad
          \sum_{i,j}|S(i,f;j,h)|^2\lesssim\eta^{4+a}.
       \quad}                                                       \tag{1}
$$
重要的是两个自由指标分居两对。留在同一对的矩阵 $B_f(i,j)=S(i,j;f,f)$ 在 $f\ge0$ 时半正定且逐项非负，但光用 $B_f(i,j)\le v_i v_j$ 和 $B_f(v,v)\le\eta^4$ 只给 $\|B_f\|_{\rm HS}^2\le\eta^4$。

先设 $h\ge0$。固定 $j$，令 $P_j(x,y)=S(x,y;j,h)/v_j$。该矩阵半正定。由正交配对质量非负及 $Kh\le v$，
$$
          0\le P_j(i,i)\le K_{ij}(Kh)_i/v_j\le \mu_i k_{ij}.
$$
故 $\operatorname{tr}P_j\le1$。对 $|u|\le v$ 还有
$$
    P_j(u,u)\le P_j^{\,*}(u,u)
        := S(u,u;j,v)/v_j\le C\eta^2 .
$$
第一步用[正交四阶型 (1)](../traceaxis/exchange.md#正交亏损的符号)，第二步为该处 $S(x,x;i,f)\le27 W\sqrt d$，取 $f=v,i=j$。也可把 $u$ 拆成两份非负窗，对每份 $w$ 用
$S(j,v;w,w)^2\le S(j,j;w,w)S(v,v;w,w)\le v_j^2\eta^4$。

把指标分成 $A=\{i:k_{ij}\le\eta^{-1}\}$ 和余下的集合。后一压缩的迹至多 $C\eta^{p-1}$。设第一压缩有正本征值 $\lambda$ 和单位本征向量 $b$，在其余位置延零。则
$$
  \lambda b_i^2\le P_j(i,i)\le\mu_i/\eta\quad(i\in A),\qquad
  \eta\lambda^2=P_j(\sqrt{\eta\lambda}\,b,\sqrt{\eta\lambda}\,b)
                         \lesssim\eta^2 .
$$
故第一压缩范数至多 $C\eta^{1/2}$。全矩阵范数由两个压缩的范数和上控，可将 Gram 列按两部分分开后在另一侧求和。令 $a=\min(1/2,p-1)$，则
$$
     \sum_{i,j}|S(i,f;j,h)|^2
         =\sum_j v_j^2\|P_j f\|_2^2
         \lesssim\eta^a\sum_j v_j^2 P_j(f,f)
         =\eta^a O(S(f,f;v,h))\lesssim\eta^{4+a}.
$$
带号 $h$ 拆成两份即得 (1)。

## 三、四分量

对 $N=3,4$，同对的两个自由指标也满足
$$
       \boxed{\qquad
          \sum_{ij}|S(i,j;f,h)|^2\lesssim\eta^{4+a},
                 \qquad |f|,|h|\le v .
       \qquad}                                                      \tag{2}
$$
确实只须非负的 $f=h$，其余由拆正负及极化。用[两个角块的振幅格条件](../amplitude/tilt.md)，给定两块的半径，两个角块独立，分别取其中一色。$Y_i^1 Y_j^1$ 及 $(Y_f^2)^2$ 的条件期望分别沿第一块半径单调增加及减少，因而
$$
     a(ij;ff)=K_{ij}K(f,f)-\mathbb E Y_i^1Y_j^1(Y_f^2)^2\ge0 .
$$
所以 $0\le S(i,j;f,f)\le S(i,j;f,f)+a(ij;ff)=2 S(i,f;j,f)$。套用 (1) 即证。对 $N\ge5$，此处只要
$a(ij;ff)\ge-(1-c) S(i,j;f,f)$，其中 $c>0$ 固定，就有相同推论。未证明这个额外条件。

(2) 成立时，任意两根复混色标记 $F,H$ 的模均至多 $v$，则
$$
 \|\kappa(Y,Y,F^\top Y,H^\top Y)\|_{\rm HS}\lesssim\eta^{2+a/2},
 \qquad
 \|\kappa(Y,F^\top Y,F^\top Y,F^\top Y)\|_2\lesssim\eta^{3+a/4}.
                                                                    \tag{3}
$$
第一式把每个四腿配对系数写成三个 $S$ 的加减，即 (1) 和 (2)。第二式完全照[单腿的三次项](palette.md#单腿的三次项)，用 (2) 代替该页中需要平方可积性的行集合论证。于是[逐色加场 (4)](palette.md#同一根场的全部次数)的三个界仍成立，均值误差的幂取 $a/4$。

## 在原点附近用复锥场

即使不假设 (2)，对所有 $N$ 仍有下列一致结论。取 $U=(-\mathrm i Y^1,Y^\perp)$，$C=\pi UU^\top$。对任意复混色标记 $|F_i|\le v_i$，以 $\exp(t F^\top U)$ 归一，读出 $U$ 的均值 $m(t)$ 和协方差 $\Sigma(t)$。则
$$
      \boxed{\qquad
           \|m(t)-t C F\|_2+\|\Sigma(t)-C\|_{\rm HS}\lesssim1,
                         \qquad |t|\le c/\eta .
        \qquad}                                                     \tag{4}
$$
常数与 $K$ 的平方谱和无关。先令 $F$ 在 $v\otimes e_1$ 的小实锥邻域内，给 $U$ 换用固定有限个闭锥标号作基。此时[两份实平方 (3)](factor.md#求平方和)的 $J\lesssim\eta^4$，因 $l_i\lesssim v_i$ 且 $F$ 能扣去固定小倍数的全部加权基方向。分母四阶界由[两对变量](../summable/average.md#两对变量的正性)给出。协方差的一阶导数为零，二阶导数范数至多 $C\eta^2$ 由 (1) 和 (2) 前述无额外幂的同对界得到。故所引 (3) 适用。一般 $F$ 逐个 Taylor 系数用[闭锥极化](palette.md#同一根场的全部次数)，缩小常数 $c$ 即可。这里及下文都不将 (4) 的协方差项直接当作趋零。
