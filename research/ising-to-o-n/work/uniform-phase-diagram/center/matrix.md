# 两种荷源下的随机矩阵与截断代价

用[圆周的二分图匹配](../../sector/matching.md#匹配表示)。本页给出有限二分图上的一种平方估计。对正在取样的那一张矩阵作空间截断时，可以用**边的势差平方**计算增加的源强。代价是还需估计同一张矩阵的逆。下一页给出[自由柱上的应用](rank.md)。以下为研究证明，待复核。

## 两组孔

有限二分图的行、列各有 $d$ 个顶点。边权 $b_{ij}\ge0$，行列编号使默认边 $b_{ii}>0$。行孔权 $q_i\ge0$，列孔权 $p_j\ge0$。每份匹配的权为所用边权和剩余孔权之积，配分记为 $Z(q,p)$。列记号放在第二个位置。令
$$
 A_{ii}=\sqrt{b_{ii}},\qquad
 A_{ij}=\sqrt{b_{ij}}\,\xi_{ij}\quad(i\ne j),
 \qquad H=\begin{pmatrix}Q&A\\-A^*&P\end{pmatrix},
$$
其中 $Q,P$ 是 $q,p$ 的对角阵。$\xi_{ij}$ 在单位圆上独立均匀，反向两条边也取独立相位。以 $\mathbb E_0$ 记此平均。$A$ 几乎处处可逆，因为行列式有非零常数项，逐变量使用一元多项式零集即可。

有
$$
 \det H=\sum_{|I|=|J|}
       q_I p_J |\det A_{I^c,J^c}|^2,\qquad
 \mathbb E_0\det H=Z(q,p).                                           \tag{1}
$$
下标集合表示对应的乘积。第一式按两组对角项展开，余下反对角块的行列式为所列模方。第二式因为每个子行列式内不同匹配使用不同的非默认边集，积分后的模方恰为永久式。以下使用概率
$$
            d\mathbb P=\frac{\det H}{Z(q,p)}\,d\mathbb P_0 .
$$
给定矩阵，按 (1) 首式的各项抽 $I,J$，不再给定矩阵后它们正是两组孔的位置。给出 $I,J$ 后相位律只用一个子行列式的模方。给定位置以后不能将其余相位一概当成独立均匀的。

写 $A^{-*}=(A^*)^{-1}$，定义
$$
       B=A^{-*}\sqrt P,\qquad
       \Xi=B(I+B^* Q B)^{-1/2},\qquad R=\Xi\Xi^* .
$$
则
$$
       R=(H^{-1})_{\rm 行,行},\qquad
       \sqrt Q R\sqrt Q\preceq I,\qquad
       A^*\Xi=\sqrt P(I+B^*Q B)^{-1/2}.                               \tag{2}
$$
可由消去列分量直接验证，或先用严格正 $p$ 作 Schur 补再取极限。中间一式用 $\sqrt Q B$ 的奇异值。给定 $A$ 后，对任意行集 $V$，令 $Q_V$ 表示只在 $V$ 保留的 $Q$，置 $W=\sqrt{Q_V}\Xi$。则
$$
       \mathbb E[t^{|I\cap V|}\mid A]=
                              \det(I+(t-1)WW^*) .                     \tag{3}
$$
确实把 $Q$ 换为 $Q+(t-1)Q_V$ 并取行列式比即可。故条件计数同分布于独立 Bernoulli 变量之和，参数是 $WW^*$ 的各本征值。

## 对同一矩阵新增一批列

取任意确定的复表 $c_{ij}$，置 $Y_{ij}=c_{ij}A_{ij}$。给列取非负对角阵 $S=\operatorname{diag}(s_j)$。有
$$
 \boxed{\quad
  \mathbb E\det(I+\sqrt S Y^* R Y\sqrt S)
       \ \le\ \frac{Z(q+u,p)}{Z(q,p)},\qquad
           u_i=2\sum_j s_j |c_{ij}|^2 b_{ij} .
 \quad}                                                             \tag{4}
$$
这里行列数、各权、$Q$ 的零点个数任意。特别是同一批相位可同时用于逆矩阵和新增各列。只将 $S$ 换成 $t S$ 并在 $t=0$ 取右导数还得到
$$
   \mathbb E\,\|\sqrt S Y^* \Xi\|_{\rm HS}^2
        \le \sum_i u_i\,\partial_{q_i}\log Z(q,p).
$$

证明 (4)。将左边乘 $Z(q,p)$，用 (2) 及行列式引理得到在 $\mathbb E_0$ 下把 $H$ 的行对角块改为 $Q+YSY^*$ 后的行列式均值。在 (1) 的展开中再用 Cauchy–Binet，这个行列式等于
$$
     \sum_{I,J,D:\,|I|+|D|=|J|}
        q_I p_J s_D\,
       \left|\det\big[\,A_{I^c,J^c}\ \ Y_{I^c,D}\,\big]\right|^2 .
$$
例如可先给新增的列各添一条单位对角项，用 Schur 补恢复 $YSY^*$，随后按所有对角项展开。$D$ 是这些新增列中未用对角项的编号。

在每个行列式中，给出一项的所有相位次数，就确定了每个非默认位置是否被使用。每一行只出现一次，未使用非默认位置的行只能使用本行默认编号的列。因此只剩下同一列编号出现两次时怎样分配给两列的选择，有至多 $2^{|D|}$ 种。先将同一相位单项式的系数合并，平方用 Cauchy，再作相位平均。所得上界为把各元换成模方后拼接矩阵的永久式乘 $2^{|D|}$。展开新增列的匹配，给新增列分到的行视为额外行孔，求和时放开这些行所选新增列的互异性。每个这样的行 $i$ 就给 $u_i$。其余匹配连同原行孔恰得 $Z(q+u,p)$，证毕。右导数比较也可直接保留 $|D|=1$ 的项。

## 从两个区域之间截断

给行与列分别赋实值 $f_i,f_j'$，对角阵记作 $F,F'$。要求在 $p_j>0$ 处 $f'_j=0$，在 $V$ 上 $f_i=1$。定义
$$
       Y=F A-AF',\qquad c_{ij}=f_i-f_j' .
$$
令 $D$ 是包含 $Y$ 的所有非零列的列集，$\iota_D$ 为补零嵌入，$S_D$ 是其上任意严格正对角阵，$S=\iota_D S_D\iota_D^*$。由 (2)，
$$
       Y^*\Xi=A^*F\Xi,\qquad W=\mathcal T\,\mathcal E,
       \quad
       \mathcal T=\sqrt{Q_V}A^{-*}\iota_D S_D^{-1/2},\qquad
       \mathcal E=S_D^{1/2}\iota_D^*Y^*\Xi .                            \tag{5}
$$
特别是即便 $p$ 很大，$\mathcal T$ 的公式中也没有它。它仍通过取样概率出现。

记 $n_1(\mathcal T)$ 为严格大于一的奇异值个数。则对任意 $a,b>0$ 使 $b<(\log 2)a$，有
$$
 \boxed{\quad
   \Pr\{n_1(\mathcal T)<a-b/\log 2\}
     \le \Pr\{\operatorname{Tr}WW^*<a\}
             + e^{-b}\frac{Z(q+u,p)}{Z(q,p)} .
 \quad}                                                             \tag{6}
$$
事实上压到 $\mathcal T$ 的左奇异向量中奇异值大于一的部分，$WW^*$ 的迹至多是该部分的维数，因为 $WW^*\preceq I$。在正交补投影 $\Pi$ 上，
$$
       \operatorname{Tr}(\Pi WW^*\Pi)\log2
          \le \log\det(I+W^*\Pi W)
          \le \log\det(I+\mathcal E^*\mathcal E).
$$
前式用 $0\le t\le1$ 时 $\log(1+t)\ge t\log2$，后式用 $\mathcal T^*\Pi\mathcal T\preceq I$。对末项用 (4) 和 Markov 即可。若已知孔数很少低于 $2a$，则 (3) 与一阶 Markov 还给
$$
      \Pr\{\operatorname{Tr}WW^*<a\}\le 2\Pr\{|I\cap V|<2a\}.
$$

因此可用新增源的配分比同时控制许多截断。相位独立性仅在未加权平均中使用，(6) 的概率始终含原行列式倾斜。
