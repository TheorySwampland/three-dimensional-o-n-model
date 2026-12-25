# 把起点的全部随机性并入同一张 Gram 阵

研究推导，待复核。取 $N=3,4,6$，分别配四元数、复数、实数。普通有限图可以不规则，各边指数为 $\beta J_e C_e$，$J_e\ge0$，$C_{ij}=s_i\cdot s_j$。取同向齐次场 $h>0$，写 $y=h^2/4$，$\alpha=N/2$，$V$ 为点数，$M=V^{-1}\sum_i\langle s_i^1\rangle$。

[固定起点表后的估计](column.md)仍须处理起点律的温度改权。下面从无边图直接出发。把每个点的起点随机秩改成若干坐标列的缺席数，温度列和坐标列一起放进同一份 Gram 行列式的平方。这样就能对**已经做好全体平均**的磁腿和每一条坐标列使用同一实根多项式。每一条坐标列给出两份正谱，其中一份对变温有利。尚缺两谱在低频的单侧比较。

## 行和列

取正数 $\lambda_a$ 使得
$$
          \Phi(u)=\sum_{n\ge0}\frac{u^n}{n!(\alpha)_n}
                         =\prod_{a\ge1}(1+\lambda_a u).
$$
这是单点配分，负实根的分解见[单点逼近](../../../ising-to-o-n/work/continuity/cone-source.md)。也可用 Bessel 乘积。特别 $\sum_a\lambda_a=1/\alpha$。

每点先放 $d$ 行，行号为 $b=(i,a)$，$1\le a\le d$。令 $D=dV$，$\lambda_b=\lambda_a$，$\mathbf e_b$ 为相应单位列。放入两类候选列。

* 每行各有一列 $\lambda_b^{-1/4}\mathbf e_b$，或者用或者不用。记选中的行号集为 $Q$。称这类列为坐标列。
* 对每条边 $e$，取两端全部行上独立标准高斯、其它行上为零的随机列。每个实坐标方差是数域实维数的倒数。将这些概率分别乘 $\beta J_e/2$ 后相加得到测度 $\kappa$。可选任意多列，选 $k$ 列时用 $\kappa^{\otimes k}/k!$。称这类列为热列。

合起来的列阵记作 $X$，在原测度上乘
$$
        \left(\prod_b\lambda_b\right)y^r\det(X^*X)^2,\qquad
                         r=D-|Q|-k .                                \tag{1}
$$
只看满列秩的项。取 $P$ 为这些列的正交补投影。写 $F_d$ 为 (1) 的总质量，归一后用 $\mathbb E_d$。以下极限均先固定图、$\beta$ 和正场。

