# 首根附近的负权圈与任意重合的对角元

研究推导，待复核。沿用原单元的[删标记判据](../../../ising-to-o-n/work/dimer-hit/cubic/first-delete.md)。以下对任意阶给出一段不要求对角元间隔的首根比较，包括原来[路径展开](../../../ising-to-o-n/work/dimer-hit/path-flow.md)未覆盖的对角多重简并。还给出三标记时所有整数 $N\ge2$ 上的全根交错反例。这里不推断留数前缀的反号。

## 设定

令 $\alpha=N/2\ge1$，高斯表的 $N$ 列独立，均为零均值、协方差 $A$。$A$ 对称正定，且可分解为非负向量的外积之和。如 $A^{-1}$ 非对角非正即满足。对指标子集 $T$，记
$$
     F_T(x)=\mathbb E\prod_{i\in T}
                  \frac{(X_i+\mathrm i\sqrt{2x}\,e_1)^2}{2},
      \qquad r_T=\min\{x>0:F_T(x)=0\}.
$$
平方为双线性，$F_\varnothing=1$，$r_\varnothing=\infty$。根全正见[实根性](../../../ising-to-o-n/work/dimer-hit/cubic/first-delete.md#实根性与归一化)。令 $S$ 为全指标，$n=|S|$，写
$$
   a=\min A_{ii},\quad b=\max A_{ii},\quad
   h=\max_{i\ne j} A_{ij},\qquad \rho=\max_i\sum_{j\ne i} A_{ij}.
$$

## 两个结论

**删点。** 若存在 $x_0\in(0,\alpha a)$ 及 $t\in(0,\alpha a-x_0)$ 使得
$$
  \boxed{\qquad x_0\ge\alpha h/2,\qquad
       \rho<t,\qquad t+x_0[(1-\rho/t)^{-2}-1]<\alpha a-x_0,\qquad}       \tag{1}
$$
则 $r_S>x_0$，且每个非空 $T$ 及其中的 $i$ 均满足 $r_T\le r_{T-i}$。特别当所有对角元为一时，可取 $x_0=\alpha/2,\ t=\alpha/4$，只要求 $\rho<\tfrac14(1-\sqrt{2/3})\alpha$。

**首根切向比较。** 进一步，令 $x=r_S$，假设 $A$ 逐项正。如果
$$
 \begin{split}
    &x\ge\alpha h,\qquad 2x\ge\alpha b ,
                   \qquad\text{或}\\
    &\alpha h\ge x>\alpha h/2,\qquad 3x\ge\alpha(b+h),
 \end{split}                                                        \tag{2}
$$
则[首根的切向二次型](../../../ising-to-o-n/work/dimer-hit/orthogonal.md#一条充分的切向比较)半正定。这里要求 (1)，(2) 两个分支任选一个。另外一个充分条件为
$$
                   \frac{h}{2x-\alpha h}\le\frac{1}{n(n-1)}
                   \quad(2x>\alpha h,\ n\ge2).                      \tag{3}
$$
故当对角元下界为正且 $n$ 固定时，不需对角元彼此分离，$h$ 充分小即可。对于任意阶且等对角元一时，可改取
$$
       x_0=2\alpha/3,\quad t=\alpha/6,\qquad
                    \rho<\tfrac16(1-2/\sqrt5)\alpha .
$$
这里用了 $h\le1$。根值和小量条件都有显式余量；非负 $A$ 可在需要首根删点的结论中取连续极限。以上只证首根，不声称其余所有谱前缀半正定。

若还满足 $A^{-1}$ 非对角非正且 $A^{-1}\mathbf1\ge0$，则由所引[切向最大值原理](../../../ising-to-o-n/work/dimer-hit/orthogonal.md#用最大值原理消去重复标记)，在这些首根切向充分条件下，任意额外增添一个高斯标记也有首根删标比较。这里扩大的协方差仍须有逆 $M$ 和超调和性质，但未要求新增列的非对角小量条件。子集的首根删点前提由第一条提供。

## 覆盖展开中的一类负权

由[圈与开路径覆盖](../../../ising-to-o-n/work/dimer-hit/cubic/first-delete.md#插入标记的公式)，$F_T$ 为不交覆盖之和，每个有向圈乘 $\alpha$，每条开路径乘 $-x$，每弧都乘 $A_{ij}$。把每条开路径补上末点回到起点的弧。单点读数是 $d_i=\alpha A_{ii}-x$。对任何长度至少二的有向简单圈 $P$，合计该圈本身和所有断去一弧所得的有向路径，得到权 $-w_P$，其中
$$
           w_P=x\sum_{e\in P}\prod_{f\in P-e} A_f
                                -\alpha\prod_{f\in P} A_f .
$$
二圈只有一个方向类，但断边时有两种。若 $x\ge\alpha h/2$，所有 $w_P\ge0$。因此
$$
           F_T=d_i F_{T-i}
                       -\sum_{P\subseteq T:\ i\in P} w_P F_{T-P}.       \tag{4}
$$

先证明 $0\le x\le x_0$ 时 $F_T>0$ 且 $F_T/F_{T-i}\ge t$。这段中 $w_P$ 不必为正。对 $|T|$ 归纳，(4) 只保留 $w_P$ 中的正部分作下界。长度 $m$ 的断边圈给一条 $m$ 点有向简单路，其中 $i$ 的位置有 $m$ 种，向两侧求和后总路权至多 $m\rho^{m-1}$。归纳给 $F_{T-P}/F_{T-i}\le t^{1-m}$。遂得
$$
       \frac{F_T}{F_{T-i}}\ \ge\ \alpha a-x_0-
             x_0\sum_{m\ge2}m(\rho/t)^{m-1}>t .
$$
接着对 $|T|$ 归纳比较第一根。在所有真子集首根的最小值处，各真子集非负。取达到最小值的一个 $T-i$，它存在是因较小集合之间的归纳比较。这一点处 (4) 第一项为零，其余均非正，所以 $F_T$ 首根不更大。若 $A$ 逐项正且 $x_0>\alpha h/2$，则二圈都严格贡献，逐阶删点严格。即使 $x_0=\alpha h/2$，实际首根严格大于它，结论相同。

## 行和与切向比较

以下在 $x=r_S$，先取 $A$ 逐项正。对所有有向简单路 $\gamma:i\to j$，记 $a_\gamma=\prod_{e\in\gamma}A_e$，$\ell_\gamma=\sum_{e\in\gamma}1/A_e$。$i=j$ 时只含单点，权一、$\ell_\gamma=0$。设
$$
       R_{ij}=\sum_{\gamma:i\to j}a_\gamma F_{S-\gamma},\qquad
       D_{ij}=\sum_{\gamma:i\to j}\ell_\gamma a_\gamma F_{S-\gamma},
       \qquad M=R\mathbf1,\qquad C=\alpha R-xD .
$$
$R$ 逐项非负，$R_{ii}=F_{S-i}>0$。所需是 $C$ 在 $M^\perp$ 半正定。由[光锥变量与首根](../../../ising-to-o-n/work/dimer-hit/orthogonal.md#用最大值原理消去重复标记)中的实稳定多项式，$D$ 在 $M^\perp$ 非正。具体地，把每条开路径的 $-x$ 改为 $-x+z_i$，其中 $i$ 是该路径起点。得到关于 $z$ 的实稳定多仿射多项式，在 $z=0$ 值为零，梯度为 $M$。两次偏导恰为 $D$，因为把从第二个指定点起步的路径反向，两段用一条记号弧拼起来就是 $\ell_\gamma$ 中划去一边的记号。沿全一方向的最大根在此为零，且简单；最大根关于任意实平移的凸性给出 $D|_{M^\perp}\preceq0$，亦见[根和的凹性](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#有限多项式)。故只须证 $R\succeq0$。

把 (4) 中的圈均从 $i$ 起步，最后一个点记为 $j$，去掉 $ji$。则
$$
       (\alpha A_{ii}-x)R_{ii}
        =\sum_{j\ne i}\sum_{\gamma:i\to j}
               [x+A_{ij}(x\ell_\gamma-\alpha)]a_\gamma F_{S-\gamma}.
$$
在 (2) 第一种情形，方括号至少是 $x$。在第二种情形，方括号至少是 $\min(x,2x-\alpha h)$，因为 $\ell_\gamma\ge1/h$。两种情形均使 $R$ 对角占优。下节的路径比较另给 (3)。

## 用二圈迭代控制任意路

这一步不要求对角元上界。在 $x=r_S$ 及任意 $T\subseteq S$ 中置
$$
          D_{ij}(T)=F_{T-i}F_{T-j}-F_TF_{T-\{i,j\}}
                        \qquad(i,j\in T,\ i\ne j).
$$
这里带集合自变量的记号与上一节的矩阵不同。用 (4) 在两处消去 $i$，得到
$$
 \begin{aligned}
 D_{ij}(T)={}&
       \sum_{P\ni i,j}w_P F_{T-P}F_{T-\{i,j\}}\\
      &+\sum_{P\ni i,\ P\not\ni j}w_P
        \left(F_{T-P}F_{T-\{i,j\}}-F_{T-i}F_{T-P-j}\right).
 \end{aligned}                                                       \tag{5}
$$
只取 $T$ 内的圈。归纳得每项非负。事实上前一行显然，后一行的括号用较小集合的同一结论，即 $F_{U}/F_{U-j}$ 随 $U$ 包含更多点时非增，从 $T-P$ 逐点增至 $T-i$。用到的真子集分母均严格正。

只保留二圈，记 $w_{ik}=A_{ik}(2x-\alpha A_{ik})$，即得
$$
      D_{ij}(T)\ge w_{ij} F_{T-\{i,j\}}^2+
                  \sum_{k\in T-\{i,j\}}w_{ik}D_{kj}(T-i).
$$
从 $S$ 开始迭代，再用 $F_S=0$，有
$$
      R_{ii}R_{jj}\ge\sum_{\gamma:i\to j}
                       F_{S-\gamma}^2\prod_{e\in\gamma}w_e .
$$
因此对 $R_{ij}$ 使用 Cauchy 得
$$
       \frac{R_{ij}^2}{R_{ii}R_{jj}}
             \le\sum_{\gamma:i\to j}
                       \prod_{e\in\gamma}\frac{A_e}{2x-\alpha A_e}.
                                                                    \tag{6}
$$
如果每个边因子至多 $u$，则长 $k$ 的路至多 $(n-2)^{k-1}$ 条，故 (3) 下右侧至多 $u/[1-(n-2)u]\le1/(n-1)^2$。于是按对角元归一后的 $R$ 对角占优。稀疏矩阵也可直接用 (6) 各行平方根的和检验，无须把全部边因子取同一上界。

## 三个标记已不能全根交错

固定 $0<u<1/2$，令 $\varepsilon>0$ 足够小。取旧协方差以及加入第三点后的矩阵
$$
    A=\begin{pmatrix}1&\varepsilon\\\varepsilon&1\end{pmatrix},
 \qquad
    A_+=\begin{pmatrix}
        1&\varepsilon&u\\ \varepsilon&1&u\\ u&u&1/\varepsilon
          \end{pmatrix}.
$$
$A_+$ 正定且逆的非对角严格负、行和严格正。用 Schur 补可见，第三列相对旧协方差的回归列为 $u\mathbf1/(1+\varepsilon)$，其和小于一；条件方差为 $1/\varepsilon-2u^2/(1+\varepsilon)$。逆阵前两行相交的非对角元为 $-(1-u^2)\varepsilon+O(\varepsilon^2)$，两行和趋一。

旧式为
$$
   F(x)=(\alpha-x)^2-2\varepsilon x+\alpha\varepsilon^2,
   \qquad r_\pm=\alpha+\varepsilon\pm
                     \sqrt{2\alpha\varepsilon+(1-\alpha)\varepsilon^2}.
$$
在较大的根 $x=r_+$ 上，增加第三点后有
$$
        F_+(r_+)=-2\alpha u^2+o(1)<0 .
$$
直接用[插入公式 (4)](../../../ising-to-o-n/work/dimer-hit/cubic/first-delete.md#插入标记的公式)。因 $F=0$，第三点的对角不贡献；$M=(\alpha-x+\varepsilon)\mathbf1=o(1)$，$C$ 的两个对角为 $\alpha(\alpha-x)=o(1)$，两个非对角均为 $\alpha\varepsilon-x\to-\alpha$，所以留下所示常数。因 $F'(r_+)>0$，$F_+/F$ 在 $r_+$ 处的留数严格为负，与全根交错不容。最小根及留数前缀仍由原单元[至多两个旧标记](../../../ising-to-o-n/work/dimer-hit/cubic/residue.md)的结论控制。
