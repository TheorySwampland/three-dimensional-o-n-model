# 按过去的记录估计二次读数

**研究推导，待复核。** 取[易平面图](leave.md)及[一对配对标签](../anisotropy/virtual.md)的记号，$N\ge3$，$0<h\le1$，$0\le s\le1$。本页不用额外噪声。将梯度表换成顺序揭示的向量场，可以在每个点只给定此前的记录。下一点是否揭示，允许依赖目前的全部输出。

## 顺序分部

点集固定次序，先用全部 $Y$ 的密度 $\rho$，上划线表示给定全部 $Y$ 的平均。固定一张实表 $a\ge h\mathbf1$。设 $w_i$ 只依赖 $Y_{\le i}$，在 $Y_i$ 上紧支光滑，关于过去有界可测，且 $\partial_i w_i$ 有界。记 $b_i=(K a)_i$、$M_{ij}=M_{ij}^a$ 为给定记录后的标签量。令
$$
 \begin{aligned}
   g^i_x&=\mathbf1_{x=i}(\partial_i w_i-2s Y_i w_i)
              +J_{x i}^{\vphantom1}(-w_i)Y_i
              +\mathbf1_{x=i}\sum_k J_{ik} w_i Y_k,\\
   q_i&=a_i Y_i w_i,\qquad R_i=q_i-\bar b\cdot g^i
              =-\rho^{-1}\partial_i(\rho\,\bar b_i w_i),\\
   D&=\bar b\bar b^{\mathsf T}-\bar M,\qquad
              R=\sum_i R_i,\qquad g=\sum_i g^i .
 \end{aligned}
$$
这里 $J_{ii}=0$。有
$$
 \boxed{\quad
  \mathbb E R^2=\mathbb E\left[
      \sum_i \bar M_{ii}(\partial_i w_i)^2+
      \sum_i (a_i\bar b_i+2s\bar M_{ii})w_i^2+
      \sum_{i<j}J_{ij}\bar M_{ij}(w_i-w_j)^2+g^{\mathsf T}Dg\right].
 \quad}                                                            \tag{1}
