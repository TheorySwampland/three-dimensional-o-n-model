# 零场稀疏方阵的逆与全部平面场

研究推导，待复核。任意有限各向同性铁磁球面图，$N\ge3$，零场，单位自旋。用两个正交坐标记
$$
           z_i=(X_i+\mathrm iY_i)/\sqrt2,\qquad z(p)=\sum_i p_i z_i .
$$
下文只用一张**零场方阵**。它的逆矩阵所给的平均特征多项式生成所有平面源。与[各阶行列式](../inequality/frame.md)的固定阶数矩阵不同，这里各阶来自同一份样本，二阶估计不必把矩阵阶数送至无穷。用 $\bar z(q)=\sum_i q_i\bar z_i$。

## 构造和结论

若 $N>3$，先固定 $X,Y$ 及另一根正交轴以外的投影，取真实零场边缘。记内三轴半径为 $b_i$，单位方向为 $u_i$，条件耦合为 $c_{ij}=J_{ij}b_i b_j$。$N=3$ 时 $b_i=1$。这里固定
$\mathbb F=\mathbb H,\ \alpha=3/2$，在四、六分量可分别改为 $\mathbb C,2$ 和 $\mathbb R,3$，此时保留相应数目的内轴。Hermite 行列式取实本征值之积，四元数上即 Moore 行列式。

给定参数 $\lambda>0$。普通边 $a=ij$ 的标签列为 $v_a=e_i+e_j$，强度 $c_a=c_{ij}$。每点另放一个**单点标签** $a=i$，列 $v_i=e_i$，强度 $c_i=\lambda$。这组标签在物理模型中只增加常数。每个标签取 $k_a$ 份，每点放 $d_i$ 行，取
$$
                 n=\sum_i d_i=\sum_a k_a .
$$
取 $n$ 阶方阵 $X$，每份标签给一列。给定重数与行数时，各元用独立中心 $\mathbb F$ 高斯，第 $i$ 点的行、第 $a$ 类列上的模方均值为 $v_{a,i}$。相对于所有重数、行数的计数及高斯律，用概率密度
$$
       \frac1{\mathcal Z}\det(X^*X)^2
                    \prod_a\frac{(c_a/2)^{k_a}}{k_a!}
                    \prod_i\frac1{d_i!(\alpha)_{d_i}} .              \tag{1}
$$
$\mathcal Z$ 是条件内轴图的配分乘
$\exp(\sum_{ij}c_{ij}+\lambda|V|/2)$，见下文。$X$ 与自旋坐标 $X_i$ 用下标区分。空矩阵也参加，行列式为一。写 $Y=X^{-1}$，几乎处处有定义。

在第 $i$ 点的行上取对角权 $D_p=b_i p_i$，在第 $i$ 点的单点标签列上取对角权 $T_q=b_i q_i/\lambda$，在普通边列上取 $T_q=0$。对 $p,q\ge0$ 写
$$
        L(p,q)=T_q^{1/2} Y D_p Y^* T_q^{1/2},\qquad
                          U(p,q)=\operatorname{tr}L(p,q).
$$
则
$$
  \boxed{\quad
       \left\langle e^{z(p)+\bar z(q)}\right\rangle
                 =\mathbb E\det(I+L(p,q)).
        \quad}                                                       \tag{2}