设行号不在 $Q$ 的每点行数为 $n_i$，$S=\sum n_i$，则 $r=S-k$。先消去坐标列，留下 $\prod_{b\notin Q}\lambda_b$ 和只用这些行的热列 Gram 行列式平方。对同一组 $n$ 求和，逐点系数由 $\prod_{a\le d}(1+\lambda_a u)$ 给出。相同 $n$ 下热列的积分与行号选择无关。因此当 $d\to\infty$，由[边关联矩阵公式 (1)](../inequality/incidence.md#每条边给一列)，
$$
     F_d\ \uparrow\ F=
       \mathbb E_0\exp\left(\beta\sum_e J_e(1+C_e)+h\sum_i s_i^1\right).
                                                                    \tag{2}
$$
这里 $\mathbb E_0$ 是独立均匀球面。具体地，在所引公式里 $z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2$，两类源系数各为 $h/\sqrt2$，所以场留下 $(h^2/4)^r$，普通边各留下 $\beta J_e/2$。各阶非负，故 (2) 也在复 $\beta,y$ 紧集上一致收敛，各固定阶导数可取极限。归一的极限律可直接按有限的 $Q^c$ 和热列构造，记作 $\mathbb E$。极限 $P$ 补零到所有行上，其秩为 $r$。

由 (2) 的 $y$ 导数和单独给正荷在点 $i$ 加乘子得
$$
       \mathbb E r=V\sqrt y\,M,\qquad
       \mathbb E\sum_{a\ge1}P_{ia,ia}=\sqrt y\,\langle s_i^1\rangle.
                                                                    \tag{3}
$$
第二式因为只在第一份行列式把点 $i$ 的源从一换为 $1+t$，其比为 $\det(I+t P E_i P)$，$E_i$ 为点 $i$ 上的行投影。等式在有限阶由所引公式的主子式展开成立，极限由 $r$ 的可积性得到。

## 同一行上的三个比

对任一行 $b$，记
$$
           q_b=\mathbb P(b\in Q),\qquad
           l_b=\frac{\mathbb E P_{bb}}y,\qquad
           n_b^*=\frac{\mathbb E P_{bb}^2}{\mathbb E P_{bb}} .
$$
其中 $n_b^*$ 并非行数。以下结论也对有限 $d$ 逐项成立。

**列插入。** 在还没有选中坐标列 $b$ 的样本上把该列插入，(1) 的乘数为 $P_{bb}^2/(\lambda_b y)$，故
$$
             \mathbb E P_{bb}^2=\lambda_b y q_b,\qquad
             n_b^*=\lambda_b q_b/l_b .
$$

**谱分解。** $l_b$ 是 Stieltjes 函数，且
$$
       \boxed{\qquad
         A_b=\frac{q_b}{l_b},\qquad B_b=\frac{1-q_b}{l_b}
       \quad\text{都具有形式}\quad
             c_0+c_1 y+\int_{(0,\infty)}\frac{y}{y+s}\,d\nu(s).
                  \qquad}                                          \tag{4}
$$
这里 $c_i\ge0$，$\nu\ge0$，$\int (1+s)^{-1}d\nu<\infty$。此外 $A_b\le1/\lambda_b$。两谱相加正好得到 $1/l_b$。

先在有限候选列阵 $W$ 上证明，原子质量吸收到列的四次方里，令 $G=W^*W$，$G'=W^*(I-\mathbf e_b\mathbf e_b^*)W$。用[两份主子式的和](column.md#两个不同的-gram-矩阵) $H$，各比为
$$
       y l_b=\frac{H(G',G;y)}{H(G,G;y)},\qquad
       \lambda_b A_b=n_b^*
               =\frac{H(G',G';y)}{H(G',G;y)} .
$$
第一比服从该文极点证明，除以 $y$ 后是 Stieltjes 函数。第二比只在另一份 Gram 阵上减去同一秩，同一证明给出常数项加若干正倍数的 $y/(y+s)$，上界为一。最后把候选列 $b$ 直接删去，记所得 $l_b$ 为 $l_b^0$，删后仍在原来的 $D$ 维上读 $\mathbf e_b$。凡是用过该列的项都满足 $P_{bb}=0$，故 $l_b=(1-q_b)l_b^0$。于是 $B_b=1/l_b^0$。有限个正简单分式之和的倒数有 (4) 的形式，因为它在上半平面虚部非负，非正实极点都是简单的且留数为负，至多有正斜率的一次多项式部分，在零点的值非负。

一般热列测度先作[原子逼近](column.md#任意候选列测度)，再送 $d\to\infty$。各比在 $y>0$ 都有正的有限极限。每个 $b$ 有正概率被选中，也有正概率该行完全自由，后一件事只须 $Q^c=\{b\}$ 且不用热列。对 (4) 用 $(1+s)^{-1}d\nu(s)$ 在 $[0,\infty]$ 上取极限，端点吸收到 $c_0,c_1$，总质量由 $y=1$ 时的值控制。对 Stieltjes 形式相同。特别由 (3) 得出逐行的正谱拆分
$$
                       \sum_a l_{ia}(y)=
                              \langle s_i^1\rangle/\sqrt y .
$$

## 正谱如何给出实际变温的两项

置 $\mathcal D=y\partial_y$。将 $A_b$ 和 $B_b$ 两份 (4) 在当前 $y$ 的各项数值合在一起，乘 $l_b$，就是一份概率。记录来自 $A_b$ 的指示数 $I$，并记录读数 $T$。对常数、一次项和积分中位置 $s$ 的项，依次令 $T=0,1,s/(y+s)$。记此概率下的均值和协方差用下标 $b$，则
$$
      \mathcal D q_b=\operatorname{Cov}_b(I,T)
       = q_b(1-q_b)\big(\mathbb E_b[T\mid I=1]-
                                     \mathbb E_b[T\mid I=0]\big).
                                                                    \tag{5}
$$
因为 $q_b=A_b/(A_b+B_b)$，而各项的对数导数正是 $T$。特别 $|\mathcal D q_b|\le q_b(1-q_b)$。

变 $\beta$ 时只动热列。由 (1)–(3)，
$$
 \boxed{\quad
       \beta\partial_\beta\log M
          =-\frac{\operatorname{Var}r}{\mathbb E r}
             -\frac{\sum_b\operatorname{Cov}_b(I,T)}{\mathbb E r},
       \qquad 0\le \frac{\operatorname{Var}r}{\mathbb E r}\le1 .
       \quad}                                                       \tag{6}
$$
确实 $\beta\partial_\beta\mathbb E r=\operatorname{Cov}(r,k)$ 且 $k=S-r$，$\mathcal D\mathbb E S=\operatorname{Cov}(S,r)$。和可交换，因为 $\sum_b(1-q_b)=\mathbb E S<\infty$ 且 $S=k+r$ 有指数矩。方差界由 $F$ 的负实零分解，也可对 $F_d$ 用 $H(G,G;y)$ 的实根性。第一项已可积，第二项中 **$B_b$ 谱平均较高时有利**。从有限 $\beta$ 到更高有限逆温，若磁化从有序回到零，第二项的分子除以 $\mathbb E r$ 对 $d\beta/\beta$ 的积分必须趋于正无穷，先取体极限再撤场。

单靠 Gram 结构不保证每个 (5) 非正。例如在三维行空间取三条标准基列，另加一条单位列 $u=(1,1,1)/\sqrt3$ 作为所读的坐标列，可转动全表使它成为坐标方向。无该列的多项式为 $(y+1)^3$。插入它后在其正交补上读，余下三列的 Gram 阵为 $I-u u^*$，多项式为 $(y+1)(y+1/3)$。故选中该列的赔率为 $(y+1/3)/(y+1)^2$，在 $0<y<1/3$ 严格增加。这个例子没有独立的高斯热列及每个点的整串 Bessel 权，不能据此判断 (6) 的实际符号。

## 逐根的矩阵界

固定正耦合边连通的底图，令 $-s$ 为 $F$ 的任一根，$s>0$。这些根是[单根](../../../ising-to-o-n/work/phase-diagram/simple.md)，对保持连通的温度变动可逐根求导。在该根记 $l_b,q_b$ 的留数分别为 $\mu_b(s),c_b(s)$，消去的极点读零。有
$$
 \boxed{\quad
      \sum_b\mu_b(s)=1,\qquad
      \begin{pmatrix}
         s\mu_b(s)&c_b(s)\\
         c_b(s)&\mu_b(s)/\lambda_b
      \end{pmatrix}\succeq0,\qquad
     \beta\partial_\beta\log s
                    =1-\frac{\sum_b c_b(s)}s .
     \quad}                                                         \tag{7}
$$
这里无需在不同体积间匹配根序号。第二式还同时给出 $|c_b(s)|\le\sqrt{s/\lambda_b}\,\mu_b(s)$。

证明在有限候选阵 $W$ 上用前述 $H$。对任一列索引空间中的向量 $v$，
$$
        \left.\partial_t\log H(G+t vv^*,G;y)\right|_{t=0}
       =\mathbb E_d\, v_I^* G_I^{-1}v_I
$$
是 $y$ 的 Stieltjes 函数。这里 $I$ 为选中的全部列，奇异子阵在微分时仍有另一份行列式为零。实根性和极点符号仍由[减一秩的证明](column.md#两个不同的-gram-矩阵)得到，无须 $G-vv^*$ 半正定。

取两个测试。第一个是 $W^*\mathbf e_b$。第二个只在候选坐标列 $b$ 的位置取 $\lambda_b^{-1/4}$，其余为零。上述式子读出矩阵
$$
          \begin{pmatrix}
               1-y l_b & q_b\\
               q_b & l_b/\lambda_b
          \end{pmatrix}.                                            \tag{8}
$$
左上为所选空间上的投影。交项在用了坐标列时恰为一，否则为零。右下在用了该列时，由 Schur 补是插入前 $P_{bb}$ 的倒数。乘回插入倍数 $P_{bb}^2/(\lambda_b y)$ 即得。任意实线性组合的二次型都是 Stieltjes 函数。按 (4) 的极限方法得到完整平均后的同一性质。

这些读数乘 $F$ 都是整函数，涉及 $l_b$ 时 $r=0$ 的项已有 $P_{bb}=0$。在复紧集上可按绝对值以正场的级数作控制。Stieltjes 函数在实极点留数非负，故 (8) 给出 (7) 中的矩阵。由 (3)，$\sum_b l_b=\partial_y\log F$。另一方面
$$
           \beta\partial_\beta\log F
                 =\sum_b(1-q_b)-y\partial_y\log F .
$$
这两处和乘 $F$ 后在复紧集上绝对一致收敛，分别用 $r,S$ 的一次矩控制。故可逐项取留数，得到 (7) 的其余两式。

取首根时，若能在任意正紧温区间上把 $\sum_b c_b(s)$ 一致从下界到 $-C s$，便可沿实际温度积分，结合[整盒首根](../../../ising-to-o-n/work/phase-diagram/first.md)排除重入。现在矩阵界逐行只给 $\sqrt s$，还带有 $\lambda_b^{-1/2}$。尤其只对固定个数的行标签 $a$、对全部位置相加，即使利用第一式也仍差一次 $\sqrt s$。这里没有把 (8) 的正性当作交项留数的正性。
