# 将分块观测带回 Ising

这里用 Ising 的二值代数检验[分块弱观测](channel.md)。它给出一个替代性的条件推论，目的是分离可迁移的概率步骤与模型专用的区域混合估计。已有的 [Ising I 四点证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean) 没有要求这里的幂律输入。

## 双副本振幅

令 $\sigma,\tau$ 是有限零场铁磁图上的两份独立 Ising 自旋。置 $r_i=\sigma_i\tau_i$。给定 $r$，$\sigma$ 在 $S_+=\{r=1\}$ 和 $S_-=\{r=-1\}$ 的两个诱导子图上独立，耦合为原来的两倍。$r$ 的概率正比于

$$
Z_{2J}(S_+) Z_{2J}(S_-).
$$

这里用单点概率归一化的配分函数。这是 FKG 格条件的直接例子。事实上 $\log Z_{2J}(S)$ 作为顶点集函数是超模的。将 $S$ 外各边置零，对非负边耦合的一阶导数及不同边混合二阶导数都由两条 Griffiths 不等式非负，故对诱导边集先比较并、交，再用顶点并集可能多出的边只增加配分函数。补集交换交与并，故两个因子都满足格条件。

取 $f\ge0$，归一化 $\mathbb E\sigma_f^2=1$。令

$$
U=(\sigma_f+\tau_f)/\sqrt2,\quad V=(\sigma_f-\tau_f)/\sqrt2,\quad
A(r)=\mathbb E[U^2\mid r].
$$

$U=\sqrt2\sum_{S_+} f_i\sigma_i$，故 $A$ 由诱导图单调性递增，$\mathbb E[V^2\mid r]=A(-r)$。条件独立给出

$$
\operatorname{Cov}(A,-A(-r))=\tfrac12(3-\mathbb E\sigma_f^4),\qquad
\operatorname{Var}A\le 2.
$$

后一个界用前式的 FKG 非负性及 $\mathbb E U^4=(\mathbb E\sigma_f^4+3)/2$ 即可。记 $G_{ij}=\mathbb E\sigma_i\sigma_j$，则

$$
\operatorname{Cov}(r_i,r_j)=G_{ij}^2,\quad
c_i=\operatorname{Cov}(A,r_i)=(Gf)_i^2.
$$

因而[后验迭代](iterate.md)给出相同形式的定量间隙，常数仅有上式的归一化差别。XY 的单份幅度在这里被 Ising 的双份重叠替代。XY 双副本重叠的相同 FKG 格条件已被[环反例](../../embedding/association/overlap.md)排除。

## 接线量的平方

对不交集合 $S,T$，写 $p(u,v)$ 为原 Ising 自旋在这两块取记录 $u,v$ 的概率。记

$$
a=p(+,+),\quad b=p(+,-),\quad
\delta=\frac{a-b}{a+b}.
$$

此 $\delta$ 就是把 $S,T$ 分别缩成两个顶点后的零场二点函数。对任意 $u,v$，有

$$
|p(u,v)-p(u,-v)|\le\delta\big(p(u,v)+p(u,-v)\big).\tag{1}
$$

证明可直接把 $S,T$ 上的符号分别写成 $u$ 和 $v$ 乘一个公共符号。则 (1) 左端除以右端括号所得的是一个有符号耦合图上的两公共符号关联的绝对值。该图的绝对耦合逐边不超过全正记录的缩图。为说明比较，给两个图各取一份 Ising 自旋 $\sigma,\tau$，分别耦合 $K_e$ 和 $J_e$，其中 $K_e\ge |J_e|$。写 $p=(\sigma+\tau)/2$，$q=(\sigma-\tau)/2$。指数中每条边为
$(K_e+J_e)(p_i p_j+q_i q_j)+(K_e-J_e)(p_i q_j+q_i p_j)$。两个端点乘积的和与差也都是 $p,q$ 的非负系数多项式。参考测度下每个单项式的积分非负，展开便得两关联的和、差都非负，证得 (1)。

令 $k$ 为重叠在两块上的联合概率质量。独立复制与同时反号的对称性给

$$
k(+,+)=\sum_{u,v}p(u,v)^2,\qquad
k(+,-)=\sum_{u,v}p(u,v)p(u,-v).
$$

在 (1) 中取平方求和，用两边的和差平方分别展开，得

$$
\frac{k(+,+)}{k(+,-)}\le \frac{1+\delta^2}{1-\delta^2}.
$$

还需从最大、最小记录转到任意记录。对任意两块上的正密度 $k$ 满足 FKG 格条件，令 $F=\log k$，$v_0=v\wedge v'$。将 $F(u,v)-F(u,v')$ 经 $v_0$ 拆成两个增量之差。在第一个差中只把 $u'$ 换成下极点，在第二个差中只把 $u'$ 换成上极点，再分别扩大第二坐标的增量区间。具体地，

