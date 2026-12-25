# 两个条件磁化率在哪些观测上同时改变

**有限图研究推导，待复核。** 以下给出 Ising、XY 和三、四分量的同一判据。对任意自适应的逐次二分观测，两份条件磁化率的预测方差各自定义一份非负测度。四阶亏损趋零等价于两份测度趋于互相奇异。后面的分量推广指出只揭示一对轴时要扣掉的量。这里没有从临界性证明两份测度有正比例的重叠。

## 两份读数

取任意有限图，零场，铁磁边权 $J_{ij}\ge0$。固定非零的 $f_i\ge0$，缩放到单分量磁窗 $M=\sum_i f_i s_i^1$ 满足 $\mathbb E M^2=1$。写
$$
              D=1-\mathbb E M^4/3 .
$$
构造一张表 $r$ 和方差为一的两个读数 $X,Y$。给定表，两份读数独立、居中。令
$$
       F(r)=\mathbb E[X^2\mid r],\qquad H(r)=\mathbb E[Y^2\mid r].
$$
这两个量是分别沿磁窗施加微小实场时的条件线性响应。

* **Ising。** 取独立副本 $\sigma,\sigma'$，$r_i=\mathbf1_{\{\sigma_i=\sigma'_i\}}$，$X=(M+M')/\sqrt2,\ Y=(M-M')/\sqrt2$。给定 $r$ 后，在 $\{r_i=1\}$、$\{r_i=0\}$ 上各有一份独立的 Ising，边权 $2J_{ij}$，跨两集的边消失。$X,Y$ 分别用这两份符号和权 $\sqrt2 f_i$。因为 $\mathbb E X^2 Y^2=(\mathbb E M^4-1)/2$，有 $-\operatorname{Cov}(F,H)=3D/2$。
* **$2\le N\le4$。** 将坐标分成 $d+e=N$，$1\le d,e\le2$。取 $r_i$ 为第一块的平方长度，$X,Y$ 各用本块的第一轴。两块的实际长度为 $\sqrt{r_i},\sqrt{1-r_i}$，分别乘在窗权及边的每一端。条件角图是独立的 Ising 或 XY。旋转不变性给 $\mathbb E X^2 Y^2=\mathbb E M^4/3$，故 $-\operatorname{Cov}(F,H)=D$。

