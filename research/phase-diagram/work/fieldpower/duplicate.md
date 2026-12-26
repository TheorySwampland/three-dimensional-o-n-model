# 多取几份活动次数后的平方磁化

研究推导，待复核。沿用[两块的重抽](refresh.md)的双实场模型，$N\ge3$，$d=N-2$。本页的附加记录不改变真实平方半径 $a$ 的分布。与只取一份活动配对不同，多取一份后可用角度次数的协方差作后验曲率。

## 条件律

在给定 $a$ 后，独立抽 $k\ge2$ 份活动块的普通角配对次数和一份被动块的总次数 $n$。被动表允许取[被动配分中的自环](radius.md#固定半径的次数过程)，参数为固定 $t_0>3\beta$。记活动块在 $j$ 处的半度数合计为 $m_j$，包括场端。另在每个点独立地以概率 $b_j=1-a_j$ 成功、以概率 $a_j$ 失败，直到取得 $r$ 次成功，$r>t_0+2$ 为固定整数，记失败数为 $l_j$。给定 $a$，所有这些实验独立。用 $\mathcal S$ 表示记录，记 $Z_X(a)$ 为活动角图的配分，**不含自环**。于是给定 $\mathcal S$ 后，令 $z_j=\log a_j<0$，密度相对 $dz$ 正比于
$$
       Z_X(a)^{1-k}\prod_j
             a_j^{1+m_j+l_j} b_j^{d/2-1+n_j+r} e^{t_0 a_j} .
                                                                    \tag{1}
$$
确实每份活动表给一个分母 $Z_X$，被动表的分母比真实被动配分多一个 $e^{t_0\sum b_j}$，贝塔先验再乘 $a_j^{l_j}b_j^r$ 和 Jacobian。还可附加任意固定次数的独立 Bernoulli 试验，或同时附加[两组 Poisson 记录](refresh.md#两块记录和一项精确平方界)。这些只增加 $a_j,b_j$ 的指数。

设 $H=\nabla_z^2\log Z_X$，即给定 $a$ 后一份普通活动次数的半度数协方差。写 $V_{\mathcal S}$ 为后验的负对数密度。则
$$
        \nabla_z^2 V_{\mathcal S}
           \succeq (k-1)H+\operatorname{diag}(a_j).
                                                                    \tag{2}
$$
这是因为 $-\partial_z^2\log b=a/b^2$。即使 $d=1$ 也保留正系数。试验次数几乎处处有限，未用其期望。

## 双角矩阵的使用

令 $\omega_i$ 为活动平面的单位角，$R_i=\langle\omega_i\rangle_a^2=x_i^2/a_i$，$Q_i=\langle\omega_i^2\rangle_a=A_i/a_i$。对任意固定实向量 $w$，令
$$
   L_{ij}=\langle\omega_i\omega_j\rangle_a
                \langle\omega_i\bar\omega_j\rangle_a-R_i R_j .
$$
有
$$
   \boxed{\qquad
       \operatorname{Var}(w^\mathsf T R\mid\mathcal S)
        \le \frac{2}{k-1}\,
                   \mathbb E[w^\mathsf T L w\mid\mathcal S].
         \qquad}                                                      \tag{3}
$$
事实上[双角协方差阵 (3)](fisher.md#角响应的矩阵比较)改用 $\log a$ 坐标时，以 $J_{ij}=\partial_{z_j}R_i$ 作非对角块，右下块改为 $2H$。故
$$
         |w^\mathsf T J v|^2\le 2(w^\mathsf T Lw)(v^\mathsf T H v).
$$
对 (1) 先限于 $[-T,-1/T]^V$。在此凸区域上用 Brascamp–Lieb 方差不等式，右端是
$\mathbb E[w^\mathsf T J(\nabla^2 V_{\mathcal S})^{-1}J^\mathsf T w]$。
也可在光滑凸内逼近上解带密度 Laplace 方程，右端取 $w^\mathsf T R$ 减均值，边界取 Neumann。两次分部给出解的梯度关于 $\nabla^2 V_{\mathcal S}$ 的能量不超过右端函数的方差，因为余下的 Hessian 平方与凸边界第二基本型贡献非负。再对方差的一次分部用带权 Cauchy 即得所用不等式。由 (2) 及双角式，逐点上界为 $2w^\mathsf T L w/(k-1)$。后者及被测函数在固定图有界，取内逼近极限再令 $T\to\infty$ 即证 (3)。

特别
$$
       \mathbb E\big[(R_i(a)-R_i(a'))^2\mid\mathcal S\big]
          \le \frac4{k-1}\mathbb E[Q_i-R_i^2\mid\mathcal S],
                                                                    \tag{4}
$$
其中 $a'$ 是按本次记录独立重抽的一张表。

## 在热响应位置上

沿[原幂同阶序列](pressure.md)，用[热响应事件 (2)](refresh.md#重抽时高响应的保留概率)的 $I,c,\mathbb P_*$，在固定 $a$ 后按[被动改权](radius.md#固定半径的次数过程) $\nu_{i,t_0}^a$ 取被动表，其余实验不变。重抽时仍用普通后验 (1)。对每个 $\epsilon>0$，
$$
       \boxed{\qquad
            \mathbb P_*\{|R_i(a')-R_i(a)|>\epsilon u^2\}
                                  \le \frac{C}{(k-1)\epsilon^2}.
               \qquad}                                               \tag{5}
$$
为证此，注意 $a'$ 的分布本身也依赖被动表。由[被动权 (1)](radius.md#固定半径的次数过程)有 $\bar W_i(a)\ge 2t_0 y_i(a)$。将初始 $a$ 的密度权由 $y_i\mathbf1_I$ 放到 $\bar W_i/(2t_0)$，未归一质量只增。乘回改权的被动表后，联合律相对全部普通实验的权正是 $W_i(t_0,n)/(2t_0)$，只读记录。因此 (4) 可直接用。还有
$$
             \mathbb E_\lambda[\bar W_i Q_i]\le C M^3.
$$
为看清分母，在 $\bar W_i$ 的每个自旋项中先放回 $a_i$，按标记的场腿或同号配对得 $O(M^3)$，常数项用 $f M^2\lesssim M^3$。再去掉 $a_i$，活动块两枚外腿各接一枚普通端，本点单项式至少含 $a_i^2$。Beta 积分只付一个局部度数多项式，由[局部度数](../disorder/charge.md#有限荷下的局部度数)吸收。由 (4) 及 Markov，未归一的大跳质量至多 $C M^3/((k-1)\epsilon^2 u^4)$，除以 (2) 的 $u^{11}$ 量级质量即得 (5)。

若不对被动表另行改权，在 $N=3,4$ 时亦有一个不带热响应标记的版本。由 $\mathbb E Q_i\lesssim M^2$ 和[真实高磁化事件](radius.md#三四分量的两种可能)的概率 $\asymp u^6$，只条件于 $x_i(a)\ge c u$，同样得到 (5) 的上界。这时重抽前后的被动表实验都用普通核。

(5) 控制的是平方磁化，且多取了活动配对次数。在热响应位置还给被动表加了一枚场标记。它与[只用一份活动次数时热响应消失的条件](refresh.md#重抽时高响应的保留概率)不是同一核，不能直接比较两处的保留概率。
