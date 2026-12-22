# 任意储区增幅时由偶数角字恢复一次圈比较

**研究推导，待复核。** 取[一个公共通道](component.md)的角图。跨边仍是非负秩一，但现在允许储区 $T$ 内任意多点任意增大振幅，也允许每支内部有很多稀疏标记。所作假设是每支内部发生的同圈标记对数合计趋零。结论只针对有此结构的图。下面给出的指数尾是关于**入选强度**的，不用一般纯二荷窗的一致指数矩。

## 条件和结论

在一列有限铁磁 XY 图上，顶点分成 $T,B_1,\ldots,B_k$，$k$ 可增长。$B_j$ 之间无边，$J_{xy}/2=w_x b_y$ 对 $x\in B=\bigcup B_j,\ y\in T$，其中 $w,b$ 非负。各部分内的图任意。非负窗 $v_x$ 支在 $B$。取平方半径表 $a$，令
$$
 \begin{aligned}
     D&=\sum_x v_x a_x e^{2\mathrm i\theta_x},
     &P_{2n}(a)&=\langle |D|^{2n}\rangle_a ,\\
     E(a)&=\sum_j\sum_{x,y\in B_j}v_x v_y a_x a_y p_{xy}(a),
     &J_2(a)&=\tfrac12 P_2(a).
 \end{aligned}