$$
右边按主子式展开后，各项是 $p,q$ 的等次齐次多项式，系数非负，故可逐系数及按解析延拓读取任意复源。这里与下文对 $b$ 也要取平均。特别地
$$
  \boxed{\begin{aligned}
       \mathbb E U(p,q)&=\langle z(p)\bar z(q)\rangle,\\
       \mathbb E[U(p,q) U(p',q')]
          &\le \langle z(p)z(q')\bar z(p')\bar z(q)\rangle
                  +\lambda^{-1}(q\cdot q')
                                  \langle z(p)\bar z(p')\rangle
                    \qquad(p,q,p',q'\ge0).
  \end{aligned}}                                                     \tag{3}
$$
第一式给出每个 $i,j$ 间的单轴二点，直接按 $Y$ 在第 $j$ 点单点标签与第 $i$ 点行之间的块取模方和，乘 $b_i b_j/\lambda$。第二式的交叉顺序来自删掉两列后，逆矩阵的每一行要垂直于另一列。

## 删除任意多列

在给定内轴外投影后做计算。每种标签在指数里贡献
$c_a|\sum_i v_{a,i}u_i|^2/2$。这在普通边上正是 $c_{ij}(1+u_i\cdot u_j)$，在单点上为 $\lambda/2$。按[任意标签列 (4)](../anisotropy/side.md#非负-gram-阵)展开，零阶给出 (1) 的归一。说明同一展开的高阶形式。允许行数之和大于列数 $r$，即矩阵 $X_0$ 多 $r$ 行，仍用 (1) 同一密度与分母 $\mathcal Z$，记此有限测度为 $\nu_r$。写 $U_0$ 为 $\ker X_0^*$ 的标准正交基，$M(w)=U_0^*\operatorname{diag}(w)U_0$，每点重复其所有行。则
$$
       2^{-r}\int\det M(bp)\det M(bq)\,d\nu_r
           =\frac{\langle z(p)^r\bar z(q)^r\rangle_b}{(r!)^2}.
                                                                       \tag{4}
$$
下标 $b$ 在这里指给定全部外投影后的期望，$bp$ 是逐点积。矩阵不满列秩的项按零权处理。

在方阵中选出一组 $r$ 个单点标签列 $S$，其余列为 $X_0$，记 $W=U_0^* X_S$。列按固定次序放入。方阵可逆时
$$
  \det(X^*X)=\det(X_0^*X_0)\det(W^*W),\qquad
            Y_{S,\cdot}=W^{-1}U_0^* .
$$
这里第二个式子由右乘 $X$ 检验。因此
$$
   \det(X^*X)^2\det[(Y D_p Y^*)_{S,S}]
         =\det(X_0^*X_0)^2\det(W^*W)\det M(bp).                    \tag{5}
$$
对于可逆矩阵 $W$ 的合同因子是 $\det(W^*W)$，可由奇异值分解得到。若 $W$ 奇异，则右侧为零，左侧在原测度下也按零处理。

给 $S$ 的每一列乘 $T_q$ 上的权，求和所选列的编号，原权中的强度和阶乘换成给所选标签每个 $b_i q_i/2$，按有序名单求和后除 $r!$。条件于 $X_0$，$W$ 各列独立高斯，协方差为相应的 $M(e_i)$。对 $\det(W^*W)$ 取高斯平均，就是把每个秩一阵换成它的协方差后读混合行列式。确实 $\det(WW^*)$ 是 $\det(\sum_a t_a w_a w_a^*)$ 中 $\prod_a t_a$ 的系数，且该系数逐个矩阵线性。故对名单求和后恰得
$2^{-r}\det M(bq)$。代入 (5) 即得 (4)，所有 $r$ 相加给 (2)。绝对收敛也直接由非负权和实非负源上 (2) 的有限性得到。

## 两行逆元

对 (3) 的次式，分为选择两支不同列与同一列。不同列依次记为 $a,c$，此时上文 $r=2$，写 $w_a,w_c$ 为 $W$ 的两列，$F=M(bp)$、$F'=M(bp')$。令
$$
        {\cal P}(F,H)=\operatorname{tr}F\operatorname{tr}H
                                  -\operatorname{tr}(F H).
$$
对 $2$ 阶半正定阵，这是 $\det(t F+s H)$ 中 $ts$ 的系数。于是
$$
     \det(W^*W)\,(Y D_pY^*)_{aa}
                       ={\cal P}(F,w_c w_c^*).
$$
事实上逆矩阵的这行要消去 $w_c$，行模方是 $\|w_c\|^2/\det(W^*W)$，这给出所写的秩一正交补公式。第二行交换 $a,c$ 并将 $F$ 换成 $F'$。相乘恰用去 (1) 中新增的行列式因子。$W$ 奇异的情形，右侧的乘积不一定为零，但非负，故保留它给上界。独立积分和标号求和后，所得上界是
$$
           \frac14\int {\cal P}(F,M(b q'))\,{\cal P}(F',M(b q))\,
                                                        d\nu_2 .
$$
这等于 (3) 第一项的条件版本，由 (4) 极化即得。两列分别有角色，故此次不除 $2!$。

同一列时，上文 $r=1$。乘入 (1) 之后，$W$ 的模平方被用两次，恰好消去。奇异时仍用非负上界。因此这一部分至多
$$
     \frac1{2\lambda}\sum_i b_i^2 q_i q'_i
                       \int M(bp) M(bp')\, d\nu_1 .
$$
再用 $b_i\le1$ 和 (4)，得到 (3) 第二项。

## 磁化率和磁化

取 $\lambda=1$，$p=q=\mathbf1$，体积记 $V$，$U=U(\mathbf1,\mathbf1)$，$s=\chi_V/N$ 为周期图的单轴磁化率。由 (3)，在任意有限铁磁图上按每点平均磁化率的相同记号，有
$$
        \mathbb E U=Vs,\qquad
        \mathbb E U^2\le 2(Vs)^2+V^2s\le(2+N)(Vs)^2.                \tag{6}
$$
确实 $\langle |z(\mathbf1)|^4\rangle\le2(Vs)^2$ 由均匀场的 Lee–Yang 乘积比较二阶系数，且 $s\ge1/N$。特别，
$$
                  \Pr\{U\ge Vs/2\}\ge\frac1{4(2+N)} .
$$
因而三维偶周期立方图的 $\beta\notin\mathcal D_N$ 等价于 $U/V$ 的概率律族紧。沿全部这类体积，$m_*=0$ 等价于 $U/V^2\to0$ 依概率，后者用[全盒极限 (1)](../../../ising-to-o-n/work/phase-diagram/first.md#一所有温度使用同一支)给出的 $Ns/V\to m_*^2$，再用 Markov 和上面的下界。这里的结论都在同一份零场矩阵模型中。

若只想用普通边列，在 $N=3,4,6$ 且底图正则、键强等于 $\beta$ 时可完全去掉单点标签。设每点度数为 $d$，(1) 仍用普通边强 $\beta$，取所有列上的 $T_q=t I$ 和所有行上的 $D_p=I$。删列时第 $ij$ 条边提供的核矩阵为 $M(e_i)+M(e_j)$，求和给 $d I$，于是
$$
     \mathbb E\det(I+t(X^*X)^{-1})
        =\left\langle\exp\Big(\sqrt{2\beta d t}
                                    \sum_i X_i\Big)\right\rangle .
                                                                    \tag{7}
$$
此处平均的是归一后的特征多项式。没有把平均多项式的根认为是某个样本的本征值。第二矩上界的同一证明在此给
$\mathbb E(\operatorname{tr}(X^*X)^{-1})^2
       \le 2(\beta d Vs)^2+\beta d V^2 s$。因此固定 $\beta>0$ 后，不加标签的版本也有前述两种概率刻画。
