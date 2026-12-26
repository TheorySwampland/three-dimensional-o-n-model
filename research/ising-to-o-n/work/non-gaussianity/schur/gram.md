# 有号探针的一访余量与任意分量的径向导数

**研究推导，待复核。** [三阶三角界](triangle.md)中的一访余量在另一种极化下给出一个实对称阵。对秩未满的实场，该阵在任意有号探针上半正定。若场已张满内部空间，要证三角界仍只需检验几份二阶主子式。零场时可用同一个阵估计[沿普通桥的径向导数](entrance.md)，不对有号窗先取绝对值，且不限制 $N\le4$。

## 两条指定桥

有限铁磁球面图、固定整数 $N\ge2$，先不加二次项。取 $\mathbf X_i=\sqrt{2q_i}s_i$，$q_i>0$，作用为
$$
        \sum_{i<j}(J_{ij}/2)\mathbf X_i\cdot\mathbf X_j
                       +\sum_i h_i\cdot\mathbf X_i .
$$
写 $K(i,j)$ 为[标记核](../../continuity/real-wick.md#被标记的一条路)，按 $\mathbf X$ 的单位，不要求此时有空轴。$R(i,j;k,l)$ 是两条指定桥 $i\to j,k\to l$ 的质量，仍只标出普通边，不接实场，余图计原实场。桥均用[实际半径和时间](../traceaxis/active.md#普通链的绝对时间)。定义
$$
 \begin{aligned}
   A(i,j;k,l)&=K(i,j)K(k,l)-R(i,j;k,l),\\
   D_{ik}(b,c)&=\tfrac12\big[A(i,b;k,c)+A(i,c;k,b)\big].
 \end{aligned}
$$
四个外腿均按多线性延拓。特别 $D_{ik}(b,b)$ 就是[三角界 (1)](triangle.md#梯度与缺额)中的 $D_b(i,k)$。由指定桥的倒读和交换，
$$
  A(i,j;k,l)
       =D_{ik}(j,l)+D_{jk}(i,l)-D_{ij}(k,l).
                                                                    \tag{1}
$$
$i,j$ 等单点下标均代表单点列。

### 何处确实半正定

若有一根共同空轴，任一对非负窗 $i,k$ 均满足
$$
           \boxed{\qquad D_{ik}(b,b)\ge0
                        \quad\text{对全部实列 }b .\qquad}         \tag{2}
$$
在[三角界 (3)](triangle.md#梯度与缺额)给空轴加场 $\epsilon b$ 时，真实场比较只要求两端 $i,k$ 非负。新增的场本身可以有号，二阶项仍是 $-D_{ik}(b,b)$。这给 (2)，也允许原作用中有保留该轴的非负二次惩罚。注意 (2) 的矩阵指标是 $b$ 的位置。这里没有把 $b$ 固定后再断言关于 $i,k$ 的矩阵也是半正定。

## 场张满后的检验

仍不加二次项。对任意实单位方向 $v$，置 $w=(h_x\cdot v)_x$，$m_i^v=\mathbb E[v\cdot\mathbf X_i]$，$C^v(i,k)$ 为这根轴的普通协方差。对任何实场均有
$$
 \begin{aligned}
    m_i^v&=K(i,w),\\
    K(i,k)-C^v(i,k)&=D_{ik}(w,w),\\
     -\partial_{h_k^v} K(i,j)&=A(i,j;k,w).
 \end{aligned}                                                       \tag{3}
$$
第三行对带实场的标记核求导。确实，均值的外腿只可接场，普通二点的两外腿要么相接，要么各自接场。后一项正是 $R(i,w;k,w)$，减去均值积给出中式。对标记路分子求导，新增的一腿不能接到已标出的路，只可在余图中接场；分母求导给 $K(i,j)m_k^v$，故得第三行。三式也可对实场展开后逐项求和。

由实场比较，(3) 中的 $0\le D_{ik}(w,w)\le2K(i,k)$ 对非负 $i,k$ 成立。若对三枚单点 $i,j,k$ 及其循环排列有
$$
       D_{ik}(j,w)^2\le D_{ik}(j,j)D_{ik}(w,w),\qquad D_{ik}(j,j)\ge0 ,
                                                                    \tag{4}
$$
则由 $D_{ik}(j,j)\le K(i,j)K(k,j)$、(1) 与 (3) 立即有
$$
           |\partial_{h_k^v}K(i,j)|^2
                 \le18 K(i,j)K(j,k)K(k,i).
                                                                    \tag{5}
$$
只需对所有 $v$ 检验 (4)，左侧即可换成场梯度的全模平方。(4) 仅是每对位置上取 $j,w$ 这两个探针的主子式条件。满秩实场下尚未证得此条件。给定 (2) 时可直接用 (4)，但[原三角界](triangle.md)的常数更好。

## 零场下的有号半径导数

此节令 $h=0$，写 $V=K$。对一枚点 $i$，令 $l$ 为入射列 $l_k=J_{ik}/2$，$l_i=0$。给非负窗 $j$ 及有号实列 $b$，$b_i,j_i$ 均表示其第 $i$ 项。在以下公式中固定各列求导。则
$$
 \boxed{\begin{aligned}
   2q_i\partial_{q_i}V(j,b)
      ={}& V(j,i)\big[b_i+V(l,b)\big]
                 +\big[j_i+V(j,l)\big]V(i,b)\\
         &-N D_{ji}(b,l)-N D_{jl}(b,i)+(N-2)D_{il}(b,j).
 \end{aligned}}                                                       \tag{6}
$$
确实，两项显式端腿的导数分别给 $j_iV(i,b), b_i V(j,i)$。作用求导给
$\operatorname{Cov}(X^1(j)X^1(b),\mathbf X_i\cdot\mathbf X(l))$。直接按三种接法展开，这是
$$
       -N A(j,b;i,l)+R(j,i;b,l)+R(j,l;b,i).
$$
将两份 $R$ 展成乘积减 $A$，再用 (1) 就得到 (6)。

对 $D$ 用 (2) 的 Cauchy，每项第二个探针均非负，因此若用 $U$ 表 (6) 右端首行，则
$$
 \boxed{\begin{aligned}
  |2q_i\partial_{q_i}V(j,b)-U|
     \le{}&N\sqrt{V(j,l)V(i,l)D_{ji}(b,b)}
         +N\sqrt{V(j,i)V(l,i)D_{jl}(b,b)}\\
         &+(N-2)\sqrt{V(i,j)V(l,j)D_{il}(b,b)} .
 \end{aligned}}                                                       \tag{7}
$$
有号列 $b$ 在所有误差中以同一个有号二次型出现。任意固定 $b$，$D_{ik}(b,b)$ 对 $i,k$ 逐项非负，故可对 $i,k$ 作非负加权求和。

例如[单桥式 (2)](entrance.md#两个端点公式)中全程固定预测的版本，取 $j=P^* u_i(q)$、$b=b_g(q^0)$，可以在每一份余图上直接套用 (6)–(7)，不求首达系数本身的导数。若只看一份初图，$b$ 在全体 $S$ 上与自旋坐标正交时，还有
$$
       D_{ji}(b,b)=-R(j,b;i,b)
                    \qquad (\operatorname{supp}j\subset S).
$$
这并不在每份余图上保持。[双向半径导数](../traceaxis/slope.md)在三、四分量对非负端给更直接的真实时间比较，这里的误差尚需按真实前缀估计。
