# 横向重叠的分块估计

**有限图推导，待复核。** 用[纵向报告后的四枚横色 (2)](../column/stable.md#四枚横色)时，先保留一个平方项与导数中的乘积相消。这样可以只要求各块之间的 Hilbert–Schmidt 范数经距离加权后统一小。整表的平方密度仍按所有块的费用相加，允许其总和很大。

## 条件和结论

采用[给定纵色的条件模型](../column/stable.md#条件模型)。第一色可有任意实场，可给出部分第一色真值或逐点第一色高斯报告。所有期望都在已给的资料下算。横向变量为有限个非负线性组合 $U_i=\sum_x a_{ix}Y_x$，$a_{ix}\ge0$，允许重复与重叠。$U_i'$ 为另一份条件独立样本。指标分为有限个块 $I_a$，$K_{ij}=E U_iU_j$。

给定非负对称的数表 $P_{ab}$，$P_{aa}=1$。要求某个固定数 $D$ 满足
$$
     \sum_l\sqrt{P_{al}P_{lb}}\le D\sqrt{P_{ab}}
                                       \quad\text{对全部 }a,b.     \tag{1}
$$
即使允许的块数很大，$D$ 也需固定。例如任取有限个整数编号，$P_{ab}=(1+|a-b|)^{-4}$ 可用；分成 $|a-l|\ge|a-b|/2$ 及 $|l-b|\ge |a-b|/2$ 两种即可。相同证明适用固定维格网上指数大于两倍维数的负幂。由 (1) 有
$\sum_l P_{al}\le D$ 及 $\sum_l P_{al}P_{lb}\le D^2P_{ab}$。

存在只依赖 $D$ 的 $\delta_*,C_D>0$，若 $0<\delta\le\delta_*$，则
$$
 \boxed{\quad
     \|K_{I_a,I_b}\|_{\rm HS}\le\delta P_{ab}\ \ \text{对全部 }a,b
       \quad\Longrightarrow\quad
    0\le\log E\exp\left(\sum_i U_i U_i'\right)
                  \le C_D\delta^2\,\#\{a\}.
       \quad}                                                       \tag{2}
$$
这里不要求整表的 Hilbert–Schmidt 范数小于固定常数。若 $a_{ix}$ 有符号，假设改用逐项取绝对值的信号，结论仍保留，由[相同的横色矩非负性](../column/stable.md#条件模型)逐项上盖。

## 保留被减去的平方项

在两份独立样本中加相互作用 $t\sum_i U_i U'_i$，$0\le t\le1$。用同一字母 $i$ 表任一份中的位置，必要时以撇号区分。记
$$
 C_{ij}=E_t U_i U_j,\quad
 c_{ab}(t)=\max_{\sigma,\tau\in\{1,2\}}
                 \|(C_{i^\sigma j^\tau})_{i\in I_a,j\in I_b}\|_{\rm HS},
        \qquad h_a(t)=\sum_{i\in I_a} C_{ii'} .
$$
$C$ 的每项非负，$h_a(0)=0$。对一项 $C_{ij}$ 微分，取第 $l$ 块中 $k$ 的贡献。令
$F_{ijk}=C_{ik}C_{jk'}+C_{ik'}C_{jk}$，其中 $k$ 在第一份。由[四枚横色 (2)](../column/stable.md#四枚横色)先平方再减去 $C_{ij}C_{kk'}$，有
$$
       E_t U_iU_jU_kU_{k'}-C_{ij}C_{kk'}
              \le 2 F_{ijk}+2\sqrt{2C_{ij}C_{kk'}F_{ijk}}.
$$
因而令 $F_{ij,l}=\sum_{k\in I_l}F_{ijk}$，对 $k$ 作 Cauchy 得
$$
             C'_{ij}\le\sum_l
                   \left(2F_{ij,l}+2\sqrt{2C_{ij}h_l F_{ij,l}}\right).
                                                                    \tag{3}
$$
右端没有 $C_{ij} h_l$ 单独一项。这一点在块数增长时很重要。

固定 $i,j$ 所属的两份样本。$i\in I_a,j\in I_b$ 上的矩阵 $F_{\cdot\cdot,l}$ 是两个矩阵积的和，故其 Hilbert–Schmidt 范数至多 $2 c_{al}c_{lb}$。对根号项再作 Cauchy。因此
$$
     c_{ab}(t)\le c_{ab}(0)
         +C\int_0^t\sum_l\left(c_{al}c_{lb}
                              +\sqrt{c_{ab}h_l c_{al}c_{lb}}\right)ds .
                                                                    \tag{4}
$$
具体是先按元素积分 (3)，再用非负矩阵的逐项比较，最后取范数及最大值，不需要假设导数非负。

对 $i\in I_a$，两份样本间的对角满足
$\sum_{i\in I_a}F_{ii',l}\le2c_{al}^2$，这是对两个块矩阵作 Hilbert–Schmidt 配对。由 (3) 有
$$
             h_a'(t)\le C\sum_l(c_{al}^2+\sqrt{h_a h_l}\,c_{al}).
                                                                    \tag{5}
$$
先设 $P$ 各项为正，令 $B(t)$ 是所有 $h_a$ 和 $c_{ab}/P_{ab}$ 的最大值。由 (1)、(4)–(5)，
$$
             B(t)\le\delta+C_D\int_0^t B(s)^2\,ds .
$$
尤其 (4) 中根号项的和至多为
$B(s)^2\sqrt{P_{ab}}\sum_l\sqrt{P_{al}P_{lb}}\le D B(s)^2P_{ab}$。
取 $\delta_*$ 足够小，有 $B(t)\le2\delta$。代回 (5) 得每个 $h_a(t)\le C_D\delta^2$。求和并对 $t$ 积分得到 (2)。

若 $P_{ab}=0$，则 $P_{al}P_{lb}=0$ 对所有 $l$ 成立，故不同正连通分量之间全为零。在本模型中，给定全部纵色后，横向符号服从零场铁磁 Ising。条件于最初的资料，除已由纵色真值强制成零的横向分量以外，其余点的横向幅度几乎处处非零。故 $K_{ij}=0$ 意味着两份非负模板在去掉这些强制点后的正边图中没有支撑相连。加两副本相互作用只把同一 $U_i$ 涉及的连通分量连接起来。不同正连通分量的块之间仍无正路，故条件符号矩及 $C_{ij}(t)$ 在这些位置恒零。于是只对 $P_{ab}>0$ 取上面的比值，证明不变。

## 条件高斯密度

设 $p$ 为给定纵向资料后，再给整份 $U$ 加独立标准高斯时相对纯噪声 $\gamma$ 的密度。任取预定的有限实数 $s$，只须把 $\delta_*$ 再缩小固定倍数，便有
$$
               \int p^s\,d\gamma
                         \le \exp(C_{D,s}\delta^2\,\#\{a\}).        \tag{6}
$$
确实，把信号放大到 $A U$，密度记为 $p_A$。$K$ 变为 $A^2 K$，代入 (2) 便是 $p_A$ 的二阶密度积分。用[原精度变换](sparse.md#转到实际精度)的正向及反向高斯不等式，取 $A$ 只依赖 $s$ 即得 (6)。该结论对纵向资料的每种允许取值成立，前提是该取值的条件二点表满足分块上盖。
