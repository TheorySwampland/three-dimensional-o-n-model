# 真二荷矩阵的逐项完全正性

**研究推导，待复核。** 任意有限图、有限整数 $N\ge2$、零外场，先验为单位球面均匀概率，边作用为 $J_e s_i\cdot s_j$。以下只给[树上秩一式](tree.md#任意有限分量)在有圈图的一种化约，未证最后的行列式比较。

令 $\kappa=N/2$，采用[树上张量](tree.md#任意有限分量) $S_{ab}$，使 $\|S_{ii}\|_F=1$。记
$$
 G_{ab}=\langle s_a\cdot s_b\rangle,\qquad
 K_{ij}=\langle S_{ii}:S_{jj}\rangle,\qquad
 A_{i,ab}=\langle S_{ii}:S_{ab}\rangle.
$$
所有大写矩阵上方加帽表示乘以配分函数 $Z$。将未归一积分按 $\prod_e J_e^{m_e}/m_e!$ 展开，以下标 $m$ 表这一项的系数。边副本逐条编号。

## 真空表

每个 $\widehat K_m$ 都完全正，即为非负向量外积之和。特别是任意主子式 $\det\widehat K_{I,I}$ 的多元幂级数系数全部非负。

证明时只需处理每个顶点度皆偶的 $m$，否则系数为零。设点 $i$ 的度为 $2d_i$。每点将半边两两相配，以 $N^{\#\mathrm{环}}$ 为权归一成概率，这正是 $Z_m$ 的球积分配对律。记 $n_i^\ell$ 为环 $\ell$ 在 $i$ 经过的配对数。则
$$
 \boxed{\quad
      \frac{\widehat K_m(i,j)}{Z_m}
       = (\kappa+1)\,\mathbb E_m\sum_\ell
            \frac{n_i^\ell n_j^\ell}{(\kappa+d_i)(\kappa+d_j)}
                        +\mathbf 1_{i=j}\frac{\kappa}{\kappa+d_i}.
 \quad}                                                            \tag{1}
$$
的确，取实对称非零无迹 $T$，两次插入 $s_i^{\mathsf T}T s_i,\ s_j^{\mathsf T}T s_j$ 的积分等于 $\widehat K_m(i,j)$ 乘 $2\operatorname{tr}(T^2)/(N(N+2))$，见[共同旋转平均](tree.md#任意有限分量)。点 $i$ 的 $2d_i$ 阶球矩中每个配对权为
$$
                [N(N+2)\cdots(N+2d_i-2)]^{-1},
$$
这也可将标准高斯向量分解为半径与均匀方向，再用高斯配对得到。若 $i\ne j$，插入的两个半边在同点互配给零。其余情形等价于选该点原有的一处配对，将两腿按任一顺序接到断口，因而每处得到因子 $2/(N+2d_i)$，$j$ 处同理。两处断口必须在同一环上，色和从 $N$ 改为 $\operatorname{tr}(T^2)$。两边除去共同常数即得 (1) 的非对角部分。

若 $i=j$，左边为一。固定其余点的配对，在 $i$ 处的 $2d_i$ 个半边已由外部路径两两联结。再给定 $i$ 处的随机配对，相当于把这 $d_i$ 段外部路径接成若干环。任一含 $r$ 段的指定块有 $2^{r-1}(r-1)!$ 种接法，故分块权正比于 $\prod_B\kappa(|B|-1)!$。它可由逐段插入生成，已有 $l$ 段时，以权 $\kappa$ 自成新块，以权 $|B|$ 加入旧块 $B$。由交换性，任意不同两段在同一环上的概率为 $1/(\kappa+1)$。因而
$$
         \mathbb E_m\sum_\ell(n_i^\ell)^2
              =d_i+\frac{d_i(d_i-1)}{\kappa+1}.
$$
这给出 (1) 的对角项。由 (1) 逐阶取外积，截断后按 Cauchy–Binet 展开主子式，每一项为实行列式平方乘非负单项式。系数稳定给所述结论。

## 一条链

加端头 $a,b$，同址时仍保留两个标签。以包含端头的总度数计 $2d_i$。只考虑各点总度数皆偶的情形。将端头按同色求和，从而积分 $\widehat G_m(a,b)$。按该项的配对律取唯一开链 $P$，$n_i^P$ 计它在 $i$ 经过的配对数，含端头处。则
$$
  \boxed{\qquad
   \frac{\widehat A_m(i,ab)}{\widehat G_m(a,b)}
           =(\kappa+1)\frac{\mathbb E_{m;ab} n_i^P}{\kappa+d_i}
           =\mathbb P_{m;ab}(P\text{ 经过 }i).
        \qquad}                                                      \tag{2}
$$
第一步将原端头处同色求和改为收缩 $T$，再插入 $s_i^{\mathsf T}T s_i$。上节的断口必须落在开链上，给出第一式。第二步固定其余点的配对，若两端已相通则 $n_i^P=0$。否则先把两端临时相连，得到 $d_i$ 段中含指定段的块。给开链也乘上 $N$ 只改变总归一。于是 $n_i^P$ 的条件均值为 $1+(d_i-1)/(\kappa+1)$，即得 (2)。

## 行列式缺口

对任意实 $f,h$，[秩一式 (6)](tree.md#任意有限分量)可写为
$$
    (h^{\mathsf T} A_{ff})^2\le G_{ff}^2\,h^{\mathsf T}K h,
              \qquad A_{ff}=\sum_{a,b} f_a f_b A_{\cdot,ab}.
$$
取 $J_e\ge0$，零阶 $\widehat K_0=I$，故 $\widehat K$ 正定。对 $f\ge0$，一个充分条件是对每四枚端头，包括同址，证明
$$
 \sum_{ab|cd}
  \left[\det(\widehat K)\widehat G_{ab}\widehat G_{cd}
           - Z\,\widehat A_{ab}^{\mathsf T}
                      \operatorname{adj}(\widehat K)\widehat A_{cd}
  \right]\ge0 .                                                     \tag{3}
$$
这里求三种配对之和。乘 $f_af_bf_cf_d$ 再求和就得到 $\widehat A_{ff}^{\mathsf T}\widehat K^{-1}\widehat A_{ff}\le\widehat G_{ff}^2/Z$。按 (1)，(3) 的第一项逐系数非负，(2) 还控制每条开链在单点的读数；尚缺带余子式的两链比较。尤其不能任意把 (2) 右边用一替换，这会失去不同点之间的关系。
