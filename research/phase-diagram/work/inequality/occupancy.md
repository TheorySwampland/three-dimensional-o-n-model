# 三分量中一次行合并与总数的扩散

研究推导，待复核。沿用[两个划分的读法](../../../ising-to-o-n/work/longitudinal-zero/partition.md)。下文只改一对单标签行，同时读**全表一的总数**。仅其方差的符号，或仅其首零点的符号，或仅恰在中间的概率的符号，每个单独就足以推出三分量的一般两键正关联。两列时方差及所有实场比较成立，允许合并任意两行。多列情形尚未证明。

## 计数

有 $n$ 个标签，给两次划分 $\mathcal R,\mathcal C$，行列块大小为 $d_i$。每个标签看成从所在行到所在列的一条边。对每一位串读出各行、各列一的个数 $a,b$，满足 $|a|=|b|=k$。有这个读数的位串数记为 $B(a,b)$。令
$$
      A_k=\sum_{|a|=|b|=k}
             \frac{B(a,b)^2}{
             \prod_{i\in\mathcal R}\binom{d_i}{a_i}
             \prod_{j\in\mathcal C}\binom{d_j}{b_j}},\qquad
    p(z)=\sum_{k=0}^n A_k z^k .
$$
给 $K$ 分布 $\Pr(K=k)=A_k/p(1)$，记 $Y=2K-n$，律关于零对称。写 $P,Q$ 为两个划分在 $(\mathbb C^2)^{\otimes n}$ 上各块内的置换平均，$\Pi_k$ 为恰有 $k$ 个一的位串的投影。则
$$
       A_k=\operatorname{Tr}P Q\Pi_k,\qquad
       \mathbb E e^{tY}=
        \frac{\operatorname{Tr}(P Q\,\operatorname{diag}(e^{-t},e^t)^{\otimes n})}
                    {\operatorname{Tr}(P Q)} .                       \tag{1}