$$
这里 $p_{xy}$ 是[同圈概率 (2)](../insert/point.md#只按圈号分组)，含 $p_{xx}=1/2$。依旋转不变性，$P_{2n}$ 只差一个固定倍数就是实部的 $2n$ 阶矩。

对任意两表 $a^+\ge a^-$，假定
$$
       J_2(a^\pm)=O(1),\qquad E(a^\pm)\to0,\qquad
       P_{2n}(a^+)-P_{2n}(a^-)\to0\quad(n\ge1).                    \tag{1}
$$
则对每个固定 $u\ge0$ 和 $\lambda>0$，
$$
             \boxed{\quad R_u(a^+)-R_u(a^-)\to0 .\quad}             \tag{2}
$$
$R_u$ 用[同圈分组 (1)](../insert/point.md#只按圈号分组)。若另有每个固定阶 $P_{2n}(a^\pm)=O_n(1)$，可不用两表有序。对有序表或[无序对耦合](../insert/order.md#双副本内的有序耦合)，$E$ 只需在大表检验，$P_{2n}$ 都属于该页可比较族。在其 $m$ 加权测度下若 $E(a^+)\to0$ 依测度成立，且有这里的图结构，则 (2) 也依测度成立。因若有反例，可由 $J_2$ 的紧性先截断，随后用可数族逐一对角选取满足 (1) 的确定性表。

## 先只读每支的开段

记 $\omega=(1+\lambda)u$。沿用[各支的悬挂腿和均匀接合](component.md#用二次谐波抽出单枚标记)。先抽
$$
          Q=\left|\sum_{y\in T}b_y\sqrt{a_y}\,e^{\mathrm i\theta_y}\right|
$$
的**全图**角边缘。给定 $Q$ 后，每个 $B_j$ 内按实场 $2Qw_x\sqrt{a_x}$ 抽其内部流、悬挂腿、配对及时间，各支独立；接回 $T$ 以前每支分为有两枚悬挂端的开段、以及不起于悬挂端的闭圈。对每个 $x\in B_j$ 记
$$
       p_x(Q)=\langle\cos(2\theta_x)\rangle_{B_j,Q},\quad
       m_j(Q)=\sum_{x\in B_j}v_x a_x p_x(Q),\quad
       M(Q)=\sum_j m_j(Q).
$$
$0\le p_x(Q)\le1$。令 $W_j$ 为该支全部开段的 $v$ 加权时间。由单枚标记的入选公式，
$\mathbb E[W_j\mid Q]=m_j(Q)$。

在每点按 $\omega v_x a_x$ 放独立 Poisson 标记，按时间分派给开段或闭圈。给定上述路径和时间，每支入选数独立，均值为 $\omega W_j$ 的 Poisson 数。接回 $T$ 是在开段上取共同的均匀置换。对同一支内任两枚入选标记，最终同圈的条件概率至少为一半，同段时则为一。于是由 Poisson 阶乘矩，
$$
                    \sum_j\mathbb E m_j(Q)^2
              \le \sum_j\mathbb E W_j^2\le 2 E(a).                 \tag{3}
$$
这里可用任意正 $\omega$ 核对，不计标记和自身成对。不同支的两标记只有各自入选且接合同圈才贡献，故还有
$$
             J_2(a)=E(a)+\tfrac12\sum_{j\ne l}
                                      \mathbb E[m_j(Q)m_l(Q)] ,
                \qquad \mathbb E M(Q)^2\le2 J_2(a).                 \tag{4}
$$

令
$$
   b_\lambda(n)=\prod_{i=0}^{n-1}
          \frac{1+\lambda+i}{(1+\lambda)(1+i)},\qquad
   L_\lambda(s)=e^{-s}\sum_{n=0}^\infty b_\lambda(n)s^n/n! .
$$
在没有同支两枚入选标记、也没有某个内部闭圈被标记两次的情形，标记分组的条件读数正是 $b_\lambda$ 作用于入选数，因为入选者位于互不相同的开段。前一例外的概率至多 $\omega^2 E(a)$，后一例外的概率至多 $\omega^2 E(a)/2$。这两个例外在接合以前就可判定，未用接合后的圈号来筛选均匀置换。因此
$$
   |R_u(a)-\mathbb E L_\lambda(\omega M(Q))|
          \le \tfrac32\omega^2 E(a)+\omega\sqrt{2E(a)} .            \tag{5}
$$
最后一项用 $L_\lambda$ 在非负轴一阶 Lipschitz 常数至多一，及
$\mathbb E(\sum_j W_j-M(Q))^2\le 2 E(a)$。后式只需给定 $Q$ 后各支独立及 (3)。

## 入选强度有指数尾

在每张图上有与图和 $v$ 无关的常数 $c,C>0$ 使得
$$
            \mathbb E\exp\big(c M(Q)/\sqrt{J_2(a)}\big)\le C         \tag{6}
$$
在 $J_2>0$ 时成立。零时由 (4) 取 $M=0$。

先记 $q^2=\mathbb E Q^2$。$Q$ 是全图非负磁窗的模。实部和虚部各有方差 $q^2/2$，由[单窗零点乘积](../amplitude/tilt.md#一根外腿的高阶相对估计)有该方差参数的次高斯估计。故 $q>0$ 时 $Q^2/q^2$ 有统一的指数尾，且 $\Pr(Q\ge q/2)$ 有统一正下界，后者也可直接由四阶界和 Cauchy 得到。$q=0$ 时各支外场为零。

另一方面 $p_x(t)$ 随 $t\ge0$ 不减，且
$$
                       p_x(ht)\le h^2 p_x(t),\qquad h\ge1.          \tag{7}
$$
单调性由有场余弦 Ginibre。对 $t>0$，在单支图取实场为 $t$ 对应的强度，以 $h$ 为放大系数。$p_x(ht)$ 是两枚同号腿 $e^{\mathrm i\theta_x}$ 的期望，虚部为零。按[逐次加腿 (2)](../tensor/flag.md#按固定标签逐次加一条腿)，将两腿和零腿的磁指数之比拆成两个正实部比，各自相对 $h=1$ 的增长至多 $h$。该有限图界无需磁场高斯假设。若点不接通外场，两端都为零，退化半径也可用连续性。

故 $M(q/2)\le C_0\sqrt{J_2}$ 由 (4) 和上述概率下界给出。对所有 $Q$ 有
$M(Q)\le M(q/2)\max(1,4Q^2/q^2)$。这就证明 (6)。

## 偶数角字的识别

对固定 $n\ge1$，在 $P_{2n}$ 中先只取 $2n$ 枚标签分别来自互不相同的支。该部分恰为
$$
                 \sum_{j_1,\ldots,j_{2n}}^{\ne}
                       \mathbb E\prod_{i=1}^{2n}m_{j_i}(Q) .
$$
确实给定储区角度后各支独立，单枚标记的相位来自公共合场，正负号数相等使总相位消去。与 $\mathbb E M(Q)^{2n}$ 的差至多
$\binom{2n}{2}\mathbb E[M(Q)^{2n-2}\sum_j m_j(Q)^2]$，由 (3)、(6) 在 $J_2$ 有界、$E\to0$ 时趋零。

两表有序时，$P_{2n}$ 展开成角字后的每一项都是非负且随半径不减，这是因为每一项都是一枚余弦的平均乘上非负半径权。故只取互不相同支以后，两表的差仍趋零。这一步没有要求 $P_{2n}$ 本身有界。

两表无序时，改用额外的固定阶矩界。给定储区角度后，令
$$
       D_j=\sum_{x\in B_j}v_x a_x e^{2\mathrm i\theta_x},
       \qquad
       Z=e^{2\mathrm i\arg\sum_{y\in T}
                           b_y\sqrt{a_y}e^{\mathrm i\theta_y}} M(Q)
$$
合场为零时取 $Z=0$。则 $\mathbb E[D\mid T]=Z$，$T$ 在条件号内表示全部储区角度。各支独立给
$$
       \mathbb E |D-Z|^2
                  \le \sum_j \mathbb E |D_j|^2 =2 E(a).            \tag{8}
$$
由 $P_{2n+2}(a^\pm)=O_n(1)$ 及 (6)、(8) 得
$P_{2n}(a^\pm)-\mathbb E M(Q^\pm)^{2n}\to0$。

至此两表的 $M$ 的任意固定偶次矩之差趋零。由 (6) 对任何共同弱聚点，乘独立公平符号后，两份实律都有原点邻域内的指数矩且所有阶矩相同，因此律相同。取绝对值收回非负的 $M$。由 $L_\lambda$ 的连续有界性和 (5) 即得 (2)。

这个结论对跨边只有一个通道的图成立，尚未把三维格点上相邻小胞间的多条边化为这种条件。各支同圈标记对代价小，单独并不意味着只有一个通道。
