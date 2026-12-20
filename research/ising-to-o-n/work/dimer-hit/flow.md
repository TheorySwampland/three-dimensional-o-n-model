# 加入公共高斯时的谱余项演化

取整数 $N=2\alpha\ge2$。本页证明[谱余项条件 (6)](../infrared/spectral-residue.md#一个充分的谱条件)在两个操作下保持，即取独立直和及加入一份公共高斯。因此对任意有限层次树的协方差、与根相配的窗口，可以同时证明全部谱余项前缀半正定、[首根切向比较](orthogonal.md)和[有符号径向四点界](../infrared/radial-sign.md)。单一公共因子的情形另见[独立叶点积分](../infrared/star-positive.md)。

全部图上若有第一前缀的半正定性，便有[有符号混合比较](leaf.md)。在 $N=2$ 这与[有限环反例](cubic/xy-cycle.md)矛盾。本页证明的保持性本身只需初图满足前缀条件。

## 记号及条件

沿用[一阶极点](../infrared/spectral-residue.md#一阶极点)。设 $A$ 为 $n$ 阶实对称正定逆 $M$ 矩阵，$A^{-1}\mathbf1\ge0$。矩阵 $X$ 的 $N$ 列独立，都是协方差 $A$ 的中心高斯。对 $y\in\mathbb R^N$ 及 $z=|y|^2/2$，置
$$
      F(z)=\mathbb E\prod_{k=1}^n\frac{|X_k+y|^2}{2}
          =\prod_{i=1}^n(z+r_i).
$$
$r_i$ 按升序排列且严格正，先假定根全单。给任意实列 $V$，将各行的 $y$ 替换为 $y+V_k v$，以 $\nabla_V$ 表示在 $v=0$ 的梯度。定义 $B$ 及 $h_i,b_i$ 如下，
$$
   \nabla_V F=y B(z),\qquad
   \frac{B(z)}{F(z)}=\sum_i\frac{b_i}{z+r_i},\qquad
   \partial_{VV^{\mathsf T}}\log F(z)
             =\sum_i\frac{h_i}{z+r_i}.
$$
$\partial$ 按协方差微分，故 $h_i=\partial_{VV^{\mathsf T}}r_i$。再置
$$
 H_i^0=\alpha b_i^2+2r_i\sum_{j\ne i}\frac{b_i b_j}{r_i-r_j},
 \qquad E_i=h_i-H_i^0,\qquad P_k=\sum_{i\le k}E_i.                   \tag{1}
$$
这里 $b_i$ 是 $V$ 的线性型，$E_i,P_k$ 是二次型。所需条件为
$$
                   P_k[V]\ge0\qquad(1\le k\le n,\ V\in\mathbb R^n).
                                                                         \tag{2}
$$
特别地，$V$ 无符号要求。谱余项恒等式给出
$b_i[V+c\mathbf1]=b_i[V]+c$ 及 $E_i[V+c\mathbf1]=E_i[V]$。前式也可直接由 $F'/F$ 得到。后式只须把与 $\mathbf1$ 极化的导数写成 $\operatorname{div}_y(y B)/(2F)$，再取部分分式即可。

## 一次公共增量

沿 $A(t)=A+t\mathbf1\mathbf1^{\mathsf T}$，$t\ge0$，记时间导数为点。由秩一求逆，精度矩阵的非对角元不增，行和仍非负。各根在有限时间内保持互异，并满足
$$
 \begin{aligned}
 \dot r_i&=\alpha+\sum_{j\ne i}\frac{2r_i}{r_i-r_j},\\
 \dot b_i&=\sum_{j\ne i}\frac{r_i+r_j}{(r_i-r_j)^2}(b_j-b_i),\\
 \dot h_i&=\sum_{j\ne i}\frac{2(r_i h_j-r_j h_i)}{(r_i-r_j)^2}.
 \end{aligned}                                                       \tag{3}
$$
事实上加公共高斯就是施行 $y$ 的热流，因而
$$
      \dot F=zF''+\alpha F',\qquad \dot B=zB''+(\alpha+1)B'.
$$
首式在根处给出 $\dot r_i$。所有根始终严格正，由波算子实根性和常数项正即可。碰撞由[根流](cubic/repeat.md#laguerre-微分的根流)中的方差计算排除。具体地，若有一簇根首次碰到同一正值 $r$，根簇绕其平均的平方偏差和此前为正，在碰撞时趋零，但导数中簇外项趋零，簇内每个无序对给 $4r>0$，矛盾。对 $\dot r_i$ 沿 $VV^{\mathsf T}$ 微分得 $\dot h_i$，因为公共热流与初始协方差微分交换。微扰的协方差不必仍为逆 $M$ 矩阵，根为单根的局部代数微分已经足够。

置 $g=B/F,\ f=F'/F$，有
$$
                \dot g=z g''+(\alpha+1+2zf)g'+f g .
$$
在 $w=z+r_i$ 处取 $w^{-1}$ 的系数。对 $g$ 用
$b_i/w-\sum_{j\ne i}b_j/(r_i-r_j)-w\sum_{j\ne i}b_j/(r_i-r_j)^2+O(w^2)$，对 $f$ 把所有 $b_j$ 换成一。即得 (3) 的第二行。

## 余项的封闭方程

沿同一流，
$$
 \boxed{\quad
 \dot E_i
    =\sum_{j\ne i}\frac{2(r_i E_j-r_j E_i)}{(r_i-r_j)^2}
      +\sum_{j\ne i}
        \frac{2r_i\big((\alpha-1)r_i-(\alpha+1)r_j\big)}
             {(r_i-r_j)^3}\,(b_i-b_j)^2 .
 \quad}                                                             \tag{4}
$$
说明三指标项的消去。设 $\mathcal J$ 是 (3) 最后一行作用在 $h$ 上的矩阵，则 (4) 的第二项应为
$(\mathcal J H^0)_i-\dot H_i^0$。在计算第 $i$ 行的某个时刻时，可把 $V$ 改为 $V-b_i\mathbf1$，减去的是该时刻的固定常数。$E$ 及其导数都不变。这样在所考察的时刻 $b_i=0$。令 $d_j=r_i-r_j$，则
$$
 \frac{(\mathcal J H^0)_i-\dot H_i^0}{2r_i}
    =\sum_{j\ne i}\frac{H_j^0}{d_j^2}
        -\sum_{j\ne i}\frac{(r_i+r_j)b_j}{d_j^2}
                           \sum_{l\ne i}\frac{b_l}{d_l}.
$$
对 $j,l$ 互异且均不同于 $i$，有
$$
 \frac{2}{r_j-r_l}
          \left(\frac{r_j}{d_j^2}-\frac{r_l}{d_l^2}\right)
    =\frac{r_i+r_j}{d_j^2d_l}+\frac{r_i+r_l}{d_l^2d_j}.
$$
所以每个 $b_j b_l$ 的系数为零。剩下 $b_j^2$ 的系数为
$\alpha/d_j^2-(r_i+r_j)/d_j^3$，还原 $V$ 就是 (4)。

## 前缀保持

记 (4) 右边的第二个和为 $S_i$。对于任意 $k$，
$$
                         \sum_{i\le k} S_i\ge0.                      \tag{5}
$$
确实内部无序对 $i<j\le k$ 的总贡献为
$2(\alpha-1)(r_i+r_j)(b_i-b_j)^2/(r_i-r_j)^2$，而跨割项 $i\le k<j$ 的分子、分母同为负号或分子为零。

再对 (4) 第一项求前缀和。它等于 $\sum_i c_i E_i$，其中
$$
 c_i=\begin{cases}
     -\displaystyle\sum_{j>k}\frac{2r_j}{(r_i-r_j)^2},&i\le k,\\
     \phantom{-}\displaystyle\sum_{j\le k}\frac{2r_j}{(r_i-r_j)^2},
                                                      &i>k .
 \end{cases}
$$
对 $i<k$ 或 $k<i<n$ 都有 $c_i\ge c_{i+1}$。故
$$
        \sum_i c_i E_i=\sum_{i<n}(c_i-c_{i+1})P_i+c_n P_n
$$
中只有 $P_k$ 的系数可能为负。取 $k=n$ 时所有 $c_i=0$。因此 $P$ 满足一个非对角系数非负、源项逐项非负的线性方程。在任意有限时间区间上系数连续有界，乘以公共指数使对角系数也非负，再迭代积分即可知非负初值保持非负。这对每个 $V$ 成立，故 (2) 在加入一份非负公共高斯方差后仍成立。

## 直和与树

若 $A$ 为两块独立直和，且两块的根各自简单、互不重合，则 (2) 也从两块传给直和。事实上 $F=F_1 F_2$，$B/F$ 是两个分式的和。设 $g_l=B_l/F_l$，则
$$
 \partial_{VV^{\mathsf T}}\log F=
    \partial_{V_1V_1^{\mathsf T}}\log F_1+
    \partial_{V_2V_2^{\mathsf T}}\log F_2+2z\,g_1 g_2 .
$$
这里 $V_l$ 为相应限制。最后一项是两块间的高斯微分，等于两个平移梯度的内积除以 $F$。它在每根的留数正好补齐 (1) 中 $H_i^0$ 的跨块部分。故各 $E_i$ 只是按根的顺序合并，任一前缀是两块的某两个前缀之和。

一阶矩阵有 $E_1=0$。从各个正方差的独立叶点开始，在每个内部节点先将子树作独立直和，再加一个公共的非负方差，就得到一切形如
$$
                A_{ij}=\sum_{v\text{ 同时为 }i,j\text{ 的祖先}} t_v
                                                                         \tag{6}
$$
的层次协方差。叶点计作自己的祖先。每次直和前可按任意接近一的正常数缩放各子树的所有方差，使不同子树的根不重合。单独缩放一棵树时 $r_i$ 同比例缩放，$h_i,b_i,E_i$ 不变。这给出整棵树及每个中间节点的单根逼近。若只要求末端根简单，最后取极限即可。一般情形中，沿逼近列可传递所有对系数连续的结论。

## 两条结论

第一，取 $x=r_1$ 和[首根矩阵](orthogonal.md) $C,M$。$F'(-r_1)>0$，此处导数按本页的 $z$ 方向。由隐函数微分和 $B$ 的定义，
$$
      h_1[V]=\frac{V^{\mathsf T} C V}{F'(-r_1)},\qquad
      b_1[V]=\frac{V^{\mathsf T}M}{F'(-r_1)}.
$$
当 $V^{\mathsf T}M=0$，有 $E_1=h_1$，故 (2) 给出切向半正定。反过来，由 $E_1$ 对 $V\mapsto V+c\mathbf1$ 不变，切向半正定也蕴含 $E_1\succeq0$。特别对 (6)，任意选择一个新增标记，若原标记子块是 (6) 且扩大后的协方差和窗口满足逆 $M$、超调和条件，则首根不增。这里扩大后的整图无须仍为 (6)。确实原子块的诸子集仍为树，已可用[树上交错](cubic/repeat.md#树上可把源和重复点分开)，再对该新增点应用[切向最大值原理](orthogonal.md#用最大值原理消去重复标记)。若原子块不连通或有重根，只需原子块自身作连通单根逼近。为此先按 (6) 给根节点加任意小的正方差再作上节的扰动。在逼近中直接保持新增点的回归列 $v$，以 $b=Av$ 代入最大值原理给出的二次不等式。该步只用 $v\ge0,\ \sum v_i\le1$，无需让任意小扰动后的整图仍有逆 $M$ 性。取极限即可恢复在旧首根处新增式非正。

第二，取[有符号径向上界](../infrared/radial-sign.md#积和式的逆导数)中的矩阵 $Q_A$，由[谱比较 (5)](../infrared/spectral-residue.md#加入一份公共高斯)，
$$
      V^{\mathsf T} Q_A(\mathbf1)V
          =\alpha(\alpha+1)\sum_i \frac{b_i^2}{r_i^2}
                         +\alpha\sum_i\frac{E_i}{r_i^2}
          \ \ge\ \alpha(\alpha+1)\sum_i\frac{b_i^2}{r_i^2}.
$$
不等号只用 (2) 及分部求和。故对 (6)，$Q_A(\mathbf1)\succeq0$，包括重根情形。也允许先作正对角合同把一般窗口归一成 $\mathbf1$，再检验 (6)。

本页给出的闭包只允许给一个已形成的块整体加入公共方差。一般图的重叠窗口增量、或不配合根的任意方向，还不能用 (3) 传递。