$$
这用[二元计数公式](../../../ising-to-o-n/work/longitudinal-zero/partition.md#二元计数的读法)，只须在每个次数上保留条件期望投影。

以撇号表示合并两行之后的读数。对每个 $k$ 有 $A'_k\le A_k$，因为 $P-P'$ 是正交投影，$Q,\Pi_k$ 也交换。合并两枚单标签行时，在两枚分别为一、零和零、一的两行中，给定其余行数及全部列数，写这两项的分子开方为 $b_1,b_2$。它们对 $A_k-A'_k$ 的贡献是 $(b_1-b_2)^2/2$ 除以相同的原分母。两位相同则没有贡献。

## 只比较一次合并

只考虑合并两个单标签行，假设对所有这样的划分有下列**某一条**。

1. $\mathbb E (Y')^2\ge\mathbb E Y^2$。
2. $\mathbb E e^{\mathrm i t Y'}$ 的最小正实零点不大于 $\mathbb E e^{\mathrm i tY}$ 的最小正实零点。若无零点则记为无穷。
3. $n$ 为偶数时，$A'_{n/2}/p'(1)\le A_{n/2}/p(1)$，这里以及以下 $p'$ 表示合并后的多项式，不指求导。

则三分量任意有限零场铁磁指数图有 $\operatorname{Cov}(C_{xy},C_{uv})\ge0$。只需在对应简单二分图上证明该假设，新合并的两枚来自不同列。

第三条还等价于对全部 $n$、与 $n$ 同奇偶的 $0\le h\le n$ 有
$$
                 \Pr(|Y'|\le h)\le\Pr(|Y|\le h).
$$
确实给原表外接一个独立分支，有 $h$ 个标签共一列，各占单独一行。该分支的多项式为 $1+z+\cdots+z^h$。用于 $n+h$ 个标签的第三条，正好给出上式。取 $h=0$ 得逆向。这个比较蕴含第一条。

### 列上的经典自旋

对二分图每边取权 $X_{ij}=(1+C_{ij})/2$，记归一化球面律为 $\mu$。由[二态自旋量的投影](../../../ising-to-o-n/work/longitudinal-zero/partition.md#一阶幂的二分图)，(1) 中实 $t$ 的右侧等于
$$
        \mu\prod_{j\in\mathcal C}
               (\cosh t-s_j^3\sinh t)^{-d_j-2}.                     \tag{2}
$$
可把第三轴定为位一对应的方向。为证 (2)，在大小为 $d$ 的列块作相干态积分。第三轴投影 $x=2u-1$，$u$ 在 $[0,1]$ 均匀。方位角积分后在位一数为 $k$ 的对称向量上，只需计算
$$
    \binom dk\int_0^1
      \frac{u^k(1-u)^{d-k}\,du}{((1-u)e^t+u e^{-t})^{d+2}}
               =\frac{e^{(2k-d)t}}{d+1}.
$$
代换 $u e^{-t}/((1-u)e^t+u e^{-t})$ 即得。各块分别代入 (1)，在行块也用无场的相干态积分，就得到 (2)。

令 $D_j=d_j+2$，$D=\sum_{j\in\mathcal C}D_j$，$S_D=\sum_{j\in\mathcal C}D_j s_j$。有精确式
$$
                \boxed{\qquad
                 \mathbb E Y^2=\tfrac13(\mu |S_D|^2-2D).
                         \qquad}                                    \tag{3}
$$
这是对 (2) 在零点微分两次，用 $\mu[(s_j^3)^2]=1/3$ 及共同转动不变性。

更一般地，独立取 $(T_j)$ 服从参数 $(D_j)$ 的 Dirichlet 律。则 $\sum_j T_j s_j^3$ 与下述随机数同律。先取 $K$，再取
$$
      2U-1,\qquad U\mid K\sim
             \operatorname{Beta}(K+|\mathcal C|,n-K+|\mathcal C|).
$$
确实，对任意 $a_j>0$，有 $\mathbb E(\sum T_j a_j)^{-D}=\prod a_j^{-D_j}$，这是先取独立 Gamma 再除以总和。应用于 (2) 两边，得到两律在 $|\theta|<1$ 上的 $\mathbb E(1-\theta x)^{-D}$ 相等，取系数即得。

### 给两个位置加读数

任取两测量 $uv,xy$，把所有原点放在列侧，用[一阶幂的二分图逼近](../../../ising-to-o-n/work/longitudinal-zero/partition.md#为什么一阶幂足够)中的偶长路径同时逼近全部指数边。固定这样的一张二分图。先在 $u,v$ 各接一个新的单标签行，合并这两个行相当于加一个共同的二度行点。积分后列侧的律恰按 $1+C_{uv}/3$ 重权。若 $u=v$，原问题中该测试为常数，可略。

另在 $x,y$ 各接 $m$ 个单标签行。这些叶不改旧自旋的联合律。用第一条及 (3)，两边除以 $m^2$，令 $m\to\infty$，便有合并后 $\mu' C_{xy}\ge\mu C_{xy}$，于是合并前 $\operatorname{Cov}_\mu(C_{xy},C_{uv})\ge0$。传入原图的逼近极限即得结论。允许两个测量重合或有公共点。

用第二条时，在 $x$ 接 $m$ 个、在 $y$ 接 $\lfloor\epsilon m\rfloor$ 个单标签行。把 $t$ 换成 $\mathrm i t/m$，由 (2) 右端在零附近的解析延拓，所得特征函数在复紧集上一致趋于
$$
                 f(t,\epsilon)=\mu e^{\mathrm i t(s_x^3+\epsilon s_y^3)} .
$$
这里每个因子取在 $t/m$ 的值，故不存在靠近的极点。实零点的首根分析只须 $\epsilon$ 小。由 $\mu[s_y\mid s_x]=(\mu C_{xy})s_x$，
$$
       f(t,\epsilon)=\frac{\sin t}t
           +\epsilon(\mu C_{xy})\,t\,\frac{d}{dt}\left(\frac{\sin t}t\right)
           +O(\epsilon^2).
$$
$\epsilon=0$ 的首根 $\pi$ 简单，于是 $\epsilon$ 充分小时首根仍简单且为 $\pi(1-\epsilon\mu C_{xy})+O(\epsilon^2)$。沿有限表的实零点趋于此首根，由紧收敛及根的变号得到，不必假设其它根的移动。合并后也一样。由第二条传到极限，再取 $\epsilon\downarrow0$ 得同一结论。

## 两列时的任意行合并

若只有两列，则任意两行合并都使 $\mathbb E e^{tY}$ 对所有实 $t$ 不减，特别第一条成立。

令两列的方向为 $u,v$，$x=(1+u\cdot v)/2$。一行分别有 $a,b$ 个标签在两列中。消去该行自旋后给出 $x$ 的权正比于
$$
                     W_{a,b}(x)=\sum_l\binom al\binom bl x^l ,
$$
这是[两个方向的对称张量范数](../../../ising-to-o-n/work/longitudinal-zero/spinor.md#两向量多项式的分解)，也可直接在给定方向的两态自旋量基上作二项式展开。合并两行时，
$$
          \frac{W_{a+c,b+d}(x)}{W_{a,b}(x)W_{c,d}(x)}
                         \quad\text{在 }[0,1]\text{ 上非减}.           \tag{4}
$$

为证 (4)，记 $m_{a,b}=x\partial_x\log W_{a,b}$，是以各级数项为权时次数的均值。$\theta=x\partial_x$，有
$$
 (1-x)\theta m_{a,b}=x(a-m_{a,b})(b-m_{a,b})-m_{a,b}^2 .
$$
这是逐项递推，$\theta m_{a,b}$ 等于次数方差。设 $m_1=m_{a,b},m_2=m_{c,d}$。则
$$
 x[(a-m_1)(d-m_2)+(b-m_1)(c-m_2)]-2m_1 m_2\ge0
$$
由算术几何平均及上述方差恒等式。故 $m_1+m_2$ 是 $m_{a+c,b+d}$ 同一方程的下解。三者在零点均为零，在 $[0,1]$ 上各自不超过原两参数的最小值。右端关于其均值在所用范围内非增，在差为正的开区间上 $m_1+m_2-m_{a+c,b+d}$ 只能不增，故全程非正。这就证明了 (4)。

所以合并后 $x$ 在似然比序下增加。取上述 Dirichlet 变量后，$\sum_j T_j s_j$ 的长度对 $x$ 非减，方向均匀。因此 (2) 在各个实 $t$ 不减，因为对称均匀坐标的 $(1-\theta x)^{-D}$ 的均值随支撑半径不减。这一证明也可用于其它行只通过这两列与外部相接、且所测量只用两列间角度的情形。

## 一个过强的逐项方向

一般不能要求 $A'_k/A_k$ 在 $k\le n/2$ 上单调。例如取四标签，行列交中标签数为
$$
      \begin{pmatrix}
         1&0\\ 0&1\\ 1&1
      \end{pmatrix}
        \quad\text{合并前两行，得到}\quad
      \begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
此时按定义得到 $A_0,A_1,A_2$ 为 $1,3/2,7/4$，合并后为 $1,1,5/4$。比值 $1,2/3,5/7$ 并不单调，归一后的中间概率则由 $7/27$ 降到 $5/21$。
