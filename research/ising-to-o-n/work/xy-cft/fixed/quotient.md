# 不动场改变时物理荷的商群与正底层

**研究推导，待复核。** 用[完整谱连续](../copy/physical.md#结论)中的不动磁场列 $P_i\to P$、同一自由超滤及物理包含。用 $G_i,G$ 表物理紧交换群，$\Gamma_i,\Gamma$ 表各自实际出现的特征标。由[固定能带内改变荷](growth.md#结论)，它们是群。$G_*\subset G$ 是全部 $[g_i]|_{\mathcal K}$ 的强闭包，见[极限子群](../copy/sector.md#紧交换群的极限)。以下检验允许 $G_*\ne G$。

## 物理能带中的全部荷标

把满足 $\sup_i d_{\alpha_i}<\infty$ 的 $\alpha_i\in\Gamma_i$ 按沿超滤相同取等价类，记为 $\Gamma_{\rm b}$，超滤小集合上可以先改取平凡特征标。由[乘积能量上界 (2)](growth.md#结论)它对逐项乘法闭合。置
$$
                N=\{\chi\in\Gamma:\chi|_{G_*}=1\}.
$$
则有自然群同构
$$
                \boxed{\quad \Gamma/N\simeq\Gamma_{\rm b} .\quad}   \tag{1}
$$
更确切地，若 $\mathfrak a=\chi N$ 对应 $[\alpha_i]$，则对离开极限端谱的 $L$，
$$
  \boxed{\begin{aligned}
    \prod_{\mathscr U} E_{i,L}\mathcal K_{i,\alpha_i}
       &=\bigoplus_{\eta\in\mathfrak a} E_L\mathcal K_\eta ,\\
    d_{\mathfrak a}:=\lim_{\mathscr U}d_{\alpha_i}
       &=\min_{\eta\in\mathfrak a}d_\eta .
  \end{aligned}}                                                     \tag{2}
$$
$E_{i,L},E_L$ 是完整径向带 $[0,L]$ 的投影。每个固定 $L$ 右侧能贡献的荷数有限。

先给 $\chi$ 取本荷单位底态在某个有限带中的代表。由[一枚行荷占优](../copy/segment.md#一枚实际行特征标占优)及[相位恢复](../copy/segment.md#恢复相位)，有一列 $\alpha_i$ 使
$$
             \lim_{\mathscr U}\alpha_i(g_i)
                     =\chi([g_i]|_{\mathcal K})
                              \qquad\text{对所有 }g_i\in G_i .       \tag{3}
$$
直接说明有界带和唯一性。若 $x_i$ 是上述单位代表，则对每列 $g_i$，
$\big|\langle x_i,g_i x_i\rangle\big|\to_{\mathscr U}1$，故逐行最坏误差也趋零。平方后取 Haar 平均，$\sum_\alpha\|P_{i,\alpha}x_i\|^4\to1$，其中 $P_{i,\alpha}$ 为荷投影。于是有一项质量趋一，它在同一带内，给 (3)。若两列不同，可在每个不同的指标选群元使二者的商同一相距至少一，因非平凡圆群元素的某一幂有此性质。这与 (3) 矛盾。乘法和核于是立刻得到。

反过来，对任一 $[\alpha_i]\in\Gamma_{\rm b}$，取[正单位底态](cone.md#结论)的超积，它在 $\mathcal K$ 中且非零。逐项群作用在此向量上为标量，故它的每个非零 $\eta$ 分量都给一份满足 (3) 的 $\eta$，从而满射。对任一左侧谱带向量同理得出 (2) 的包含。反向可在右侧的每个 $\eta$ 上分别取整带代表，因所有 $g_i$ 的作用相位满足 (3)，逐行取最坏元再平均即得其在 $P_{i,\alpha_i}$ 外的质量趋零。于是有第一式。用底态代表及完整带中本征值的传递即有第二式。特别若 $\mathfrak a\ne N$，每行可能出现的多个低态仍须合并到同一份极限限制标号。$\mathfrak a=N$ 则是[磁谱的余项](../copy/sector.md#结论)。

## 哪些三点数可能趋零

每个商群元素有一枚实际正底态的极限
$$
        w_{\mathfrak a}=[v_{i,\alpha_i}]
          =\sum_{\substack{\eta\in\mathfrak a\\ d_\eta=d_{\mathfrak a}}}
                          c_\eta v_\eta,\qquad
                   c_\eta\ge0,\quad \sum c_\eta^2=1.                \tag{4}
$$
这是因为真实角正锥按[跨场的包含](../cofinal/family.md#一个共同的嵌入)和[正锥的识别](../cofinal/polar.md#实正锥与乘法)保持。每份荷投影是角指标乘子，故分量仍非负。按 (2)，有分量的每份荷都在底层，用其单重性即得 (4)。记 $S_{\mathfrak a}$ 为 (4) 的正系数支撑。$S_N=\{1\}$，$S_{\mathfrak a^{-1}}=S_{\mathfrak a}^{-1}$，后一式用[正底态的模共轭](fusion.md#结论)及[模图传递](../cofinal/family.md#两个图核心)。

取三份有共同底能上界的行荷 $\alpha_i,\beta_i,\gamma_i$，商群标号依次为 $\mathfrak a,\mathfrak b,\mathfrak c$。在任意固定严格有序欧氏三点上，以 $C_i$ 表三份正底场 $F_{\alpha_i},F_{\beta_i},F_{\bar\gamma_i}$ 的配对。则
$$
       \boxed{\qquad
          \lim_{\mathscr U} C_i>0
              \quad\Longleftrightarrow\quad
          S_{\mathfrak a} S_{\mathfrak b}\cap S_{\mathfrak c}
                                          \ne\varnothing .
       \qquad}                                                      \tag{5}
$$
事实上按[欧氏插入的带连续](../copy/euclidean.md#结论)取极限，逐项代入 (4)，每项按[严格正配对](fusion.md#结论)恰在荷积平凡时有正值。任意固定多个严格有序欧氏点的同类判断，只须各自取正支撑相乘，检查是否含平凡特征标。若 $\gamma_i=\alpha_i\beta_i$，(2) 保证第三项底能也有共同上界，但它的极限正支撑未必已由 (2) 唯一指定。特别不能从逐场三点严格正直接推断无条件的一致正下界。

另有一个不需检验支撑的共同下界。在固定 $L$ 上，取其中任意两份底能 $\le L$ 的荷 $\alpha,\beta$，按次序插入
$F_\alpha,F_\beta,F_{\bar\beta},F_{\bar\alpha}$。在任意严格有序的欧氏配置紧集上，真空四点数有场无关的严格正下界。否则取使其趋零的场列和配置列，按紧性取收敛子列，(4) 的前两项各任选一个正系数，再取其相应逆荷，给出严格正的极限项，矛盾。