两种情形下，$F$ 递增，$H$ 递减，表律有 FKG 格条件。对球面使用[两块振幅](../../../os/vector/cluster.md#振幅单调差与正链权)。对 Ising，表权正比于两份诱导子图配分之积。把第一份延拓到 $0\le r_i\le1$，用边权 $2J_{ij}r_i r_j$，第二份用 $1-r$。按概率先验，两份延拓在二值点给所需值。配分对数的异点混合导数非负，因一阶边导数是非负的两点，二阶边导数是非负的键协方差。第二份的两次反向符号相消。限制回二值表即得格条件，读数的单调性直接由 Griffiths 不等式得到。

## 二分观测与方差分配

每一步按已知记录选一个点和一个阈值，只读该坐标是否超过阈值。允许在同一点反复细分，要求最终的记录确定 $F,H$，例如各坐标依次作二进逼近。令 $v$ 遍历观测树的有限历史。记 $p_v$ 为在该历史下读到高侧的条件概率，置
$$
 \begin{split}
 w_v&=\Pr(\text{到达 }v)\,p_v(1-p_v),\\
 a_v&=\mathbb E[F\mid v,+]-\mathbb E[F\mid v,-],\\
 b_v&=\mathbb E[H\mid v,-]-\mathbb E[H\mid v,+].
 \end{split}
$$
略去零权节点。每个确定历史限制的是一个乘积矩形，故条件表律仍有格条件。对本步的上侧指标分别与 $F,-H$ 用正关联，得 $a_v,b_v\ge0$。定义
$$
       P_v=w_va_v^2,\quad Q_v=w_v b_v^2,\qquad
       L=\sum_v\min(P_v,Q_v),\qquad
       c_1=3/2,\quad c_2=c_3=c_4=1 .
$$
$P_v,Q_v$ 是两次预测在该步解释的方差。由条件期望鞅的增量正交性，
$$
 \sum_v P_v=\operatorname{Var} F,\qquad
 \sum_v Q_v=\operatorname{Var} H,\qquad
 \boxed{\qquad c_N D=\sum_v\sqrt{P_v Q_v}.\qquad}                    \tag{1}
$$
事实上在节点 $v$，两条鞅（第二条预测 $-H$）的增量恰为同一中心化的上侧指标乘 $a_v,b_v$。先对有限深度相乘取期望，再用平方均值收敛即可。只读部分坐标也可把已出现节点的和用作下界。

由 (1)，$D\ge0$。两个读数四阶矩至多三，Ising 情形用 $\mathbb E X^4=(\mathbb E M^4+3)/2$，其余用旋转。故两份测度总质量各不超过二。于是
$$
           \boxed{\qquad L\le c_N D\le\sqrt{L(4-L)}.\qquad}          \tag{2}
$$
上界是对节点上较小值和较大值用 Cauchy。特别 $L$ 等于
$$
                 \inf_{S}\left\{\sum_{v\in S}Q_v
                                      +\sum_{v\notin S}P_v\right\},
$$
$S$ 是在读出下一位以前即可决定的历史集合，选 $P_v\ge Q_v$ 就达到下确界。因此沿任意一列有限图，$D\to0$ 当且仅当能把观测按历史分给两方，使分错一方的方差之和趋零。这个描述允许两边各自有常数量级的方差，也允许其中一边的方差本身趋零。它是关于未归一的两份测度的结论。对一套完整观测成立便对每套成立。

若记
$$
    P_{\rm tot}=\operatorname{Var} F,\quad Q_{\rm tot}=\operatorname{Var}H,
    \qquad
    L_K=\sum_{v:\, K^{-1}\le a_v/b_v\le K} P_v
$$
（须有 $a_v b_v>0$），则对任意 $K\ge1$ 有
$$
    K^{-1}L_K\le c_N D
           \le K L_K+(P_{\rm tot}+Q_{\rm tot})/K.                 \tag{3}
$$
两侧比值超出范围的节点分别用 $a_v^2/K$ 或 $b_v^2/K$ 计费。因此要找有正底的子列，恰好只需在某个**固定有限倍率**内保住一份正的预测方差。无需让比值趋于一。相比[逐点揭示](../../../embedding/association/reveal.md)及[全部环境已知的局部估计](../../../dimer-hit/reveal.md)，(1)–(3) 保留历史的依赖性，且给出了反向的必要条件。

## 单点看见了什么

记 $G_{ij}=\langle s_i\cdot s_j\rangle$。Ising 有
$$
   \operatorname{Cov}(F,r_i)=-\operatorname{Cov}(H,r_i)
                  =\tfrac12 (G f)_i^2,\qquad
   \operatorname{Cov}(r_i,r_j)=\tfrac14 G_{ij}^2 .                 \tag{4}
$$
这是直接展开 $2r_i-1=\sigma_i\sigma_i'$ 并用副本独立。对球面，令 $z_i=s_i^1+\mathrm i s_i^{d+1}$，$z_f=\sum f_i z_i$，写
$$
   I_i=\mathbb E z_i^2\bar z_f^2,\qquad K_{ij}=\mathbb E z_i^2\bar z_j^2 .
$$
有
$$
   \operatorname{Cov}(F,r_i)=\frac e{4N} I_i,\qquad
   -\operatorname{Cov}(H,r_i)=\frac d{4N} I_i,\qquad
   \operatorname{Cov}(r_i,r_j)=\frac{de}{4N} K_{ij}.               \tag{5}
$$
确实，记 $A=\mathbb E X^2(s_i^1)^2,\ B=\mathbb E X^2(s_i^{d+1})^2$。旋转两个轴 $45$ 度，得 $2\mathbb E XY s_i^1 s_i^{d+1}=A-B$。故 $I_i=4(A-B)$，再用 $A+(N-1)B=1$ 得首式，次式交换两块。取单点窗，不作方差定标时等式由齐次性保持。对第一块各轴求和得末式。

这给出 Ising 中平方二点与球面中二荷二点在同一观测里的位置。两者都可用来预估某一格点**最先**被读时的响应。将很多初始响应相加，需要证明读过前面的坐标后还有足够多响应同时留在两方。若直接在 (4) 或 (5) 中求平方和，就忽略了同一份信息可以由多个位置重复报告。

## 任意分量与真正的抵消项

任取 $N\ge2$，把各点第一、二坐标的平方和记成表 $T$。给定 $T$ 后，平面内为零场 XY，边权 $J_{ij}\sqrt{T_iT_j}$，磁窗权 $f_i\sqrt{T_i}$，不需要其余 $N-2$ 轴的单调性。仍取 $X,Y$ 为两实轴，$V(T)=\mathbb E[X^2\mid T]=\mathbb E[Y^2\mid T]$。在该条件图内，把第一轴占平面的平方份额按上节方式逐位揭示，用**原窗单位**记 $P_v(T),Q_v(T)$，无须再除以 $V(T)$。则
$$
 \boxed{\quad D=\mathbb E_T\sum_v\sqrt{P_v(T) Q_v(T)}
                           -\operatorname{Var}_T V(T).\quad}         \tag{6}
$$
由全协方差分解及条件图的 (1) 直接得到。若 $T_i=0$ 则删去该点。还可把第一项写成 $\mathbb E_T[V(T)^2 D_{\rm XY}(T)]$，其中 $D_{\rm XY}(T)$ 用条件方差定标，零方差时乘积取零。二分量时 $T$ 确定；三、四分量时用前述两块同时覆盖全部坐标，可回到全非负的 (1)。更高分量时 (6) 仍为等式，缺乏的是对两项差的正下界。

类似地，只留一轴并给定其绝对值，条件符号构成 Ising。用 $V$ 表示该条件方差，同样有
$$
               D=\mathbb E[V^2 D_{\rm Ising}]-\operatorname{Var}V .
$$
这解释了为何不能只证明典型角图或符号图有正的亏损。甚至在一个概率变量上，标准高斯取绝对值后再给随机符号，每份条件符号的标准化亏损是 $2/3$，而 $\mathbb E V^2=3$、$\operatorname{Var} V=2$，恰好抵消。这是条件化的例子，不是格点反例。

上述等式均为有限图式。用于无限图的宏观窗时，先固定窗和半径，取逼近目标态的有限图使二、四阶矩误差在方差单位内充分小，再令窗长趋于无穷。只需在这样的对角列上检验 (2)、(3) 或 (6)，没有假定无限图给定每点振幅后仍有唯一符号态。
