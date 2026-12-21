# 一枚磁场与任意多枚二荷所生的交换子

**研究稿，待复核。** 取[二磁腿定则](cumulant.md)的三维临界自由 XY、磁高斯及二荷合格半径，允许 $3/2<\rho<3$。这里只涉及两种荷的分离点极限及由它们构造的实时间算符。把普通磁端两种符号称为磁槽，记为 $Z,\bar Z$，二荷槽记作 $U,\bar U$。每次使用可独立选择 Schwartz 测试。

## 实时间上的结论

在磁场与二荷生成的共同词域中，记 $\mathfrak a$ 为二荷槽生成的复 Lie 代数，用普通对易子作 Lie 括号。令 $\mathfrak v$ 为全部
$$
        [U_1,[\cdots,[U_m,X]\cdots]],\qquad m\ge0
$$
的线性张成，其中 $X$ 只用一枚磁槽，$U_j$ 各取任一二荷槽。则
$$
 \boxed{\begin{gathered}
    \operatorname{cum}(V_1,\ldots,V_l)=0
                        \qquad (l\ne2,\ l\ge1,\ V_i\in\mathfrak v),\\
        [V,W]=\langle\Omega,[V,W]\Omega\rangle\,1
                             \qquad(V,W\in\mathfrak v),\\
               [\mathfrak a,\mathfrak v]\subseteq \mathfrak v .
 \end{gathered}}                                                     \tag{1}
$$
即任意层的这些交换子在真空下**联合高斯**，其对易子在完整词域上都是常数。并且在第一行的连通读数中插入任意有限多个 $\mathfrak a$ 槽，任意词序，仍得零。特别地，这给出[磁场二次交换](../spectrum/commute.md#联合词的连通磁腿数)在全部上述合格子列上的版本，以及磁槽被更长交换子代替时的版本。没有断言 $\mathfrak a$ 本身为高斯，也未给出中间各层一粒子空间的维数。

## 两种标签的重构

这里不需要假设所有整数荷同时有幂正则性。两种标签的分离实解析性、各坐标反射空间、平移和坐标谱锥，由[分离解析图](../../embedding/association/harmonic-array.md#解析图)及[反射空间与谱](../../embedding/association/harmonic-limit.md#反射空间与谱)获得。固定词的输入只用 $|q|\le2$ 的反射界与[任意多二荷行和 (1)–(2)](../../embedding/association/harmonic-row.md#结论)。其时间分离界为 $[C(\log(e+n)/t)^\rho]^n$，对最小间隔 $0<t\le1$ 和任意词长 $n$ 成立。用此界作[正深度截断与有序插入](../../embedding/association/harmonic-complete.md#相邻时间隙的全部右半平面)，取插入界的指数为 $\rho$，得到全部词的相邻复时间隙延拓、温和边界及正时间复原。截断中用的是 $\log^\rho(e+n)$ 在 $n$ 为指数级时只有多项式增长，未用 $\rho<2$。恢复向量和左添算符用[全部词的反射内积](../../embedding/association/harmonic-all.md#结论)中的同一方法。

特别注意 $\rho\ge2$ 时无需断言二荷为洛伦兹标量。用[有限角轨道](../../embedding/association/harmonic-orbit.md)中对任意固定有限组玻色标签的结论即可。上面的有序插入及坐标谱锥、格点对称、分离实解析性给出该文假设，从而有完整闭前锥谱和全部类空局域交换。在共同词域上先用紧支光滑测试，若一个局域多项式消去真空，就可用[局部零向量](../../embedding/association/harmonic-commutator.md#局部零向量的使用)令它在整个词域上为零。此论证仅需完整谱锥、真空循环性及类空局域性。

[二磁腿定则 (1)](cumulant.md#结论)第一式在每个严格欧氏时间室中成立。对每项先在各分拆块作有序延拓，同一分拆的各块变量互不相交。取边界得任意原始词序的实时间连通分布在磁槽多于两枚时为零。恰一枚磁槽时由共同反号也为零。

## 合并相邻两槽

对任意有序的算符列，用真空矩按普通集合分拆定义累积量，分拆块内部保持原序。相邻两槽有恒等式
$$
 \begin{aligned}
 &\operatorname{cum}(\ldots,[A,B],\ldots)\\
 &\qquad=\operatorname{cum}(\ldots,A,B,\ldots)
                 -\operatorname{cum}(\ldots,B,A,\ldots).
 \end{aligned}                                                       \tag{2}
$$
确实先对两种完整矩相减。将 $A,B$ 分到不同块的项完全相消；其余项把这两槽视作同一位置，惟一改变的是它们所在块的累积量差。和以 $[A,B]$ 为一槽的原始展开比较，按总槽数归纳即得 (2)。这里不要求对易子同中心，也不要求真空是迹。

反复用 (2) 把所有 Lie 词逐层打开。每个 $\mathfrak v$ 槽在每一项里恰贡献一枚磁槽，每个 $\mathfrak a$ 槽贡献零枚，故实时间上的消失定则给出第一行及带 $\mathfrak a$ 的推广。$\mathfrak v$ 在取伴随后仍封闭，因为 $[A,B]^\dagger=[B^\dagger,A^\dagger]$。因此任意 $V,W\in\mathfrak v$ 的四槽真空矩满足 Wick 公式，给
$$
       \|([V,W]-\langle\Omega,[V,W]\Omega\rangle)\Omega\|^2=0 .
$$
在紧支测试时用上节的局部零向量性质。再对任意两个固定词向量的矩阵元用温和连续性延至 Schwartz 测试，得 (1) 第二行。末行是 Jacobi 恒等式。

## 一粒子空间与它的局限

写 $\mathfrak h_1=\overline{\mathfrak v\Omega}$。$\mathfrak v$ 的测试词在真空上生成的闭包等距于对称 Fock 空间 $\mathcal F_{\rm s}(\mathfrak h_1)$。事实上将词作用于真空后扣去内部配对，由 (1) 两个同长度的结果的内积为全部跨词配对之和，不同长度则正交。用标准对称张量的 $\sqrt{n!}$ 规范即得等距和满性。此处 $\mathfrak h_1$ 容许一般奇数荷。各对易子无需支在单点，也不应直接把这一空间当作一组已知质量的标量场。

还有一个确定的闭合关系。对任意 $D\in\mathfrak a$，令 $\omega(V,W)=\langle\Omega,[V,W]\Omega\rangle$。则
$$
            \omega([D,V],W)+\omega(V,[D,W])=0 .
$$
因为 $[V,W]$ 已经是常数。若 $\omega(V,\cdot)=0$，则 $V$ 与全部 $\mathfrak v$ 对易。这时 $V\Omega=0$。确实对任意平移 $a$，$V(a)^\dagger$ 仍属于 $\mathfrak v$，所以 $\langle V(a)\Omega,V\Omega\rangle=\langle\Omega,V V(a)^\dagger\Omega\rangle$ 的平移谱同时在前后两锥内，只能在零点。共同平移的唯一不变方向是真空，且 $\langle V\rangle=0$。对紧支的 $V$ 还可推出域上为零。由此二荷的交换作用在取掉 $\omega$ 的零方向后仍有定义。

(1) 没有直接给出 $D$ 的 Wick 二次式。即使交换作用已知，仍可有与这些高斯槽对易的额外方向。特别是只凭 (1) 不能排除磁场本身是一个有质量自由场的情形。