$$
各项皆非负。事实上只保留一个 $i$ 时是[完整平方恒等式 (6)](../anisotropy/virtual.md#两次分部)，二次项的变化见[质量项](leave.md#带质量的记录算子)。其中没有 $w_i$ 对过去的导数，这也可由先平滑过去再用有界收敛得到。对 $i<j$，写
$$
     R_iR_j-(g^i)^{\mathsf T}Dg^j
         =q_i R_j-\sum_x g^i_x
                         \left(q_j\bar b_x-\sum_y\bar M_{xy}g^j_y\right).
$$
只用[两式分部 (5)](../anisotropy/virtual.md#两次分部)的第 $j$ 项，$\partial_j q_i=0$，$\partial_j g^i_x=\mathbf1_{x=i}J_{ij}w_i$，故右侧平均为 $-\mathbb E J_{ij}\bar M_{ij}w_i w_j$。这说明允许任意大的下三角导数，也不需要对过去可微。$D\succeq0$ 及 $\bar M_{ij}\ge0$ 同[标签的 (4)](../anisotropy/virtual.md#结论)。

诸 $R$ 之和的像在全部 $Y$ 的零均值平方可积空间稠密。若与 $F$ 正交，由最后一项的分部，对几乎每份过去有 $\partial_n F=0$，这是因为单点内区间上 $\rho\bar b_n$ 光滑且严格正。$F$ 因此只读前 $n-1$ 个变量。将第 $n$ 个积分掉，下一项的系数换成相应的边缘密度乘条件均值，仍光滑严格正。逐点倒推即见 $F$ 为常数。

## 单点加权不等式

在一个尚未读出的点 $i$，给定前面的记录。以下 $m_i,b_i,d_i$ 指此时的
$$
  \langle X_i\rangle,\qquad
  \langle W_i W_a\rangle,\qquad
  \langle Y_i W_i W_a\rangle .
$$
用 $b_i(y),M_{ii}(y)$ 表示再读 $Y_i=y$ 后的量，$q(y)$ 为这一次的条件密度，$r^2=1-y^2$，$\alpha=(N-3)/2$。则在开区间上一致有
$$
 \begin{aligned}
       q(y)&\asymp r^{2\alpha},&
             b_i(y)&\asymp r^2 b_i,\\
       M_{ii}(y)&\ge c r^8\,[m_i^4+a_i b_i].
 \end{aligned}                                                       \tag{2}
$$
常数只依赖 $N$ 和键强、度数的上界。第一式只用单点作用有界。第二式只需 $a=e_k$，把第 $i$ 点剩余自旋写成 $r$ 乘标准的 $N-1$ 分量球面自旋。给定所有 $W$ 以外的坐标及 $|W|$，余下 $W$ 符号为零场 Ising。相较 $y=0$，所有与 $i$ 相接的符号耦合都乘了 $r$，其它作用在给定标准自旋下只改有界因子。若 $k=i$，外腿正好给 $r^2$。若 $k\ne i$，外腿给 $r$，余下的符号二点再给一个与 $r$ 可比的因子。上界由 $\tanh$ 展开中每个 $i,k$ 源项都要经过至少一条与 $i$ 相接的边。下界可删去 $i$，记邻点符号场为 $H=\sum_l J_{il}|W_i^{\rm std}W_l|\epsilon_l$，分子正比于 $\mathbb E[\epsilon_k\sinh(rH)]$。在无 $i$ 的符号图上所有奇次项非负，且
$$
     \mathbb E[\epsilon_k \sinh H]\le C\mathbb E[\epsilon_k H].
$$
确实对 $H^j$ 尽取实系数，$\mathbb E(\epsilon_k\epsilon_{l_1}\cdots\epsilon_{l_j})\le\sum_{a=1}^j\mathbb E(\epsilon_k\epsilon_{l_a})$，可由零场 Ising 的随机簇着色直接得出。其余 $j-1$ 枚系数之和至多固定常数的 $j-1$ 次方。于是所述分子在 $r$ 下与 $r$ 倍的原值可比。取回平均并再用 $q$ 的比较即得第二式，对 $a=h\mathbf1$ 同样说明 $m_i(y)\asymp r^2 m_i$。

由[圆周局部下界 (5)](../anisotropy/modulus.md#对角的单点费用)，在 $Y_i=y$ 时 $H^a_{ii}(y)\ge c r^2 b_i(y)$。具体地，第 $i$ 点角半径改为 $r$ 乘标准球面在强平面的投影半径。在带一对腿的质量中该标准半径平方至少为 $1/2$ 的部分仍占固定正比例，点的有界作用比较及角配分的非负系数不变。将该点相接的角作用加倍，符号边的 $\tanh$ 比至多二，故局部入腿数的一阶矩控制也一致。给 $M_{ii}(y)$ 留 $a_i H_{ii}^a(y)$，再用 $M_{ii}(y)\ge m_i(y)^4$，得到 (2)。

记 $\bar w=\int b_i(y)q(y)w(y)\,dy/b_i$。由 (2) 逐点有
$$
 \left|\int y b_i(y)q(y)w(y)\,dy\right|^2
  \le C\left[\frac{b_i^2}{m_i^4+a_i b_i}+\frac{d_i^2}{a_i b_i}\right]
             \int [M_{ii}(y)|w'(y)|^2+a_i b_i(y) w(y)^2]q(y)\,dy .
                                                                    \tag{3}
$$
事实上 $\bar w d_i$ 用质量项。余项是加权协方差，将 $w$ 减去 $w(0)$，一维 Cauchy 给出模的上界
$$
 C b_i\left(\frac{\int M_{ii}|w'|^2 q}{m_i^4+a_i b_i}\right)^{1/2}
            \int_0^1 (1-y)^{\alpha+1-(\alpha+3)/2}\,dy .
$$
末项有限。这里不用先对 $1-Y_i^2$ 取一次负矩，故也适用 $N=3$。

## 按记录决定下一个抽样

固定 $a\ge h\mathbf1$，对各点依次处理。历史 $\mathcal H_{i-1}$ 只含此前是否入选及入选位置的 $Y$ 值。当前点以概率 $p_i(\mathcal H_{i-1})$ 入选，用一枚新的独立随机数，结果记作 $I_i$。假定 $0<p_*\le p_i\le1$。取任意确定实表 $f_i$，按各点当时的历史计算 (2) 中的 $m_i,b_i,d_i$。则
$$
 \boxed{\quad
 \operatorname{Var}_\mu\sum_i f_i Y_i^2
     \le C \sum_i f_i^2\,\mathbb E\left[
         \frac1{p_i}\left(
             \frac{b_i^2}{m_i^4+a_i b_i}+\frac{d_i^2}{a_i b_i}\right)
                                         \right] .
 \quad}                                                              \tag{4}
$$
允许只对确定的点集有 $f_i\ne0$，其它点从一开始就留到最后。也可开始时独立抽取 $f,a$ 及次序，左侧此时可用平均后的 $f$，只须右侧同样平均。

证明时先把所有入选点按原次序揭示，仍在每次决定前抛相应的随机数。最后将所有未入选点按原次序补齐。令 $w_i$ 在入选时依赖 $\mathcal H_{i-1}$ 和 $Y_i$，未入选时依赖最终的全部历史及补齐到自己的各次读数。只要求关于本次 $Y_i$ 的同样紧支光滑性。按实际顺序仍有 (1)。确实对任何两点，固定全部随机数，在较迟一点上分部其余较早的系数。若较迟的一点入选，确定它入选及此前历史不使用它的读数。若它没有入选，它的值更不会影响整个抽样过程。故两点次序事件及前一点的 $w$ 均不涉及它的读数，仍是同一求导式。

另加任意有界的
$$
             N_i=(I_i-p_i)\eta_i(\mathcal H_{i-1}).
$$
这些量彼此正交，也与所有 $R_j$ 正交。当第 $j$ 点在该次随机数之前读取时，给定全表 $Y$ 和此前的抽样即可消去 $N_i$。否则在第 $j$ 点分部，$N_i$ 不用那个读数，亦得零。诸 $R$ 和 $\sum_i N_i$ 的线性和在 $Y,I$ 的联合零均值空间稠密。先从补齐步骤倒推，在每个固定的指标结果下，抽样因素均与补齐变量无关，故与像正交的函数只能依赖最终历史。然后若只依赖 $\mathcal H_i$，在 $I_i=1$ 分支上对第 $i$ 点的 $R_i$ 作同一正交论证，得该函数只依赖此前历史及 $I_i$。与 $N_i$ 正交即表示它只依赖此前历史。这一倒推即使某些历史使 $p_i=1$ 也成立。

取
$$
                     F=\sum_i f_i I_i Y_i^2/p_i .
$$
给定全表后期望正是所求，故只需估计此 $F$ 的方差。它与补齐步骤的 $R_j$ 正交。与已入选的第 $j$ 步作配对时，先给定全表及此步结束时的历史，未来各项换成 $f_iY_i^2$。这时第 $j$ 点的偏导只作用到当前这一项，故
$$
      \mathbb E F R_j=2 f_j\mathbb E[ I_j Y_j\bar b_j w_j/p_j].
$$
按 $\mathcal H_{j-1}$ 用 (3)，再合并各步用 (1) 和 Cauchy，费用恰是 (4) 右端。最后与 $N_i$ 配对，只有当前一项贡献，平方费用至多 $\sum_i f_i^2\mathbb E[1/p_i]$，因 $|Y_i|\le1$。由 $b_i\ge m_i$、$b_i\ge c a_i$，此项并入 (4)。由稠密性完成证明。

(4) 的 $a$ 目前仍须事先选定。若把新抛的随机数也用于 $a$，先前步骤的 $R_j$ 可能通过 $a$ 读到该随机数，与 $N_i$ 的正交性及上面换去未来各项的步骤就都需要另证。