$$
\begin{aligned}
&F(u,v)+F(u',v')-F(u,v')-F(u',v)\\
&\quad\le F(u,v)-F(u,v_0)-F(-,v)+F(-,v_0)\\
&\qquad+F(+,v')-F(+,v_0)-F(u,v')+F(u,v_0)\\
&\quad\le F(u,+)-F(u,-)-F(-,+)+F(-,-)\\
&\qquad+F(+,+)-F(+,-)-F(u,+)+F(u,-)\\
&\quad=F(+,+)+F(-,-)-F(+,-)-F(-,+).
\end{aligned}
$$

对换 $v,v'$ 得反向界。FKG 格条件经边缘化保留，例如逐个消去二值坐标时可直接用四函数不等式。应用于重叠的边缘 $k$，再用 $k(+,+)=k(-,-)$、$k(+,-)=k(-,+)$，指数化并积分掉另两份记录，可得

$$
\left|\log\frac{k(r_S,r_T)}{k_S(r_S) k_T(r_T)}\right|
\le 2\log\frac{1+\delta^2}{1-\delta^2}.\tag{2}
$$

这给出接线关联较小时的平方增益。相同的交比推导也适用于单份 XY 的连续振幅，用 $\log k$ 在闭立方体上的连续性处理极端值，此时最后一式右端为 $2\log(Z_{uu}/Z_{uv})$。

## 幂律检验

例如在分离立方盒上，假设 $G(x)\asymp (1+|x|)^{-\alpha}$，$0<\alpha<3/2$。则 $c_i$ 在叶集上有 $R^{-\alpha}$ 量级，具体取方差归一的大盒指标，$Gf$ 的量级为 $R^{-\alpha/2}$。协方差 $G^2$ 满足[分离数位盒](sparse.md)中所需的幂次。若相距同阶的直接子块与其他兄弟之并的接线相关一致小于一，且两个同层小盒在向上 $j$ 层首次合并时 $\delta\lesssim b^{-\alpha j}$，并在所有这些几何中一致小于一，则 (2) 允许取 $\eta=2\alpha>4\alpha-3$。因此[同一分块方法](channel.md)也给出 Ising 的同窗四阶间隙。这里的假设是该替代路线的输入，未在此页证明。

## 运输形式与双簇割

[分位间距与指定方向的运输](diameter.md)的 (1)–(3) 可直接用于这里的 $r_i=\sigma_i\tau_i$。令 $F=U^2,F'=V^2,A=(F-F')/2=\sigma_f\tau_f$，$H=\sum_i w_i r_i$，$w_i\ge0$，$\mathbb E H^2=1$。此时
$$
\operatorname{Cov}(F,-F')=D/2,\qquad
D=3-\mathbb E\sigma_f^4,\qquad
L=\mathbb E AH=\sum_i w_i(Gf)_i^2 .
$$
证明只用补反射、条件独立和 FKG，所以[交叉式](transverse.md)中的末行和分位证明仍成立。截断用 $\mathbb E U^6\le15$，由两份独立系统上实磁窗的六阶 Wick 界得到。这里没有用涉及 $s_i$ 的转角公式。于是若 $L\ge\ell>0$，给 $d_i>0$ 满足 $\sum w_i^2/d_i=1$，取 $O_T=\sqrt{Td}\,r+Z$，就有
$$
D(1+\log(2/D))\ge \frac{c(\ell)T}{1+\mathcal W_H(T)^2}
$$
以及同一式中的 $\mathcal W_A(T)$ 版本。

对这两个量可直接给出一个带随机割的上界。在两份独立 Ising 图上分别抽自由 FK 簇。将第一、第二份的簇分别作为二分图两侧顶点，每个 $i\in I$ 给一条边，连接它在两份图中的簇 $P_i,Q_i$，容量 $d_i$。簇顶点保留所有孤立点。记 $k(P_a,Q_b)$ 为分开这两点的最小割容量，不通时为零。则
$$
\begin{aligned}
\mathcal W_H(T)&\le\sqrt T\sum_i w_i\,\mathbb E\sqrt{k(P_i,Q_i)},\\
\mathcal W_A(T)&\le\sqrt T\sum_{a,b} f_a f_b\,\mathbb E\sqrt{k(P_a,Q_b)} .
\end{aligned}
$$
事实上给定两份划分，各簇符号独立公正。记 $\xi=\sigma_a\tau_b$。翻转最小割一侧的全部簇符号保留条件律，且使 $\xi$ 变号。固定同一高斯噪声，翻转前后的记录欧氏距离恰为 $2\sqrt{T k(P_a,Q_b)}$。将 $\mathbb E[\xi g(O_T)]$ 与翻转后的表示平均，用 $g$ 的 Lipschitz 界即可。逐项求和得到两式。以上估计即使 $g$ 不递增也成立。没有证明临界立方格上这些割的加权和有界，尤其不可将给定划分后的任意割都当成有界代价。
