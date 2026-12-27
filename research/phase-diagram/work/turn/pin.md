# 同向场的整颗星与同向钉扎的无截断一访界

研究推导，待复核。用[剥因子的单端式](pole.md)及原单元[给定两块长度后的单调性](../../../ising-to-o-n/work/non-gaussianity/rise/pin.md#在被求导点给出两块的长度)。$N=3,4$，参数和一次窗 $f$ 如前页，$m_f=\langle X_f\rangle_h$，$B$ 只要求在 $i$ 有界。允许把自旋含半径的点积键在分量上分别求导，$\partial_{J_{ij}^d}$ 表对第 $d$ 分量的系数求导，在原各向同性点取值。用 $X$ 及任意正交补基底。则
$$
 \boxed{\quad
   q_i|\partial_{q_i}m_f|+
    h_i|\partial_{h_i}m_f|+
    \sum_{j}J_{ij}\sum_{d=1}^N |\partial_{J_{ij}^d}m_f|
             \le \frac{C_B}{q_i}U_i^h(f,h).
       \quad}                                                       \tag{1}
$$
不要求其它场很小，右边没有与体积或误差精度有关的因子。分别改动键时不对改动以后的模型作单调性断言。

## 固定本点两块长度

含场块 $P$ 取 $X$ 及 $N-3$ 根横轴，第二块正是 $Y,Z$。置 $a=|P s_i|^2/q_i$。积分时先固定本点的两块平方长度 $b,c$，对两份方向各用单位球面先验乘相应长度。令 $\Psi(b,c)$ 为均值，取 $\psi(a)=\Psi(q_i a,q_i(1-a))$。以 $J^P,J^\perp$ 记每条边上的两块系数。先只在给定 $b,c$ 的图上求导。

$\partial_{J_{ij}^P}\Psi\ge0,\ \partial_{J_{ij}^\perp}\Psi\le0,\ \partial_{h_i}\Psi\ge0$。事实上给定其余全部两块长度后，$P$ 是同向场的 Ising 或圆周，另一块是无场圆周。含场块的 $X_f$ 与该块的一条点积或单点 $X_i$ 的条件协方差非负，与另一块的点积条件独立。固定 $b,c$ 时剩余长度有格条件，三种条件均值按所需方向单调。此论证也给 $f_i\langle X_i\rangle\ge0$。因本点长度只乘相接的边、场及本点的外腿，有
$$
 \begin{aligned}
  2b\partial_b\Psi
    &= f_i\langle X_i\rangle_{b,c}
        +h_i\partial_{h_i}\Psi+\sum_j J_{ij}\partial_{J_{ij}^P}\Psi,\\
  2c\partial_c\Psi
    &=\sum_j J_{ij}\partial_{J_{ij}^\perp}\Psi .
 \end{aligned}
$$
故固定 $a$ 时
$$
 \begin{aligned}
 q_i|\partial_{q_i}\psi| &\le \psi'(a),\\
 h_i|\partial_{h_i}\psi|+\sum_j J_{ij}
  \big(|\partial_{J_{ij}^P}\psi|+|\partial_{J_{ij}^\perp}\psi|\big)
                            &\le 2\psi'(a).
 \end{aligned}
$$
因为 $\psi'=q_i(\partial_b\Psi-\partial_c\Psi)$，且 $b,c\le q_i$。按[剥因子 (1)](pole.md)，$\|\psi'\|_\infty\le C_B U_i^h(f,h)/q_i$。

## 恢复边缘

$a$ 的密度为 $\operatorname{Beta}((N-2)/2,1)$ 乘固定 $b,c$ 后的配分，再归一。对 $q_i\partial_{q_i},h_i\partial_{h_i},J_{ij}\partial_{J_{ij}^P},J_{ij}\partial_{J_{ij}^\perp}$ 逐项求导，未归一配分对数的导数绝对值之和至多 $C_B$。直接在本点作用上求导，使用全部实际自旋长度至多一即可。因此恢复边缘时新添的协方差绝对值之和至多 $C_B\operatorname{osc}\psi$。这个结论先给出 (1) 的两组键版本。回到实际图后，所有横轴的单轴导数都相同，等于第二块导数的一半，含场轴的导数则是第一块导数减去该数的 $N-3$ 倍。即得 (1)。

## 钉住一批点

令 $D$ 内钉在单位方向 $e_X$，外部无额外场，记磁化为 $M_D(f)$，$i\notin D$。每边的 $J_{ij}$ 现在指原点积强度。在**未钉**零场原图上读 $U_i^0$，则
$$
 \boxed{\quad
       q_i|\partial_{q_i}M_D(f)|+
                   \sum_j J_{ij}|\partial_{J_{ij}} M_D(f)|
        \le \frac{C_B}{q_i}
                   \sum_{u\in D,\,v\notin D}J_{uv} U_i^0(f,v).
       \quad}                                                       \tag{2}
$$
$D$ 可任意大，钉住前的 $q_u$ 可趋零。这里 $B$ 只要求 $i$ 在原图的入射总强度有界。

确实用原单元[一批钉住的位置](../../../ising-to-o-n/work/non-gaussianity/rise/pin.md#一批钉住的位置)的场表 $h_u=t$ 于 $D$，$h_v=\sum_{u\in D}J_{uv}(1-\sqrt{q_u})$ 于其余点。$f$ 在 $D$ 置零，那里最终只补常数。本点半径求导时上述场不动。对跨入 $D$ 的键求导还要对 $h_i$ 求导，但带权的附加项总计至多 $h_i|\partial_{h_i}m_f|$，已有 (1)。先对每个固定有限图传入 $t\to\infty$，用有界测试收敛，包括所有固定的导数插入。对 (1) 右边原样用该文的局部转动及横向两块单调，得到 (2)。按非负性可将窗恢复为全部 $f$。

另一个推论是未钉图上取 $h=\epsilon g$，除以 $\epsilon$ 后送零，得到对一轴零场二点 $V(f,g)=\langle X_f X_g\rangle_0$ 的同一颗星估计
$$
       q_i|\partial_{q_i}V(f,g)|+
                 \sum_j J_{ij}\sum_d|\partial_{J_{ij}^d}V(f,g)|
                      \le C_B U_i^0(f,g)/q_i.
$$
只读半径且在零场时已有[更精确的有号常数](../../../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md)。
